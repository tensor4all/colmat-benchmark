#!/bin/bash
#SBATCH -p F1cpu
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 128
#SBATCH --exclusive
#SBATCH -t 24:00:00
#SBATCH -J p306.1-colmat80-team32
#SBATCH -o /home/k0156/k015600/work/p306.1/logs/%x.%j.out
#SBATCH -e /home/k0156/k015600/work/p306.1/logs/%x.%j.err
#
# p306.1: colmat-rs#80 Team32 scaling cells on ohtaka (one cell class per --exclusive job).
#
# Mode is required (all-classes-in-one-job is disallowed):
#   bash ohtaka-team32.sbatch prepare            # login node: cargo fetch against pinned Cargo.lock
#   sbatch ... ohtaka-team32.sbatch dry-run      # release build + 1 --smoke cell + record + validation
#   sbatch ... ohtaka-team32.sbatch real Seq     # 8 cells: n=128..1024 x {f64,c64}, 1T (CPU 0)
#   sbatch ... ohtaka-team32.sbatch real Team8   # 8 cells: n=128..1024 x {f64,c64}, 8T (CPUs 0-7)
#   sbatch ... ohtaka-team32.sbatch real Team32  # 2 cells: n=512,1024 x f64, 32T (CPUs 0-31)
#
# Total across the three real jobs: 18 cells, chained with --dependency=afterany:<prev job id>
# via data/probes/p306.1-colmat80/submit.sh (never afterok):
#   bash data/probes/p306.1-colmat80/submit.sh prepare
#   bash data/probes/p306.1-colmat80/submit.sh dry-run
#   bash data/probes/p306.1-colmat80/submit.sh real   # only after the owner's explicit yes
#
# Before submitting, on the ohtaka login node (network; compute nodes have no DNS):
#   git clone https://github.com/tensor4all/colmat-benchmark.git ~/work/p306.1/colmat-benchmark
#   git -C ~/work/p306.1/colmat-benchmark checkout <this branch>
#   git clone https://github.com/tensor4all/colmat-rs.git ~/work/p306.1/colmat-rs
#   git -C ~/work/p306.1/colmat-rs checkout --detach 273503a6915e2e4e1c21dd1831b9cabb3df5716f
#   bash ~/work/p306.1/colmat-benchmark/data/probes/p306.1-colmat80/submit.sh prepare
#
# The probe source is the existing colmat-rs#80 probe (p284.3/p287.1), built in release
# against the pinned colmat-rs checkout. Each cell class runs in its own --exclusive allocation;
# each cell is launched by srun with --ntasks=1 --cpus-per-task=<threads> --exact, and
# the probe reads back Cpus_allowed_list from /proc/self/status for validation.
set -u

MODE="${1:-}"
CELL_CLASS="${2:-}"
case "$MODE" in
    prepare|dry-run)
        if [ -n "$CELL_CLASS" ]; then
            echo "usage: $0 prepare | dry-run | real <Seq|Team8|Team32>" >&2
            exit 2
        fi
        ;;
    real)
        case "$CELL_CLASS" in
            Seq|Team8|Team32) ;;
            *)
                echo "ERROR: real mode requires one cell class: Seq, Team8, or Team32 (all-classes-in-one-job is disallowed)" >&2
                echo "usage: $0 prepare | dry-run | real <Seq|Team8|Team32>" >&2
                exit 2
                ;;
        esac
        ;;
    *)
        echo "usage: $0 prepare | dry-run | real <Seq|Team8|Team32>" >&2
        exit 2
        ;;
esac

export PATH="$HOME/.cargo/bin:/usr/bin:/bin:$PATH"
export RUSTUP_TOOLCHAIN=1.96.0
export CARGO_NET_OFFLINE=true
export CARGO_BUILD_JOBS="$(nproc 2>/dev/null || echo 1)"
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS FBENCH_TARGET_CPU FBENCH_TARGET_FEATURES

# The batch spool copy has no repo beside it; --chdir sets PWD to the checkout.
REPO_ROOT="${P306_REPO:-}"
if [ -z "$REPO_ROOT" ] || [ ! -f "$REPO_ROOT/data/probes/p287.1-colmat80/harness/generate.py" ]; then
    if [ -f "$PWD/data/probes/p287.1-colmat80/harness/generate.py" ]; then
        REPO_ROOT="$PWD"
    elif [ -f "${SLURM_SUBMIT_DIR:-}/data/probes/p287.1-colmat80/harness/generate.py" ]; then
        REPO_ROOT="$SLURM_SUBMIT_DIR"
    elif [ -f "$(dirname "$0")/../../../data/probes/p287.1-colmat80/harness/generate.py" ]; then
        REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
    else
        REPO_ROOT="$HOME/work/p306.1/colmat-benchmark"
    fi
fi
export REPO_ROOT
export P306_ROOT="${P306_ROOT:-$HOME/work/p306.1}"

PYTHON_BIN="${P306_PYTHON:-$HOME/venv-cb143/bin/python3}"
if [ ! -x "$PYTHON_BIN" ]; then PYTHON_BIN="$(command -v python3)"; fi
exec "$PYTHON_BIN" - "$MODE" "$CELL_CLASS" <<'PY'
import hashlib
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

MODE = sys.argv[1]
CELL_CLASS = sys.argv[2] if len(sys.argv) > 2 else ""
COLMAT_REV = "273503a6915e2e4e1c21dd1831b9cabb3df5716f"
CROSS_CHECK_RTOL = 5e-10
CELL_CLASSES = ("Seq", "Team8", "Team32")

WORK = Path(os.environ["P306_ROOT"]).expanduser().resolve()
REPO = Path(os.environ["REPO_ROOT"]).resolve()
COLMAT = WORK / "colmat-rs"
PROBE = WORK / "probe"
TARGET = WORK / "target-probe"
BIN = WORK / "bin" / "pfaffian-colmat-probe"
MATRICES = WORK / "matrices"
LOGS = WORK / "logs"
GENERATE = REPO / "data" / "probes" / "p287.1-colmat80" / "harness" / "generate.py"

PROBE_CARGO = """[package]
name = "pfaffian-colmat-probe"
version = "0.0.0"
edition = "2021"

[dependencies]
colmat = { path = "%s/faer" }
pulp = { version = "0.22.2", default-features = false, features = ["std", "x86-v3"] }

[profile.release]
debug = 0
""" % COLMAT

PROBE_MAIN = r'''use colmat::dyn_stack::{MemBuffer, MemStack};
use colmat::linalg::pfaffian::{pfaffian, pfaffian_scratch};
use colmat::traits::{ext::*, ComplexField};
use colmat::{c64, Mat, Par};
use std::env;
use std::fs;
use std::hint::black_box;
use std::time::{Duration, Instant};

struct Lane;
impl pulp::WithSimd for Lane {
    type Output = (&'static str, usize, usize);
    fn with_simd<S: pulp::Simd>(self, _: S) -> Self::Output {
        let real = std::mem::size_of::<S::f64s>() / 8;
        (
            std::any::type_name::<S>(),
            real,
            if S::IS_SCALAR { 1 } else { real / 2 },
        )
    }
}

fn read_cpus_allowed_list() -> String {
    let status = fs::read_to_string("/proc/self/status").unwrap_or_default();
    for line in status.lines() {
        if let Some(rest) = line.strip_prefix("Cpus_allowed_list:") {
            return rest.trim().to_string();
        }
    }
    String::new()
}

fn touch_env_path(var: &str, content: &str) {
    if let Ok(path) = env::var(var) {
        if !path.is_empty() {
            fs::write(&path, content).expect("failed to write marker/affinity file");
        }
    }
}

fn run<T: ComplexField<Real = f64>>(a: Mat<T>, dtype: &str, width: usize, smoke: bool) {
    let n = a.nrows();
    let cpus_allowed = read_cpus_allowed_list();
    touch_env_path("AFFINITY_OUT", &format!("{cpus_allowed}\n"));

    let mut mem = MemBuffer::new(pfaffian_scratch::<T>(n));
    let mut times = [0.0f64; 10];
    let mut iterations = [0u64; 10];
    let mut result = None;
    let prime_ms: u64 = env::var("PRIME_MS")
        .ok()
        .and_then(|s| s.parse().ok())
        .unwrap_or(2500);
    let sample_ms: u64 = env::var("SAMPLE_MS")
        .ok()
        .and_then(|s| s.parse().ok())
        .unwrap_or(500);

    let mut execute = |mut par: Par<'_>| {
        if smoke {
            result = Some(pfaffian(a.as_ref(), par.reborrow(), MemStack::new(&mut mem)).unwrap());
        } else {
            let priming = Instant::now();
            let mut warmups = 0u64;
            while warmups < 3 || priming.elapsed() < Duration::from_millis(prime_ms) {
                black_box(pfaffian(
                    black_box(a.as_ref()),
                    par.reborrow(),
                    MemStack::new(&mut mem),
                ))
                .unwrap();
                warmups += 1;
            }
            touch_env_path("ACTIVE_START_MARKER", "active\n");
            for i in 0..10 {
                let start = Instant::now();
                loop {
                    let value = black_box(pfaffian(
                        black_box(a.as_ref()),
                        par.reborrow(),
                        MemStack::new(&mut mem),
                    ));
                    result = Some(value.unwrap());
                    iterations[i] += 1;
                    if start.elapsed() >= Duration::from_millis(sample_ms) {
                        break;
                    }
                }
                times[i] = start.elapsed().as_secs_f64() / iterations[i] as f64;
            }
            touch_env_path("ACTIVE_END_MARKER", "done\n");
        }
    };

    if width == 0 {
        execute(Par::Seq);
    } else {
        colmat::team::with_team(width, execute);
    }

    let value = result.unwrap();
    assert!(value.real().is_finite() && value.imag().is_finite());

    let mut sorted = times;
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let median = (sorted[4] + sorted[5]) / 2.0;
    let q25 = sorted[2];
    let q75 = sorted[7];
    let (lane, real, complex) = pulp::Arch::new().dispatch(Lane);
    let impl_name = "colmat-default";
    let width_label = if width == 0 {
        "Seq".to_string()
    } else {
        format!("Team{width}")
    };
    let threads = if width == 0 { 1 } else { width };

    println!(
        "{{\"implementation\":\"{impl_name}\",\"width_label\":\"{width_label}\",\"n\":{n},\"dtype\":\"{dtype}\",\"threads\":{threads},\"width_arg\":{width},\"cpus_allowed\":\"{cpus_allowed}\",\"median_seconds\":{median:.17e},\"q25_seconds\":{q25:.17e},\"q75_seconds\":{q75:.17e},\"samples_seconds\":{times:?},\"batch_iterations\":{iterations:?},\"pf_re\":{:.17e},\"pf_im\":{:.17e},\"runtime_lane\":\"{lane}\",\"f64_lanes\":{real},\"c64_lanes\":{complex}}}",
        value.real(),
        value.imag()
    );
}

fn main() {
    let args: Vec<_> = env::args().collect();
    assert!(
        args.len() == 5 || (args.len() == 6 && args[5] == "--smoke"),
        "usage: pfaffian-colmat-probe MATRIX_BIN N DTYPE WIDTH [--smoke]"
    );
    let n: usize = args[2].parse().unwrap();
    let dtype = &args[3];
    let width: usize = args[4].parse().unwrap();
    let smoke = args.len() == 6 && args[5] == "--smoke";
    assert!(
        [0, 1, 4, 8, 32].contains(&width),
        "unsupported width {width}; allowed: 0 (Seq), 1, 4, 8, 32"
    );
    let bytes = fs::read(&args[1]).unwrap();
    assert_eq!(bytes.len() % 8, 0);
    let words: Vec<_> = bytes
        .chunks_exact(8)
        .map(|a| f64::from_le_bytes(a.try_into().unwrap()))
        .collect();
    if dtype == "f64" {
        assert_eq!(words.len(), n * n);
        run(Mat::<f64>::from_fn(n, n, |i, j| words[j * n + i]), dtype, width, smoke);
    } else {
        assert_eq!(dtype, "c64");
        assert_eq!(words.len(), n * n * 2);
        run(
            Mat::<c64>::from_fn(n, n, |i, j| {
                c64::new(words[(j * n + i) * 2], words[(j * n + i) * 2 + 1])
            }),
            dtype,
            width,
            smoke,
        );
    }
}
'''


def write_probe_sources():
    (PROBE / "src").mkdir(parents=True, exist_ok=True)
    (PROBE / "Cargo.toml").write_text(PROBE_CARGO)
    (PROBE / "src" / "main.rs").write_text(PROBE_MAIN)


def require_checkout():
    if not (COLMAT / ".git").exists():
        raise SystemExit(f"ERROR: missing colmat-rs checkout at {COLMAT} (stage it on the login node)")
    head = subprocess.check_output(["git", "-C", str(COLMAT), "rev-parse", "HEAD"], text=True).strip()
    if head != COLMAT_REV:
        raise SystemExit(f"ERROR: colmat-rs HEAD {head} != pinned {COLMAT_REV}")
    dirty = subprocess.check_output(["git", "-C", str(COLMAT), "status", "--porcelain"], text=True).strip()
    if dirty:
        raise SystemExit(f"ERROR: colmat-rs checkout is dirty:\n{dirty}")
    if not GENERATE.exists():
        raise SystemExit(f"ERROR: missing generator {GENERATE}")


def prepare():
    WORK.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    require_checkout()
    write_probe_sources()
    # Start from colmat-rs's own lock so the probe uses the same dependency versions
    # the pinned checkout declares (e.g. t4a-private-gemm-x86 0.1.33, not a newer semver).
    shutil.copy2(COLMAT / "Cargo.lock", PROBE / "Cargo.lock")
    env = os.environ.copy()
    env["CARGO_NET_OFFLINE"] = "false"
    env["RUSTUP_TOOLCHAIN"] = "1.96.0"
    env["PATH"] = str(Path.home() / ".cargo/bin") + ":" + env.get("PATH", "/usr/bin:/bin")
    proc = subprocess.run(
        ["cargo", "fetch", "--manifest-path", str(PROBE / "Cargo.toml")],
        env=env,
        text=True,
        capture_output=True,
    )
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)
    lock = PROBE / "Cargo.lock"
    if not lock.exists():
        raise SystemExit("ERROR: cargo fetch did not produce Cargo.lock")
    print(f"PREPARE OK: {PROBE} lock={lock} colmat={COLMAT_REV}")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def utc_now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def build():
    env = os.environ.copy()
    env["CARGO_NET_OFFLINE"] = "true"
    env["CARGO_TARGET_DIR"] = str(TARGET)
    env["RUSTUP_TOOLCHAIN"] = "1.96.0"
    env["CARGO_BUILD_JOBS"] = str(os.cpu_count() or 1)
    env["PATH"] = str(Path.home() / ".cargo/bin") + ":" + env.get("PATH", "/usr/bin:/bin")
    job_id = os.environ.get("SLURM_JOB_ID", "local")
    log = LOGS / f"build-probe.{job_id}.log"
    with open(log, "w") as fh:
        proc = subprocess.run(
            ["cargo", "build", "--release", "--offline", "--manifest-path", str(PROBE / "Cargo.toml")],
            env=env,
            stdout=fh,
            stderr=subprocess.STDOUT,
        )
    if proc.returncode != 0:
        tail = "\n".join(log.read_text(errors="replace").splitlines()[-40:])
        raise SystemExit(f"ERROR: release build failed (rc={proc.returncode}); see {log}\n{tail}")
    built = TARGET / "release" / "pfaffian-colmat-probe"
    if not built.exists():
        raise SystemExit(f"ERROR: build produced no {built}")
    BIN.parent.mkdir(parents=True, exist_ok=True)
    tmp_bin = BIN.with_name(f".{BIN.name}.tmp.{job_id}")
    shutil.copy2(built, tmp_bin)
    os.chmod(tmp_bin, 0o755)
    os.replace(tmp_bin, BIN)
    print(f"BUILD OK: {BIN} sha256={sha256_file(BIN)} log={log}")


def _matrices_valid():
    manifest = MATRICES / "manifest.json"
    if not manifest.exists():
        return False
    try:
        data = json.loads(manifest.read_text())
        recs = data.get("matrices", [])
        if not recs:
            return False
        for rec in recs:
            p = MATRICES / rec["path"]
            if not p.exists() or sha256_file(p) != rec["sha256"]:
                return False
        return True
    except Exception:
        return False


def generate_matrices():
    MATRICES.mkdir(parents=True, exist_ok=True)
    if _matrices_valid():
        print(f"MATRICES OK (cached): {MATRICES / 'manifest.json'}")
        return
    proc = subprocess.run([sys.executable, str(GENERATE), str(MATRICES)], text=True, capture_output=True)
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)
    manifest = MATRICES / "manifest.json"
    if not manifest.exists():
        raise SystemExit(f"ERROR: generator produced no {manifest}")
    data = json.loads(manifest.read_text())
    for rec in data["matrices"]:
        p = MATRICES / rec["path"]
        if not p.exists():
            raise SystemExit(f"ERROR: missing matrix {p}")
        if sha256_file(p) != rec["sha256"]:
            raise SystemExit(f"ERROR: matrix hash mismatch for {p}")


def expected_cpus(threads):
    return "0" if threads == 1 else f"0-{threads - 1}"


def class_cells(cell_class):
    if cell_class == "Seq":
        return [
            (n, dtype, 0, "Seq", 1, "0")
            for n in (128, 256, 512, 1024)
            for dtype in ("f64", "c64")
        ]
    if cell_class == "Team8":
        return [
            (n, dtype, 8, "Team8", 8, "0-7")
            for n in (128, 256, 512, 1024)
            for dtype in ("f64", "c64")
        ]
    if cell_class == "Team32":
        return [
            (n, "f64", 32, "Team32", 32, "0-31")
            for n in (512, 1024)
        ]
    raise SystemExit(f"ERROR: unknown cell class {cell_class!r}; expected one of {CELL_CLASSES}")


ALL_REAL_CELLS = [cell for cls in CELL_CLASSES for cell in class_cells(cls)]
assert len(ALL_REAL_CELLS) == 18, len(ALL_REAL_CELLS)


def cell_list(mode, cell_class):
    if mode == "dry-run":
        return [(128, "f64", 0, "Seq", 1, "0")]
    if mode == "real":
        return class_cells(cell_class)
    raise SystemExit(f"ERROR: unsupported mode {mode!r}")


def run_cells(mode, cell_class):
    job_id = os.environ.get("SLURM_JOB_ID", "")
    if not job_id:
        raise SystemExit("ERROR: SLURM_JOB_ID not set; refusing to run outside Slurm")
    cpu_model = ""
    for line in subprocess.check_output(["lscpu"], text=True).splitlines():
        if line.startswith("Model name:"):
            cpu_model = line.split(":", 1)[1].strip()
            break
    if "EPYC 7702" not in cpu_model:
        raise SystemExit(f"ERROR: not an ohtaka-cpu node: {cpu_model}")
    nproc = os.cpu_count() or 0
    if nproc != 128:
        raise SystemExit(f"ERROR: expected nproc=128, got {nproc}")
    host = platform.node()

    effective_class = "Seq" if mode == "dry-run" else cell_class
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    if mode == "dry-run":
        run_group = None
        run_dir = WORK / "dry-run" / f"{ts}-dry-run-j{job_id}"
    else:
        run_group = os.environ.get("P306_RUN_GROUP", "").strip() or f"{ts}-j{job_id}"
        run_dir = WORK / "results" / run_group / f"{effective_class}-j{job_id}"

    raw_dir = run_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    records_path = run_dir / "records.jsonl"
    if records_path.exists():
        records_path.unlink()

    cells = cell_list(mode, effective_class)
    smoke = mode == "dry-run"
    run_started = utc_now()
    for n, dtype, width, label, threads, cpus_expected in cells:
        tag = f"{n}-{dtype}-{label}"
        mat = MATRICES / f"n{n}-{dtype}.bin"
        affinity = raw_dir / f"{tag}.affinity"
        if affinity.exists():
            affinity.unlink()
        env = os.environ.copy()
        env["PRIME_MS"] = "2500"
        env["SAMPLE_MS"] = "500"
        env["AFFINITY_OUT"] = str(affinity)
        env.pop("ACTIVE_START_MARKER", None)
        env.pop("ACTIVE_END_MARKER", None)
        for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
            if width == 0:
                env[k] = "1"
            else:
                env.pop(k, None)
        cmd = [
            "srun", "--ntasks=1", f"--cpus-per-task={threads}", "--exact",
            str(BIN), str(mat), str(n), dtype, str(width),
        ]
        if smoke:
            cmd.append("--smoke")
        cell_started = utc_now()
        t0 = time.time()
        proc = subprocess.run(cmd, env=env, text=True, capture_output=True)
        elapsed = time.time() - t0
        (raw_dir / f"{tag}.out").write_text(proc.stdout)
        (raw_dir / f"{tag}.err").write_text(proc.stderr)
        row = {
            "colmat_sha": COLMAT_REV,
            "mode": mode,
            "cell_class": effective_class,
            "status": "ok",
            "job_id": job_id,
            "host": host,
            "nproc": nproc,
            "cpu_model": cpu_model,
            "profile": "ohtaka-cpu",
            "placement": "allocated",
            "n": n,
            "dtype": dtype,
            "width_label": label,
            "width_arg": width,
            "threads": threads,
            "expected_cpus": cpus_expected,
            "smoke": smoke,
        }
        if run_group is not None:
            row["run_group"] = run_group
        if proc.returncode != 0:
            row["status"] = "failed"
            row["error"] = f"probe rc={proc.returncode} stderr={proc.stderr[-500:]}"
        else:
            lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
            try:
                rec = json.loads(lines[-1])
            except Exception as exc:
                row["status"] = "failed"
                row["error"] = f"cannot parse probe output: {exc}"
                rec = None
            if rec is not None:
                cpus_allowed = str(rec.get("cpus_allowed", "")).strip()
                if not cpus_allowed and affinity.exists():
                    cpus_allowed = affinity.read_text().strip()
                row["cpus_allowed"] = cpus_allowed
                row["affinity_ok"] = cpus_allowed == cpus_expected
                row["runtime_lane"] = rec.get("runtime_lane", "")
                row["f64_lanes"] = rec.get("f64_lanes", 0)
                row["c64_lanes"] = rec.get("c64_lanes", 0)
                row["pf_re"] = rec.get("pf_re")
                row["pf_im"] = rec.get("pf_im")
                if smoke:
                    row["timing"] = None
                    row["timing_note"] = "dry-run --smoke cell; no timing recorded"
                else:
                    row["timing"] = {
                        "median_seconds": rec.get("median_seconds"),
                        "q25_seconds": rec.get("q25_seconds"),
                        "q75_seconds": rec.get("q75_seconds"),
                        "samples_seconds": rec.get("samples_seconds"),
                        "batch_iterations": rec.get("batch_iterations"),
                    }
                if not row["affinity_ok"]:
                    row["status"] = "failed"
                    row["error"] = f"affinity mismatch: got {cpus_allowed!r}, expected {cpus_expected!r}"
        row["wall_seconds"] = round(elapsed, 6)
        row["started_at"] = cell_started
        row["finished_at"] = utc_now()
        with open(records_path, "a") as fh:
            fh.write(json.dumps(row) + "\n")
        print(f"cell {tag}: status={row['status']} affinity={row.get('affinity_ok')} wall={elapsed:.3f}s", flush=True)
        if mode == "dry-run" and row["status"] != "ok":
            break

    manifest = {
        "schema": "p306.1-colmat80/2",
        "mode": mode,
        "cell_class": effective_class,
        "run_group": run_group,
        "dry_run": smoke,
        "colmat_sha": COLMAT_REV,
        "colmat_rs_checkout": str(COLMAT),
        "job_id": job_id,
        "host": host,
        "cpu_model": cpu_model,
        "nproc": nproc,
        "profile": "ohtaka-cpu",
        "placement": "allocated",
        "binary": str(BIN),
        "binary_sha256": sha256_file(BIN),
        "build": {
            "profile": "release",
            "features": "default",
            "rustup_toolchain": "1.96.0",
            "rustflags": "",
            "target_cpu_native": False,
            "offline": True,
        },
        "cells": [
            {"n": n, "dtype": dtype, "width_arg": width, "width_label": label,
             "threads": threads, "expected_cpus": cpus_expected}
            for n, dtype, width, label, threads, cpus_expected in cells
        ],
        "records_file": "records.jsonl",
        "matrices_manifest_sha256": sha256_file(MATRICES / "manifest.json"),
        "slurm": {
            "submit_dir": os.environ.get("SLURM_SUBMIT_DIR", ""),
            "partition": os.environ.get("SLURM_JOB_PARTITION", ""),
            "job_name": os.environ.get("SLURM_JOB_NAME", ""),
            "dependency": os.environ.get("SLURM_JOB_DEPENDENCY", ""),
        },
        "started_at": run_started,
        "finished_at": utc_now(),
    }
    (run_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")

    errors = validate(run_dir, cells, mode, effective_class)
    validation = {
        "ok": not errors,
        "errors": errors,
        "checked_at": utc_now(),
        "run_dir": str(run_dir),
        "cell_class": effective_class,
        "colmat_sha": COLMAT_REV,
    }
    (run_dir / "validation.json").write_text(json.dumps(validation, indent=2) + "\n")
    if errors:
        for err in errors:
            print(f"VALIDATION ERROR: {err}", file=sys.stderr)
        print(f"RUN DIR: {run_dir}")
        return 1
    print(f"VALIDATION OK: {run_dir}")
    return 0


def _load_seq_reference(group_dir):
    seq_dirs = sorted(group_dir.glob("Seq-j*"), reverse=True)
    for seq_dir in seq_dirs:
        rec_path = seq_dir / "records.jsonl"
        if not rec_path.exists():
            continue
        refs = {}
        with open(rec_path) as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except Exception:
                    continue
                if (row.get("colmat_sha") == COLMAT_REV and row.get("status") == "ok" and
                        row.get("width_label") == "Seq" and
                        isinstance(row.get("pf_re"), (int, float)) and
                        isinstance(row.get("pf_im"), (int, float))):
                    refs[(row.get("n"), row.get("dtype"))] = row
        if refs:
            return rec_path, refs
    return None, {}


def validate(run_dir, cells, mode, cell_class):
    errors = []
    records_path = run_dir / "records.jsonl"
    manifest_path = run_dir / "manifest.json"
    if not records_path.exists():
        return [f"missing {records_path}"]
    if not manifest_path.exists():
        return [f"missing {manifest_path}"]
    manifest = json.loads(manifest_path.read_text())
    if manifest.get("colmat_sha") != COLMAT_REV or not re.fullmatch(r"[0-9a-f]{40}", str(manifest.get("colmat_sha", ""))):
        errors.append(f"manifest colmat_sha is not the pinned 40-hex revision: {manifest.get('colmat_sha')!r}")
    if manifest.get("cell_class") != cell_class:
        errors.append(f"manifest cell_class is {manifest.get('cell_class')!r}, expected {cell_class!r}")
    if manifest.get("binary_sha256") != sha256_file(BIN):
        errors.append("manifest binary_sha256 does not match the built binary")
    if manifest.get("job_id") != os.environ.get("SLURM_JOB_ID", ""):
        errors.append("manifest job_id does not match SLURM_JOB_ID")
    if manifest.get("nproc") != 128:
        errors.append(f"manifest nproc is {manifest.get('nproc')}, expected 128")
    if manifest.get("dry_run") != (mode == "dry-run"):
        errors.append("manifest dry_run flag does not match mode")

    rows = []
    with open(records_path) as fh:
        for i, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except Exception as exc:
                errors.append(f"records.jsonl line {i}: invalid JSON: {exc}")
                continue
            rows.append(row)
    if len(rows) != len(cells):
        errors.append(f"records.jsonl has {len(rows)} rows, expected {len(cells)}")
    expected = {(n, dtype, width, label, threads, cpus) for n, dtype, width, label, threads, cpus in cells}
    seen = set()
    for idx, row in enumerate(rows, 1):
        keys = list(row.keys())
        if not keys or keys[0] != "colmat_sha":
            errors.append(f"row {idx}: first field is {keys[0] if keys else None!r}, expected 'colmat_sha'")
        sha = row.get("colmat_sha")
        if sha != COLMAT_REV or not re.fullmatch(r"[0-9a-f]{40}", str(sha or "")):
            errors.append(f"row {idx}: colmat_sha is not the pinned 40-hex revision: {sha!r}")
        if row.get("cell_class") != cell_class:
            errors.append(f"row {idx}: cell_class {row.get('cell_class')!r} != {cell_class!r}")
        key = (row.get("n"), row.get("dtype"), row.get("width_arg"), row.get("width_label"),
               row.get("threads"), row.get("expected_cpus"))
        if key in seen:
            errors.append(f"row {idx}: duplicate cell {key}")
        seen.add(key)
        if key not in expected:
            errors.append(f"row {idx}: unexpected cell {key}")
        if row.get("status") != "ok":
            errors.append(f"row {idx}: status {row.get('status')!r} error={row.get('error', '')}")
        if row.get("cpus_allowed") != row.get("expected_cpus") or row.get("affinity_ok") is not True:
            errors.append(f"row {idx}: affinity {row.get('cpus_allowed')!r} != expected {row.get('expected_cpus')!r}")
        if not row.get("runtime_lane"):
            errors.append(f"row {idx}: missing runtime_lane")
        if not (isinstance(row.get("f64_lanes"), int) and row["f64_lanes"] > 0 and
                isinstance(row.get("c64_lanes"), int) and row["c64_lanes"] > 0):
            errors.append(f"row {idx}: invalid lane counts {row.get('f64_lanes')}/{row.get('c64_lanes')}")
        pf_re, pf_im = row.get("pf_re"), row.get("pf_im")
        if not (isinstance(pf_re, (int, float)) and isinstance(pf_im, (int, float)) and
                math.isfinite(pf_re) and math.isfinite(pf_im)):
            errors.append(f"row {idx}: non-finite Pfaffian {pf_re}/{pf_im}")
        if not row.get("started_at") or not row.get("finished_at"):
            errors.append(f"row {idx}: missing started_at/finished_at")
        if mode == "dry-run":
            if row.get("smoke") is not True:
                errors.append(f"row {idx}: dry-run row is not a --smoke cell")
            if row.get("timing") is not None:
                errors.append(f"row {idx}: dry-run row carries timing data")
        else:
            timing = row.get("timing")
            if not isinstance(timing, dict):
                errors.append(f"row {idx}: missing timing")
            else:
                samples = timing.get("samples_seconds")
                if not (isinstance(samples, list) and len(samples) == 10 and all(
                        isinstance(v, (int, float)) and v > 0 for v in samples)):
                    errors.append(f"row {idx}: timing.samples_seconds is not 10 positive samples")
                med = timing.get("median_seconds")
                if not (isinstance(med, (int, float)) and med > 0):
                    errors.append(f"row {idx}: timing.median_seconds is not positive")
    missing = expected - seen
    if missing:
        errors.append(f"missing cells: {sorted(missing)}")

    if mode == "real" and cell_class != "Seq":
        seq_path, refs = _load_seq_reference(run_dir.parent)
        if not refs:
            (run_dir / "cross_checks.json").write_text(json.dumps({
                "status": "seq_reference_unavailable",
                "rtol": CROSS_CHECK_RTOL,
                "note": "no completed Seq job in run group yet; cross-check deferred",
                "checks": [],
            }, indent=2) + "\n")
        else:
            cross = []
            for row in rows:
                n, dtype, label = row.get("n"), row.get("dtype"), row.get("width_label")
                ref = refs.get((n, dtype))
                if ref is None:
                    errors.append(f"no Seq reference row for n={n} dtype={dtype} in {seq_path}")
                    continue
                diff = max(abs(row["pf_re"] - ref["pf_re"]), abs(row["pf_im"] - ref["pf_im"]))
                scale = max(abs(row["pf_re"]), abs(row["pf_im"]),
                            abs(ref["pf_re"]), abs(ref["pf_im"]), 1e-300)
                ok = diff <= CROSS_CHECK_RTOL * scale
                cross.append({"n": n, "dtype": dtype, "label": label, "match_seq": ok, "max_abs_diff": diff})
                if not ok:
                    errors.append(f"n={n} {dtype} {label} Pfaffian differs from Seq: {diff} > {CROSS_CHECK_RTOL}*{scale}")
            (run_dir / "cross_checks.json").write_text(json.dumps({
                "status": "checked",
                "rtol": CROSS_CHECK_RTOL,
                "seq_records": str(seq_path),
                "checks": cross,
            }, indent=2) + "\n")
    return errors


if MODE == "prepare":
    prepare()
    raise SystemExit(0)

require_checkout()
write_probe_sources()
generate_matrices()
build()
raise SystemExit(run_cells(MODE, CELL_CLASS))
PY

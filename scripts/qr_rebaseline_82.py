#!/usr/bin/env python3
"""Runner, dry-run planner, and summarizer for tensor4all/colmat-rs#82 QR re-baseline.

Measures tall-skinny QR (`qr_factor` and `qr`, 4096x256, f64, column-major F order)
across 1, 4, and 8 threads on the MKL arm (`colmat`, `faer`, `lapack-mkl`) at the
pinned `tensor4all/colmat-rs` `main` full SHA, following colmat-benchmark protocol:
- Hardware profile & L3-disjoint observer sets: `benchmarks/profiles.yaml` (`evo2-zen5-16c-smt-off`)
- Execution & idle guard: `benchmarks/scripts/pinned.sh` with `PINNED_RETRIES=8`
- Frequency attribution: `FreqSampler` (`scripts/p100/measure.py`) over `PINNED_BOUNDARY_FD`
  at 20 ms interval; 2,000,000 kHz (`scaling_min_freq`) readings from `scaling_cur_freq`
  are classified as idle samples and excluded from the active-only verdict against the
  recorded 2,850,000 kHz threshold.
- One cell (one thread count) per exclusive Slurm job on `evo2` partition `perf`.
- Ambient vendor thread variables (`benchmarks/campaign.yaml` `vendor_env`) are stripped
  before every `fbench` invocation.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import pathlib
import shlex
import socket
import statistics
import subprocess
import sys
import threading
from dataclasses import dataclass

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from evo2_placement import resolve_placement  # noqa: E402
from p100 import measure as p100_measure  # noqa: E402

CAMPAIGN_ID = "qr-rebaseline-82"
DEFAULT_PROFILE = "evo2-zen5-16c-smt-off"
TARGET_COLMAT_SHA = "e54107a19fd79b6852746f2c92adef765d2fb941"
TARGET_UPSTREAM_REF = "faer-v0.24.4"
TARGET_SHAPE = "4096x256"
TARGET_DTYPE = "f64"
TARGET_ORDER = "f"
TARGET_FAMILIES = ("qr_factor", "qr")
TARGET_ROWS = ("colmat", "faer", "lapack-mkl")
TARGET_THREADS = (1, 4, 8)
TARGET_VENDOR = "mkl"

FROZEN_PRIME_MS = 250
FROZEN_REPS = 5
FROZEN_AA = 3
FROZEN_STATISTIC = "median"
FROZEN_PINNED_RETRIES = 8
EXPECTED_MAX_FREQ_KHZ = 3_000_000
EXPECTED_GOVERNOR = "performance"
EXPECTED_BOOST = "0"
FREQ_THRESHOLD_KHZ = p100_measure.FREQ_THRESHOLD_KHZ  # 2_850_000
FREQ_FLOOR_MHZ = FREQ_THRESHOLD_KHZ / 1000.0
IDLE_FREQ_KHZ = p100_measure.IDLE_FREQ_KHZ  # 2_000_000

DEFAULT_VENDOR_ENV = (
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "MKL_DOMAIN_NUM_THREADS",
    "MKL_INTERFACE_LAYER",
    "MKL_THREADING_LAYER",
    "MKL_DYNAMIC",
    "MKL_ENABLE_INSTRUCTIONS",
    "MKL_CBWR",
    "BLIS_NUM_THREADS",
    "FLA_NUM_THREADS",
    "OMP_NUM_THREADS",
    "OMP_THREAD_LIMIT",
    "OMP_PROC_BIND",
    "OMP_PLACES",
    "KMP_AFFINITY",
    "GOMP_CPU_AFFINITY",
    "RAYON_NUM_THREADS",
)

TSV_COLUMNS = [
    "colmat_sha",
    "upstream_faer_sha",
    "harness_sha",
    "campaign",
    "cell_id",
    "slurm_job_id",
    "host",
    "profile",
    "nproc",
    "governor",
    "boost",
    "scaling_max_freq_khz",
    "cpus_measured",
    "cpus_observer",
    "placement",
    "cpus_effective",
    "vendor",
    "family",
    "dtype",
    "order",
    "m",
    "n",
    "threads",
    "backend",
    "aa_repeat",
    "prime_ms",
    "reps",
    "statistic",
    "time_ms",
    "mhz_min",
    "mhz_median",
    "mhz_max",
    "freq_threshold_khz",
    "freq_source",
    "active_samples",
    "idle_samples",
    "freq_verdict",
    "status",
    "note",
]


@dataclass(frozen=True)
class CellSpec:
    cell_id: str
    threads: int
    shape: str = TARGET_SHAPE
    dtype: str = TARGET_DTYPE
    order: str = TARGET_ORDER
    vendor: str = TARGET_VENDOR
    families: tuple[str, ...] = TARGET_FAMILIES
    rows: tuple[str, ...] = TARGET_ROWS


def build_cell_grid() -> list[CellSpec]:
    """Return the 3 exclusive per-thread cells for colmat-rs#82 QR re-baseline."""
    return [
        CellSpec(cell_id=f"qr-4096x256-f64-f-{t}t", threads=t)
        for t in TARGET_THREADS
    ]


def load_vendor_env_keys(harness: pathlib.Path) -> tuple[str, ...]:
    """Read vendor_env list from benchmarks/campaign.yaml, falling back to DEFAULT_VENDOR_ENV."""
    cfg_path = harness / "benchmarks/campaign.yaml"
    if cfg_path.exists():
        cfg = yaml.safe_load(cfg_path.read_text())
        keys = cfg.get("vendor_env")
        if isinstance(keys, list) and keys:
            return tuple(str(k) for k in keys)
    return DEFAULT_VENDOR_ENV


def clean_measurement_env(
    base_env: dict[str, str],
    harness: pathlib.Path,
    extra: dict[str, str] | None = None,
) -> dict[str, str]:
    """Return an environment with ambient vendor/thread vars stripped before extra overrides."""
    env = dict(base_env)
    for key in load_vendor_env_keys(harness):
        env.pop(key, None)
    if extra:
        env.update(extra)
    return env


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_rev_parse(repo: pathlib.Path, ref: str = "HEAD") -> str:
    return subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", ref], text=True
    ).strip()


def read_online_cpus(cpu_root: pathlib.Path) -> list[int]:
    online_path = cpu_root / "online"
    if online_path.exists():
        return p100_measure.parse_cpus(online_path.read_text().strip())
    out: list[int] = []
    for child in sorted(cpu_root.glob("cpu[0-9]*")):
        suffix = child.name[3:]
        if suffix.isdigit():
            out.append(int(suffix))
    return sorted(out)


def read_power_state(cpu_root: pathlib.Path | None = None) -> dict:
    """Read live governor, boost (per-CPU priority over whole-host), and scaling_max_freq."""
    root = (
        pathlib.Path(os.environ.get("QR82_CPU_ROOT", "/sys/devices/system/cpu"))
        if cpu_root is None
        else pathlib.Path(cpu_root)
    )
    cpus = read_online_cpus(root)
    govs: set[str] = set()
    max_freqs: set[int] = set()
    per_cpu_boosts: list[str] = []
    for c in cpus:
        g_path = root / f"cpu{c}/cpufreq/scaling_governor"
        if g_path.exists():
            govs.add(g_path.read_text().strip())
        mf_path = root / f"cpu{c}/cpufreq/scaling_max_freq"
        if mf_path.exists():
            max_freqs.add(int(mf_path.read_text().strip()))
        b_path = root / f"cpu{c}/cpufreq/boost"
        if b_path.exists():
            per_cpu_boosts.append(b_path.read_text().strip())

    if cpus and len(per_cpu_boosts) == len(cpus):
        boost_vals = sorted(set(per_cpu_boosts))
        boost_str = boost_vals[0] if len(boost_vals) == 1 else ",".join(boost_vals)
        boost_source = "per-cpu"
    else:
        g_boost = root / "cpufreq/boost"
        boost_str = g_boost.read_text().strip() if g_boost.exists() else "unknown"
        boost_source = "global"

    gov_list = sorted(govs)
    gov_str = gov_list[0] if len(gov_list) == 1 else (",".join(gov_list) if gov_list else "unknown")
    mf_list = sorted(max_freqs)
    mf_str = str(mf_list[0]) if len(mf_list) == 1 else (",".join(str(x) for x in mf_list) if mf_list else "unknown")
    return {
        "online_cpus": len(cpus),
        "governor": gov_str,
        "boost": boost_str,
        "boost_source": boost_source,
        "scaling_max_freq_khz": mf_str,
    }


def evaluate_power_and_freq_guard(
    power_before: dict, power_after: dict, freq_meta: dict
) -> tuple[bool, list[str]]:
    """Fail-closed guard on governor/boost/max-freq and active-only MHz >= 2850 MHz.

    Idle samples at 2,000,000 kHz (`scaling_min_freq`) are separated by `FreqSampler`
    into `idle_samples` and excluded from `active_samples` / `mhz_min` / `freq_verdict`,
    while `freq_threshold_khz` (2,850,000) is always recorded.
    """
    reasons: list[str] = []
    for tag, p in (("before", power_before), ("after", power_after)):
        if p.get("governor") != EXPECTED_GOVERNOR:
            reasons.append(f"governor_{tag}={p.get('governor')!r} != {EXPECTED_GOVERNOR!r}")
        if p.get("boost") != EXPECTED_BOOST:
            reasons.append(f"boost_{tag}={p.get('boost')!r} != {EXPECTED_BOOST!r}")
        if str(p.get("scaling_max_freq_khz")) != str(EXPECTED_MAX_FREQ_KHZ):
            reasons.append(
                f"scaling_max_freq_{tag}={p.get('scaling_max_freq_khz')!r} != {EXPECTED_MAX_FREQ_KHZ}"
            )

    verdict = freq_meta.get("freq_verdict")
    mhz_min = freq_meta.get("mhz_min")
    active = int(freq_meta.get("active_samples", 0) or 0)
    if verdict != "PASS":
        reasons.append(
            f"freq_verdict={verdict!r} (active_samples={active}, "
            f"idle_samples={freq_meta.get('idle_samples', 0)}, "
            f"mhz_min={mhz_min}, threshold_khz={FREQ_THRESHOLD_KHZ})"
        )
    if active <= 0 or mhz_min is None:
        reasons.append("no active frequency samples recorded")
    elif float(mhz_min) < FREQ_FLOOR_MHZ:
        reasons.append(f"observed active mhz_min={mhz_min} < floor {FREQ_FLOOR_MHZ} MHz")

    return (len(reasons) == 0), reasons


def build_fbench_mkl(
    harness: pathlib.Path,
    colmat_repo: pathlib.Path,
    upstream_repo: pathlib.Path,
    out_dir: pathlib.Path,
    profile: str,
) -> tuple[pathlib.Path, dict[str, str]]:
    """Build fbench with --vendor mkl using build_for_faer_rev.sh and safe CARGO_BUILD_JOBS."""
    out_dir.mkdir(parents=True, exist_ok=True)
    env_file = out_dir / "build.env"
    env = os.environ.copy()
    for var in (
        "BENCH_BUILD_PROFILE",
        "FBENCH_FORK_EXTRA_FEATURES",
        "FBENCH_OPENBLAS_SYSTEM",
        "FBENCH_TARGET_CPU",
        "FBENCH_TARGET_FEATURES",
        "RUSTFLAGS",
        "CARGO_ENCODED_RUSTFLAGS",
    ):
        env.pop(var, None)
    env["BENCH_VENDOR"] = TARGET_VENDOR
    env["CARGO_BUILD_JOBS"] = os.environ.get("QR82_CARGO_BUILD_JOBS", "4")
    env["FBENCH_PYTHON"] = sys.executable

    cmd = [
        str(harness / "scripts/build_for_faer_rev.sh"),
        "--checkout", str(colmat_repo),
        "--upstream", str(upstream_repo),
        "--vendor", TARGET_VENDOR,
        "--out", str(env_file),
        "--bin", "fbench",
        "--target-profile", profile,
    ]
    profile_cpus, _ = p100_measure.load_profile_thread_rows(profile, root=harness)
    build_cpus = p100_measure.parse_cpus(profile_cpus[min(profile_cpus)])
    with p100_measure.FreqSampler(build_cpus) as fs:
        proc = subprocess.run(cmd, env=env, text=True, capture_output=True)
    meta = fs.stats()
    (out_dir / "build.log").write_text(proc.stdout + "\n=== stderr ===\n" + proc.stderr)
    if proc.returncode != 0:
        raise SystemExit(f"fbench mkl build failed rc={proc.returncode}; see {out_dir / 'build.log'}")

    vals = p100_measure.shell_source(
        env_file,
        [
            "BIN_DIR",
            "FAER_FORK_REV",
            "FAER_FORK_DIRTY",
            "FAER_UPSTREAM_REV",
            "FAER_UPSTREAM_REF",
            "BUILD_TARGET_CPU",
            "BUILD_TARGET_FEATURES",
            "BUILD_ENV",
            "BUILD_VENDOR",
        ],
    )
    p100_measure.write_json(
        out_dir / "build.json",
        {**vals, "build_mhz": meta, "nproc": p100_measure.nproc_now()},
    )
    return pathlib.Path(vals["BIN_DIR"]) / "fbench", vals


def run_guarded_20ms(
    cmd: list[str],
    cpus: str,
    observer_spec: str,
    log: pathlib.Path,
    *,
    harness: pathlib.Path,
    profile: str,
    env_extra: dict[str, str] | None = None,
    pinned_csv: pathlib.Path | None = None,
    retries: int = FROZEN_PINNED_RETRIES,
) -> tuple[int, dict]:
    """Run cmd via pinned.sh with observer off measured L3 domain and 20 ms FreqSampler."""
    cpus_l = p100_measure.parse_cpus(cpus)
    obs_l = p100_measure.parse_cpus(observer_spec)
    if set(cpus_l) & set(obs_l):
        raise SystemExit(f"ERROR: observer CPUs {observer_spec!r} overlap measured CPUs {cpus!r}")

    env = clean_measurement_env(os.environ, harness, env_extra)
    env["PINNED_PLACEMENT"] = resolve_placement(harness, profile, env)
    p100_measure.set_affinity(obs_l)
    env["PINNED_RETRIES"] = str(retries)
    env.setdefault("PINNED_WAIT", "30")
    env.setdefault("PINNED_EVIDENCE_DIR", str(log.parent / "failed-evidence"))
    if pinned_csv is not None:
        env["PINNED_CSV"] = str(pinned_csv)

    pinned = harness / "benchmarks/scripts/pinned.sh"
    args = ["bash", str(pinned), cpus, "--", *cmd]
    child_sock, parent_sock = socket.socketpair()
    env["PINNED_BOUNDARY_FD"] = str(child_sock.fileno())
    try:
        with p100_measure.FreqSampler(cpus_l, interval=0.02) as fs:
            proc = subprocess.Popen(
                args,
                env=env,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                pass_fds=(child_sock.fileno(),),
            )
            child_sock.close()
            boundary_thread = threading.Thread(
                target=p100_measure._serve_boundary,
                args=(parent_sock, fs, None),
                daemon=True,
            )
            boundary_thread.start()
            stdout, stderr = proc.communicate()
            boundary_thread.join(timeout=2)
            meta = fs.stats()
    finally:
        p100_measure.set_affinity(None)

    meta.update({
        "nproc": p100_measure.nproc_now(),
        "cpus": cpus,
        "observer": observer_spec,
        "cmd": " ".join(shlex.quote(x) for x in cmd),
        "rc": proc.returncode,
        **p100_measure.placement_fields(env["PINNED_PLACEMENT"], cpus_l, proc.returncode),
    })
    log.write_text(
        "=== cmd ===\n" + meta["cmd"]
        + "\n=== rc ===\n" + str(proc.returncode)
        + "\n=== stdout ===\n" + stdout
        + "\n=== stderr ===\n" + stderr
    )
    return proc.returncode, meta


def cmd_plan(args) -> int:
    harness = pathlib.Path(args.harness).resolve()
    cells = build_cell_grid()
    profile_cpus, profile_obs = p100_measure.load_profile_thread_rows(args.profile, root=harness)
    for t in TARGET_THREADS:
        if t not in profile_cpus or not profile_obs.get(t):
            raise SystemExit(f"ERROR: profile {args.profile!r} missing measured/observer row for {t}T")
        m_set = set(p100_measure.parse_cpus(profile_cpus[t]))
        o_set = set(p100_measure.parse_cpus(profile_obs[t]))
        if m_set & o_set:
            raise SystemExit(f"ERROR: profile {args.profile!r} {t}T measured and observer overlap")

    if args.cell:
        selected = [c for c in cells if c.cell_id == args.cell]
        if not selected:
            raise SystemExit(f"ERROR: unknown cell_id {args.cell!r}")
    else:
        selected = cells

    header = [
        "cell_id", "colmat_sha", "vendor", "families", "shape", "dtype", "order",
        "threads", "cpus_measured", "cpus_observer", "rows", "frozen_flags",
    ]
    print("\t".join(header))
    frozen = (
        f"--prime-ms {FROZEN_PRIME_MS} --reps {FROZEN_REPS} --aa {FROZEN_AA} "
        f"--statistic {FROZEN_STATISTIC} PINNED_RETRIES={FROZEN_PINNED_RETRIES}"
    )
    for c in selected:
        print("\t".join([
            c.cell_id,
            args.expected_colmat_sha,
            c.vendor,
            ",".join(c.families),
            c.shape,
            c.dtype,
            c.order,
            str(c.threads),
            profile_cpus[c.threads],
            profile_obs[c.threads],
            ",".join(c.rows),
            frozen,
        ]))
    if args.dry_run:
        print(
            f"# dry-run OK: campaign={CAMPAIGN_ID} profile={args.profile} cells={len(selected)} "
            f"vendor={TARGET_VENDOR} shape={TARGET_SHAPE} dtype={TARGET_DTYPE} order={TARGET_ORDER} "
            f"target_colmat={args.expected_colmat_sha} frozen=({frozen})",
            file=sys.stderr,
        )
    return 0


def cmd_build_verify(args) -> int:
    harness = pathlib.Path(args.harness).resolve()
    colmat_repo = pathlib.Path(args.colmat_repo).resolve()
    upstream_repo = pathlib.Path(args.upstream_repo).resolve()
    work_dir = pathlib.Path(args.work_dir).resolve()
    build_dir = work_dir / "build"
    verify_dir = work_dir / "verify"
    build_dir.mkdir(parents=True, exist_ok=True)
    verify_dir.mkdir(parents=True, exist_ok=True)

    actual_colmat = git_rev_parse(colmat_repo)
    if actual_colmat != args.expected_colmat_sha:
        raise SystemExit(
            f"ERROR: colmat repo {colmat_repo} is at {actual_colmat}, expected {args.expected_colmat_sha}"
        )
    actual_upstream = git_rev_parse(upstream_repo)
    actual_harness = git_rev_parse(harness)

    print(
        f"build-verify: colmat={actual_colmat} upstream={actual_upstream} harness={actual_harness} "
        f"profile={args.profile} vendor={TARGET_VENDOR} nproc={p100_measure.nproc_now()}",
        flush=True,
    )
    fbench_bin, build_vals = build_fbench_mkl(
        harness, colmat_repo, upstream_repo, build_dir, args.profile
    )
    bin_sha = sha256_file(fbench_bin)

    info_env = clean_measurement_env(os.environ, harness)
    info_out = subprocess.check_output(
        [str(fbench_bin), "info", "--threads", "1"], env=info_env, text=True
    )
    (build_dir / "fbench-info.txt").write_text(info_out)
    if "vendor.name=mkl" not in info_out:
        raise SystemExit(f"ERROR: expected vendor.name=mkl in fbench info, got:\n{info_out}")

    profile_cpus, profile_obs = p100_measure.load_profile_thread_rows(args.profile, root=harness)
    for t in TARGET_THREADS:
        vcmd = [
            str(fbench_bin), "verify",
            "--threads", str(t),
            "--n", TARGET_SHAPE,
            "--dtype", TARGET_DTYPE,
            "--family", ",".join(TARGET_FAMILIES),
            "--regime", "linalg-tall",
            "--rows", ",".join(TARGET_ROWS),
        ]
        rc, meta = run_guarded_20ms(
            vcmd,
            profile_cpus[t],
            profile_obs[t],
            verify_dir / f"fbench-verify-{t}t.log",
            profile=args.profile, harness=harness,
            env_extra={"FBENCH_ORDER": TARGET_ORDER, "FBENCH_PROFILE": args.profile},
        )
        print(
            f"fbench verify {t}T: rc={rc} mhz_min={meta.get('mhz_min')} "
            f"active={meta.get('active_samples')} idle={meta.get('idle_samples')}",
            flush=True,
        )
        if rc != 0:
            raise SystemExit(f"ERROR: fbench verify failed at {t}T (rc={rc})")

    provenance = {
        "campaign": CAMPAIGN_ID,
        "profile": args.profile,
        "vendor": TARGET_VENDOR,
        "slurm_job_id": os.environ.get("SLURM_JOB_ID", "unset"),
        "host": socket.gethostname(),
        "nproc": p100_measure.nproc_now(),
        "colmat_sha": actual_colmat,
        "upstream_faer_sha": actual_upstream,
        "upstream_faer_ref": build_vals.get("FAER_UPSTREAM_REF", ""),
        "harness_sha": actual_harness,
        "build_target_cpu": build_vals.get("BUILD_TARGET_CPU", ""),
        "build_target_features": build_vals.get("BUILD_TARGET_FEATURES", ""),
        "build_env": build_vals.get("BUILD_ENV", ""),
        "fbench_bin": str(fbench_bin),
        "fbench_sha256": bin_sha,
        "fbench_info": info_out.strip().splitlines(),
    }
    p100_measure.write_json(work_dir / "build-provenance.json", provenance)
    print(f"build-verify OK: wrote {work_dir / 'build-provenance.json'}", flush=True)
    return 0


def cmd_cell(args) -> int:
    harness = pathlib.Path(args.harness).resolve()
    work_dir = pathlib.Path(args.work_dir).resolve()
    prov_path = work_dir / "build-provenance.json"
    if not prov_path.exists():
        raise SystemExit(f"ERROR: missing {prov_path}; run build-verify job first")
    prov = json.loads(prov_path.read_text())

    fbench_bin = pathlib.Path(prov["fbench_bin"])
    if not fbench_bin.is_file():
        raise SystemExit(f"ERROR: fbench binary missing: {fbench_bin}")
    if sha256_file(fbench_bin) != prov["fbench_sha256"]:
        raise SystemExit("ERROR: fbench binary sha256 mismatch against build-provenance.json")

    cells = {c.cell_id: c for c in build_cell_grid()}
    if args.cell_id not in cells:
        raise SystemExit(f"ERROR: unknown cell_id {args.cell_id!r}")
    cell = cells[args.cell_id]

    profile_cpus, profile_obs = p100_measure.load_profile_thread_rows(args.profile, root=harness)
    cpus_measured = profile_cpus[cell.threads]
    cpus_observer = profile_obs[cell.threads]
    slurm_job_id = os.environ.get("SLURM_JOB_ID", "unset")
    host = socket.gethostname()
    nproc = p100_measure.nproc_now()

    cell_dir = work_dir / "cells"
    raw_dir = work_dir / "raw" / cell.cell_id
    cell_dir.mkdir(parents=True, exist_ok=True)
    raw_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict] = []
    aa_metas: list[dict] = []
    guard_failures: list[str] = []

    for aa in range(1, FROZEN_AA + 1):
        power_before = read_power_state()
        csv_path = raw_dir / f"fbench-aa{aa}.csv"
        if csv_path.exists():
            csv_path.unlink()
        fcmd = [
            str(fbench_bin), "run",
            "--threads", str(cell.threads),
            "--n", cell.shape,
            "--dtype", cell.dtype,
            "--family", ",".join(cell.families),
            "--regime", "linalg-tall",
            "--rows", ",".join(cell.rows),
            "--reps", str(FROZEN_REPS),
            "--prime-ms", str(FROZEN_PRIME_MS),
            "--rotate-rows", str(aa - 1),
            "--statistic", FROZEN_STATISTIC,
            "--csv", str(csv_path),
        ]
        rc, meta = run_guarded_20ms(
            fcmd,
            cpus_measured,
            cpus_observer,
            raw_dir / f"fbench-aa{aa}.log",
            profile=args.profile, harness=harness,
            env_extra={"FBENCH_ORDER": cell.order, "FBENCH_PROFILE": args.profile},
            pinned_csv=csv_path,
            retries=FROZEN_PINNED_RETRIES,
        )
        power_after = read_power_state()
        ok_guard, reasons = evaluate_power_and_freq_guard(power_before, power_after, meta)
        aa_metas.append({
            "aa": aa,
            "rc": rc,
            "guard_ok": ok_guard,
            "reasons": reasons,
            "meta": meta,
            "power_before": power_before,
            "power_after": power_after,
        })
        if rc != 0 or not csv_path.exists():
            raise SystemExit(f"ERROR: fbench cell {cell.cell_id} aa={aa} failed rc={rc}")
        if not ok_guard:
            guard_failures.append(f"fbench aa={aa}: {'; '.join(reasons)}")

        with csv_path.open(newline="") as f:
            for r in csv.DictReader(f):
                rows.append({
                    "colmat_sha": prov["colmat_sha"],
                    "upstream_faer_sha": prov["upstream_faer_sha"],
                    "harness_sha": prov["harness_sha"],
                    "campaign": CAMPAIGN_ID,
                    "cell_id": cell.cell_id,
                    "slurm_job_id": slurm_job_id,
                    "host": host,
                    "profile": args.profile,
                    "nproc": nproc,
                    "governor": power_after["governor"],
                    "boost": power_after["boost"],
                    "scaling_max_freq_khz": power_after["scaling_max_freq_khz"],
                    "cpus_measured": cpus_measured,
                    "cpus_observer": cpus_observer,
                    "placement": meta["placement"],
                    "cpus_effective": meta["cpus_effective"],
                    "vendor": cell.vendor,
                    "family": r["family"],
                    "dtype": r["dtype"],
                    "order": r["order"],
                    "m": r["m"],
                    "n": r["n"],
                    "threads": r["threads"],
                    "backend": r["row"],
                    "aa_repeat": aa,
                    "prime_ms": FROZEN_PRIME_MS,
                    "reps": FROZEN_REPS,
                    "statistic": FROZEN_STATISTIC,
                    "time_ms": r["total_ms"],
                    "mhz_min": meta.get("mhz_min"),
                    "mhz_median": meta.get("mhz_median"),
                    "mhz_max": meta.get("mhz_max"),
                    "freq_threshold_khz": meta.get("freq_threshold_khz", FREQ_THRESHOLD_KHZ),
                    "freq_source": meta.get("freq_source"),
                    "active_samples": meta.get("active_samples"),
                    "idle_samples": meta.get("idle_samples"),
                    "freq_verdict": meta.get("freq_verdict"),
                    "status": r["status"],
                    "note": r.get("note", ""),
                })

    out_tsv = cell_dir / f"{cell.cell_id}.tsv"
    with out_tsv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=TSV_COLUMNS, delimiter="\t")
        w.writeheader()
        w.writerows(rows)

    p100_measure.write_json(cell_dir / f"{cell.cell_id}.meta.json", {
        "campaign": CAMPAIGN_ID,
        "cell_id": cell.cell_id,
        "colmat_sha": prov["colmat_sha"],
        "slurm_job_id": slurm_job_id,
        "host": host,
        "nproc": nproc,
        "guard_ok": len(guard_failures) == 0,
        "guard_failures": guard_failures,
        "aa_runs": aa_metas,
    })

    print(
        f"cell={cell.cell_id} job={slurm_job_id} host={host} nproc={nproc} "
        f"rows={len(rows)} guard_ok={len(guard_failures) == 0} tsv={out_tsv}",
        flush=True,
    )
    if guard_failures:
        print(
            f"ERROR: governor/boost/freq guard FAILED for {cell.cell_id}: {guard_failures}",
            file=sys.stderr,
        )
        return 3
    return 0


def summarize_cells(
    cells_dir: pathlib.Path,
    *,
    out_tsv: pathlib.Path | None = None,
    out_md: pathlib.Path | None = None,
) -> dict:
    """Aggregate per-cell TSVs across 1/4/8T and report qr_factor & qr medians."""
    grid = build_cell_grid()
    summary_rows: list[dict] = []
    missing_cells: list[str] = []
    guard_fails: list[str] = []
    colmat_shas_all: set[str] = set()
    cells_by_placement: dict[str, set[str]] = {}

    for cell in grid:
        tsv_path = cells_dir / f"{cell.cell_id}.tsv"
        if not tsv_path.exists():
            missing_cells.append(cell.cell_id)
            continue
        with tsv_path.open(newline="") as f:
            crows = list(csv.DictReader(f, delimiter="\t"))

        mhz_mins: list[float] = []
        mhz_meds: list[float] = []
        mhz_maxs: list[float] = []
        active_total = 0
        idle_total = 0
        job_ids: set[str] = set()
        hosts: set[str] = set()
        nprocs: set[str] = set()
        govs: set[str] = set()
        boosts: set[str] = set()
        colmat_shas: set[str] = set()
        freq_sources: set[str] = set()
        thresholds: set[str] = set()
        cell_guard_ok = True
        # TSVs without the column predate p62.5, when this runner always ran `declared`.
        placements = {p100_measure.row_placement(r) for r in crows}
        for p in placements:
            cells_by_placement.setdefault(p, set()).add(cell.cell_id)
        cpu_sets = {r.get("cpus_effective") or r.get("cpus_measured") or "" for r in crows}

        # (family, backend) -> list of primary total_ms
        primary_times: dict[tuple[str, str], list[float]] = {}
        api_inc_times: dict[tuple[str, str], list[float]] = {}
        seen_aa_meta: set[tuple[str, str]] = set()

        for r in crows:
            job_ids.add(r["slurm_job_id"])
            hosts.add(r["host"])
            nprocs.add(r["nproc"])
            govs.add(r["governor"])
            boosts.add(r["boost"])
            colmat_shas.add(r["colmat_sha"])
            colmat_shas_all.add(r["colmat_sha"])
            freq_sources.add(r.get("freq_source", ""))
            thresholds.add(r.get("freq_threshold_khz", str(FREQ_THRESHOLD_KHZ)))
            if (
                r["governor"] != EXPECTED_GOVERNOR
                or r["boost"] != EXPECTED_BOOST
                or r["freq_verdict"] != "PASS"
                or not r["mhz_min"]
                or float(r["mhz_min"]) < FREQ_FLOOR_MHZ
            ):
                cell_guard_ok = False
            aa_key = (r["slurm_job_id"], r["aa_repeat"])
            if aa_key not in seen_aa_meta:
                seen_aa_meta.add(aa_key)
                if r["mhz_min"]:
                    mhz_mins.append(float(r["mhz_min"]))
                if r["mhz_median"]:
                    mhz_meds.append(float(r["mhz_median"]))
                if r["mhz_max"]:
                    mhz_maxs.append(float(r["mhz_max"]))
                active_total += int(r.get("active_samples") or 0)
                idle_total += int(r.get("idle_samples") or 0)
            if r["status"] == "ok":
                key = (r["family"], r["backend"])
                if r.get("note", "") == "api-inclusive":
                    api_inc_times.setdefault(key, []).append(float(r["time_ms"]))
                else:
                    primary_times.setdefault(key, []).append(float(r["time_ms"]))

        if not cell_guard_ok:
            guard_fails.append(cell.cell_id)

        for fam in TARGET_FAMILIES:
            colmat_vals = primary_times.get((fam, "colmat"), [])
            faer_vals = primary_times.get((fam, "faer"), [])
            mkl_vals = primary_times.get((fam, "lapack-mkl"), [])
            colmat_ms = statistics.median(colmat_vals) if colmat_vals else None
            faer_ms = statistics.median(faer_vals) if faer_vals else None
            mkl_ms = statistics.median(mkl_vals) if mkl_vals else None
            ratio = (colmat_ms / mkl_ms) if (colmat_ms is not None and mkl_ms) else None
            api_colmat_vals = api_inc_times.get((fam, "colmat"), [])
            api_colmat_ms = statistics.median(api_colmat_vals) if api_colmat_vals else None

            summary_rows.append({
                "colmat_sha": ",".join(sorted(colmat_shas)),
                "cell_id": cell.cell_id,
                "slurm_job_id": ",".join(sorted(job_ids)),
                "host": ",".join(sorted(hosts)),
                "nproc": ",".join(sorted(nprocs)),
                "governor": ",".join(sorted(govs)),
                "boost": ",".join(sorted(boosts)),
                "family": fam,
                "shape": cell.shape,
                "dtype": cell.dtype,
                "order": cell.order,
                "threads": cell.threads,
                "placement": ",".join(sorted(placements)),
                "cpus_effective": ";".join(sorted(cpu_sets)),
                "colmat_ms": f"{colmat_ms:.6f}" if colmat_ms is not None else "",
                "faer_ms": f"{faer_ms:.6f}" if faer_ms is not None else "",
                "mkl_ms": f"{mkl_ms:.6f}" if mkl_ms is not None else "",
                "colmat_over_mkl": f"{ratio:.4f}" if ratio is not None else "",
                "colmat_api_inclusive_ms": f"{api_colmat_ms:.6f}" if api_colmat_ms is not None else "",
                "mhz_min": f"{min(mhz_mins):.3f}" if mhz_mins else "",
                "mhz_median": f"{statistics.median(mhz_meds):.3f}" if mhz_meds else "",
                "mhz_max": f"{max(mhz_maxs):.3f}" if mhz_maxs else "",
                "freq_threshold_khz": ",".join(sorted(thresholds)),
                "freq_source": ",".join(sorted(freq_sources)),
                "active_samples": str(active_total),
                "idle_samples": str(idle_total),
                "guard_ok": str(cell_guard_ok),
            })

    p100_measure.require_single_placement(cells_by_placement)

    if out_tsv is not None and summary_rows:
        out_tsv.parent.mkdir(parents=True, exist_ok=True)
        with out_tsv.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()), delimiter="\t")
            w.writeheader()
            w.writerows(summary_rows)

    if out_md is not None:
        out_md.parent.mkdir(parents=True, exist_ok=True)
        sha_line = ",".join(sorted(colmat_shas_all)) or TARGET_COLMAT_SHA
        placement_desc = ",".join(sorted({r["placement"] for r in summary_rows}))
        lines = [
            "# `qr-rebaseline-82` Measurement (`tensor4all/colmat-rs#82`)",
            "",
            f"- Measured `colmat-rs` full SHA: `{sha_line}`",
            f"- Profile: `{DEFAULT_PROFILE}` (`evo2` / `EVO-X2`, SMT off, boost=0, governor=performance, 3.0 GHz cap)",
            f"- Placement: `{placement_desc}`; effective CPU sets: "
            + "; ".join(f"`{r['threads']}T` `{r['cpus_effective']}`" for r in summary_rows if r["family"] == TARGET_FAMILIES[0]),
            f"- Grid: `4096x256`, `f64`, column-major `f`, threads `1 / 4 / 8`, MKL arm (`colmat`, `faer`, `lapack-mkl`), families `qr_factor` and `qr`",
            f"- Frozen protocol: `--prime-ms {FROZEN_PRIME_MS} --reps {FROZEN_REPS} --aa {FROZEN_AA} --statistic {FROZEN_STATISTIC}`, `PINNED_RETRIES={FROZEN_PINNED_RETRIES}`, 20 ms active-window `FreqSampler` (`freq_threshold_khz={FREQ_THRESHOLD_KHZ}`, idle `2000000` kHz excluded from active verdict)",
            "",
            "| colmat_sha | job_id | host | nproc | family | T | colmat (ms) | faer (ms) | lapack-mkl (ms) | colmat/mkl | MHz (min/med/max) | threshold (kHz) | active/idle | guard |",
            "|---|---:|---|---:|---|---:|---:|---:|---:|---:|---|---:|---|---|",
        ]
        for r in summary_rows:
            lines.append(
                f"| `{r['colmat_sha']}` | `{r['slurm_job_id']}` | `{r['host']}` | `{r['nproc']}` | "
                f"`{r['family']}` | {r['threads']} | `{r['colmat_ms']}` | `{r['faer_ms']}` | "
                f"`{r['mkl_ms']}` | `{r['colmat_over_mkl']}` | "
                f"`{r['mhz_min']}` / `{r['mhz_median']}` / `{r['mhz_max']}` | "
                f"`{r['freq_threshold_khz']}` | `{r['active_samples']}/{r['idle_samples']}` | "
                f"{'PASS' if r['guard_ok'] == 'True' else 'FAIL'} |"
            )
        lines.append("")
        out_md.write_text("\n".join(lines) + "\n")

    return {
        "total_expected_cells": len(grid),
        "recorded_cells": len(grid) - len(missing_cells),
        "missing_cells": missing_cells,
        "guard_fails": guard_fails,
        "rows": summary_rows,
    }


def cmd_summarize(args) -> int:
    cells_dir = pathlib.Path(args.cells_dir).resolve()
    out_tsv = pathlib.Path(args.out_tsv).resolve() if args.out_tsv else None
    out_md = pathlib.Path(args.out_md).resolve() if args.out_md else None
    res = summarize_cells(cells_dir, out_tsv=out_tsv, out_md=out_md)
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=2))
    if res["missing_cells"] or res["guard_fails"]:
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="colmat-rs#82 tall-skinny QR re-baseline runner")
    ap.add_argument("--harness", default=str(ROOT))
    ap.add_argument("--profile", default=DEFAULT_PROFILE)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_plan = sub.add_parser("plan", help="print and validate the 3-cell plan (dry-run)")
    p_plan.add_argument("--dry-run", action="store_true")
    p_plan.add_argument("--cell", default="")
    p_plan.add_argument("--expected-colmat-sha", default=TARGET_COLMAT_SHA)
    p_plan.set_defaults(fn=cmd_plan)

    p_bv = sub.add_parser("build-verify", help="build MKL fbench and verify 4096x256 f64 F QR")
    p_bv.add_argument("--colmat-repo", required=True)
    p_bv.add_argument("--upstream-repo", required=True)
    p_bv.add_argument("--work-dir", required=True)
    p_bv.add_argument("--expected-colmat-sha", default=TARGET_COLMAT_SHA)
    p_bv.set_defaults(fn=cmd_build_verify)

    p_cell = sub.add_parser("cell", help="measure one thread-count cell in an exclusive Slurm job")
    p_cell.add_argument("cell_id")
    p_cell.add_argument("--work-dir", required=True)
    p_cell.set_defaults(fn=cmd_cell)

    p_sum = sub.add_parser("summarize", help="aggregate per-cell TSVs into summary TSV and Markdown")
    p_sum.add_argument("--cells-dir", required=True)
    p_sum.add_argument("--out-tsv", default="")
    p_sum.add_argument("--out-md", default="")
    p_sum.set_defaults(fn=cmd_summarize)

    args = ap.parse_args(argv)
    return int(args.fn(args))


if __name__ == "__main__":
    raise SystemExit(main())

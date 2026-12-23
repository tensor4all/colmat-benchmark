#!/usr/bin/env python3
"""Runner, dry-run planner, and acceptance summarizer for suite `svd-thin-271` (colmat-rs#372).

Follows the existing colmat-benchmark campaign conventions:
- Suite declaration: `benchmarks/suites/svd-thin-271.yaml`
- Hardware profile & L3-disjoint observer sets: `benchmarks/profiles.yaml` (`evo2-zen5-16c-smt-off`)
- Execution & idle guard: `benchmarks/scripts/pinned.sh` with `PINNED_RETRIES=8`
- Frequency attribution: `FreqSampler` (`scripts/p100/measure.py`) over `PINNED_BOUNDARY_FD`
- One cell per exclusive Slurm job on `evo2` partition `perf` (never mixes cells in one allocation).
- Governor/boost/frequency guard fails closed if boost != 0, governor != performance,
  or active observed MHz drops below 2850 MHz (including idle minimum 2000 MHz).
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

SUITE_ID = "svd-thin-271"
DEFAULT_PROFILE = "evo2-zen5-16c-smt-off"
TARGET_COLMAT_SHA = "b2b8eefe3e0a5007264f548f2d9338c6a62780b8"
DEFAULT_JULIA_BIN = "/home/shinaoka/opt/julia-1.13.4/bin/julia"
DEFAULT_JULIA_DEPOT = "/home/shinaoka/opt/julia-depot-perf285"
FROZEN_PRIME_MS = 250
FROZEN_REPS = 5
FROZEN_AA = 3
FROZEN_STATISTIC = "median"
FROZEN_PINNED_RETRIES = 8
EXPECTED_MAX_FREQ_KHZ = 3_000_000
EXPECTED_GOVERNOR = "performance"
EXPECTED_BOOST = "0"
FREQ_FLOOR_MHZ = 2850.0
IDLE_MIN_MHZ = 2000.0

TSV_COLUMNS = [
    "suite",
    "block",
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
    "colmat_sha",
    "upstream_faer_sha",
    "harness_sha",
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
    block: str
    regime: str
    dtype: str
    n: int
    threads: int
    backends: tuple[str, ...]
    acceptance: str


def build_cell_grid(suite_path: pathlib.Path | None = None) -> list[CellSpec]:
    """Derive the exact 20-cell acceptance/guard grid from `benchmarks/suites/svd-thin-271.yaml`."""
    path = suite_path or (ROOT / "benchmarks/suites/svd-thin-271.yaml")
    suite = yaml.safe_load(path.read_text())
    if suite.get("id") != SUITE_ID:
        raise ValueError(f"expected suite id {SUITE_ID!r}, got {suite.get('id')!r}")
    run = suite["runs"][0]
    pops = {p["regime"]: p for p in run["populations"]}

    for req in ("svd-thin-271-small", "svd-thin-271-pureblas", "svd-thin-271-guard"):
        if req not in pops:
            raise ValueError(f"suite {SUITE_ID!r} missing required population {req!r}")

    cells: list[CellSpec] = []
    # Block A: svd_thin f64 n=32,64 x threads 1/4/8 (openblas + colmat)
    for n_str in pops["svd-thin-271-small"]["n"]:
        n = int(n_str)
        for t in run["threads"]:
            cells.append(CellSpec(
                cell_id=f"A-f64-n{n}-{t}t",
                block="A",
                regime="svd-thin-271-small",
                dtype="f64",
                n=n,
                threads=int(t),
                backends=("openblas", "colmat"),
                acceptance="colmat <= openblas",
            ))

    # Block B: svd_thin f64 n=96,128 x threads 1 (pureblas + colmat)
    for n_str in pops["svd-thin-271-pureblas"]["n"]:
        n = int(n_str)
        cells.append(CellSpec(
            cell_id=f"B-f64-n{n}-1t",
            block="B",
            regime="svd-thin-271-pureblas",
            dtype="f64",
            n=n,
            threads=1,
            backends=("pureblas", "colmat"),
            acceptance="colmat <= pureblas",
        ))

    # Block C: svd_thin c64 n=32,64 x threads 1/4/8 (openblas + colmat)
    for n_str in pops["svd-thin-271-small"]["n"]:
        n = int(n_str)
        for t in run["threads"]:
            cells.append(CellSpec(
                cell_id=f"C-c64-n{n}-{t}t",
                block="C",
                regime="svd-thin-271-small",
                dtype="c64",
                n=n,
                threads=int(t),
                backends=("openblas", "colmat"),
                acceptance="parity, <=1.0x",
            ))

    # Block D (guard): svd_thin f64 + c64 n=256 x threads 1/4/8 (vs recorded baseline)
    for dtype in ("f64", "c64"):
        for n_str in pops["svd-thin-271-guard"]["n"]:
            n = int(n_str)
            for t in run["threads"]:
                cells.append(CellSpec(
                    cell_id=f"D-{dtype}-n{n}-{t}t",
                    block="D",
                    regime="svd-thin-271-guard",
                    dtype=dtype,
                    n=n,
                    threads=int(t),
                    backends=("openblas", "colmat"),
                    acceptance="no regression vs recorded baseline",
                ))

    return cells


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
    root = pathlib.Path(os.environ.get("SVD271_CPU_ROOT", "/sys/devices/system/cpu")) if cpu_root is None else pathlib.Path(cpu_root)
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


def evaluate_power_and_freq_guard(power_before: dict, power_after: dict, freq_meta: dict) -> tuple[bool, list[str]]:
    """Fail-closed guard: boost must be 0, governor performance, observed active MHz >= 2850."""
    reasons: list[str] = []
    for tag, p in (("before", power_before), ("after", power_after)):
        if p.get("governor") != EXPECTED_GOVERNOR:
            reasons.append(f"governor_{tag}={p.get('governor')!r} != {EXPECTED_GOVERNOR!r}")
        if p.get("boost") != EXPECTED_BOOST:
            reasons.append(f"boost_{tag}={p.get('boost')!r} != {EXPECTED_BOOST!r}")
        if str(p.get("scaling_max_freq_khz")) != str(EXPECTED_MAX_FREQ_KHZ):
            reasons.append(f"scaling_max_freq_{tag}={p.get('scaling_max_freq_khz')!r} != {EXPECTED_MAX_FREQ_KHZ}")

    verdict = freq_meta.get("freq_verdict")
    mhz_min = freq_meta.get("mhz_min")
    active = int(freq_meta.get("active_samples", 0) or 0)
    if verdict != "PASS":
        reasons.append(f"freq_verdict={verdict!r} (active_samples={active}, mhz_min={mhz_min})")
    if active <= 0 or mhz_min is None:
        reasons.append("no active frequency samples recorded")
    elif float(mhz_min) <= IDLE_MIN_MHZ + 50.0:
        reasons.append(f"observed active mhz_min={mhz_min} is near idle minimum ({IDLE_MIN_MHZ} MHz)")
    elif float(mhz_min) < FREQ_FLOOR_MHZ:
        reasons.append(f"observed active mhz_min={mhz_min} < floor {FREQ_FLOOR_MHZ} MHz")

    return (len(reasons) == 0), reasons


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
    """Run cmd through pinned.sh with observer pinned outside the measured L3 domain and 20 ms MHz sampling."""
    cpus_l = p100_measure.parse_cpus(cpus)
    obs_l = p100_measure.parse_cpus(observer_spec)
    if set(cpus_l) & set(obs_l):
        raise SystemExit(f"ERROR: observer CPUs {observer_spec!r} overlap measured CPUs {cpus!r}")

    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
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
        "=== cmd ===\n" + meta["cmd"] +
        "\n=== rc ===\n" + str(proc.returncode) +
        "\n=== stdout ===\n" + stdout +
        "\n=== stderr ===\n" + stderr
    )
    return proc.returncode, meta


def cmd_plan(args) -> int:
    harness = pathlib.Path(args.harness).resolve()
    cells = build_cell_grid(harness / "benchmarks/suites/svd-thin-271.yaml")
    profile_cpus, profile_obs = p100_measure.load_profile_thread_rows(args.profile, root=harness)
    for t in (1, 4, 8):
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
        "cell_id", "block", "regime", "dtype", "n", "threads",
        "cpus_measured", "cpus_observer", "backends", "frozen_flags", "acceptance",
    ]
    print("\t".join(header))
    frozen = f"--prime-ms {FROZEN_PRIME_MS} --reps {FROZEN_REPS} --aa {FROZEN_AA} --statistic {FROZEN_STATISTIC} PINNED_RETRIES={FROZEN_PINNED_RETRIES}"
    for c in selected:
        print("\t".join([
            c.cell_id,
            c.block,
            c.regime,
            c.dtype,
            str(c.n),
            str(c.threads),
            profile_cpus[c.threads],
            profile_obs[c.threads],
            ",".join(c.backends),
            frozen,
            c.acceptance,
        ]))
    if args.dry_run:
        print(
            f"# dry-run OK: suite={SUITE_ID} profile={args.profile} cells={len(selected)} "
            f"target_colmat={TARGET_COLMAT_SHA} frozen=({frozen})",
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

    # Clear ambient build vars so build_for_faer_rev.sh resolves target strictly from profile.
    for var in (
        "BENCH_BUILD_PROFILE", "FBENCH_FORK_EXTRA_FEATURES", "FBENCH_OPENBLAS_SYSTEM",
        "FBENCH_TARGET_CPU", "FBENCH_TARGET_FEATURES", "RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS",
    ):
        os.environ.pop(var, None)

    print(
        f"build-verify: colmat={actual_colmat} upstream={actual_upstream} harness={actual_harness} "
        f"profile={args.profile} nproc={p100_measure.nproc_now()}",
        flush=True,
    )
    fbench_bin = p100_measure.build_fbench(
        harness, colmat_repo, upstream_repo, build_dir, args.profile, vendor="openblas"
    )
    bin_sha = sha256_file(fbench_bin)
    info_out = subprocess.check_output([str(fbench_bin), "info", "--threads", "1"], text=True)
    (build_dir / "fbench-info.txt").write_text(info_out)

    # Verify every thread count across the full svd-thin-271 grid (f64, c64; n=32,64,96,128,256; F-order).
    profile_cpus, profile_obs = p100_measure.load_profile_thread_rows(args.profile, root=harness)
    for t in (1, 4, 8):
        vcmd = [
            str(fbench_bin), "verify",
            "--threads", str(t),
            "--n", "32,64,96,128,256",
            "--dtype", "f64,c64",
            "--family", "svd_thin",
            "--regime", SUITE_ID,
            "--rows", "colmat,faer,lapack-openblas",
        ]
        rc, meta = run_guarded_20ms(
            vcmd, profile_cpus[t], profile_obs[t], verify_dir / f"fbench-verify-{t}t.log",
            profile=args.profile, harness=harness, env_extra={"FBENCH_ORDER": "f"},
        )
        print(f"fbench verify {t}T: rc={rc} mhz_min={meta.get('mhz_min')}", flush=True)
        if rc != 0:
            raise SystemExit(f"ERROR: fbench verify failed at {t}T (rc={rc})")

    # Materialise an offline Julia environment pointing at the preinstalled PureBLAS depot,
    # then verify PureBLAS.jl at 1T for n=96,128.
    julia_project = work_dir / "julia-pureblas-env"
    julia_project.mkdir(parents=True, exist_ok=True)
    pb_env = {
        "JULIA_DEPOT_PATH": args.julia_depot,
        "JULIA_NUM_THREADS": "1",
        "OPENBLAS_NUM_THREADS": "1",
    }
    if not (julia_project / "Manifest.toml").exists():
        julia_setup = (
            'using Pkg; Pkg.offline(true); '
            'try '
            'Pkg.add(url="https://github.com/el-oso/PureBLAS.jl", rev="078149195bd4740cee67b6c85baa28fd9b3511cb"); '
            'catch; '
            'pb_dir = first(sort(readdir(joinpath(ENV["JULIA_DEPOT_PATH"], "packages", "PureBLAS"), join=true))); '
            'Pkg.develop(path=pb_dir); '
            'end'
        )
        subprocess.run(
            [
                args.julia_bin,
                f"--project={julia_project}",
                "-e",
                julia_setup,
            ],
            env={**os.environ, **pb_env},
            check=True,
        )
    pb_info = subprocess.check_output(
        [
            args.julia_bin, f"--project={julia_project}", "--threads=1",
            str(harness / "scripts/pureblas_svd_thin.jl"), "info",
        ],
        env={**os.environ, **pb_env},
        text=True,
    )
    (build_dir / "pureblas-info.txt").write_text(pb_info)

    pb_vcmd = [
        args.julia_bin, f"--project={julia_project}", "--threads=1",
        str(harness / "scripts/pureblas_svd_thin.jl"),
        "verify", "--n", "96,128",
    ]
    rc, meta = run_guarded_20ms(
        pb_vcmd, profile_cpus[1], profile_obs[1], verify_dir / "pureblas-verify-1t.log",
        profile=args.profile, harness=harness, env_extra=pb_env,
    )
    print(f"pureblas verify 1T: rc={rc} mhz_min={meta.get('mhz_min')}", flush=True)
    if rc != 0:
        raise SystemExit(f"ERROR: pureblas verify failed (rc={rc})")

    provenance = {
        "suite": SUITE_ID,
        "profile": args.profile,
        "slurm_job_id": os.environ.get("SLURM_JOB_ID", "unset"),
        "host": socket.gethostname(),
        "nproc": p100_measure.nproc_now(),
        "colmat_sha": actual_colmat,
        "upstream_faer_sha": actual_upstream,
        "harness_sha": actual_harness,
        "fbench_bin": str(fbench_bin),
        "fbench_sha256": bin_sha,
        "julia_bin": args.julia_bin,
        "julia_depot": args.julia_depot,
        "julia_project": str(julia_project),
        "fbench_info": info_out.strip().splitlines(),
        "pureblas_info": pb_info.strip().splitlines(),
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

    cells = {c.cell_id: c for c in build_cell_grid(harness / "benchmarks/suites/svd-thin-271.yaml")}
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
        # 1. Native fbench arm (always run for A, B, C, D)
        power_before = read_power_state()
        csv_path = raw_dir / f"fbench-aa{aa}.csv"
        if csv_path.exists():
            csv_path.unlink()
        fcmd = [
            str(fbench_bin), "run",
            "--threads", str(cell.threads),
            "--n", str(cell.n),
            "--dtype", cell.dtype,
            "--family", "svd_thin",
            "--regime", cell.regime,
            "--rows", "colmat,faer,lapack-openblas",
            "--reps", str(FROZEN_REPS),
            "--prime-ms", str(FROZEN_PRIME_MS),
            "--statistic", FROZEN_STATISTIC,
            "--csv", str(csv_path),
        ]
        rc, meta = run_guarded_20ms(
            fcmd, cpus_measured, cpus_observer, raw_dir / f"fbench-aa{aa}.log",
            profile=args.profile, harness=harness, env_extra={"FBENCH_ORDER": "f"}, pinned_csv=csv_path,
            retries=FROZEN_PINNED_RETRIES,
        )
        power_after = read_power_state()
        ok_guard, reasons = evaluate_power_and_freq_guard(power_before, power_after, meta)
        aa_metas.append({"arm": "fbench", "aa": aa, "rc": rc, "guard_ok": ok_guard, "reasons": reasons, "meta": meta, "power_before": power_before, "power_after": power_after})
        if rc != 0 or not csv_path.exists():
            raise SystemExit(f"ERROR: fbench cell {cell.cell_id} aa={aa} failed rc={rc}")
        if not ok_guard:
            guard_failures.append(f"fbench aa={aa}: {'; '.join(reasons)}")

        with csv_path.open(newline="") as f:
            for r in csv.DictReader(f):
                rows.append({
                    "suite": SUITE_ID,
                    "block": cell.block,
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
                    "colmat_sha": prov["colmat_sha"],
                    "upstream_faer_sha": prov["upstream_faer_sha"],
                    "harness_sha": prov["harness_sha"],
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
                    "freq_source": meta.get("freq_source"),
                    "active_samples": meta.get("active_samples"),
                    "idle_samples": meta.get("idle_samples"),
                    "freq_verdict": meta.get("freq_verdict"),
                    "status": r["status"],
                    "note": r.get("note", ""),
                })

        # 2. PureBLAS arm (Block B only, 1T, f64, n=96/128)
        if "pureblas" in cell.backends:
            pb_power_before = read_power_state()
            pb_tsv = raw_dir / f"pureblas-aa{aa}.tsv"
            if pb_tsv.exists():
                pb_tsv.unlink()
            pb_env = {
                "JULIA_DEPOT_PATH": prov["julia_depot"],
                "JULIA_NUM_THREADS": "1",
                "OPENBLAS_NUM_THREADS": "1",
            }
            pb_cmd = [
                prov["julia_bin"], f"--project={prov['julia_project']}", "--threads=1",
                str(harness / "scripts/pureblas_svd_thin.jl"),
                "run",
                "--n", str(cell.n),
                "--prime-ms", str(FROZEN_PRIME_MS),
                "--reps", str(FROZEN_REPS),
                "--statistic", FROZEN_STATISTIC,
                "--tsv", str(pb_tsv),
            ]
            rc, meta = run_guarded_20ms(
                pb_cmd, cpus_measured, cpus_observer, raw_dir / f"pureblas-aa{aa}.log",
                profile=args.profile, harness=harness, env_extra=pb_env, pinned_csv=pb_tsv,
                retries=FROZEN_PINNED_RETRIES,
            )
            pb_power_after = read_power_state()
            ok_guard, reasons = evaluate_power_and_freq_guard(pb_power_before, pb_power_after, meta)
            aa_metas.append({"arm": "pureblas", "aa": aa, "rc": rc, "guard_ok": ok_guard, "reasons": reasons, "meta": meta, "power_before": pb_power_before, "power_after": pb_power_after})
            if rc != 0 or not pb_tsv.exists():
                raise SystemExit(f"ERROR: pureblas cell {cell.cell_id} aa={aa} failed rc={rc}")
            if not ok_guard:
                guard_failures.append(f"pureblas aa={aa}: {'; '.join(reasons)}")

            with pb_tsv.open(newline="") as f:
                for r in csv.DictReader(f, delimiter="\t"):
                    rows.append({
                        "suite": SUITE_ID,
                        "block": cell.block,
                        "cell_id": cell.cell_id,
                        "slurm_job_id": slurm_job_id,
                        "host": host,
                        "profile": args.profile,
                        "nproc": nproc,
                        "governor": pb_power_after["governor"],
                        "boost": pb_power_after["boost"],
                        "scaling_max_freq_khz": pb_power_after["scaling_max_freq_khz"],
                        "cpus_measured": cpus_measured,
                        "cpus_observer": cpus_observer,
                        "placement": meta["placement"],
                        "cpus_effective": meta["cpus_effective"],
                        "colmat_sha": prov["colmat_sha"],
                        "upstream_faer_sha": prov["upstream_faer_sha"],
                        "harness_sha": prov["harness_sha"],
                        "family": "svd_thin",
                        "dtype": cell.dtype,
                        "order": "f",
                        "m": str(cell.n),
                        "n": str(cell.n),
                        "threads": "1",
                        "backend": r["backend"],
                        "aa_repeat": aa,
                        "prime_ms": FROZEN_PRIME_MS,
                        "reps": FROZEN_REPS,
                        "statistic": FROZEN_STATISTIC,
                        "time_ms": r["time_ms"],
                        "mhz_min": meta.get("mhz_min"),
                        "mhz_median": meta.get("mhz_median"),
                        "mhz_max": meta.get("mhz_max"),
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
        "cell_id": cell.cell_id,
        "block": cell.block,
        "slurm_job_id": slurm_job_id,
        "host": host,
        "nproc": nproc,
        "guard_ok": len(guard_failures) == 0,
        "guard_failures": guard_failures,
        "aa_runs": aa_metas,
    })

    print(
        f"cell={cell.cell_id} job={slurm_job_id} rows={len(rows)} guard_ok={len(guard_failures) == 0} "
        f"tsv={out_tsv}",
        flush=True,
    )
    if guard_failures:
        print(f"ERROR: governor/boost/freq guard FAILED for {cell.cell_id}: {guard_failures}", file=sys.stderr)
        return 3
    return 0


def load_recorded_block_d_baseline(harness: pathlib.Path) -> dict[tuple[str, int], dict[str, float]]:
    """Load recorded evo2-zen5-16c-smt-off baseline for Block D (n=256, f64/c64, 1/4/8T, f-order)."""
    baselines: dict[tuple[str, int], dict[str, float]] = {}
    # 1. Published pin 7b9ad9af (`colmat-kernels`, MKL arm carries primary colmat svd_thin)
    mkl_dir = harness / "data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261211T031808Z-7b9ad9af-small-mkl"
    for t in (1, 4, 8):
        samples: dict[str, list[float]] = {"f64": [], "c64": []}
        for r in (0, 1, 2):
            p = mkl_dir / f"run{r}-linalg-mid-{t}t.csv"
            if not p.exists():
                continue
            with p.open(newline="") as f:
                for row in csv.DictReader(f):
                    if (
                        row["family"] == "svd_thin"
                        and row["m"] == "256"
                        and row["order"] == "f"
                        and row["row"] == "colmat"
                        and row["status"] == "ok"
                        and row.get("note", "") != "api-inclusive"
                        and row["dtype"] in samples
                    ):
                        samples[row["dtype"]].append(float(row["total_ms"]))
        for dt, vals in samples.items():
            if vals:
                baselines.setdefault((dt, t), {})["pin_7b9ad9af_ms"] = statistics.median(vals)

    # 2. Pre-#372 paired baseline dcd94124 (`docs/evo2-275/svd-372-openblas-paired.csv`)
    paired_csv = harness / "docs/evo2-275/svd-372-openblas-paired.csv"
    if paired_csv.exists():
        with paired_csv.open(newline="") as f:
            for row in csv.DictReader(f):
                if (
                    row.get("family") == "svd_thin"
                    and row.get("shape") == "256x256"
                    and row.get("order") == "f"
                    and row.get("row") == "colmat"
                    and row.get("note", "") != "api-inclusive"
                    and row.get("dtype") in ("f64", "c64")
                ):
                    t = int(row["threads"])
                    dt = row["dtype"]
                    val_s = row.get("base_median_s")
                    if val_s:
                        baselines.setdefault((dt, t), {})["pre372_dcd94124_ms"] = float(val_s) * 1000.0
    return baselines


def summarize_cells(
    cells_dir: pathlib.Path,
    harness: pathlib.Path,
    *,
    out_tsv: pathlib.Path | None = None,
    out_md: pathlib.Path | None = None,
) -> dict:
    """Aggregate per-cell TSVs, verify all guards, and evaluate Blocks A, B, C, D."""
    grid = build_cell_grid(harness / "benchmarks/suites/svd-thin-271.yaml")
    baselines_d = load_recorded_block_d_baseline(harness)

    all_rows: list[dict] = []
    summary_rows: list[dict] = []
    missing_cells: list[str] = []
    guard_fails: list[str] = []
    cells_by_placement: dict[str, set[str]] = {}

    for cell in grid:
        tsv_path = cells_dir / f"{cell.cell_id}.tsv"
        if not tsv_path.exists():
            missing_cells.append(cell.cell_id)
            continue
        with tsv_path.open(newline="") as f:
            crows = list(csv.DictReader(f, delimiter="\t"))
        all_rows.extend(crows)

        # Primary (non api-inclusive) rows grouped by backend
        by_backend: dict[str, list[float]] = {}
        mhz_mins: list[float] = []
        mhz_meds: list[float] = []
        job_ids: set[str] = set()
        hosts: set[str] = set()
        nprocs: set[str] = set()
        govs: set[str] = set()
        boosts: set[str] = set()
        colmat_shas: set[str] = set()
        cell_guard_ok = True
        # TSVs without the column predate p62.5, when this runner always ran `declared`.
        placements = {p100_measure.row_placement(r) for r in crows}
        for p in placements:
            cells_by_placement.setdefault(p, set()).add(cell.cell_id)
        cpu_sets = {r.get("cpus_effective") or r.get("cpus_measured") or "" for r in crows}

        for r in crows:
            job_ids.add(r["slurm_job_id"])
            hosts.add(r["host"])
            nprocs.add(r["nproc"])
            govs.add(r["governor"])
            boosts.add(r["boost"])
            colmat_shas.add(r["colmat_sha"])
            if (
                r["governor"] != EXPECTED_GOVERNOR
                or r["boost"] != EXPECTED_BOOST
                or r["freq_verdict"] != "PASS"
                or not r["mhz_min"]
                or float(r["mhz_min"]) < FREQ_FLOOR_MHZ
            ):
                cell_guard_ok = False
            if r["mhz_min"]:
                mhz_mins.append(float(r["mhz_min"]))
            if r["mhz_median"]:
                mhz_meds.append(float(r["mhz_median"]))
            if r["status"] == "ok" and r.get("note", "") != "api-inclusive":
                by_backend.setdefault(r["backend"], []).append(float(r["time_ms"]))

        if not cell_guard_ok:
            guard_fails.append(cell.cell_id)

        colmat_ms = statistics.median(by_backend["colmat"]) if "colmat" in by_backend else None
        openblas_ms = statistics.median(by_backend["lapack-openblas"]) if "lapack-openblas" in by_backend else None
        pureblas_ms = statistics.median(by_backend["pureblas"]) if "pureblas" in by_backend else None
        faer_ms = statistics.median(by_backend["faer"]) if "faer" in by_backend else None

        ref_label = ""
        ref_ms = None
        ratio = None
        verdict = "FAIL"

        if not cell_guard_ok or colmat_ms is None:
            verdict = "GUARD_FAIL"
        elif cell.block == "A":
            ref_label = "openblas"
            ref_ms = openblas_ms
            if ref_ms is not None:
                ratio = colmat_ms / ref_ms
                verdict = "PASS" if colmat_ms <= ref_ms else "FAIL"
        elif cell.block == "B":
            ref_label = "pureblas"
            ref_ms = pureblas_ms
            if ref_ms is not None:
                ratio = colmat_ms / ref_ms
                verdict = "PASS" if colmat_ms <= ref_ms else "FAIL"
        elif cell.block == "C":
            ref_label = "openblas"
            ref_ms = openblas_ms
            if ref_ms is not None:
                ratio = colmat_ms / ref_ms
                verdict = "PASS" if ratio <= 1.0 else "FAIL"
        elif cell.block == "D":
            base = baselines_d.get((cell.dtype, cell.threads), {})
            ref_ms = base.get("pin_7b9ad9af_ms") or base.get("pre372_dcd94124_ms")
            ref_label = "baseline_7b9ad9af" if "pin_7b9ad9af_ms" in base else "baseline_dcd94124"
            if placements != {"declared"}:
                # The recorded baselines were timed under `declared`: no regression verdict across modes.
                verdict = "NOT_COMPARABLE"
            elif ref_ms is not None:
                ratio = colmat_ms / ref_ms
                verdict = "PASS" if ratio <= 1.03 else "FAIL"

        summary_rows.append({
            "block": cell.block,
            "cell_id": cell.cell_id,
            "slurm_job_id": ",".join(sorted(job_ids)),
            "host": ",".join(sorted(hosts)),
            "nproc": ",".join(sorted(nprocs)),
            "governor": ",".join(sorted(govs)),
            "boost": ",".join(sorted(boosts)),
            "colmat_sha": ",".join(sorted(colmat_shas)),
            "dtype": cell.dtype,
            "n": cell.n,
            "threads": cell.threads,
            "placement": ",".join(sorted(placements)),
            "cpus_effective": ";".join(sorted(cpu_sets)),
            "colmat_ms": f"{colmat_ms:.6f}" if colmat_ms is not None else "",
            "openblas_ms": f"{openblas_ms:.6f}" if openblas_ms is not None else "",
            "pureblas_ms": f"{pureblas_ms:.6f}" if pureblas_ms is not None else "",
            "faer_ms": f"{faer_ms:.6f}" if faer_ms is not None else "",
            "ref_label": ref_label,
            "ref_ms": f"{ref_ms:.6f}" if ref_ms is not None else "",
            "ratio_colmat_over_ref": f"{ratio:.4f}" if ratio is not None else "",
            "mhz_min": f"{min(mhz_mins):.3f}" if mhz_mins else "",
            "mhz_median": f"{statistics.median(mhz_meds):.3f}" if mhz_meds else "",
            "guard_ok": str(cell_guard_ok),
            "verdict": verdict,
        })

    p100_measure.require_single_placement(cells_by_placement)

    if out_tsv is not None:
        out_tsv.parent.mkdir(parents=True, exist_ok=True)
        cols = list(summary_rows[0].keys()) if summary_rows else []
        with out_tsv.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=cols, delimiter="\t")
            w.writeheader()
            w.writerows(summary_rows)

    if out_md is not None:
        out_md.parent.mkdir(parents=True, exist_ok=True)
        recorded_splits = {
            (int(row["threads"]), row.get("cpus_measured") or "not recorded",
             row.get("cpus_observer") or "not recorded")
            for row in all_rows
        }
        placement_desc = ",".join(sorted({p100_measure.row_placement(row) for row in all_rows}))
        split_desc = "; ".join(
            f"`{t}T`: measured `{measured}` / observer `{observer}`"
            for t, measured, observer in sorted(recorded_splits)
        ) or "not recorded"
        lines = [
            f"# `svd-thin-271` Acceptance Measurement (`colmat-rs#372` / `#271`)",
            "",
            f"- Measured `colmat-rs` revision: `{TARGET_COLMAT_SHA}`",
            f"- Profile: `{DEFAULT_PROFILE}` (AMD Ryzen AI MAX+ 395, 16 logical CPUs, SMT off, boost=0, governor=performance, 3.0 GHz cap)",
            f"- Frozen protocol: `--prime-ms {FROZEN_PRIME_MS} --reps {FROZEN_REPS} --aa {FROZEN_AA} --statistic {FROZEN_STATISTIC}`, `PINNED_RETRIES={FROZEN_PINNED_RETRIES}`, observer pinned outside measured L3 domain ({split_desc}).",
            f"- Placement: `{placement_desc}`.",
            "- One cell per `sbatch --exclusive` job on partition `perf` (no `candidate_compare.py`).",
            "",
        ]
        for blk, title in (
            ("A", "Block A — `svd_thin` `f64` `n=32,64` × 1/4/8T (`colmat <= openblas`)"),
            ("B", "Block B — `svd_thin` `f64` `n=96,128` × 1T (`colmat <= pureblas`)"),
            ("C", "Block C — `svd_thin` `c64` `n=32,64` × 1/4/8T (`colmat <= openblas`, parity <=1.0x)"),
            ("D", "Block D (Guard) — `svd_thin` `f64`/`c64` `n=256` × 1/4/8T (no regression vs recorded baseline)"),
        ):
            brows = [r for r in summary_rows if r["block"] == blk]
            passed = sum(1 for r in brows if r["verdict"] == "PASS")
            skipped = sum(1 for r in brows if r["verdict"] == "NOT_COMPARABLE")
            note = f", {skipped} NOT_COMPARABLE (baseline was recorded under `declared`)" if skipped else ""
            lines.append(f"## {title} — {passed}/{len(brows)} PASS{note}")
            lines.append("")
            lines.append("| job_id | cell_id | dtype | n | T | colmat (ms) | ref (`ref_label`) (ms) | colmat/ref | openblas (ms) | pureblas (ms) | min/med MHz | gov/boost | verdict |")
            lines.append("|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|")
            for r in brows:
                lines.append(
                    f"| `{r['slurm_job_id']}` | `{r['cell_id']}` | `{r['dtype']}` | {r['n']} | {r['threads']} | "
                    f"`{r['colmat_ms']}` | `{r['ref_ms']}` (`{r['ref_label']}`) | `{r['ratio_colmat_over_ref']}` | "
                    f"`{r['openblas_ms'] or '—'}` | `{r['pureblas_ms'] or '—'}` | "
                    f"`{r['mhz_min']}` / `{r['mhz_median']}` | `{r['governor']}` / `{r['boost']}` | **{r['verdict']}** |"
                )
            lines.append("")
        out_md.write_text("\n".join(lines) + "\n")

    return {
        "total_expected": len(grid),
        "recorded": len(summary_rows),
        "missing_cells": missing_cells,
        "guard_fails": guard_fails,
        "rows": summary_rows,
    }


def cmd_summarize(args) -> int:
    harness = pathlib.Path(args.harness).resolve()
    cells_dir = pathlib.Path(args.cells_dir).resolve()
    out_tsv = pathlib.Path(args.out_tsv).resolve() if args.out_tsv else None
    out_md = pathlib.Path(args.out_md).resolve() if args.out_md else None
    res = summarize_cells(cells_dir, harness, out_tsv=out_tsv, out_md=out_md)
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=2))
    if res["missing_cells"] or res["guard_fails"]:
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="svd-thin-271 acceptance runner")
    ap.add_argument("--harness", default=str(ROOT))
    ap.add_argument("--profile", default=DEFAULT_PROFILE)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_plan = sub.add_parser("plan", help="print and validate the 20-cell plan (dry-run)")
    p_plan.add_argument("--dry-run", action="store_true")
    p_plan.add_argument("--cell", default="")
    p_plan.set_defaults(fn=cmd_plan)

    p_bv = sub.add_parser("build-verify", help="build fbench and run verify across svd-thin-271")
    p_bv.add_argument("--colmat-repo", required=True)
    p_bv.add_argument("--upstream-repo", required=True)
    p_bv.add_argument("--work-dir", required=True)
    p_bv.add_argument("--expected-colmat-sha", default=TARGET_COLMAT_SHA)
    p_bv.add_argument("--julia-bin", default=DEFAULT_JULIA_BIN)
    p_bv.add_argument("--julia-depot", default=DEFAULT_JULIA_DEPOT)
    p_bv.set_defaults(fn=cmd_build_verify)

    p_cell = sub.add_parser("cell", help="measure one cell in an exclusive Slurm job")
    p_cell.add_argument("cell_id")
    p_cell.add_argument("--work-dir", required=True)
    p_cell.set_defaults(fn=cmd_cell)

    p_sum = sub.add_parser("summarize", help="aggregate per-cell TSVs and evaluate acceptance")
    p_sum.add_argument("--cells-dir", required=True)
    p_sum.add_argument("--out-tsv", default="")
    p_sum.add_argument("--out-md", default="")
    p_sum.set_defaults(fn=cmd_summarize)

    args = ap.parse_args(argv)
    return int(args.fn(args))


if __name__ == "__main__":
    raise SystemExit(main())

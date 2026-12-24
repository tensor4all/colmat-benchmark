#!/usr/bin/env python3
"""Runner, dry-run planner, and summarizer for suite `gemm-nano-gate-438` (colmat-rs#438).

Follows the existing colmat-benchmark campaign conventions:
- Suite declaration: `benchmarks/suites/gemm-nano-gate-438.yaml`
- Hardware profile & L3-disjoint observer sets: `benchmarks/profiles.yaml` (`evo2-zen5-16c-smt-off`)
- Execution & idle guard: `benchmarks/scripts/pinned.sh` with `PINNED_RETRIES=8`
- Frequency attribution: `FreqSampler` (`scripts/p100/measure.py`) over `PINNED_BOUNDARY_FD`
- Route evidence: `next-probes/src/bin/probe_s1.rs` (`trace-plans`, counting only)
- One cell per exclusive Slurm job on `evo2` partition `perf` (never mixes cells in one allocation).
- Governor/boost/frequency guard fails closed if boost != 0, governor != performance,
  or active observed MHz drops below 2850 MHz (including idle minimum 2000 MHz).
- Every row carries the full 40-char `colmat_sha` as its FIRST column.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import pathlib
import re
import shlex
import socket
import statistics
import subprocess
import sys
import threading
from dataclasses import dataclass
from decimal import Decimal

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from evo2_placement import resolve_placement  # noqa: E402
from p100 import measure as p100_measure  # noqa: E402

SUITE_ID = "gemm-nano-gate-438"
DEFAULT_PROFILE = "evo2-zen5-16c-smt-off"
TARGET_COLMAT_SHA = "eaa613cc0d7001742d7e2ae053f2e42dcc994712"
NANO_GEMM_THRESHOLD = 16 * 16 * 16  # 4096
FROZEN_PRIME_MS = 250
FROZEN_REPS = 25
FROZEN_AA = 5
FROZEN_STATISTIC = "best"
FROZEN_PINNED_RETRIES = 8
MAX_BUILD_JOBS = 4
EXPECTED_MAX_FREQ_KHZ = 3_000_000
EXPECTED_GOVERNOR = "performance"
EXPECTED_BOOST = "0"
FREQ_FLOOR_MHZ = 2850.0
IDLE_MIN_MHZ = 2000.0

# colmat_sha MUST be the FIRST field of every row.
TSV_COLUMNS = [
    "colmat_sha",
    "suite",
    "family_group",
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
    "cpus_affinity",
    "placement",
    "upstream_faer_sha",
    "harness_sha",
    "colmat_next_sha",
    "family",
    "dtype",
    "order",
    "m",
    "k",
    "n",
    "volume",
    "expected_gate",
    "probe_s1_route",
    "probe_s1_routes_json",
    "threads",
    "backend",
    "aa_repeat",
    "prime_ms",
    "reps",
    "statistic",
    "time_ms",
    "ns_per_call",
    "ns_per_row",
    "mhz_min",
    "mhz_median",
    "mhz_max",
    "khz_min",
    "khz_median",
    "khz_max",
    "freq_source",
    "active_samples",
    "idle_samples",
    "freq_verdict",
    "status",
    "note",
]

SUMMARY_COLUMNS = [
    "colmat_sha",
    "family_group",
    "cell_id",
    "slurm_job_id",
    "host",
    "m",
    "k",
    "n",
    "volume",
    "expected_gate",
    "probe_s1_route",
    "probe_s1_routes_json",
    "colmat_best_ns_per_call",
    "colmat_best_ns_per_row",
    "colmat_median_ns_per_call",
    "colmat_median_ns_per_row",
    "faer_best_ns_per_call",
    "faer_best_ns_per_row",
    "colmat_over_faer",
    "mhz_min",
    "mhz_median",
    "mhz_max",
    "khz_min",
    "khz_median",
    "khz_max",
    "governor",
    "boost",
    "nproc",
    "cpus_affinity",
    "guard_ok",
]


@dataclass(frozen=True)
class CellSpec:
    cell_id: str
    family_group: str
    regime: str
    dtype: str
    order: str
    m: int
    k: int
    n: int
    threads: int

    @property
    def shape_mxkxn(self) -> str:
        return f"{self.m}x{self.k}x{self.n}"

    @property
    def volume(self) -> int:
        return self.m * self.k * self.n

    @property
    def expected_gate(self) -> str:
        return "nano_gemm" if self.volume <= NANO_GEMM_THRESHOLD else "general"


def mhz_to_khz_str(mhz_val) -> str:
    """Convert a recorded MHz value to an exact kHz string without float drift."""
    if mhz_val is None or str(mhz_val).strip() == "":
        return ""
    khz = Decimal(str(mhz_val).strip()) * Decimal(1000)
    if khz == khz.to_integral_value():
        return str(int(khz))
    return format(khz.normalize(), "f")


def parse_mxkxn(shape_str: str) -> tuple[int, int, int]:
    parts = shape_str.split("x")
    if len(parts) != 3:
        raise ValueError(f"expected MxKxN shape string, got {shape_str!r}")
    return int(parts[0]), int(parts[1]), int(parts[2])


def build_cell_grid(suite_path: pathlib.Path | None = None) -> list[CellSpec]:
    """Derive the exact cell grid from `benchmarks/suites/gemm-nano-gate-438.yaml`."""
    path = suite_path or (ROOT / "benchmarks/suites/gemm-nano-gate-438.yaml")
    suite = yaml.safe_load(path.read_text(encoding="utf-8"))
    if suite.get("id") != SUITE_ID:
        raise ValueError(f"expected suite id {SUITE_ID!r}, got {suite.get('id')!r}")
    run = suite["runs"][0]
    pops = {p["regime"]: p for p in run["populations"]}

    for req in ("gemm-nano-gate-a", "gemm-nano-gate-b"):
        if req not in pops:
            raise ValueError(f"suite {SUITE_ID!r} missing required population {req!r}")

    cells: list[CellSpec] = []
    for family_group, regime in (("A", "gemm-nano-gate-a"), ("B", "gemm-nano-gate-b")):
        for shape_str in pops[regime]["n"]:
            m, k, n = parse_mxkxn(str(shape_str))
            cells.append(CellSpec(
                cell_id=f"{family_group}-f64-{m}x{k}x{n}-1t",
                family_group=family_group,
                regime=regime,
                dtype="f64",
                order="f",
                m=m,
                k=k,
                n=n,
                threads=1,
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


def read_colmat_next_rev(harness: pathlib.Path) -> str:
    cargo_toml = (harness / "next-probes/Cargo.toml").read_text(encoding="utf-8")
    m = re.search(
        r'colmat-core\s*=\s*\{[^}]*rev\s*=\s*"([0-9a-f]{40})"',
        cargo_toml,
    )
    return m.group(1) if m else "unknown"


def read_online_cpus(cpu_root: pathlib.Path) -> list[int]:
    online_path = cpu_root / "online"
    if online_path.exists():
        return p100_measure.parse_cpus(online_path.read_text(encoding="utf-8").strip())
    out: list[int] = []
    for child in sorted(cpu_root.glob("cpu[0-9]*")):
        suffix = child.name[3:]
        if suffix.isdigit():
            out.append(int(suffix))
    return sorted(out)


def read_power_state(cpu_root: pathlib.Path | None = None) -> dict:
    """Read live governor, boost (per-CPU priority over whole-host), and scaling_max_freq."""
    root = (
        pathlib.Path(os.environ.get("NANO438_CPU_ROOT", "/sys/devices/system/cpu"))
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
            govs.add(g_path.read_text(encoding="utf-8").strip())
        mf_path = root / f"cpu{c}/cpufreq/scaling_max_freq"
        if mf_path.exists():
            max_freqs.add(int(mf_path.read_text(encoding="utf-8").strip()))
        b_path = root / f"cpu{c}/cpufreq/boost"
        if b_path.exists():
            per_cpu_boosts.append(b_path.read_text(encoding="utf-8").strip())

    if cpus and len(per_cpu_boosts) == len(cpus):
        boost_vals = sorted(set(per_cpu_boosts))
        boost_str = boost_vals[0] if len(boost_vals) == 1 else ",".join(boost_vals)
        boost_source = "per-cpu"
    else:
        g_boost = root / "cpufreq/boost"
        boost_str = g_boost.read_text(encoding="utf-8").strip() if g_boost.exists() else "unknown"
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


def read_affinity_sidecar(csv_path: pathlib.Path) -> tuple[str, str]:
    aff_path = pathlib.Path(f"{csv_path}.affinity")
    if not aff_path.exists():
        return "unknown", "unknown"
    cpus = "unknown"
    placement = "unknown"
    for line in aff_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("observed_cpus:") or line.startswith("Cpus_allowed_list:"):
            cpus = line.split(":", 1)[1].strip()
        elif line.startswith("placement:"):
            placement = line.split(":", 1)[1].strip()
    return cpus, placement


def write_probe_s1_cells_file(cells: list[CellSpec], out_path: pathlib.Path) -> None:
    """Write 8-column TSV for `next-probes/src/bin/probe_s1.rs`:
    primitive, dtype, m, n, k, order, group, width
    """
    lines = ["# primitive\tdtype\tm\tn\tk\torder\tgroup\twidth"]
    for c in cells:
        lines.append(f"gemm\t{c.dtype}\t{c.m}\t{c.n}\t{c.k}\t{c.order}\t{c.regime}\t{c.threads}")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_probe_s1(probe_s1_bin: pathlib.Path, cells: list[CellSpec], out_jsonl: pathlib.Path, aff_path: pathlib.Path) -> dict[tuple[int, int, int], dict]:
    cells_file = out_jsonl.with_suffix(".cells.tsv")
    write_probe_s1_cells_file(cells, cells_file)
    cmd = [
        str(probe_s1_bin),
        "--cells-file", str(cells_file),
        "--rep", "0",
        "--out", str(out_jsonl),
        "--affinity-out", str(aff_path),
    ]
    proc = subprocess.run(cmd, text=True, capture_output=True)
    if proc.returncode != 0:
        raise SystemExit(f"ERROR: probe_s1 failed rc={proc.returncode}: {proc.stderr.strip()}")
    routes: dict[tuple[int, int, int], dict] = {}
    for line in out_jsonl.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        key = (int(rec["m"]), int(rec["k"]), int(rec["n"]))
        routes[key] = {
            "kernel": str(rec.get("kernel", "none")),
            "routes": rec.get("counters", {}).get("routes", {}),
            "calls": int(rec.get("counters", {}).get("calls", 0)),
            "dispatches": int(rec.get("counters", {}).get("dispatches", 0)),
            "isa": str(rec.get("isa", "")),
            "passed": bool(rec.get("passed", False)),
        }
    return routes


def run_guarded_20ms(
    cmd: list[str],
    cpus: str,
    observer_spec: str,
    log: pathlib.Path,
    *,
    harness: pathlib.Path,
    profile: str = DEFAULT_PROFILE,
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
        "\n=== stderr ===\n" + stderr,
        encoding="utf-8",
    )
    return proc.returncode, meta


def cmd_plan(args) -> int:
    harness = pathlib.Path(args.harness).resolve()
    cells = build_cell_grid(harness / "benchmarks/suites/gemm-nano-gate-438.yaml")
    profile_cpus, profile_obs = p100_measure.load_profile_thread_rows(args.profile, root=harness)
    if 1 not in profile_cpus or not profile_obs.get(1):
        raise SystemExit(f"ERROR: profile {args.profile!r} missing measured/observer row for 1T")
    if set(p100_measure.parse_cpus(profile_cpus[1])) & set(p100_measure.parse_cpus(profile_obs[1])):
        raise SystemExit(f"ERROR: profile {args.profile!r} 1T measured and observer overlap")

    if args.cell:
        selected = [c for c in cells if c.cell_id == args.cell]
        if not selected:
            raise SystemExit(f"ERROR: unknown cell_id {args.cell!r}")
    else:
        selected = cells

    header = [
        "cell_id", "family_group", "regime", "dtype", "order", "m", "k", "n",
        "volume", "expected_gate", "threads", "cpus_measured", "cpus_observer", "frozen_flags",
    ]
    print("\t".join(header))
    frozen = (
        f"--prime-ms {FROZEN_PRIME_MS} --reps {FROZEN_REPS} --aa {FROZEN_AA} "
        f"--statistic {FROZEN_STATISTIC} PINNED_RETRIES={FROZEN_PINNED_RETRIES}"
    )
    for c in selected:
        print("\t".join([
            c.cell_id,
            c.family_group,
            c.regime,
            c.dtype,
            c.order,
            str(c.m),
            str(c.k),
            str(c.n),
            str(c.volume),
            c.expected_gate,
            str(c.threads),
            profile_cpus[1],
            profile_obs[1],
            frozen,
        ]))
    if args.dry_run:
        print(
            f"# dry-run OK: suite={SUITE_ID} profile={args.profile} cells={len(selected)} "
            f"target_colmat={args.expected_colmat_sha} frozen=({frozen})",
            file=sys.stderr,
        )
    return 0


def build_fbench_capped(
    harness: pathlib.Path,
    colmat_repo: pathlib.Path,
    upstream_repo: pathlib.Path,
    build_dir: pathlib.Path,
    profile: str,
    max_jobs: int = MAX_BUILD_JOBS,
) -> tuple[pathlib.Path, dict[str, str]]:
    env_file = build_dir / "build.env"
    env = os.environ.copy()
    for var in (
        "BENCH_BUILD_PROFILE", "FBENCH_FORK_EXTRA_FEATURES", "FBENCH_OPENBLAS_SYSTEM",
        "FBENCH_TARGET_CPU", "FBENCH_TARGET_FEATURES", "RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS",
    ):
        env.pop(var, None)
    env["BENCH_VENDOR"] = "none"
    env["CARGO_BUILD_JOBS"] = str(max_jobs)
    env["OMP_NUM_THREADS"] = str(max_jobs)
    env["FBENCH_PYTHON"] = sys.executable

    cmd = [
        str(harness / "scripts/build_for_faer_rev.sh"),
        "--checkout", str(colmat_repo),
        "--upstream", str(upstream_repo),
        "--vendor", "none",
        "--out", str(env_file),
        "--bin", "fbench",
        "--target-profile", profile,
    ]
    proc = subprocess.run(cmd, env=env, text=True, capture_output=True)
    (build_dir / "fbench-build.log").write_text(
        proc.stdout + "\n=== stderr ===\n" + proc.stderr, encoding="utf-8"
    )
    if proc.returncode != 0:
        raise SystemExit(
            f"ERROR: fbench build failed rc={proc.returncode}; see {build_dir / 'fbench-build.log'}"
        )
    vals = p100_measure.shell_source(
        env_file,
        ["BIN_DIR", "FAER_FORK_REV", "FAER_UPSTREAM_REV", "BUILD_TARGET_CPU", "BUILD_TARGET_FEATURES", "BUILD_ENV"],
    )
    return pathlib.Path(vals["BIN_DIR"]) / "fbench", vals


def build_probe_s1_capped(
    harness: pathlib.Path,
    build_dir: pathlib.Path,
    max_jobs: int = MAX_BUILD_JOBS,
) -> pathlib.Path:
    env = os.environ.copy()
    for var in ("RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS"):
        env.pop(var, None)
    target_dir = build_dir / "next-probes-target"
    env["CARGO_TARGET_DIR"] = str(target_dir)
    env["CARGO_BUILD_JOBS"] = str(max_jobs)
    env["OMP_NUM_THREADS"] = str(max_jobs)
    cmd = [
        "cargo", "build",
        "--manifest-path", str(harness / "next-probes/Cargo.toml"),
        "--release",
        "--bin", "probe_s1",
        "--features", "trace-plans,probe-counters",
        "-j", str(max_jobs),
    ]
    proc = subprocess.run(cmd, env=env, text=True, capture_output=True)
    (build_dir / "probe-s1-build.log").write_text(
        proc.stdout + "\n=== stderr ===\n" + proc.stderr, encoding="utf-8"
    )
    if proc.returncode != 0:
        raise SystemExit(
            f"ERROR: probe_s1 build failed rc={proc.returncode}; see {build_dir / 'probe-s1-build.log'}"
        )
    bin_path = target_dir / "release" / "probe_s1"
    if not bin_path.is_file():
        raise SystemExit(f"ERROR: probe_s1 binary not found at {bin_path}")
    return bin_path


def inspect_colmat_gate_source(colmat_repo: pathlib.Path) -> dict:
    mod_rs = colmat_repo / "faer/src/linalg/matmul/mod.rs"
    if not mod_rs.is_file():
        return {"found": False}
    text = mod_rs.read_text(encoding="utf-8")
    matches = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if "NANO_GEMM_THRESHOLD" in line:
            matches.append({"line": lineno, "text": line.strip()})
    return {"found": bool(matches), "file": "faer/src/linalg/matmul/mod.rs", "matches": matches}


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
    dirty = subprocess.check_output(
        ["git", "-C", str(colmat_repo), "status", "--porcelain"], text=True
    ).strip()
    if dirty:
        raise SystemExit(f"ERROR: colmat repo {colmat_repo} is dirty:\n{dirty}")

    actual_upstream = git_rev_parse(upstream_repo)
    actual_harness = git_rev_parse(harness)
    colmat_next_sha = read_colmat_next_rev(harness)

    print(
        f"build-verify: colmat={actual_colmat} upstream={actual_upstream} harness={actual_harness} "
        f"colmat_next={colmat_next_sha} profile={args.profile} build_jobs={MAX_BUILD_JOBS}",
        flush=True,
    )

    fbench_bin, build_vals = build_fbench_capped(
        harness, colmat_repo, upstream_repo, build_dir, args.profile, max_jobs=MAX_BUILD_JOBS
    )
    fbench_sha = sha256_file(fbench_bin)
    info_out = subprocess.check_output([str(fbench_bin), "info", "--threads", "1"], text=True)
    (build_dir / "fbench-info.txt").write_text(info_out, encoding="utf-8")

    cells = build_cell_grid(harness / "benchmarks/suites/gemm-nano-gate-438.yaml")
    all_shapes = ",".join(c.shape_mxkxn for c in cells)
    profile_cpus, profile_obs = p100_measure.load_profile_thread_rows(args.profile, root=harness)
    vcmd = [
        str(fbench_bin), "verify",
        "--threads", "1",
        "--n", all_shapes,
        "--batch", "1",
        "--dtype", "f64",
        "--family", "gemm",
        "--regime", SUITE_ID,
        "--rows", "colmat,faer",
    ]
    rc, meta = run_guarded_20ms(
        vcmd, profile_cpus[1], profile_obs[1], verify_dir / "fbench-verify-1t.log",
        harness=harness, profile=args.profile, env_extra={"FBENCH_ORDER": "f", "FBENCH_PROFILE": args.profile},
    )
    print(f"fbench verify 1T: rc={rc} mhz_min={meta.get('mhz_min')}", flush=True)
    if rc != 0:
        raise SystemExit(f"ERROR: fbench verify failed (rc={rc}); see {verify_dir / 'fbench-verify-1t.log'}")

    probe_s1_bin = build_probe_s1_capped(harness, build_dir, max_jobs=MAX_BUILD_JOBS)
    probe_s1_sha = sha256_file(probe_s1_bin)
    routes_jsonl = work_dir / "probe-s1-routes.jsonl"
    routes_aff = verify_dir / "probe-s1.affinity"
    routes = run_probe_s1(probe_s1_bin, cells, routes_jsonl, routes_aff)
    for c in cells:
        r = routes.get((c.m, c.k, c.n))
        if not r or not r["passed"]:
            raise SystemExit(f"ERROR: probe_s1 failed or missing row for {c.cell_id}: {r}")
        print(f"probe_s1 {c.cell_id}: route={r['kernel']} routes={r['routes']} expected_gate={c.expected_gate}", flush=True)

    gate_source = inspect_colmat_gate_source(colmat_repo)
    provenance = {
        "suite": SUITE_ID,
        "profile": args.profile,
        "slurm_job_id": os.environ.get("SLURM_JOB_ID", "unset"),
        "host": socket.gethostname(),
        "nproc": p100_measure.nproc_now(),
        "colmat_sha": actual_colmat,
        "upstream_faer_sha": actual_upstream,
        "harness_sha": actual_harness,
        "colmat_next_sha": colmat_next_sha,
        "fbench_bin": str(fbench_bin),
        "fbench_sha256": fbench_sha,
        "probe_s1_bin": str(probe_s1_bin),
        "probe_s1_sha256": probe_s1_sha,
        "build_target_cpu": build_vals.get("BUILD_TARGET_CPU", ""),
        "build_target_features": build_vals.get("BUILD_TARGET_FEATURES", ""),
        "build_env": build_vals.get("BUILD_ENV", ""),
        "fbench_info": info_out.strip().splitlines(),
        "colmat_gate_source": gate_source,
        "probe_s1_routes": {f"{m}x{k}x{n}": info for (m, k, n), info in routes.items()},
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
    prov = json.loads(prov_path.read_text(encoding="utf-8"))

    fbench_bin = pathlib.Path(prov["fbench_bin"])
    probe_s1_bin = pathlib.Path(prov["probe_s1_bin"])
    if not fbench_bin.is_file() or sha256_file(fbench_bin) != prov["fbench_sha256"]:
        raise SystemExit(f"ERROR: fbench binary missing or sha256 mismatch: {fbench_bin}")
    if not probe_s1_bin.is_file() or sha256_file(probe_s1_bin) != prov["probe_s1_sha256"]:
        raise SystemExit(f"ERROR: probe_s1 binary missing or sha256 mismatch: {probe_s1_bin}")

    cells = {c.cell_id: c for c in build_cell_grid(harness / "benchmarks/suites/gemm-nano-gate-438.yaml")}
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

    # 1. Counting route check for this exact cell (outside timed fbench loop).
    s1_routes = run_probe_s1(
        probe_s1_bin,
        [cell],
        raw_dir / "probe-s1.jsonl",
        raw_dir / "probe-s1.affinity",
    )
    s1 = s1_routes.get((cell.m, cell.k, cell.n))
    if not s1 or not s1["passed"]:
        raise SystemExit(f"ERROR: probe_s1 failed for {cell.cell_id}: {s1}")
    probe_s1_route = s1["kernel"]
    probe_s1_routes_json = json.dumps(s1["routes"], sort_keys=True, separators=(",", ":"))

    # 2. Timed fbench passes (AA independent guarded loops, best-of-reps per loop).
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
            "--n", cell.shape_mxkxn,
            "--batch", "1",
            "--dtype", cell.dtype,
            "--family", "gemm",
            "--regime", cell.regime,
            "--rows", "colmat,faer",
            "--reps", str(FROZEN_REPS),
            "--prime-ms", str(FROZEN_PRIME_MS),
            "--statistic", FROZEN_STATISTIC,
            "--csv", str(csv_path),
        ]
        rc, meta = run_guarded_20ms(
            fcmd, cpus_measured, cpus_observer, raw_dir / f"fbench-aa{aa}.log",
            harness=harness,
            profile=args.profile,
            env_extra={"FBENCH_ORDER": cell.order, "FBENCH_PROFILE": args.profile},
            pinned_csv=csv_path,
            retries=FROZEN_PINNED_RETRIES,
        )
        power_after = read_power_state()
        ok_guard, reasons = evaluate_power_and_freq_guard(power_before, power_after, meta)
        cpus_aff, placement = read_affinity_sidecar(csv_path)
        aa_metas.append({
            "aa": aa, "rc": rc, "guard_ok": ok_guard, "reasons": reasons,
            "cpus_affinity": cpus_aff, "placement": placement,
            "meta": meta, "power_before": power_before, "power_after": power_after,
        })
        if rc != 0 or not csv_path.exists():
            raise SystemExit(f"ERROR: fbench cell {cell.cell_id} aa={aa} failed rc={rc}")
        if not ok_guard:
            guard_failures.append(f"fbench aa={aa}: {'; '.join(reasons)}")

        with csv_path.open(newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                status = r.get("status", "")
                per_item_us = float(r["per_item_us"]) if r.get("per_item_us") else None
                ns_per_call = per_item_us * 1000.0 if per_item_us is not None else None
                ns_per_row = ns_per_call / cell.m if ns_per_call is not None else None
                rows.append({
                    "colmat_sha": prov["colmat_sha"],
                    "suite": SUITE_ID,
                    "family_group": cell.family_group,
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
                    "cpus_affinity": cpus_aff,
                    "placement": placement,
                    "upstream_faer_sha": prov["upstream_faer_sha"],
                    "harness_sha": prov["harness_sha"],
                    "colmat_next_sha": prov["colmat_next_sha"],
                    "family": "gemm",
                    "dtype": cell.dtype,
                    "order": cell.order,
                    "m": cell.m,
                    "k": cell.k,
                    "n": cell.n,
                    "volume": cell.volume,
                    "expected_gate": cell.expected_gate,
                    "probe_s1_route": probe_s1_route,
                    "probe_s1_routes_json": probe_s1_routes_json,
                    "threads": cell.threads,
                    "backend": r["row"],
                    "aa_repeat": aa,
                    "prime_ms": FROZEN_PRIME_MS,
                    "reps": FROZEN_REPS,
                    "statistic": FROZEN_STATISTIC,
                    "time_ms": r["total_ms"],
                    "ns_per_call": f"{ns_per_call:.3f}" if ns_per_call is not None else "",
                    "ns_per_row": f"{ns_per_row:.6f}" if ns_per_row is not None else "",
                    "mhz_min": meta.get("mhz_min"),
                    "mhz_median": meta.get("mhz_median"),
                    "mhz_max": meta.get("mhz_max"),
                    "khz_min": mhz_to_khz_str(meta.get("mhz_min")),
                    "khz_median": mhz_to_khz_str(meta.get("mhz_median")),
                    "khz_max": mhz_to_khz_str(meta.get("mhz_max")),
                    "freq_source": meta.get("freq_source"),
                    "active_samples": meta.get("active_samples"),
                    "idle_samples": meta.get("idle_samples"),
                    "freq_verdict": meta.get("freq_verdict"),
                    "status": status,
                    "note": r.get("note", ""),
                })

    out_tsv = cell_dir / f"{cell.cell_id}.tsv"
    with out_tsv.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=TSV_COLUMNS, delimiter="\t")
        w.writeheader()
        w.writerows(rows)

    p100_measure.write_json(raw_dir / "cell-meta.json", {
        "colmat_sha": prov["colmat_sha"],
        "cell_id": cell.cell_id,
        "slurm_job_id": slurm_job_id,
        "host": host,
        "probe_s1": s1,
        "guard_ok": len(guard_failures) == 0,
        "guard_failures": guard_failures,
        "aa_metas": aa_metas,
    })

    print(
        f"cell {cell.cell_id}: job={slurm_job_id} route={probe_s1_route} rows={len(rows)} "
        f"guard_ok={len(guard_failures) == 0} out={out_tsv}",
        flush=True,
    )
    if guard_failures:
        for msg in guard_failures:
            print(f"ERROR: guard failure in {cell.cell_id}: {msg}", file=sys.stderr)
        return 2
    return 0


def summarize_cells(cells_dir: pathlib.Path, harness: pathlib.Path) -> dict:
    expected = build_cell_grid(harness / "benchmarks/suites/gemm-nano-gate-438.yaml")
    summary_rows: list[dict] = []
    missing_cells: list[str] = []
    guard_fails: list[str] = []

    for cell in expected:
        tsv = cells_dir / f"{cell.cell_id}.tsv"
        if not tsv.exists():
            missing_cells.append(cell.cell_id)
            continue
        with tsv.open(newline="", encoding="utf-8") as f:
            records = list(csv.DictReader(f, delimiter="\t"))
        if not records:
            missing_cells.append(cell.cell_id)
            continue

        colmat_ns: list[float] = []
        faer_ns: list[float] = []
        mhz_mins: list[float] = []
        mhz_meds: list[float] = []
        mhz_maxs: list[float] = []
        cell_ok = True

        for r in records:
            if r.get("status") != "ok":
                cell_ok = False
                guard_fails.append(f"{cell.cell_id}: backend={r.get('backend')} status={r.get('status')}")
            if r.get("governor") != EXPECTED_GOVERNOR or r.get("boost") != EXPECTED_BOOST:
                cell_ok = False
                guard_fails.append(f"{cell.cell_id}: gov={r.get('governor')} boost={r.get('boost')}")
            if r.get("freq_verdict") != "PASS":
                cell_ok = False
                guard_fails.append(f"{cell.cell_id}: freq_verdict={r.get('freq_verdict')}")
            if r.get("mhz_min"):
                mv = float(r["mhz_min"])
                mhz_mins.append(mv)
                if mv < FREQ_FLOOR_MHZ:
                    cell_ok = False
                    guard_fails.append(f"{cell.cell_id}: mhz_min={mv} < {FREQ_FLOOR_MHZ}")
            if r.get("mhz_median"):
                mhz_meds.append(float(r["mhz_median"]))
            if r.get("mhz_max"):
                mhz_maxs.append(float(r["mhz_max"]))
            if r.get("ns_per_call"):
                val = float(r["ns_per_call"])
                if r.get("backend") == "colmat":
                    colmat_ns.append(val)
                elif r.get("backend") == "faer":
                    faer_ns.append(val)

        if not colmat_ns:
            cell_ok = False
            guard_fails.append(f"{cell.cell_id}: no colmat timing rows")
            continue

        r0 = records[0]
        c_best = min(colmat_ns)
        c_med = statistics.median(colmat_ns)
        f_best = min(faer_ns) if faer_ns else None
        ratio = (c_best / f_best) if (f_best and f_best > 0) else None

        mhz_min_str = f"{min(mhz_mins):.3f}" if mhz_mins else ""
        mhz_med_str = f"{statistics.median(mhz_meds):.3f}" if mhz_meds else ""
        mhz_max_str = f"{max(mhz_maxs):.3f}" if mhz_maxs else ""

        summary_rows.append({
            "colmat_sha": r0["colmat_sha"],
            "family_group": cell.family_group,
            "cell_id": cell.cell_id,
            "slurm_job_id": r0["slurm_job_id"],
            "host": r0["host"],
            "m": str(cell.m),
            "k": str(cell.k),
            "n": str(cell.n),
            "volume": str(cell.volume),
            "expected_gate": cell.expected_gate,
            "probe_s1_route": r0["probe_s1_route"],
            "probe_s1_routes_json": r0["probe_s1_routes_json"],
            "colmat_best_ns_per_call": f"{c_best:.3f}",
            "colmat_best_ns_per_row": f"{c_best / cell.m:.6f}",
            "colmat_median_ns_per_call": f"{c_med:.3f}",
            "colmat_median_ns_per_row": f"{c_med / cell.m:.6f}",
            "faer_best_ns_per_call": f"{f_best:.3f}" if f_best is not None else "",
            "faer_best_ns_per_row": f"{f_best / cell.m:.6f}" if f_best is not None else "",
            "colmat_over_faer": f"{ratio:.4f}" if ratio is not None else "",
            "mhz_min": mhz_min_str,
            "mhz_median": mhz_med_str,
            "mhz_max": mhz_max_str,
            "khz_min": mhz_to_khz_str(mhz_min_str),
            "khz_median": mhz_to_khz_str(mhz_med_str),
            "khz_max": mhz_to_khz_str(mhz_max_str),
            "governor": r0["governor"],
            "boost": r0["boost"],
            "nproc": r0["nproc"],
            "cpus_affinity": r0.get("cpus_affinity", ""),
            "guard_ok": str(cell_ok),
        })

    return {
        "total_expected": len(expected),
        "recorded": len(summary_rows),
        "missing_cells": missing_cells,
        "guard_fails": guard_fails,
        "rows": summary_rows,
    }


def render_markdown(res: dict, prov: dict | None, campaign_path: str) -> str:
    colmat_sha = (prov or {}).get("colmat_sha") or (res["rows"][0]["colmat_sha"] if res["rows"] else TARGET_COLMAT_SHA)
    colmat_next_sha = (prov or {}).get("colmat_next_sha", "unknown")
    upstream_sha = (prov or {}).get("upstream_faer_sha", "unknown")
    target_cpu = (prov or {}).get("build_target_cpu", "znver5")
    lines = [
        "# `gemm-nano-gate-438` Measurement (`colmat-rs#438`)",
        "",
        f"- Measured `colmat-rs` revision: `{colmat_sha}`",
        f"- Upstream `faer` baseline: `{upstream_sha}`",
        f"- Route-probe `colmat-next-rs` revision (`next-probes/src/bin/probe_s1.rs`): `{colmat_next_sha}`",
        f"- Campaign path on `evo2`: `{campaign_path}`",
        f"- Profile: `{DEFAULT_PROFILE}` (AMD Ryzen AI MAX+ 395, 16 logical CPUs, SMT off, boost=0, governor=performance, 3.0 GHz cap, `-C target-cpu={target_cpu}`)",
        f"- Protocol: `f64`, column-major (`order=f`), 1 thread (`Par::Seq`), `alpha=1.0`, `Accum::Replace`, `--prime-ms {FROZEN_PRIME_MS} --reps {FROZEN_REPS} --aa {FROZEN_AA} --statistic {FROZEN_STATISTIC}`, `PINNED_RETRIES={FROZEN_PINNED_RETRIES}`, measured CPU `8` / observer `0-7`.",
        "- One cell per `sbatch --exclusive` job on `evo2` partition `perf`.",
        "",
        "## Per-cell timings and observed routes",
        "",
        "| colmat_sha | job_id | host | family | m | k | n | vol | expected_gate | probe_s1_route | colmat best ns/call | colmat best ns/row | colmat med ns/row | faer best ns/row | colmat/faer | MHz min/med/max | kHz min/med/max | guard |",
        "|---|---:|---|---|---:|---:|---:|---:|---|---|---:|---:|---:|---:|---:|---|---|---|",
    ]
    for r in res["rows"]:
        mhz_str = f"{r['mhz_min']} / {r['mhz_median']} / {r['mhz_max']}"
        khz_str = f"{r['khz_min']} / {r['khz_median']} / {r['khz_max']}"
        lines.append(
            f"| `{r['colmat_sha']}` | `{r['slurm_job_id']}` | `{r['host']}` | `{r['family_group']}` "
            f"| {r['m']} | {r['k']} | {r['n']} | {r['volume']} | `{r['expected_gate']}` | `{r['probe_s1_route']}` "
            f"| `{r['colmat_best_ns_per_call']}` | `{r['colmat_best_ns_per_row']}` | `{r['colmat_median_ns_per_row']}` "
            f"| `{r['faer_best_ns_per_row']}` | `{r['colmat_over_faer']}` | `{mhz_str}` | `{khz_str}` | `{r['guard_ok']}` |"
        )
    if res["missing_cells"]:
        lines.extend(["", f"Missing cells ({len(res['missing_cells'])}): " + ", ".join(f"`{c}`" for c in res["missing_cells"])])
    lines.append("")
    return "\n".join(lines)


def cmd_summarize(args) -> int:
    harness = pathlib.Path(args.harness).resolve()
    cells_dir = pathlib.Path(args.cells_dir).resolve()
    res = summarize_cells(cells_dir, harness)
    prov = None
    if args.provenance and pathlib.Path(args.provenance).is_file():
        prov = json.loads(pathlib.Path(args.provenance).read_text(encoding="utf-8"))

    if args.out_tsv:
        out_tsv = pathlib.Path(args.out_tsv)
        out_tsv.parent.mkdir(parents=True, exist_ok=True)
        with out_tsv.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=SUMMARY_COLUMNS, delimiter="\t")
            w.writeheader()
            w.writerows(res["rows"])

    if args.out_md:
        out_md = pathlib.Path(args.out_md)
        out_md.parent.mkdir(parents=True, exist_ok=True)
        out_md.write_text(render_markdown(res, prov, args.campaign_path), encoding="utf-8")

    print(
        f"summarize: recorded={res['recorded']}/{res['total_expected']} "
        f"missing={len(res['missing_cells'])} guard_fails={len(res['guard_fails'])}"
    )
    if res["guard_fails"]:
        for gf in res["guard_fails"]:
            print(f"GUARD FAIL: {gf}", file=sys.stderr)
        return 2
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Runner for suite gemm-nano-gate-438 (colmat-rs#438).")
    ap.add_argument("--harness", default=str(ROOT), help="Path to colmat-benchmark checkout")
    ap.add_argument("--profile", default=DEFAULT_PROFILE, help="Hardware profile name")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_plan = sub.add_parser("plan", help="Print the declared per-cell plan")
    p_plan.add_argument("--cell", default=None, help="Filter to one cell_id")
    p_plan.add_argument("--dry-run", action="store_true", help="Validate plan and print dry-run marker")
    p_plan.add_argument("--expected-colmat-sha", default=TARGET_COLMAT_SHA)

    p_bv = sub.add_parser("build-verify", help="Build fbench + probe_s1, verify correctness and routes")
    p_bv.add_argument("--colmat-repo", required=True)
    p_bv.add_argument("--upstream-repo", required=True)
    p_bv.add_argument("--work-dir", required=True)
    p_bv.add_argument("--expected-colmat-sha", default=TARGET_COLMAT_SHA)

    p_cell = sub.add_parser("cell", help="Run one timing cell inside an exclusive Slurm allocation")
    p_cell.add_argument("cell_id")
    p_cell.add_argument("--work-dir", required=True)

    p_sum = sub.add_parser("summarize", help="Summarize per-cell TSVs into summary.tsv and README.md")
    p_sum.add_argument("--cells-dir", required=True)
    p_sum.add_argument("--provenance", default=None)
    p_sum.add_argument("--out-tsv", default=None)
    p_sum.add_argument("--out-md", default=None)
    p_sum.add_argument("--campaign-path", default="<home>/work/p127.2-nano-gemm")

    args = ap.parse_args(argv)
    if args.cmd == "plan":
        return cmd_plan(args)
    if args.cmd == "build-verify":
        return cmd_build_verify(args)
    if args.cmd == "cell":
        return cmd_cell(args)
    if args.cmd == "summarize":
        return cmd_summarize(args)
    return 2


if __name__ == "__main__":
    sys.exit(main())

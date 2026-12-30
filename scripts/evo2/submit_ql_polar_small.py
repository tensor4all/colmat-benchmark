#!/usr/bin/env python3
"""Submit the six-cell ql-polar first small set for colmat-benchmark#84 on evo2.

One `sbatch --exclusive` job per workload family (`ql`, `rq`, `lq`, `qp3`, `polar_svd`,
`polar_qdwh`) on the small square shape 64, f64, 1T, both declared orders, for one vendor arm.
Each job runs the existing `scripts/evo2/run.sbatch` ql-polar route with a per-family filter; the
six jobs form one `afterany` chain. `--dry-run` validates the suite/profile/pins/checkout/toolkit
and runs `sbatch --test-only` for every job before any live `sbatch`; `--submit` repeats that dry
run first.
"""
import argparse
import datetime
import os
import pathlib
import re
import shutil
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
SUITE_ID = "colmat-kernels-ql-polar"
CELL = "ql-polar"
REGIME = "ql-polar-square"
SHAPE = "64"
DTYPE = "f64"
THREADS = "1"
FAMILIES = ("ql", "rq", "lq", "qp3", "polar_svd", "polar_qdwh")
PROFILE = "evo2-zen5-16c-smt-off"
MAX_WALLTIME_SEC = 43200  # 12:00:00 bench partition ceiling
REFUSED_ENV = (
    "EVO2_CHECKOUT", "EVO2_WORK_ROOT", "EVO2_FORK_CHECKOUT", "EVO2_UPSTREAM_CHECKOUT",
    "EVO2_SCRIPTS_DIR", "EVO2_HOST_ROOT", "EVO2_EVIDENCE_ROOT",
    "EVO2_OUTPUT_ROOT", "PINNED_EVIDENCE_DIR", "SBATCH_DEPENDENCY", "FBENCH_ORDER",
)

sys.path.insert(0, str(ROOT / "scripts" / "submit"))
import evo2_submit_guard as submit_guard  # noqa: E402
import preflight_core as core  # noqa: E402


def die(message, code=2):
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(code)


def call_core(fn, *args, **kwargs):
    try:
        return fn(*args, **kwargs)
    except core.PreflightError as exc:
        die(exc.message, exc.code)


def git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), *args], text=True, capture_output=True)
    if result.returncode != 0:
        die(f"git -C {repo} {' '.join(args)} failed: {result.stderr.strip()}", 3)
    return result.stdout.strip()


def pin_value(path):
    values = [line.strip() for line in path.read_text().splitlines()
              if line.strip() and not line.lstrip().startswith("#")]
    if len(values) != 1:
        die(f"{path} must contain exactly one pin value")
    return values[0]


def load_plan(harness_dir):
    suite_path = harness_dir / "benchmarks" / "suites" / f"{SUITE_ID}.yaml"
    if not suite_path.is_file():
        die(f"missing suite declaration {suite_path}")
    suite = yaml.safe_load(suite_path.read_text())
    if suite.get("id") != SUITE_ID:
        die(f"{suite_path} id is {suite.get('id')!r}, expected {SUITE_ID!r}")
    run = suite["runs"][0]
    threads = (run.get("profile_threads") or {}).get(PROFILE) or run.get("threads") or []
    if int(THREADS) not in [int(t) for t in threads]:
        die(f"suite {SUITE_ID} does not declare {THREADS}T for profile {PROFILE}")
    if DTYPE not in (run.get("dtypes") or []):
        die(f"suite {SUITE_ID} does not declare dtype {DTYPE}")
    orders = [str(o) for o in (run.get("order") or [])]
    if not orders:
        die(f"suite {SUITE_ID} declares no order")
    groups = suite.get("family_groups") or {}
    populations = [p for p in (run.get("populations") or []) if p.get("regime") == REGIME]
    if len(populations) != 1:
        die(f"suite {SUITE_ID} must declare exactly one {REGIME} population")
    pop = populations[0]
    pop_families = []
    for group in pop.get("groups") or []:
        for family in groups.get(group) or []:
            if family not in pop_families:
                pop_families.append(family)
    if SHAPE not in [str(n) for n in pop.get("n") or []]:
        die(f"suite {SUITE_ID} regime {REGIME} does not declare shape {SHAPE}")
    missing = [f for f in FAMILIES if f not in pop_families]
    if missing:
        die(f"suite {SUITE_ID} regime {REGIME} does not declare families {missing}")

    profiles_path = harness_dir / "benchmarks" / "profiles.yaml"
    profiles = yaml.safe_load(profiles_path.read_text())
    profile = next((p for p in profiles.get("profiles") or []
                    if isinstance(p, dict) and p.get("name") == PROFILE), None)
    if profile is None:
        die(f"profile {PROFILE!r} is not declared in {profiles_path}")
    row = next((r for r in profile.get("thread_rows") or []
                if str(r.get("threads")) == THREADS), None)
    if row is None:
        die(f"profile {PROFILE!r} declares no {THREADS}T thread row")
    return {
        "orders": orders,
        "observer": str(row.get("observer") or "").strip(),
        "families": list(FAMILIES),
    }


def require_inside(path, work_dir, what):
    real = path.resolve()
    if not real.is_relative_to(work_dir):
        die(f"{what} {path} resolves to {real}, outside work-dir {work_dir}")
    return real


def validate_walltime(raw):
    try:
        seconds = submit_guard.parse_slurm_time_sec(raw, allow_unlimited=False)
    except submit_guard.GuardError as exc:
        die(exc.message, core.EXIT_USAGE)
    if seconds > MAX_WALLTIME_SEC:
        die(f"--time {raw!r} ({seconds}s) exceeds the 12:00:00 ({MAX_WALLTIME_SEC}s) "
            f"bench ceiling", core.EXIT_USAGE)
    return seconds


def check_evidence_destinations(root, work_dir):
    try:
        real_root = require_inside(root, work_dir, "evidence directory")
        try:
            children = list(real_root.iterdir())
        except FileNotFoundError:
            return
        for child in children:
            if not re.fullmatch(r"[0-9]+", child.name):
                continue
            if child.is_symlink():
                die(f"per-job evidence directory must not be a symlink: {child}")
            if not child.is_dir():
                die(f"per-job evidence path is not a directory: {child}")
            if child.resolve(strict=True) != child:
                die(f"per-job evidence directory {child} resolves outside evidence root {real_root}")
    except (OSError, RuntimeError) as exc:
        die(f"cannot check evidence directory {root}: {exc}")


def validate_checkout(harness_dir, checkout, work_dir):
    if not checkout.is_dir():
        die(f"job checkout directory does not exist: {checkout}")
    if not (checkout / "scripts" / "evo2" / "run.sbatch").is_file():
        die(f"{checkout} is missing scripts/evo2/run.sbatch")
    if not (checkout / "scripts" / "record_run.py").is_file():
        die(f"{checkout} is missing scripts/record_run.py")
    harness_head = git(harness_dir, "rev-parse", "HEAD")
    checkout_head = git(checkout, "rev-parse", "HEAD")
    if checkout_head != harness_head:
        die(f"checkout HEAD {checkout_head} != harness HEAD {harness_head}; "
            f"the submitted job would run a different harness")
    for label, repo in (("harness", harness_dir), ("checkout", checkout)):
        if git(repo, "status", "--porcelain", "--untracked-files=no"):
            die(f"{label} {repo} has uncommitted tracked changes; commit or revert before submitting")
    pins_dir = harness_dir / "pins"
    colmat_rev = pin_value(pins_dir / "colmat.rev")
    upstream_ref = pin_value(pins_dir / "upstream-faer.rev")
    colmat_dir = checkout / "extern" / "colmat"
    upstream_dir = checkout / "extern" / "upstream-faer"
    if not (colmat_dir / ".git").exists() or not (upstream_dir / ".git").exists():
        die(f"{checkout} is missing the extern/colmat and extern/upstream-faer checkouts")
    for label, repo in (("extern/colmat", colmat_dir), ("extern/upstream-faer", upstream_dir)):
        if git(repo, "status", "--porcelain", "--untracked-files=no"):
            die(f"{label} {repo} has uncommitted tracked changes; commit or revert before submitting")
    actual_colmat = git(colmat_dir, "rev-parse", "HEAD")
    if actual_colmat != colmat_rev:
        die(f"extern/colmat HEAD {actual_colmat} != pins/colmat.rev {colmat_rev}")
    actual_upstream = git(upstream_dir, "rev-parse", "HEAD")
    expected_upstream = git(colmat_dir, "rev-parse", f"{upstream_ref}^{{commit}}")
    if actual_upstream != expected_upstream:
        die(f"extern/upstream-faer HEAD {actual_upstream} != {upstream_ref} {expected_upstream}")
    require_inside(checkout / "data" / "results", work_dir, "results directory")
    require_inside(checkout / "data" / "results" / PROFILE / SUITE_ID, work_dir,
                   "record directory")
    check_evidence_destinations(checkout / "failed-evidence", work_dir)


def host_profile(args, checkout):
    return {
        "sbatch": {
            "program": os.environ.get("SBATCH_BIN", "sbatch"),
            "base_args": [
                "--parsable", "--partition=bench", "--nodes=1", "--ntasks=1",
                "--cpus-per-task=16", "--exclusive", "--nice=10000",
            ],
            "allowed_cells": [CELL],
            "script": str(checkout / "scripts" / "evo2" / "run.sbatch"),
            "work_root": str(args.work_dir),
        },
        "grid": {"vendors": ["mkl", "openblas", "aocl"]},
    }


def cell_job(args, checkout, family, dependency):
    return {
        "cell": CELL,
        "vendor": args.vendor,
        "suite": SUITE_ID,
        "checkout": str(checkout),
        "walltime": args.time,
        "script": str(checkout / "scripts" / "evo2" / "run.sbatch"),
        "job_name": f"colmat84-{family}-{args.vendor}-1t",
        "dependency": dependency,
    }


def filter_args(family):
    return [
        "--regimes", REGIME,
        "--families", family,
        "--shapes", SHAPE,
        "--dtypes", DTYPE,
        "--threads", THREADS,
        "--no-publish",
    ]


def clean_env():
    env = dict(os.environ)
    for name in REFUSED_ENV:
        env.pop(name, None)
    return env


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--work-dir", required=True,
                        help="campaign directory holding the ql-polar-<vendor> checkout")
    parser.add_argument("--vendor", default="mkl", choices=("mkl", "openblas", "aocl"))
    parser.add_argument("--python", default=os.environ.get("EVO2_PYTHON") or sys.executable)
    parser.add_argument("--time", default="01:00:00")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--submit", action="store_true")
    args = parser.parse_args(argv)
    if args.submit == args.dry_run:
        die("pass exactly one of --dry-run or --submit")
    for name in REFUSED_ENV:
        if name in os.environ:
            die(f"refusing ambient {name}={os.environ[name]!r}")
    validate_walltime(args.time)
    work_dir = pathlib.Path(args.work_dir).expanduser().resolve()
    if "/projects/workers/" in str(work_dir) or str(work_dir).endswith("/projects/workers"):
        die(f"refusing --work-dir inside a worker slot: {work_dir}")
    checkout = (work_dir / f"{CELL}-{args.vendor}").resolve()
    if not checkout.is_relative_to(work_dir):
        die(f"checkout {checkout} escapes work-dir {work_dir}")
    harness_dir = ROOT.resolve()
    args.work_dir = work_dir
    python_path = pathlib.Path(args.python).expanduser()
    if not python_path.is_absolute():
        found = shutil.which(args.python)
        if not found:
            die(f"python interpreter not found: {args.python}", 8)
        python_path = pathlib.Path(found)
    args.python = os.path.abspath(str(python_path))

    plan = load_plan(harness_dir)
    validate_checkout(harness_dir, checkout, work_dir)
    toolkit_profile = {
        "target_profile": PROFILE,
        "toolkit": {"python": args.python},
    }
    call_core(core.check_toolkit_import, toolkit_profile, harness_dir)
    (work_dir / "dry").mkdir(parents=True, exist_ok=True)

    print(f"ql_polar_small plan suite={SUITE_ID} regime={REGIME} shape={SHAPE} "
          f"dtype={DTYPE} threads={THREADS} orders={','.join(plan['orders'])} "
          f"families={','.join(plan['families'])} vendor={args.vendor} "
          f"observer={plan['observer'] or 'none'} checkout={checkout}", flush=True)
    for family in plan["families"]:
        print(f"cell family={family} shape={SHAPE} dtype={DTYPE} threads={THREADS} "
              f"orders={','.join(plan['orders'])} writes="
              + ",".join(f"run{r}-{REGIME}-{THREADS}t.csv" for r in range(3)),
              flush=True)

    profile = host_profile(args, checkout)
    job_env = {
        "EVO2_PYTHON": args.python,
        "EVO2_PROFILE": PROFILE,
        "EVO2_CHAIN_JOBS_TSV": str(work_dir / "jobs.tsv"),
    }
    if plan["observer"]:
        job_env["EVO2_RECORDER_TASKSET"] = plan["observer"]

    # Harness dry run: validate every cell and run sbatch --test-only before any live sbatch.
    for family in plan["families"]:
        named = cell_job(args, checkout, family, None)
        argv, cwd = call_core(core.build_sbatch_argv, profile, named, filter_args(family))
        argv = [a for a in argv if a != "--parsable"]
        argv.insert(1, "--test-only")
        log = work_dir / "dry" / f"{family}.test-only.log"
        env = clean_env()
        env.update(job_env)
        try:
            result = subprocess.run(argv, cwd=cwd, env=env, text=True, capture_output=True)
        except OSError as exc:
            die(f"cannot run sbatch --test-only for {family}: {exc}", core.EXIT_SUBMIT)
        log.write_text(f"$ {' '.join(argv)}\nrc={result.returncode}\n--- stdout ---\n"
                       f"{result.stdout}\n--- stderr ---\n{result.stderr}\n")
        if result.returncode != 0:
            die(f"sbatch --test-only failed for {family} (see {log}): {result.stderr.strip()}",
                core.EXIT_SUBMIT)
    print(f"dry-run PASS: {len(plan['families'])} ql-polar cells tested with sbatch --test-only",
          flush=True)
    if args.dry_run:
        return 0

    jobs_tsv = work_dir / "jobs.tsv"
    try:
        with jobs_tsv.open("x") as handle:
            handle.write("family\tvendor\tshape\tdtype\tthreads\tjob_id\tdependency\tsubmitted_at\n")
    except FileExistsError:
        die(f"refusing to resubmit: {jobs_tsv} already exists")
    prev = ""
    for family in plan["families"]:
        dependency = f"afterany:{prev}" if prev else None
        named = cell_job(args, checkout, family, dependency)
        job_id = call_core(core.submit_sbatch, profile, named, filter_args(family),
                           env_overrides=job_env)
        dep = dependency or "-"
        with jobs_tsv.open("a") as handle:
            handle.write("\t".join([
                family, args.vendor, SHAPE, DTYPE, THREADS, job_id, dep,
                datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
            ]) + "\n")
        print(f"submitted family={family} job_id={job_id} dependency={dep}", flush=True)
        prev = job_id
    return 0


if __name__ == "__main__":
    sys.exit(main())

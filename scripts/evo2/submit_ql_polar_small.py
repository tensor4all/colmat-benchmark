#!/usr/bin/env python3
"""Submit the six-cell ql-polar first small set for colmat-benchmark#84 on evo2.

One `sbatch --exclusive` job per workload family (`ql`, `rq`, `lq`, `qp3`, `polar_svd`,
`polar_qdwh`) on the small square shape 64, f64, 1T, both declared orders, for one vendor arm.
Each job runs the existing `scripts/evo2/run.sbatch` ql-polar route with a per-family filter; the
six jobs form one `afterany` chain. `--dry-run` validates the suite/profile/pins and runs
`sbatch --test-only` for every job before any live `sbatch`; `--submit` repeats that dry run first.
"""
import argparse
import datetime
import os
import pathlib
import re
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
DEFAULT_PROFILE = "evo2-zen5-16c-smt-off"
REFUSED_ENV = (
    "EVO2_CHECKOUT", "EVO2_WORK_ROOT", "EVO2_FORK_CHECKOUT", "EVO2_UPSTREAM_CHECKOUT",
    "EVO2_SCRIPTS_DIR", "EVO2_HOST_ROOT", "EVO2_EVIDENCE_ROOT",
    "EVO2_OUTPUT_ROOT", "PINNED_EVIDENCE_DIR",
)


def die(message, code=2):
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(code)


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


def load_plan(harness_dir, profile_name):
    suite_path = harness_dir / "benchmarks" / "suites" / f"{SUITE_ID}.yaml"
    if not suite_path.is_file():
        die(f"missing suite declaration {suite_path}")
    suite = yaml.safe_load(suite_path.read_text())
    if suite.get("id") != SUITE_ID:
        die(f"{suite_path} id is {suite.get('id')!r}, expected {SUITE_ID!r}")
    run = suite["runs"][0]
    threads = (run.get("profile_threads") or {}).get(profile_name) or run.get("threads") or []
    if int(THREADS) not in [int(t) for t in threads]:
        die(f"suite {SUITE_ID} does not declare {THREADS}T for profile {profile_name}")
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
                    if isinstance(p, dict) and p.get("name") == profile_name), None)
    if profile is None:
        die(f"profile {profile_name!r} is not declared in {profiles_path}")
    row = next((r for r in profile.get("thread_rows") or []
                if str(r.get("threads")) == THREADS), None)
    if row is None:
        die(f"profile {profile_name!r} declares no {THREADS}T thread row")
    return {
        "orders": orders,
        "observer": str(row.get("observer") or "").strip(),
        "families": list(FAMILIES),
    }


def validate_checkout(harness_dir, checkout):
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
    pins_dir = harness_dir / "pins"
    colmat_rev = pin_value(pins_dir / "colmat.rev")
    upstream_ref = pin_value(pins_dir / "upstream-faer.rev")
    colmat_dir = checkout / "extern" / "colmat"
    upstream_dir = checkout / "extern" / "upstream-faer"
    if not (colmat_dir / ".git").exists() or not (upstream_dir / ".git").exists():
        die(f"{checkout} is missing the extern/colmat and extern/upstream-faer checkouts")
    actual_colmat = git(colmat_dir, "rev-parse", "HEAD")
    if actual_colmat != colmat_rev:
        die(f"extern/colmat HEAD {actual_colmat} != pins/colmat.rev {colmat_rev}")
    actual_upstream = git(upstream_dir, "rev-parse", "HEAD")
    expected_upstream = git(colmat_dir, "rev-parse", f"{upstream_ref}^{{commit}}")
    if actual_upstream != expected_upstream:
        die(f"extern/upstream-faer HEAD {actual_upstream} != {upstream_ref} {expected_upstream}")


def check_toolkit(args, harness_dir):
    probe = """\
import sys
from campaign_toolkit import allocation, descriptor
descriptor.set_root(sys.argv[1])
name = sys.argv[2]
for declared in descriptor.current().profiles():
    if declared.get("name") == name:
        value = declared.get("placement", "allocated")
        if value not in allocation.PLACEMENTS:
            raise SystemExit(f"profile {name!r} declares invalid placement {value!r}")
        print(value)
        break
else:
    raise SystemExit(f"profile {name!r} is not declared by {sys.argv[1]}")
"""
    result = subprocess.run([args.python, "-c", probe, str(harness_dir), args.profile],
                            text=True, capture_output=True)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        die(f"campaign_toolkit import/placement gate failed under {args.python}: {detail}", 8)


def build_argv(args, checkout, observer, family, *, test_only, dependency):
    sbatch = os.environ.get("SBATCH_BIN", "sbatch")
    script = checkout / "scripts" / "evo2" / "run.sbatch"
    argv = [sbatch]
    if test_only:
        argv.append("--test-only")
    argv += [
        "--parsable",
        "--partition=bench",
        "--nodes=1",
        "--ntasks=1",
        "--cpus-per-task=16",
        "--exclusive",
        f"--chdir={checkout}",
        f"--job-name=colmat84-{family}-{args.vendor}-1t",
        f"--time={args.time}",
        f"--output={args.work_dir / 'logs' / (family + '-%j.out')}",
    ]
    if dependency:
        argv.append(f"--dependency=afterany:{dependency}")
    exported = ["ALL", f"EVO2_PYTHON={args.python}"]
    if observer:
        exported.append(f"EVO2_RECORDER_TASKSET={observer}")
    argv.append(f"--export={','.join(exported)}")
    argv += [
        str(script), CELL, args.vendor, "--",
        "--regimes", REGIME,
        "--families", family,
        "--shapes", SHAPE,
        "--dtypes", DTYPE,
        "--threads", THREADS,
        "--no-publish",
    ]
    return argv


def run_sbatch(argv, checkout, *, test_only):
    env = dict(os.environ)
    for name in REFUSED_ENV:
        env.pop(name, None)
    result = subprocess.run(argv, cwd=checkout, env=env, text=True, capture_output=True)
    if result.returncode != 0:
        die(f"{'sbatch --test-only' if test_only else 'sbatch'} failed (rc={result.returncode}): "
            f"{' '.join(argv)}\n{result.stderr.strip()}", 7 if not test_only else 2)
    if test_only:
        return None
    line = next((ln.strip() for ln in result.stdout.splitlines() if ln.strip()), "")
    job_id = line.split(";", 1)[0].strip()
    if not re.fullmatch(r"[0-9A-Za-z_.-]+", job_id):
        die(f"sbatch returned an invalid job id {job_id!r} for {' '.join(argv)}", 7)
    return job_id


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--work-dir", required=True,
                        help="campaign directory holding the ql-polar-<vendor> checkout")
    parser.add_argument("--vendor", default="mkl", choices=("mkl", "openblas", "aocl"))
    parser.add_argument("--profile", default=DEFAULT_PROFILE)
    parser.add_argument("--python", default=os.environ.get("EVO2_PYTHON", "python3"))
    parser.add_argument("--time", default="01:00:00")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--submit", action="store_true")
    args = parser.parse_args(argv)
    if args.submit == args.dry_run:
        die("pass exactly one of --dry-run or --submit")
    for name in REFUSED_ENV:
        if name in os.environ:
            die(f"refusing ambient {name}={os.environ[name]!r}")
    work_dir = pathlib.Path(args.work_dir).expanduser().resolve()
    if "/projects/workers/" in str(work_dir) or str(work_dir).endswith("/projects/workers"):
        die(f"refusing --work-dir inside a worker slot: {work_dir}")
    checkout = (work_dir / f"{CELL}-{args.vendor}").resolve()
    if not checkout.is_relative_to(work_dir):
        die(f"checkout {checkout} escapes work-dir {work_dir}")
    harness_dir = ROOT.resolve()
    args.work_dir = work_dir
    args.harness_dir = harness_dir

    plan = load_plan(harness_dir, args.profile)
    validate_checkout(harness_dir, checkout)
    check_toolkit(args, harness_dir)
    (work_dir / "logs").mkdir(parents=True, exist_ok=True)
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

    # Harness dry run: validate every cell and run sbatch --test-only before any live sbatch.
    for family in plan["families"]:
        argv = build_argv(args, checkout, plan["observer"], family,
                          test_only=True, dependency="")
        log = work_dir / "dry" / f"{family}.test-only.log"
        result = subprocess.run(argv, cwd=checkout, text=True, capture_output=True)
        log.write_text(f"$ {' '.join(argv)}\nrc={result.returncode}\n--- stdout ---\n"
                       f"{result.stdout}\n--- stderr ---\n{result.stderr}\n")
        if result.returncode != 0:
            die(f"sbatch --test-only failed for {family} (see {log}): {result.stderr.strip()}")
    print(f"dry-run PASS: {len(plan['families'])} ql-polar cells tested with sbatch --test-only",
          flush=True)
    if args.dry_run:
        return 0

    jobs_tsv = work_dir / "jobs.tsv"
    if jobs_tsv.exists() and jobs_tsv.read_text().strip():
        die(f"refusing to resubmit: {jobs_tsv} already exists")
    header = "family\tvendor\tshape\tdtype\tthreads\tjob_id\tdependency\tsubmitted_at\n"
    jobs_tsv.write_text(header)
    prev = ""
    for family in plan["families"]:
        argv = build_argv(args, checkout, plan["observer"], family,
                          test_only=False, dependency=prev)
        job_id = run_sbatch(argv, checkout, test_only=False)
        dep = f"afterany:{prev}" if prev else "-"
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

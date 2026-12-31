#!/usr/bin/env python3
"""Dry-run and submit the p378.3 evo2 recursion_threshold sweep chain.

Inside the step the build job gates every cell with afterok; cell jobs gate the
next one with afterany.  No external step dependency is used.
"""
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path("/home/shinaoka/work/p378.3-colmat516")
S = pathlib.Path("/home/shinaoka/projects/workers/evo-w16/p378.3-colmat516")
H = W / "harness"
SCRIPT = W / "run.sbatch"
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"

# (name, mode args, time limit, nice, dependency template)
# class A nice = 10000 + 100 * minutes of the job's time limit.
JOBS_SPEC = [
    ("A-p378.3-build", ["build"], "00:59:00", 15900, None),
    ("A-p378.3-t8", ["cell", "8"], "00:15:00", 11500, "afterok:build"),
    ("A-p378.3-t12", ["cell", "12"], "00:15:00", 11500, "afterok:build,afterany:prev"),
    ("A-p378.3-t16", ["cell", "16"], "00:15:00", 11500, "afterok:build,afterany:prev"),
    ("A-p378.3-t24", ["cell", "24"], "00:15:00", 11500, "afterok:build,afterany:prev"),
    ("A-p378.3-t32", ["cell", "32"], "00:15:00", 11500, "afterok:build,afterany:prev"),
]


def sbatch_argv(name, args, tlimit, nice, hold=False, dependency=None, test_only=False):
    argv = [
        "sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
        "--exclusive", f"--time={tlimit}", f"--nice={nice}",
        f"--chdir={H}", f"--job-name={name}",
        f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
        f"--export=ALL,P378_WORK_DIR={W},P378_SLOT_DIR={S},P378_REHEARSE=0",
    ]
    if test_only:
        argv.append("--test-only")
    if hold:
        argv.append("--hold")
    if dependency:
        argv.append(f"--dependency={dependency}")
    argv += [str(SCRIPT), *args]
    return argv


def dry_run(force=False):
    if JOBS.exists() and not force:
        sys.exit(f"refusing: {JOBS} exists")
    DRY.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    failed = []
    for name, args, tlimit, nice, dep in JOBS_SPEC:
        cmd = sbatch_argv(name, args, tlimit, nice, test_only=True)
        res = subprocess.run(cmd, text=True, capture_output=True)
        (DRY / f"{name}.test-only.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        lines.append("\t".join([name, name, dep or "-", "PASS" if ok else "FAIL", msg]))
        print(f"dry-run {'PASS' if ok else 'FAIL'} {name}: {msg}", flush=True)
        if not ok:
            failed.append(name)
    DRY_TSV.write_text("\n".join(lines) + "\n")
    if failed:
        sys.exit(f"refusing to submit: dry-run failed for {failed}")


def submit(hold=False):
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 1 + len(JOBS_SPEC):
        sys.exit(f"refusing: dry runs not all PASS or wrong count ({len(rows)-1}/{len(JOBS_SPEC)})")
    LOGS.mkdir(parents=True, exist_ok=True)
    existing = {}
    if JOBS.exists():
        for line in JOBS.read_text().splitlines()[1:]:
            if not line.strip():
                continue
            parts = line.split("\t")
            existing[parts[0]] = parts[2]
    else:
        with JOBS.open("w") as fh:
            fh.write("step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tnice\tsubmitted_at\n")
    jids = dict(existing)
    prev = None
    for name, args, tlimit, nice, dep in JOBS_SPEC:
        if name in existing:
            jid = existing[name]
            prev = jid
            print(f"already submitted {name} job {jid}", flush=True)
            continue
        deps = []
        if dep:
            for part in dep.split(","):
                kind, ref = part.split(":", 1)
                if ref == "build":
                    target = jids.get("A-p378.3-build") or jids.get("build")
                else:
                    target = prev
                if not target:
                    sys.exit(f"no previous job id for {name} dependency {part}")
                deps.append(f"{kind}:{target}")
        dep_arg = ",".join(deps)
        argv = sbatch_argv(name, args, tlimit, nice, hold=hold, dependency=dep_arg or None)
        res = subprocess.run(argv, text=True, capture_output=True)
        (LOGS / f"submit-{name}.log").write_text(
            f"$ {' '.join(argv)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
        if res.returncode != 0:
            sys.exit(f"submit failed for {name}: {res.stderr}")
        jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
        if not jid.isdigit():
            sys.exit(f"no numeric job id for {name}: {res.stdout!r} {res.stderr!r}")
        jids[name] = jid
        prev = jid
        now = datetime.datetime.now().isoformat(timespec="seconds")
        with JOBS.open("a") as fh:
            fh.write("\t".join([name, name, jid, dep_arg or "-", " ".join(args), tlimit, str(nice), now]) + "\n")
        print(f"submitted {name} job {jid} dep {dep_arg or '-'} hold={'yes' if hold else 'no'} nice={nice}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "dry":
        dry_run(force=("--force" in sys.argv[2:]))
    elif mode == "submit":
        submit(hold=("--hold" in sys.argv[2:]))
    else:
        sys.exit("usage: submit.py dry [--force]|submit [--hold]")

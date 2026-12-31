#!/usr/bin/env python3
"""Dry-run (sbatch --test-only) and submit the p1.7 colmat-rs#518 fix chain on evo2.

build gates the single cell job with afterok; the cell job runs all 3 ABBA
rounds of both suites (f and c) in one class A job.
"""
import pathlib
import subprocess
import sys

W = pathlib.Path.home() / "work" / "p1.7-518-fix"
S = pathlib.Path.home() / "projects" / "workers" / "evo-w8" / "p1.7-518-fix"
SCRIPT = W / "run.sbatch"
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"

JOBS_SPEC = [
    ("A-p1.7-518-fix-build", ["build"], "00:45:00", 11000, None),
    ("A-p1.7-518-fix-cell", ["cell"], "01:00:00", 11000, "afterok:build"),
]


def base_cmd(name, args, tlimit, nice):
    return [
        "sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
        "--exclusive", f"--nice={nice}", f"--time={tlimit}", f"--chdir={W}",
        f"--job-name={name}", f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
        f"--export=ALL,P17_WORK_DIR={W},P17_SLOT_DIR={S}",
    ]


def dry_run():
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    DRY.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    failed = []
    for name, args, tlimit, nice, dep in JOBS_SPEC:
        cmd = base_cmd(name, args, tlimit, nice) + ["--test-only", str(SCRIPT), *args]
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


def submit():
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 1 + len(JOBS_SPEC):
        sys.exit(f"refusing: dry runs not all PASS or wrong count ({len(rows)-1}/{len(JOBS_SPEC)})")
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    LOGS.mkdir(parents=True, exist_ok=True)
    jids = {}
    with JOBS.open("w") as fh:
        fh.write("step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tnice\tsubmitted_at\n")
        for name, args, tlimit, nice, dep in JOBS_SPEC:
            deps = []
            if dep:
                for part in dep.split(","):
                    kind, ref = part.split(":", 1)
                    target = jids.get(ref) or jids.get("A-p1.7-518-fix-" + ref)
                    if not target:
                        sys.exit(f"no job id for {name} dependency {part}")
                    deps.append(f"{kind}:{target}")
            cmd = base_cmd(name, args, tlimit, nice)
            if deps:
                cmd.append("--dependency=" + ",".join(deps))
            cmd += [str(SCRIPT), *args]
            res = subprocess.run(cmd, text=True, capture_output=True)
            if res.returncode != 0:
                sys.exit(f"sbatch failed for {name}: {res.stderr}\n{res.stdout}")
            jid = res.stdout.strip().split(";")[0]
            if not jid.isdigit():
                sys.exit(f"bad job id {jid!r} for {name}")
            jids[name] = jid
            import datetime
            fh.write("\t".join([name, name, jid, ",".join(deps) or "-", " ".join(args),
                                tlimit, str(nice), datetime.datetime.now().astimezone().isoformat(timespec="seconds")]) + "\n")
            fh.flush()
            print(f"submitted {jid} {name} dep={','.join(deps) or '-'}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("dry", "submit"):
        sys.exit("usage: submit.py dry|submit")
    if sys.argv[1] == "dry":
        dry_run()
    else:
        submit()

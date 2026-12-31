#!/usr/bin/env python3
"""Dry-run (sbatch --test-only) and submit the p411.1 colmat-rs#518 chain on evo2.

Two build jobs (before 460d103b, after d357ce4c) gate both cell jobs with afterok;
the 16T cell job also follows the 8T cell job with afterany. Class A nice =
10000 + 100 * time-limit minutes.
"""
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path.home() / "work" / "p411.1-518-d357ce4c"
S = pathlib.Path.home() / "projects" / "workers" / "evo-w13" / "p411.1-518-d357ce4c"
SCRIPT = W / "run.sbatch"
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"

JOBS_SPEC = [
    ("A-p411.1-518-build-before", ["build", "before"], "00:30:00", 13000, None),
    ("A-p411.1-518-build-after", ["build", "after"], "00:30:00", 13000, None),
    ("A-p411.1-518-8t", ["cell", "8"], "00:45:00", 14500,
     "afterok:build-before,afterok:build-after"),
    ("A-p411.1-518-16t", ["cell", "16"], "01:00:00", 16000,
     "afterok:build-before,afterok:build-after,afterany:prev"),
]


def base_cmd(name, args, tlimit, nice):
    return [
        "sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
        "--exclusive", f"--nice={nice}", f"--time={tlimit}", f"--chdir={W}",
        f"--job-name={name}", f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
        f"--export=ALL,P411_WORK_DIR={W},P411_SLOT_DIR={S}",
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
            prev = existing[name]
            print(f"already submitted {name} job {existing[name]}", flush=True)
            continue
        deps = []
        if dep:
            for part in dep.split(","):
                kind, ref = part.split(":", 1)
                if ref == "prev":
                    target = prev
                else:
                    target = jids.get("A-p411.1-518-" + ref) or jids.get(ref)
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
        prev = jid
        with JOBS.open("a") as fh:
            fh.write("\t".join([name, name, jid, ",".join(deps) or "-", " ".join(args),
                                tlimit, str(nice),
                                datetime.datetime.now().astimezone().isoformat(timespec="seconds")]) + "\n")
        print(f"submitted {jid} {name} dep={','.join(deps) or '-'}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("dry", "submit"):
        sys.exit("usage: submit.py dry|submit")
    if sys.argv[1] == "dry":
        dry_run()
    else:
        submit()

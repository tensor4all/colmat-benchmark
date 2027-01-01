#!/usr/bin/env python3
"""Dry-run (sbatch --test-only) and submit the p324.3 colmat-rs#82 QR chain on evo2.

One build job gates one cell job (all 1T/4T/8T cells in the same job) with afterok.
Job names start A-; class A nice = 10000 + 100 * minutes of the time limit.
sbatch is invoked from the work folder, so SLURM_SUBMIT_DIR is the work folder.

Archived as-run record: the `~/...` paths below are sanitized literals from the
recorded run and are not passed through `pathlib.Path.expanduser()`.
"""
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path("~/work/p324.3-colmat82-qr")
S = pathlib.Path("~/projects/workers/evo-w12/p324.3-colmat82-qr")
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"

JOBS_SPEC = [
    ("A-p324.3-colmat82-qr-build", ["build"], "00:45:00", 14500, []),
    ("A-p324.3-colmat82-qr-cell", ["cell"], "01:00:00", 16000,
     ["afterok:A-p324.3-colmat82-qr-build"]),
]


def base_cmd(name, args, tlimit, nice):
    return [
        "sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
        "--exclusive", f"--nice={nice}", f"--time={tlimit}",
        f"--job-name={name}", f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
        f"--export=ALL,P324_SLOT_DIR={S},P324_SUITE=p324-82-qr-mkl,P324_REHEARSE=0",
    ]


def resolve_deps(deps, jids):
    out = []
    for dep in deps:
        kind, name = dep.split(":", 1)
        jid = jids.get(name)
        if not jid:
            sys.exit(f"no job id for dependency {dep}")
        out.append(f"{kind}:{jid}")
    return out


def dry_run():
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    DRY.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    failed = []
    for name, args, tlimit, nice, deps in JOBS_SPEC:
        cmd = base_cmd(name, args, tlimit, nice) + ["--test-only", "run.sbatch", *args]
        res = subprocess.run(cmd, text=True, capture_output=True, cwd=W)
        (DRY / f"{name}.test-only.log").write_text(
            f"$ (cd {W} && {' '.join(cmd)})\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        lines.append("\t".join([name, name, ",".join(deps) or "-", "PASS" if ok else "FAIL", msg]))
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
        for name, args, tlimit, nice, deps in JOBS_SPEC:
            dep_args = resolve_deps(deps, jids)
            cmd = base_cmd(name, args, tlimit, nice)
            if dep_args:
                cmd.append("--dependency=" + ",".join(dep_args))
            cmd += ["run.sbatch", *args]
            res = subprocess.run(cmd, text=True, capture_output=True, cwd=W)
            (LOGS / f"submit-{name}.log").write_text(
                f"$ (cd {W} && {' '.join(cmd)})\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
            if res.returncode != 0:
                sys.exit(f"submit failed for {name}: {res.stderr}\n{res.stdout}")
            jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
            if not jid.isdigit():
                sys.exit(f"no numeric job id for {name}: {res.stdout!r} {res.stderr!r}")
            jids[name] = jid
            now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
            fh.write("\t".join([name, name, jid, ",".join(dep_args) or "-", " ".join(args),
                                tlimit, str(nice), now]) + "\n")
            fh.flush()
            print(f"submitted {name} job {jid} dep {','.join(dep_args) or '-'}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "dry":
        dry_run()
    elif mode == "submit":
        submit()
    else:
        sys.exit("usage: submit.py dry|submit")

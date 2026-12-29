#!/usr/bin/env python3
"""Dry-run and submit the p348.1 repeat cells for the refused 8T cells.

Two cells, one sbatch --exclusive job each, afterany chain. No build job: the
build artifacts from the original build job are reused.
"""
import datetime, pathlib, subprocess, sys

W = pathlib.Path.home() / "work/p348.1-colmat40"
SCRIPT = W / "run.sbatch"
LOGS = W / "logs"
DRY = W / "dry-repeats"
JOBS = W / "jobs-repeats.tsv"
DRY_TSV = W / "dry-runs-repeats.tsv"
TLIMIT = "00:45:00"

CELLS = [
    ("p348-40-4096x256-8t-r2", "40", "4096x256", "8"),
    ("p348-40-16384x256-8t-r2", "40", "16384x256", "8"),
]


def base_cmd(name, args, extra):
    cmd = ["sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", f"--time={TLIMIT}", f"--chdir={W / 'harness'}",
           f"--job-name=p348-r2-{name}", f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
           "--export=ALL,P348_WORK_DIR=" + str(W)]
    cmd += extra
    cmd += [str(SCRIPT), *args]
    return cmd


def dry_run():
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    DRY.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    failed = []
    prev = None
    for cell_id, kind, shape, threads in CELLS:
        dep = f"afterany:{prev}" if prev else None
        cmd = base_cmd(cell_id, ["cell", kind, shape, threads], ["--test-only"])
        res = subprocess.run(cmd, text=True, capture_output=True)
        (DRY / f"{cell_id}.test-only.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        lines.append("\t".join([cell_id, cell_id, dep or "-", "PASS" if ok else "FAIL", msg]))
        print(f"dry-run {'PASS' if ok else 'FAIL'} {cell_id}: {msg}", flush=True)
        if not ok:
            failed.append(cell_id)
        prev = cell_id
    DRY_TSV.write_text("\n".join(lines) + "\n")
    if failed:
        sys.exit(f"refusing to submit: dry-run failed for {failed}")


def submit():
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs-repeats.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 1 + len(CELLS):
        sys.exit(f"refusing: dry runs not all PASS or wrong count ({len(rows)-1}/{len(CELLS)})")
    LOGS.mkdir(parents=True, exist_ok=True)
    with JOBS.open("w") as fh:
        fh.write("step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tsubmitted_at\n")
    prev = None
    for cell_id, kind, shape, threads in CELLS:
        dep = f"afterany:{prev}" if prev else None
        cmd = base_cmd(cell_id, ["cell", kind, shape, threads],
                       [f"--dependency={dep}"] if dep else [])
        res = subprocess.run(cmd, text=True, capture_output=True)
        (LOGS / f"submit-{cell_id}.log").write_text(f"$ {' '.join(cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
        if res.returncode != 0:
            sys.exit(f"submit failed for {cell_id}: {res.stderr}")
        jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
        if not jid.isdigit():
            sys.exit(f"no numeric job id for {cell_id}: {res.stdout!r} {res.stderr!r}")
        now = datetime.datetime.now().isoformat(timespec="seconds")
        with JOBS.open("a") as fh:
            fh.write("\t".join([cell_id, cell_id, jid, dep or "-", f"cell {kind} {shape} {threads}", TLIMIT, now]) + "\n")
        print(f"submitted {cell_id} job {jid} dep {dep or '-'}", flush=True)
        prev = jid


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "dry":
        dry_run()
    elif mode == "submit":
        submit()
    else:
        sys.exit("usage: submit_repeat.py dry|submit")

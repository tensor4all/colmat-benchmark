#!/usr/bin/env python3
"""p312.1 colmat-rs#496 timing: dry-run and Slurm submission for all 32 cells x 2 runs."""
import csv
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path("/home/shinaoka/work/p312.1-colmat496")
CELLS_TSV = W / "cells.tsv"
GUARDS = W / "scripts/run-guards.sbatch"
TARGET = W / "scripts/run-target.sbatch"
DRY_TSV = W / "dry-runs.tsv"
JOBS_TSV = W / "jobs.tsv"
LOGS = W / "logs"
P248_JOBS = pathlib.Path("/home/shinaoka/work/p248.1-colmat470/merged-4a5347fb/jobs.tsv")


def load_cells():
    return list(csv.DictReader(CELLS_TSV.open(), delimiter="\t"))


def time_for(cell):
    return "01:15:00" if cell["regime"] == "guards" else "00:30:00"


def script_and_args(cell, run):
    if cell["regime"] == "guards":
        script = GUARDS
        args = [cell["family"], cell["shape"], cell["dtype"], cell["threads"],
                cell["regime"], cell["cell_id"], str(run)]
    else:
        script = TARGET
        args = [cell["family"], cell["shape"], cell["dtype"], cell["threads"],
                cell["cell_id"], str(run)]
    return script, args


def base_cmd(cell, run, extra):
    script, args = script_and_args(cell, run)
    cmd = ["sbatch", "--parsable", "-p", "bench", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", f"--time={time_for(cell)}", f"--chdir={W}",
           f"--job-name=p312-{cell['cell_id']}r{run}",
           f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err"]
    cmd += extra
    cmd += [str(script), *args]
    return cmd


def dry():
    if JOBS_TSV.exists():
        sys.exit(f"refusing: {JOBS_TSV} exists")
    cells = load_cells()
    lines = ["candidate_rev\tbaseline_rev\tcell_id\trun\tfamily\tshape\tdtype\tthreads\tregime\ttime_limit\tstatus\tmessage"]
    failed = []
    for cell in cells:
        for run in (1, 2):
            cmd = base_cmd(cell, run, ["--test-only"])
            res = subprocess.run(cmd, text=True, capture_output=True)
            log = W / "dry" / f"sbatch-test-only-{cell['cell_id']}r{run}.log"
            log.write_text(f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
            ok = res.returncode == 0
            msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
            if not ok:
                failed.append(f"{cell['cell_id']}r{run}")
            lines.append("\t".join([cell["candidate_rev"], cell["baseline_rev"], cell["cell_id"],
                                    str(run), cell["family"], cell["shape"], cell["dtype"],
                                    cell["threads"], cell["regime"], time_for(cell),
                                    "PASS" if ok else "FAIL", msg]))
            print(f"dry-run {'PASS' if ok else 'FAIL'} cell {cell['cell_id']} run {run} "
                  f"time={time_for(cell)}: {msg}", flush=True)
    DRY_TSV.write_text("\n".join(lines) + "\n")
    if failed:
        sys.exit(f"refusing: dry-run failed for {failed}")


def p248_tail():
    lines = [l for l in P248_JOBS.read_text().splitlines() if l.strip()]
    if len(lines) < 2:
        sys.exit("refusing: cannot read p248 jobs.tsv tail")
    fields = lines[-1].split("\t")
    return fields[2], lines[-1]


def load_done():
    done = set()
    last = None
    if JOBS_TSV.exists():
        for line in JOBS_TSV.read_text().splitlines()[1:]:
            if not line.strip():
                continue
            f = line.split("\t")
            done.add((f[0], int(f[1])))
            last = f[2]
    return done, last


def readback_time(jid):
    res = subprocess.run(["scontrol", "show", "job", str(jid), "-o"], text=True, capture_output=True)
    if res.returncode != 0:
        sys.exit(f"scontrol failed for job {jid}: {res.stderr}")
    for tok in res.stdout.split():
        if tok.startswith("TimeLimit="):
            return tok.split("=", 1)[1]
    sys.exit(f"no TimeLimit in scontrol output for job {jid}: {res.stdout}")


def submit_one(cell, run, dependency):
    cmd = base_cmd(cell, run, [f"--dependency={dependency}"] if dependency else [])
    res = subprocess.run(cmd, text=True, capture_output=True)
    log = W / "dry" / f"sbatch-submit-{cell['cell_id']}r{run}.log"
    log.write_text(f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
    if res.returncode != 0:
        sys.exit(f"submit failed for cell {cell['cell_id']} run {run}: {res.stderr}")
    jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
    if not jid.isdigit():
        sys.exit(f"no numeric job id for cell {cell['cell_id']} run {run}: {res.stdout!r} {res.stderr!r}")
    got = readback_time(jid)
    if got != time_for(cell):
        sys.exit(f"time limit readback mismatch for job {jid}: got {got}, expected {time_for(cell)}")
    return jid, got


def submit(after_jobid):
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 65:
        sys.exit(f"refusing: dry runs not all PASS or wrong count ({len(rows)-1}/64)")
    cells = load_cells()
    done, last = load_done()
    if after_jobid == "auto":
        after_jobid, p248_line = p248_tail()
        print(f"p248 tail job id {after_jobid} from {P248_JOBS}: {p248_line}", flush=True)
    if not after_jobid.isdigit():
        sys.exit(f"invalid after_jobid {after_jobid!r}")
    if not JOBS_TSV.exists():
        JOBS_TSV.write_text("cell_id\trun\tjob_id\tdependency\tfamily\tshape\tdtype\tthreads\tregime\tcandidate_rev\tbaseline_rev\ttime_limit\tsubmitted_at\n")
    prev = last if last else after_jobid
    for cell in cells:
        for run in (1, 2):
            if (cell["cell_id"], run) in done:
                continue
            dep = f"afterany:{prev}"
            jid, tlim = submit_one(cell, run, prev)
            with JOBS_TSV.open("a") as fh:
                fh.write("\t".join([cell["cell_id"], str(run), jid, dep, cell["family"],
                                    cell["shape"], cell["dtype"], cell["threads"], cell["regime"],
                                    cell["candidate_rev"], cell["baseline_rev"], tlim,
                                    datetime.datetime.now().isoformat(timespec="seconds")]) + "\n")
            print(f"submitted cell {cell['cell_id']} run {run} job {jid} dep {dep} time_limit={tlim}", flush=True)
            prev = jid


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: submit_p312.py dry | submit <after_jobid|auto>")
    if sys.argv[1] == "dry":
        dry()
    elif sys.argv[1] == "submit":
        submit(sys.argv[2] if len(sys.argv) > 2 else "auto")
    else:
        sys.exit(f"unknown mode {sys.argv[1]}")

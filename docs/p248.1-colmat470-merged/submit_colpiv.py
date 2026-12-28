#!/usr/bin/env python3
"""p248.1 colmat-rs#470 merged-tree column-pivoted QR cells: dry-run and Slurm chain.

Cells 25 (qp3 32 f32 8T) and 26 (qp3 512 f64 8T) were already recorded in jobs.tsv
by submit_p248.py. This script adds the remaining 10 cells (cell ids 27-36), two runs
each, with the faer control inside every cell, on the same baseline/merged pair.
"""
import csv
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path("/home/shinaoka/work/p248.1-colmat470/merged-4a5347fb")
SCRIPT = W / "run.sbatch"
CANDIDATE = "4a5347fb7a30fb629a918afb8969e2ac08be2b80"
BASELINE = "9ed2c94a669eeec703c35748b3cac72fa9327b68"
CELLS = [
    ("27", "qp3", "32", "f32", "1", "qp3"),
    ("28", "qp3", "32", "f32", "4", "qp3"),
    ("29", "qp3", "512", "f64", "1", "qp3"),
    ("30", "qp3", "512", "f64", "4", "qp3"),
    ("31", "qp3", "1656x772", "f64", "1", "qp3"),
    ("32", "qp3", "1656x772", "f64", "4", "qp3"),
    ("33", "qp3", "1656x772", "f64", "8", "qp3"),
    ("34", "qp3", "1656x772", "c64", "1", "qp3"),
    ("35", "qp3", "1656x772", "c64", "4", "qp3"),
    ("36", "qp3", "1656x772", "c64", "8", "qp3"),
]
RUNS = [(cell, run) for cell in CELLS for run in (1, 2)]
assert len(CELLS) == 10 and len(RUNS) == 20

DRY_TSV = W / "dry-runs-colpiv.tsv"
JOBS_TSV = W / "jobs.tsv"


def git(path, *args):
    return subprocess.run(["git", "-C", str(path), *args], check=True,
                          capture_output=True, text=True).stdout.strip()


def preflight():
    assert git(W / "baseline", "rev-parse", "HEAD") == BASELINE
    assert git(W / "merged", "rev-parse", "HEAD") == CANDIDATE
    assert git(W / "merged", "rev-parse", "HEAD^1") == BASELINE
    assert git(W / "merged", "rev-parse", "HEAD^2") == "215534a4077397ba5ca1b25543471d3fd36f7cac"
    assert git(W / "merged", "merge-base", BASELINE, CANDIDATE) == BASELINE
    assert git(W / "upstream", "rev-parse", "HEAD") == "0539947ffb757a739d7e703a7d2fa0c792a909c1"
    assert git(W / "toolkit", "rev-parse", "HEAD") == "764e66540baf6577ccf2da340e620173637961b9"
    assert git(W / "baseline", "status", "--porcelain") == ""
    assert git(W / "merged", "status", "--porcelain") == ""


def cell_key(cell):
    cid, family, shape, dtype, threads, regime = cell
    return f"{family}-{shape}-{dtype}-{threads}T"


def base_cmd(cell, run, extra):
    cid, family, shape, dtype, threads, regime = cell
    cmd = ["sbatch", "--parsable", "-p", "bench", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", "--time=01:15:00", f"--chdir={W}",
           f"--job-name=p248-{cid}r{run}",
           f"--output={W}/logs/%j.out", f"--error={W}/logs/%j.err"]
    cmd += extra
    cmd += [str(SCRIPT), family, shape, dtype, threads, regime, cid, str(run)]
    return cmd


def dry():
    preflight()
    lines = ["candidate_rev\tbaseline_rev\tcell_id\trun\tfamily\tshape\tdtype\tthreads\tregime\tstatus\tmessage"]
    failed = []
    (W / "logs" / "dry").mkdir(parents=True, exist_ok=True)
    for cell, run in RUNS:
        cid = cell[0]
        cmd = base_cmd(cell, run, ["--test-only"])
        res = subprocess.run(cmd, text=True, capture_output=True)
        (W / "logs" / "dry" / f"sbatch-test-only-{cid}r{run}.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        if not ok:
            failed.append(f"{cid}r{run}")
        lines.append("\t".join([CANDIDATE, BASELINE, cid, str(run), cell[1], cell[2],
                                cell[3], cell[4], cell[5], "PASS" if ok else "FAIL", msg]))
        print(f"dry-run {'PASS' if ok else 'FAIL'} cell {cid} run {run}: {msg}", flush=True)
    DRY_TSV.write_text("\n".join(lines) + "\n")
    if failed:
        sys.exit(f"refusing: dry-run failed for {failed}")


def load_jobs():
    if not JOBS_TSV.exists():
        return []
    return list(csv.DictReader(JOBS_TSV.open(), delimiter="\t"))


def existing_keys(jobs):
    return {(j["family"], j["shape"], j["dtype"], j["threads"]) for j in jobs}


def submit_one(cell, run, dependency):
    extra = [f"--dependency={dependency}"] if dependency else []
    cmd = base_cmd(cell, run, extra)
    res = subprocess.run(cmd, text=True, capture_output=True)
    if res.returncode != 0:
        sys.exit(f"submit failed for cell {cell[0]} run {run}: {res.stderr}")
    jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
    if not jid.isdigit():
        sys.exit(f"no numeric job id for cell {cell[0]} run {run}: {res.stdout!r} {res.stderr!r}")
    return jid


def append_job(cell, run, jid, dep):
    cid, family, shape, dtype, threads, regime = cell
    if not JOBS_TSV.exists():
        JOBS_TSV.write_text("cell_id\trun\tjob_id\tdependency\tfamily\tshape\tdtype\tthreads\tregime\tcandidate_rev\tbaseline_rev\tsubmitted_at\n")
    with JOBS_TSV.open("a") as fh:
        fh.write("\t".join([cid, str(run), jid, dep, family, shape, dtype, threads, regime,
                            CANDIDATE, BASELINE,
                            datetime.datetime.now().isoformat(timespec="seconds")]) + "\n")


def submit(after):
    preflight()
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs-colpiv.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if any("\tFAIL\t" in r for r in rows) or len(rows) != len(RUNS) + 1:
        sys.exit("refusing: dry runs not all PASS")
    jobs = load_jobs()
    done_ids = {(j["cell_id"], j["run"]) for j in jobs}
    existing = existing_keys(jobs)
    clashes = [cell for cell in CELLS if cell_key(cell) in existing]
    if clashes:
        sys.exit(f"refusing: cells already present in jobs.tsv by key: {[c[0] for c in clashes]}")
    pending = [(c, r) for c, r in RUNS if (c[0], str(r)) not in done_ids]
    if len(pending) != len(RUNS):
        sys.exit("refusing: some new cell-runs already present in jobs.tsv")
    prev = after
    for cell, run in pending:
        dep = f"afterany:{prev}" if prev else "-"
        jid = submit_one(cell, run, f"afterany:{prev}" if prev else None)
        append_job(cell, run, jid, dep)
        print(f"submitted cell {cell[0]} run {run} job {jid} dep {dep}", flush=True)
        prev = jid


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: submit_colpiv.py dry | submit [after_jobid]")
    if sys.argv[1] == "dry":
        dry()
    elif sys.argv[1] == "submit":
        submit(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        sys.exit(f"unknown mode {sys.argv[1]}")

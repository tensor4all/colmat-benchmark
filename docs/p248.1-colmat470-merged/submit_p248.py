#!/usr/bin/env python3
"""p248.1 colmat-rs#470 merged-tree measurement: dry-run and Slurm submission."""
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path("/home/shinaoka/work/p248.1-colmat470/merged-4a5347fb")
SCRIPT = W / "run.sbatch"
CANDIDATE = "4a5347fb7a30fb629a918afb8969e2ac08be2b80"
BASELINE = "9ed2c94a669eeec703c35748b3cac72fa9327b68"
CELLS = []


def add(family, shape, dtype, threads, regime):
    CELLS.append({"cell_id": str(len(CELLS) + 1), "family": family, "shape": shape,
                  "dtype": dtype, "threads": str(threads), "regime": regime})


for family in ("svd_values", "svd_thin", "qr_factor", "qr"):
    for dtype in ("f64", "c64"):
        for threads in (4, 8):
            add(family, "4096x256", dtype, threads, "guards")
for shape in ("4096x256", "8192x512"):
    for dtype in ("f64", "c64"):
        for threads in (4, 8):
            add("householder_apply", shape, dtype, threads, "householder")
add("qp3", "32", "f32", 8, "qp3")
add("qp3", "512", "f64", 8, "qp3")
assert len(CELLS) == 26

RUNS = [(c, r) for c in CELLS for r in (1, 2)]
assert len(RUNS) == 52

DRY_TSV = W / "dry-runs.tsv"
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
    assert git(W / "harness", "rev-parse", "HEAD") == "6f51a4b07dd77a1c8f90ae55b61fd10ee5e7df16"
    assert git(W / "toolkit", "rev-parse", "HEAD") == "764e66540baf6577ccf2da340e620173637961b9"
    assert git(W / "upstream", "rev-parse", "HEAD") == "0539947ffb757a739d7e703a7d2fa0c792a909c1"
    assert git(W / "baseline", "status", "--porcelain") == ""
    assert git(W / "merged", "status", "--porcelain") == ""


def base_cmd(cell, run, extra):
    cell_key = f"{cell['family']}-{cell['shape']}-{cell['dtype']}-{cell['threads']}T-r{run}"
    cmd = ["sbatch", "--parsable", "-p", "bench", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", "--time=01:15:00", f"--chdir={W}",
           f"--job-name=p248-{cell['cell_id']}r{run}",
           f"--output={W}/logs/%j.out", f"--error={W}/logs/%j.err"]
    cmd += extra
    cmd += [str(SCRIPT), cell["family"], cell["shape"], cell["dtype"], cell["threads"],
            cell["regime"], cell["cell_id"], str(run)]
    return cmd, cell_key


def dry():
    preflight()
    lines = ["candidate_rev\tbaseline_rev\tcell_id\trun\tfamily\tshape\tdtype\tthreads\tregime\tstatus\tmessage"]
    failed = []
    for cell, run in RUNS:
        cmd, cell_key = base_cmd(cell, run, ["--test-only"])
        res = subprocess.run(cmd, text=True, capture_output=True)
        (W / "logs" / "dry" / f"sbatch-test-only-{cell['cell_id']}r{run}.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        if not ok:
            failed.append(f"{cell['cell_id']}r{run}")
        lines.append("\t".join([CANDIDATE, BASELINE, cell["cell_id"], str(run), cell["family"],
                                cell["shape"], cell["dtype"], cell["threads"], cell["regime"],
                                "PASS" if ok else "FAIL", msg]))
        print(f"dry-run {'PASS' if ok else 'FAIL'} cell {cell['cell_id']} run {run}: {msg}", flush=True)
    DRY_TSV.write_text("\n".join(lines) + "\n")
    if failed:
        sys.exit(f"refusing: dry-run failed for {failed}")


def submit_one(cell, run, dependency):
    extra = [f"--dependency={dependency}"] if dependency else []
    cmd, _ = base_cmd(cell, run, extra)
    res = subprocess.run(cmd, text=True, capture_output=True)
    if res.returncode != 0:
        sys.exit(f"submit failed for cell {cell['cell_id']} run {run}: {res.stderr}")
    jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
    if not jid.isdigit():
        sys.exit(f"no numeric job id for cell {cell['cell_id']} run {run}: {res.stdout!r} {res.stderr!r}")
    return jid


def load_done():
    done = set()
    if JOBS_TSV.exists():
        for line in JOBS_TSV.read_text().splitlines()[1:]:
            if not line.strip():
                continue
            f = line.split("\t")
            done.add((f[0], int(f[1])))
    return done


def append_job(cell, run, jid, dep):
    if not JOBS_TSV.exists():
        JOBS_TSV.write_text("cell_id\trun\tjob_id\tdependency\tfamily\tshape\tdtype\tthreads\tregime\tcandidate_rev\tbaseline_rev\tsubmitted_at\n")
    with JOBS_TSV.open("a") as fh:
        fh.write("\t".join([cell["cell_id"], str(run), jid, dep, cell["family"], cell["shape"],
                            cell["dtype"], cell["threads"], cell["regime"], CANDIDATE, BASELINE,
                            datetime.datetime.now().isoformat(timespec="seconds")]) + "\n")


def submit(mode):
    preflight()
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 53:
        sys.exit("refusing: dry runs not all PASS")
    done = load_done()
    if mode == "pilot":
        cell, run = RUNS[0]
        if ("1", 1) in done:
            sys.exit("refusing: pilot already submitted")
        jid = submit_one(cell, run, None)
        append_job(cell, run, jid, "-")
        print(f"submitted pilot cell 1 run 1 job {jid}")
        return
    if mode == "rest":
        after = sys.argv[2]
        prev = after
        for cell, run in RUNS:
            if (cell["cell_id"], run) in done:
                continue
            dep = f"afterany:{prev}"
            jid = submit_one(cell, run, dep)
            append_job(cell, run, jid, dep)
            print(f"submitted cell {cell['cell_id']} run {run} job {jid} dep {dep}", flush=True)
            prev = jid
        return
    sys.exit(f"unknown mode {mode}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: submit_p248.py dry|pilot|rest <after_jobid>")
    if sys.argv[1] == "dry":
        dry()
    elif sys.argv[1] in ("pilot", "rest"):
        submit(sys.argv[1])
    else:
        sys.exit(f"unknown mode {sys.argv[1]}")

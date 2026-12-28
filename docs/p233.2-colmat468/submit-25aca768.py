#!/usr/bin/env python3
import csv, pathlib, subprocess, sys, datetime

W = pathlib.Path("/home/shinaoka/work/468-25aca768")
SCRIPT = W / "run-25aca768.sbatch"
CELLS = list(csv.DictReader((W / "cells-25aca768.tsv").open(), delimiter="\t"))
DRY = W / "dry"
LOGS = W / "logs"
JOBS = W / "jobs-25aca768.tsv"
DRY_TSV = W / "dry-runs-25aca768.tsv"
CANDIDATE = "25aca7686a814e4ab1158cbc33336e9d3446bce5"
BASELINE = "240869b2cbe3b69b9d81ae490e42eaedce6ef278"

def args_for(cell):
    return [cell["candidate_rev"], cell["baseline_rev"], cell["family"], cell["shape"],
            cell["dtype"], cell["threads"], cell["regime"], cell["order"], cell["cell_id"], cell["run"]]

def git(path, *args):
    return subprocess.run(["git", "-C", str(path), *args], check=True,
                          capture_output=True, text=True).stdout.strip()

def check_ancestry():
    for cell in CELLS:
        if cell["candidate_rev"] != CANDIDATE or cell["baseline_rev"] != BASELINE:
            sys.exit(f"refusing: cell {cell['cell_id']} run {cell['run']} does not carry the full 40-hex revisions")
    head = git(W / "colmat-rs", "rev-parse", "HEAD")
    base_head = git(W / "baseline", "rev-parse", "HEAD")
    if head != CANDIDATE:
        sys.exit(f"refusing: candidate checkout HEAD {head} != {CANDIDATE}")
    if base_head != BASELINE:
        sys.exit(f"refusing: baseline checkout HEAD {base_head} != {BASELINE}")
    mb = git(W / "colmat-rs", "merge-base", BASELINE, CANDIDATE)
    if mb != BASELINE:
        sys.exit(f"refusing: merge-base({BASELINE}, {CANDIDATE}) = {mb} != baseline {BASELINE}; "
                 "baseline is not an ancestor of candidate")
    print(f"merge-base assertion passed: merge-base({BASELINE}, {CANDIDATE}) = {mb} == baseline", flush=True)
    # Negative control: the reversed pair must fail the same assertion.
    old_mb = git(W / "colmat-rs", "merge-base", CANDIDATE, BASELINE)
    if old_mb == CANDIDATE:
        sys.exit("ERROR: negative control failed: reversed pair unexpectedly passes ancestry assertion")
    print(f"negative control passed: merge-base({CANDIDATE}, {BASELINE}) = {old_mb} != {CANDIDATE}", flush=True)

def test_only(cell):
    cmd = ["sbatch", "--test-only", "--parsable", "-p", "bench", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", "--time=01:15:00", f"--chdir={W}",
           f"--job-name=p2332b-{cell['cell_id']}r{cell['run']}",
           f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err", str(SCRIPT), *args_for(cell)]
    res = subprocess.run(cmd, text=True, capture_output=True)
    (DRY / f"sbatch-test-only-{cell['cell_id']}r{cell['run']}.log").write_text(
        f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
    return res.returncode == 0, (res.stderr or res.stdout).strip()

def submit(cell, dependency):
    cmd = ["sbatch", "--parsable", "-p", "bench", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", "--time=01:15:00", f"--chdir={W}",
           f"--job-name=p2332b-{cell['cell_id']}r{cell['run']}",
           f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err"]
    if dependency:
        cmd += [f"--dependency=afterany:{dependency}"]
    cmd += [str(SCRIPT), *args_for(cell)]
    res = subprocess.run(cmd, text=True, capture_output=True)
    (DRY / f"sbatch-submit-{cell['cell_id']}r{cell['run']}.log").write_text(
        f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
    if res.returncode != 0:
        sys.exit(f"submit failed for cell {cell['cell_id']} run {cell['run']}: {res.stderr}")
    jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
    if not jid.isdigit():
        sys.exit(f"no numeric job id for cell {cell['cell_id']} run {cell['run']}: {res.stdout!r} {res.stderr!r}")
    return jid

def main():
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    check_ancestry()
    dry_lines = ["candidate_rev\tbaseline_rev\tcell_id\trun\tfamily\tshape\tdtype\tthreads\tregime\torder\tstatus\tmessage"]
    failed = []
    for cell in CELLS:
        ok, msg = test_only(cell)
        print(f"dry-run {'PASS' if ok else 'FAIL'} cell {cell['cell_id']} run {cell['run']}: {msg}", flush=True)
        dry_lines.append("\t".join([cell["candidate_rev"], cell["baseline_rev"], cell["cell_id"],
                                    cell["run"], cell["family"], cell["shape"], cell["dtype"],
                                    cell["threads"], cell["regime"], cell["order"],
                                    "PASS" if ok else "FAIL", msg]))
        if not ok:
            failed.append(f"{cell['cell_id']}r{cell['run']}")
    DRY_TSV.write_text("\n".join(dry_lines) + "\n")
    if failed:
        sys.exit(f"refusing to submit: dry-run failed for cells {failed}")
    lines = ["candidate_rev\tbaseline_rev\tcell_id\trun\tjob_id\tdependency\tfamily\tshape\tdtype\tthreads\tregime\torder\tsubmitted_at"]
    prev = ""
    for cell in CELLS:
        dep = f"afterany:{prev}" if prev else "-"
        jid = submit(cell, prev)
        print(f"submitted cell {cell['cell_id']} run {cell['run']} job {jid} dep {dep}", flush=True)
        lines.append("\t".join([cell["candidate_rev"], cell["baseline_rev"], cell["cell_id"],
                                cell["run"], jid, dep, cell["family"], cell["shape"],
                                cell["dtype"], cell["threads"], cell["regime"], cell["order"],
                                datetime.datetime.now().isoformat(timespec="seconds")]))
        JOBS.write_text("\n".join(lines) + "\n")
        prev = jid
    print("done", flush=True)

if __name__ == "__main__":
    main()

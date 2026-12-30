#!/usr/bin/env python3
"""Dry-run and submit the p371.1 evo2 chain under the owner's ABBA rule.

One build job parent, two cell jobs (4T and 16T) with afterok on the build;
the 16T cell also waits on the 4T cell with afterany.  Each cell job runs all
13 probe cells for its thread count, before/after alternating ABBA in the same
job (three rounds per arm), one record_run per order suite and arm-round.

colmat-rs#518 cells only: before 460d103b (PR base on main, includes #517), after
335fb5f7 (PR #518 head, merge of main; APPROVE + green CI).
"""
import datetime, pathlib, subprocess, sys

W = pathlib.Path.home() / "work/p371.1-colmat518"
SCRIPT = W / "run.sbatch"
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"
BUILD_TLIMIT = "00:45:00"
CELL_TLIMIT = "01:00:00"

CELLS = [("p371-518-4t", "4", CELL_TLIMIT), ("p371-518-16t", "16", CELL_TLIMIT)]


def base_cmd(name, args, extra, tlimit):
    exports = "ALL,P371_WORK_DIR=" + str(W)
    cmd = ["sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", f"--time={tlimit}", f"--chdir={W / 'harness'}",
           f"--job-name={name}", f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
           "--export=" + exports]
    cmd += extra
    cmd += [str(SCRIPT), *args]
    return cmd


def dry_run():
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    DRY.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    jobs = [("build", "build", ["build"], None, BUILD_TLIMIT)]
    prev = None
    for cell_id, threads, tlimit in CELLS:
        dep = f"afterok:build" if not prev else f"afterok:build,afterany:{prev}"
        jobs.append((cell_id, cell_id, ["cell", threads], dep, tlimit))
        prev = cell_id
    failed = []
    for name, cell_id, args, dep, tlimit in jobs:
        cmd = base_cmd(name, args, ["--test-only"], tlimit)
        res = subprocess.run(cmd, text=True, capture_output=True)
        (DRY / f"{name}.test-only.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        lines.append("\t".join([name, cell_id, dep or "-", "PASS" if ok else "FAIL", msg]))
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
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 1 + 1 + len(CELLS):
        sys.exit(f"refusing: dry runs not all PASS or wrong count ({len(rows)-1}/{1+len(CELLS)})")
    LOGS.mkdir(parents=True, exist_ok=True)
    with JOBS.open("w") as fh:
        fh.write("step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tsubmitted_at\n")
    build_cmd = base_cmd("build", ["build"], [], BUILD_TLIMIT)
    res = subprocess.run(build_cmd, text=True, capture_output=True)
    (LOGS / "submit-build.log").write_text(f"$ {' '.join(build_cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
    if res.returncode != 0:
        sys.exit(f"submit failed for build: {res.stderr}")
    build_jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
    if not build_jid.isdigit():
        sys.exit(f"no numeric job id for build: {res.stdout!r} {res.stderr!r}")
    now = datetime.datetime.now().isoformat(timespec="seconds")
    with JOBS.open("a") as fh:
        fh.write("\t".join(["build", "build", build_jid, "-", "build", BUILD_TLIMIT, now]) + "\n")
    print(f"submitted build job {build_jid}", flush=True)
    prev = None
    for cell_id, threads, tlimit in CELLS:
        deps = [f"afterok:{build_jid}"]
        if prev:
            deps.append(f"afterany:{prev}")
        dep = ",".join(deps)
        cmd = base_cmd(cell_id, ["cell", threads], [f"--dependency={dep}"], tlimit)
        res = subprocess.run(cmd, text=True, capture_output=True)
        (LOGS / f"submit-{cell_id}.log").write_text(f"$ {' '.join(cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
        if res.returncode != 0:
            sys.exit(f"submit failed for {cell_id}: {res.stderr}")
        jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
        if not jid.isdigit():
            sys.exit(f"no numeric job id for {cell_id}: {res.stdout!r} {res.stderr!r}")
        now = datetime.datetime.now().isoformat(timespec="seconds")
        with JOBS.open("a") as fh:
            fh.write("\t".join([cell_id, cell_id, jid, dep, f"cell {threads}", tlimit, now]) + "\n")
        print(f"submitted {cell_id} job {jid} dep {dep}", flush=True)
        prev = jid


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "dry":
        dry_run()
    elif mode == "submit":
        submit()
    else:
        sys.exit("usage: submit.py dry|submit")

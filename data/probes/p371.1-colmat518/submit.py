#!/usr/bin/env python3
"""Dry-run and submit the p371.1 evo2 chain: one build job parent, one cell = one exclusive job.

colmat-rs#518 cells: 13 shapes x 2 thread counts (4,16) x 2 revisions (before f62ce33d,
after 7701004d), one arm per job, 52 cell jobs total.
"""
import datetime, pathlib, subprocess, sys

W = pathlib.Path.home() / "work/p371.1"
SCRIPT = W / "run.sbatch"
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"
TLIMIT = "00:45:00"

# (family, shape, dtype, order, regime, slug)
SPECS = [
    ("householder_apply", "1024x64", "f64", "f", "target", "householder_apply-f64-f-1024x64"),
    ("qr", "1024x64", "f64", "f", "target", "qr-f64-f-1024x64"),
    ("lu", "1024x64", "c64", "f", "target", "lu-c64-f-1024x64"),
    ("lu", "64x1024", "f64", "f", "target", "lu-f64-f-64x1024"),
    ("svd_values", "512", "c64", "f", "target", "svd_values-c64-f-512"),
    ("eigh", "64", "f64", "f", "target", "eigh-f64-f-64"),
    ("qr_factor", "1024x64", "f64", "c", "target", "qr_factor-f64-c-1024x64"),
    ("qr", "1024x64", "f64", "c", "target", "qr-f64-c-1024x64"),
    ("lu", "1024x64", "c64", "c", "target", "lu-c64-c-1024x64"),
    ("lu", "64x1024", "f64", "c", "target", "lu-f64-c-64x1024"),
    ("householder_apply", "1024x64", "f64", "c", "target", "householder_apply-f64-c-1024x64"),
    ("gemm", "64x64x64", "f64", "f", "gemm-tiny", "gemm-f64-f-64x64x64"),
    ("gemm", "32x32x32", "c64", "f", "gemm-tiny", "gemm-c64-f-32x32x32"),
]

CELLS = []
for family, shape, dtype, order, regime, slug in SPECS:
    for t in (4, 16):
        for arm in ("before", "after"):
            CELLS.append((f"p371-518-{arm}-{slug}-{t}t", arm, family, shape, dtype, order, str(t), regime, slug))


def base_cmd(name, args, extra, before_job=None):
    exports = "ALL,P371_WORK_DIR=" + str(W)
    if before_job:
        exports += f",P371_BEFORE_JOB={before_job}"
    cmd = ["sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", f"--time={TLIMIT}", f"--chdir={W / 'harness'}",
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
    jobs = [("build", "build", ["build"], None, None)]
    for c in CELLS:
        jobs.append((c[0], c[0], ["cell", *c[1:]], "afterok:build", "0" if c[1] == "after" else None))
    failed = []
    for name, cell_id, args, dep, bj in jobs:
        cmd = base_cmd(name, args, ["--test-only"], before_job=bj)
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
    build_cmd = base_cmd("build", ["build"], [])
    res = subprocess.run(build_cmd, text=True, capture_output=True)
    (LOGS / "submit-build.log").write_text(f"$ {' '.join(build_cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
    if res.returncode != 0:
        sys.exit(f"submit failed for build: {res.stderr}")
    build_jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
    if not build_jid.isdigit():
        sys.exit(f"no numeric job id for build: {res.stdout!r} {res.stderr!r}")
    now = datetime.datetime.now().isoformat(timespec="seconds")
    with JOBS.open("a") as fh:
        fh.write("\t".join(["build", "build", build_jid, "-", "build", TLIMIT, now]) + "\n")
    print(f"submitted build job {build_jid}", flush=True)
    prev = None
    before_jobs = {}
    for cell_id, arm, family, shape, dtype, order, threads, regime, slug in CELLS:
        deps = [f"afterok:{build_jid}"]
        if prev:
            deps.append(f"afterany:{prev}")
        dep = ",".join(deps)
        bj = before_jobs.get((slug, threads)) if arm == "after" else None
        args = ["cell", arm, family, shape, dtype, order, threads, regime, slug]
        cmd = base_cmd(cell_id, args, [f"--dependency={dep}"], before_job=bj)
        res = subprocess.run(cmd, text=True, capture_output=True)
        (LOGS / f"submit-{cell_id}.log").write_text(f"$ {' '.join(cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
        if res.returncode != 0:
            sys.exit(f"submit failed for {cell_id}: {res.stderr}")
        jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
        if not jid.isdigit():
            sys.exit(f"no numeric job id for {cell_id}: {res.stdout!r} {res.stderr!r}")
        if arm == "before":
            before_jobs[(slug, threads)] = jid
        now = datetime.datetime.now().isoformat(timespec="seconds")
        with JOBS.open("a") as fh:
            fh.write("\t".join([cell_id, cell_id, jid, dep, f"cell {arm} {family} {shape} {dtype} {order} {threads} {regime} {slug}", TLIMIT, now]) + "\n")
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

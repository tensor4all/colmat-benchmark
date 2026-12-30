#!/usr/bin/env python3
"""Dry-run and submit the p123.1 evo2 chain: one build job parent, one cell = one exclusive job.

colmat-rs#419 acceptance: B2-trsm-upanel-234 (f, c), B2-stride-270 (trsm, syrk; f, c; 512 and
1024), and LU/Cholesky at 255/256/257 (f64, F, 1T/4T) guards.
"""
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path.home() / "work/p123.1-colmat419"
SCRIPT = W / "run.sbatch"
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"
H = W / "harness"

UPANEL = "benchmarks/probes/b2-stride/B2-trsm-upanel-234.yaml"
STRIDE = "benchmarks/probes/b2-stride/B2-stride-270.yaml"

CELLS = []  # (cell_id, args, time_limit)

for order in ("f", "c"):
    cid = f"b2-upanel-{order}"
    CELLS.append((cid, ["b2", UPANEL, str(W / "results/B2-trsm-upanel-234" / order), "--orders", order], "00:30:00"))

for primitive in ("trsm", "syrk"):
    for order in ("f", "c"):
        for shape in ("512x512x512", "1024x1024x1024"):
            cid = f"b2-stride-{primitive}-{order}-{shape}"
            out = W / "results/B2-stride-270" / f"{primitive}-{order}-{shape}"
            CELLS.append((cid, ["b2", STRIDE, str(out), "--primitives", primitive, "--orders", order, "--shapes", shape], "00:30:00"))

for family in ("lu", "cholesky"):
    for shape in ("255", "256", "257"):
        for threads in ("1", "4"):
            cid = f"guard-{family}-{shape}-{threads}t"
            CELLS.append((cid, ["guard", family, shape, threads], "00:45:00"))


def base_cmd(name, args, tlimit, extra):
    cmd = ["sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", f"--time={tlimit}", f"--chdir={H}",
           f"--job-name=p123-{name}", f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
           "--export=ALL,P123_WORK_DIR=" + str(W)]
    cmd += extra
    cmd += [str(SCRIPT), *args]
    return cmd


def dry_run():
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    DRY.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    jobs = [("build", "build", ["build"], "00:45:00", None)]
    jobs += [(cid, cid, args, tlimit, "afterok:build") for cid, args, tlimit in CELLS]
    failed = []
    for name, cell_id, args, tlimit, dep in jobs:
        cmd = base_cmd(name, args, tlimit, ["--test-only"])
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
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 2 + len(CELLS):
        sys.exit(f"refusing: dry runs not all PASS or wrong count ({len(rows)-1}/{1+len(CELLS)})")
    LOGS.mkdir(parents=True, exist_ok=True)
    with JOBS.open("w") as fh:
        fh.write("step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tsubmitted_at\n")
    build_cmd = base_cmd("build", ["build"], "00:45:00", [])
    res = subprocess.run(build_cmd, text=True, capture_output=True)
    (LOGS / "submit-build.log").write_text(
        f"$ {' '.join(build_cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
    if res.returncode != 0:
        sys.exit(f"submit failed for build: {res.stderr}")
    build_jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
    if not build_jid.isdigit():
        sys.exit(f"no numeric job id for build: {res.stdout!r} {res.stderr!r}")
    now = datetime.datetime.now().isoformat(timespec="seconds")
    with JOBS.open("a") as fh:
        fh.write("\t".join(["build", "build", build_jid, "-", "build", "00:45:00", now]) + "\n")
    print(f"submitted build job {build_jid}", flush=True)
    prev = None
    for cell_id, args, tlimit in CELLS:
        deps = [f"afterok:{build_jid}"]
        if prev:
            deps.append(f"afterany:{prev}")
        dep = ",".join(deps)
        cmd = base_cmd(cell_id, args, tlimit, [f"--dependency={dep}"])
        res = subprocess.run(cmd, text=True, capture_output=True)
        (LOGS / f"submit-{cell_id}.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
        if res.returncode != 0:
            sys.exit(f"submit failed for {cell_id}: {res.stderr}")
        jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
        if not jid.isdigit():
            sys.exit(f"no numeric job id for {cell_id}: {res.stdout!r} {res.stderr!r}")
        now = datetime.datetime.now().isoformat(timespec="seconds")
        with JOBS.open("a") as fh:
            fh.write("\t".join([cell_id, cell_id, jid, dep, " ".join(args), tlimit, now]) + "\n")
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

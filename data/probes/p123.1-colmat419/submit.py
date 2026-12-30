#!/usr/bin/env python3
"""Dry-run and submit the p123.1 evo2 chain: one build job parent, one cellset job per thread count.

colmat-rs#419 acceptance: B2-trsm-upanel-234 (f, c), B2-stride-270 (trsm, syrk; f, c; 512 and
1024), and LU/Cholesky at 255/256/257 (f64, F, 1T/4T) guards. All cells of one thread count run
sequentially in one exclusive perf job (<= 60 min).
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

# One cell spec is a `|`-joined token consumed by run.sbatch: b2|grid|out|args...
# or guard|family|shape|threads. All B2 cells are 1T (the grids declare width 1).
CELLS_1T = []
for order in ("f", "c"):
    out = W / "results/B2-trsm-upanel-234" / order
    CELLS_1T.append(f"b2|{UPANEL}|{out}|--orders|{order}")

for primitive in ("trsm", "syrk"):
    for order in ("f", "c"):
        for shape in ("512x512x512", "1024x1024x1024"):
            out = W / "results/B2-stride-270" / f"{primitive}-{order}-{shape}"
            CELLS_1T.append(
                f"b2|{STRIDE}|{out}|--primitives|{primitive}|--orders|{order}|--shapes|{shape}")

for family in ("lu", "cholesky"):
    for shape in ("255", "256", "257"):
        CELLS_1T.append(f"guard|{family}|{shape}|1")

CELLS_4T = []
for family in ("lu", "cholesky"):
    for shape in ("255", "256", "257"):
        CELLS_4T.append(f"guard|{family}|{shape}|4")

# (job name, args, time limit, dependency label)
JOBS_SPEC = [
    ("build", ["build"], "00:45:00", None),
    ("cellset-1t", ["cellset", "1", *CELLS_1T], "00:59:00", "afterok:build"),
    ("cellset-4t", ["cellset", "4", *CELLS_4T], "00:59:00", "afterok:build,afterany:cellset-1t"),
]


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
    failed = []
    for name, args, tlimit, dep in JOBS_SPEC:
        # --test-only validates allocation/partition/walltime; Slurm rejects dependency
        # references to jobs that do not exist yet, so the chain dependency is added on submit.
        cmd = base_cmd(name, args, tlimit, ["--test-only"])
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
    with JOBS.open("w") as fh:
        fh.write("step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tsubmitted_at\n")
    jids = {}
    prev = None
    for name, args, tlimit, dep in JOBS_SPEC:
        deps = []
        if dep:
            for part in dep.split(","):
                kind, ref = part.split(":", 1)
                if ref == "build":
                    deps.append(f"{kind}:{jids['build']}")
                elif ref in jids:
                    deps.append(f"{kind}:{jids[ref]}")
                else:
                    # dependency on the preceding cellset job
                    deps.append(f"{kind}:{prev}")
        dep_arg = ",".join(deps)
        extra = [f"--dependency={dep_arg}"] if deps else []
        cmd = base_cmd(name, args, tlimit, extra)
        res = subprocess.run(cmd, text=True, capture_output=True)
        (LOGS / f"submit-{name}.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
        if res.returncode != 0:
            sys.exit(f"submit failed for {name}: {res.stderr}")
        jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
        if not jid.isdigit():
            sys.exit(f"no numeric job id for {name}: {res.stdout!r} {res.stderr!r}")
        jids[name] = jid
        prev = jid
        now = datetime.datetime.now().isoformat(timespec="seconds")
        with JOBS.open("a") as fh:
            fh.write("\t".join([name, name, jid, dep_arg or "-", " ".join(args), tlimit, now]) + "\n")
        print(f"submitted {name} job {jid} dep {dep_arg or '-'}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "dry":
        dry_run()
    elif mode == "submit":
        submit()
    else:
        sys.exit("usage: submit.py dry|submit")

#!/usr/bin/env python3
"""Dry-run and submit the p378.1 evo2 chain.

Pinned campaign-toolkit (4d1ddd57) refuses afterok/afterany dependencies outside
its managed --chain mode, and that managed chain runs one record_run cell per
job (it cannot express one build parent plus per-thread/order ABBA jobs).  As
in p376.2 (campaign-toolkit#218), each job goes through the toolkit preflight
(`campaign-toolkit submit --local --dry-run --json`) and the dependency lines
are added to the toolkit's own sbatch argv at submission time.
"""
import datetime
import json
import pathlib
import subprocess
import sys

W = pathlib.Path.home() / "work/p378.1-colmat516"
S = pathlib.Path.home() / "projects/workers/evo-w14/p378.1-colmat516"
H = W / "harness"
T = S / "toolkit"
SCRIPT = W / "run.sbatch"
LOGS = W / "logs"
DRY = W / "dry"
DRY_TOOLKIT = W / "dry-toolkit"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"
PROFILE = "evo2-zen5-16c-smt-off"
# Existing evo2 fbench binary used only for the toolkit link/version preflight; the job
# builds and records its own before/after binaries inside run.sbatch.
PREFLIGHT_BINARY = "/home/shinaoka/work/p376.2-colmat519/harness/target/faer-rev/f62ce33db86b-openblas/release/fbench"

JOBS_SPEC = [
    ("build", ["build"], "00:55:00", None),
    ("p378-516-1t", ["cell", "1t", "1", "f64"], "00:45:00", "afterok:build"),
    ("p378-516-4t-f-64", ["cell", "grid-f", "4", "f64,c64"], "00:55:00", "afterok:build,afterany:prev"),
    ("p378-516-4t-f-32", ["cell", "grid-f", "4", "f32,c32"], "00:55:00", "afterok:build,afterany:prev"),
    ("p378-516-4t-c-64", ["cell", "grid-c", "4", "f64,c64"], "00:55:00", "afterok:build,afterany:prev"),
    ("p378-516-4t-c-32", ["cell", "grid-c", "4", "f32,c32"], "00:55:00", "afterok:build,afterany:prev"),
    ("p378-516-8t-f-64", ["cell", "grid-f", "8", "f64,c64"], "00:55:00", "afterok:build,afterany:prev"),
    ("p378-516-8t-f-32", ["cell", "grid-f", "8", "f32,c32"], "00:55:00", "afterok:build,afterany:prev"),
    ("p378-516-8t-c-64", ["cell", "grid-c", "8", "f64,c64"], "00:55:00", "afterok:build,afterany:prev"),
    ("p378-516-8t-c-32", ["cell", "grid-c", "8", "f32,c32"], "00:55:00", "afterok:build,afterany:prev"),
]


def toolkit_cmd(name, args, tlimit):
    suite = "p378-516-1t"
    threads = None
    if len(args) >= 2 and args[0] == "cell":
        kind, th = args[1], args[2]
        if kind == "grid-f":
            suite = "p378-516-grid-f"
        elif kind == "grid-c":
            suite = "p378-516-grid-c"
        threads = th
    cmd = [
        "python3", str(T / "scripts/submit.py"), "--local", "--dry-run", "--json",
        "--workdir", str(H), "--toolkit-root", str(T), "--profile", PROFILE,
        "--binary", PREFLIGHT_BINARY, "--suite", suite,
    ]
    if threads:
        cmd += ["--threads", threads]
    cmd += [
        "--script", str(SCRIPT), "--time", tlimit, "--job-name", name,
        "--nodes", "1", "--ntasks", "1", "--cpus-per-task", "16", "--exclusive",
        "--output", str(LOGS / "%j.out"), "--error", str(LOGS / "%j.err"),
        "--export", f"ALL,P378_WORK_DIR={W},P378_SLOT_DIR={S}", "--parsable",
        "--", *args,
    ]
    return cmd


def test_only_cmd(name, args, tlimit):
    return [
        "sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
        "--exclusive", f"--time={tlimit}", f"--chdir={H}", f"--job-name={name}",
        f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
        f"--export=ALL,P378_WORK_DIR={W},P378_SLOT_DIR={S}", "--test-only",
        str(SCRIPT), *args,
    ]


def dry_run():
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    DRY.mkdir(parents=True, exist_ok=True)
    DRY_TOOLKIT.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    failed = []
    for name, args, tlimit, dep in JOBS_SPEC:
        tk = toolkit_cmd(name, args, tlimit)
        res = subprocess.run(tk, text=True, capture_output=True)
        (DRY_TOOLKIT / f"{name}.json").write_text(res.stdout or res.stderr)
        tk_ok = res.returncode == 0
        if not tk_ok:
            (DRY_TOOLKIT / f"{name}.err").write_text(res.stderr)
        # Scheduling test-only without dependency refs (Slurm refuses refs to not-yet-existing jobs).
        tcmd = test_only_cmd(name, args, tlimit)
        tres = subprocess.run(tcmd, text=True, capture_output=True)
        (DRY / f"{name}.test-only.log").write_text(
            f"$ {' '.join(tcmd)}\nrc={tres.returncode}\n--- stdout ---\n{tres.stdout}\n--- stderr ---\n{tres.stderr}\n")
        ok = tk_ok and tres.returncode == 0
        msg = (tres.stderr or tres.stdout).strip().replace("\n", " | ")
        if not tk_ok:
            msg = "toolkit preflight failed: " + (res.stderr or res.stdout).strip().replace("\n", " | ")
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
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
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
                target = jids["build"] if ref == "build" else prev
                if not target:
                    sys.exit(f"no previous job id for {name} dependency {part}")
                deps.append(f"{kind}:{target}")
        dep_arg = ",".join(deps)
        pre = json.loads((DRY_TOOLKIT / f"{name}.json").read_text())
        argv = list(pre["sbatch_exec_argv"])
        script_idx = argv.index(str(SCRIPT))
        if dep_arg:
            argv = argv[:script_idx] + [f"--dependency={dep_arg}"] + argv[script_idx:]
        res = subprocess.run(argv, text=True, capture_output=True)
        (LOGS / f"submit-{name}.log").write_text(
            f"$ {' '.join(argv)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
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

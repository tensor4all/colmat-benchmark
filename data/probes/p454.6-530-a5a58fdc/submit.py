#!/usr/bin/env python3
"""Dry-run (sbatch --test-only) and submit the p454.6 colmat-rs#530 evo2 chain.

Run from the work folder (~/work/p454.6-530-a5a58fdc).  The build job gates
every cell job with afterok; cell jobs are chained afterany in submission order.
Short pilot cells (n=64..256 at 1T and 4T) come first, then the rest.

pins.env in the work folder (or the environment) supplies:
  P454_SLOT_DIR, P454_BEFORE_REPO, P454_AFTER_REPO, P454_HARNESS_DIR
"""
import datetime
import os
import pathlib
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"

# Class A nice = 10000 + 100 * minutes of the job's time limit.
JOBS_SPEC = [
    ("A-p454.6-530-build", ["build"], "00:30:00", 13000, None),
    # Short first: n=64..256 at 1T and 4T.
    ("A-p454.6-530-pilot-t1", ["cell", "1", "pilot"], "00:30:00", 13000, "afterok:build"),
    ("A-p454.6-530-pilot-t4", ["cell", "4", "pilot"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    # Remaining small sizes.
    ("A-p454.6-530-small-rest-t1", ["cell", "1", "small-rest"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-small-rest-t4", ["cell", "4", "small-rest"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-small-t8", ["cell", "8", "small"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-small-t16", ["cell", "16", "small"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    # n=4096 f64 (both ops in one job per thread; each cell < 10 min).
    ("A-p454.6-530-n4096-f64-t1", ["cell", "1", "n4096-f64"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-f64-t4", ["cell", "4", "n4096-f64"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-f64-t8", ["cell", "8", "n4096-f64"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-f64-t16", ["cell", "16", "n4096-f64"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    # n=4096 c64: each op is its own job (1T cells are > 10 min each).
    ("A-p454.6-530-n4096-c64-tridiag-t1", ["cell", "1", "n4096-c64-tridiag"], "00:45:00", 14500, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-c64-evd-t1", ["cell", "1", "n4096-c64-evd"], "00:45:00", 14500, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-c64-tridiag-t4", ["cell", "4", "n4096-c64-tridiag"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-c64-evd-t4", ["cell", "4", "n4096-c64-evd"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-c64-tridiag-t8", ["cell", "8", "n4096-c64-tridiag"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-c64-evd-t8", ["cell", "8", "n4096-c64-evd"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-c64-tridiag-t16", ["cell", "16", "n4096-c64-tridiag"], "00:30:00", 13000, "afterok:build,afterany:prev"),
    ("A-p454.6-530-n4096-c64-evd-t16", ["cell", "16", "n4096-c64-evd"], "00:30:00", 13000, "afterok:build,afterany:prev"),
]


def load_env():
    env = {}
    pins = W / "pins.env"
    if pins.is_file():
        for line in pins.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    for k in ("P454_SLOT_DIR", "P454_BEFORE_REPO", "P454_AFTER_REPO", "P454_HARNESS_DIR"):
        if os.environ.get(k):
            env[k] = os.environ[k]
    slot_dir = env.get("P454_SLOT_DIR")
    if not slot_dir:
        sys.exit("P454_SLOT_DIR missing: set it in pins.env or the environment")
    slot = pathlib.Path(slot_dir).expanduser()
    env["P454_SLOT_DIR"] = str(slot)
    env.setdefault("P454_BEFORE_REPO", str(slot / "colmat-before"))
    env.setdefault("P454_AFTER_REPO", str(slot / "colmat-after"))
    env.setdefault("P454_HARNESS_DIR", str(slot / "harness"))
    return env


def base_cmd(name, args, tlimit, nice, env):
    export = {
        "ALL": None,
        "P454_WORK_DIR": str(W),
        "P454_SLOT_DIR": env["P454_SLOT_DIR"],
        "P454_BEFORE_REPO": env["P454_BEFORE_REPO"],
        "P454_AFTER_REPO": env["P454_AFTER_REPO"],
        "P454_HARNESS_DIR": env["P454_HARNESS_DIR"],
        "P454_REHEARSE": "0",
    }
    export_arg = ",".join("ALL" if k == "ALL" else f"{k}={v}" for k, v in export.items())
    return [
        "sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
        "--exclusive", f"--time={tlimit}", f"--nice={nice}",
        f"--chdir={W}", f"--job-name={name}",
        f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
        f"--export={export_arg}",
    ]


def dry_run(env):
    if JOBS.exists():
        sys.exit(f"refusing: {JOBS} exists")
    DRY.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    failed = []
    for name, args, tlimit, nice, dep in JOBS_SPEC:
        cmd = base_cmd(name, args, tlimit, nice, env) + ["--test-only", str(W / "run.sbatch"), *args]
        res = subprocess.run(cmd, text=True, capture_output=True, cwd=str(W))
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


def submit(env):
    if not DRY_TSV.exists():
        sys.exit("refusing: no dry-runs.tsv")
    rows = DRY_TSV.read_text().splitlines()
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 1 + len(JOBS_SPEC):
        sys.exit(f"refusing: dry runs not all PASS or wrong count ({len(rows)-1}/{len(JOBS_SPEC)})")
    LOGS.mkdir(parents=True, exist_ok=True)
    existing = {}
    if JOBS.exists():
        for line in JOBS.read_text().splitlines()[1:]:
            if not line.strip():
                continue
            parts = line.split("\t")
            existing[parts[0]] = parts[2]
    else:
        with JOBS.open("w") as fh:
            fh.write("step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tnice\tsubmitted_at\n")
    jids = dict(existing)
    prev = None
    for name, args, tlimit, nice, dep in JOBS_SPEC:
        if name in existing:
            jid = existing[name]
            prev = jid
            print(f"already submitted {name} job {jid}", flush=True)
            continue
        deps = []
        if dep:
            for part in dep.split(","):
                kind, ref = part.split(":", 1)
                if ref == "build":
                    target = jids.get("A-p454.6-530-build")
                else:
                    target = prev
                if not target:
                    sys.exit(f"no previous job id for {name} dependency {part}")
                deps.append(f"{kind}:{target}")
        dep_arg = ",".join(deps)
        cmd = base_cmd(name, args, tlimit, nice, env)
        if dep_arg:
            cmd.append(f"--dependency={dep_arg}")
        cmd += [str(W / "run.sbatch"), *args]
        res = subprocess.run(cmd, text=True, capture_output=True, cwd=str(W))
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
            fh.write("\t".join([name, name, jid, dep_arg or "-", " ".join(args), tlimit, str(nice), now]) + "\n")
        print(f"submitted {name} job {jid} dep {dep_arg or '-'}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    env = load_env()
    if mode == "dry":
        dry_run(env)
    elif mode == "submit":
        submit(env)
    else:
        sys.exit("usage: submit.py dry|submit")

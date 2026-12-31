#!/usr/bin/env python3
"""Dry-run (sbatch --test-only) and submit the p413.1 LU recursion-threshold sweep.

Run this from the work folder (the folder containing run.sbatch, cells.tsv,
summarize.py and probe/main.rs); sbatch is run with its working directory set
to this folder and given --chdir=<this folder>, so SLURM_SUBMIT_DIR is the work
folder.  The build job gates both cell jobs with afterok; the 8T cell job
follows the 1T cell job with afterany.

Pins are read from the environment or from pins.env in the work folder:
  P413_BEFORE_SHA, P413_AFTER_SHA, P413_SLOT_DIR
  (optional: P413_BEFORE_REPO, P413_AFTER_REPO, P413_HARNESS_DIR)

Nothing may be submitted until hz-xiaxz's colmat-rs change is pushed and
core/owner names the pin.  `submit` refuses without valid 40-hex pins and
matching clean checkouts; `dry` may run before the pin is named only to check
the Slurm command shape and prints a warning.
"""
import datetime
import os
import pathlib
import re
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent
LOGS = W / "logs"
DRY = W / "dry"
JOBS = W / "jobs.tsv"
DRY_TSV = W / "dry-runs.tsv"
HARNESS = W / "harness"

# Class B nice = 20000 + 100 * minutes of the job's time limit.
JOBS_SPEC = [
    ("B-p413.1-lu-build", ["build"], "00:30:00", 23000, None),
    ("B-p413.1-lu-t1", ["cell", "1"], "00:20:00", 22000, "afterok:build"),
    ("B-p413.1-lu-t8", ["cell", "8"], "00:20:00", 22000, "afterok:build,afterany:prev"),
]
SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def load_env():
    env = {}
    pins_file = W / "pins.env"
    if pins_file.is_file():
        for line in pins_file.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    for k in (
        "P413_BEFORE_SHA", "P413_AFTER_SHA", "P413_SLOT_DIR",
        "P413_BEFORE_REPO", "P413_AFTER_REPO", "P413_HARNESS_DIR",
    ):
        if os.environ.get(k):
            env[k] = os.environ[k]
    slot = pathlib.Path(env.get("P413_SLOT_DIR", "")).expanduser()
    if env.get("P413_SLOT_DIR"):
        env["P413_SLOT_DIR"] = str(slot)
    env.setdefault("P413_BEFORE_REPO", str(slot / "colmat-before"))
    env.setdefault("P413_AFTER_REPO", str(slot / "colmat-after"))
    env.setdefault("P413_HARNESS_DIR", str(env.get("P413_HARNESS_DIR") or HARNESS))
    return env


def check_pins(env, require):
    before = env.get("P413_BEFORE_SHA", "")
    after = env.get("P413_AFTER_SHA", "")
    slot = env.get("P413_SLOT_DIR", "")
    problems = []
    if not SHA_RE.match(before):
        problems.append("P413_BEFORE_SHA is not a 40-hex commit")
    if not SHA_RE.match(after):
        problems.append("P413_AFTER_SHA is not a 40-hex commit")
    if not slot:
        problems.append("P413_SLOT_DIR is unset")
    if problems:
        msg = "; ".join(problems)
        if require:
            sys.exit(f"refusing: {msg} (wait for hz-xiaxz's colmat-rs push and the pin core/owner names)")
        print(f"warning: pins incomplete for dry-run: {msg}", flush=True)
        return
    if not require:
        return
    for arm, repo_key in (("before", "P413_BEFORE_REPO"), ("after", "P413_AFTER_REPO")):
        repo = pathlib.Path(env[repo_key])
        want = before if arm == "before" else after
        if not repo.is_dir():
            sys.exit(f"refusing: {repo_key} does not exist: {repo}")
        got = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
        if got != want:
            sys.exit(f"refusing: {repo} HEAD {got} != {want}")
        dirty = subprocess.check_output(
            ["git", "-C", str(repo), "status", "--porcelain", "--untracked-files=no"], text=True
        ).strip()
        if dirty:
            sys.exit(f"refusing: {repo} has tracked modifications")
    harness = pathlib.Path(env["P413_HARNESS_DIR"])
    common = harness / "scripts" / "evo2" / "common.sh"
    if not common.is_file():
        sys.exit(f"refusing: harness common.sh missing: {common}")
    for name in ("run.sbatch", "cells.tsv", "summarize.py", "probe/main.rs"):
        if not (W / name).is_file():
            sys.exit(f"refusing: work folder is missing {name}: {W}")


def base_cmd(name, args, tlimit, nice, env):
    export = {
        "ALL": None,
        "P413_WORK_DIR": str(W),
        "P413_SLOT_DIR": env.get("P413_SLOT_DIR", ""),
        "P413_BEFORE_SHA": env.get("P413_BEFORE_SHA", ""),
        "P413_AFTER_SHA": env.get("P413_AFTER_SHA", ""),
        "P413_BEFORE_REPO": env.get("P413_BEFORE_REPO", ""),
        "P413_AFTER_REPO": env.get("P413_AFTER_REPO", ""),
        "P413_HARNESS_DIR": env.get("P413_HARNESS_DIR", ""),
        "P413_REHEARSE": "0",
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
                    target = jids.get("B-p413.1-lu-build")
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
        now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
        with JOBS.open("a") as fh:
            fh.write("\t".join([name, name, jid, dep_arg or "-", " ".join(args), tlimit, str(nice), now]) + "\n")
        print(f"submitted {name} job {jid} dep {dep_arg or '-'} nice={nice}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    env = load_env()
    if mode == "dry":
        check_pins(env, require=False)
        dry_run(env)
    elif mode == "submit":
        check_pins(env, require=True)
        submit(env)
    else:
        sys.exit("usage: submit.py dry|submit")

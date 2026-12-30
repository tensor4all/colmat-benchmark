#!/usr/bin/env python3
"""Dry-run and submit a p376.2 evo2 chain under the ABBA rule.

Usage: submit.py dry|submit primary|wide

primary: build job parent, then 4T and 8T cell jobs (the PR's main parallel
cells and the 8T stage minima).  wide: build job parent, then 1T, 2T and 3T
cell jobs.  Each cell job runs n=512,1024,2048 for its thread count, with
before/after alternating ABBA in the same job (three rounds per arm).

colmat-rs#519 cells only: svd_thin, f64, F order, before f62ce33d and after
2b202216.  Data and logs stay under ~/work/p376.2-colmat519 on evo2.
"""
import datetime
import pathlib
import subprocess
import sys

W = pathlib.Path.home() / "work/p376.2-colmat519"
S = pathlib.Path.home() / "projects/workers/evo-w8/p376.2-colmat519"
SCRIPT = W / "run.sbatch"
LOGS = W / "logs"

CHAINS = {
    "all": {
        "cells": [("p376-519-1t", "1"), ("p376-519-2t", "2"), ("p376-519-3t", "3"),
                  ("p376-519-4t", "4"), ("p376-519-8t", "8")],
        "jobs": W / "jobs.tsv",
        "dry_tsv": W / "dry-runs.tsv",
        "dry_dir": W / "dry",
        "build_name": "p376-519-build",
        "prefix": "p376-519",
    },
    "primary": {
        "cells": [("p376-519-4t", "4"), ("p376-519-8t", "8")],
        "jobs": W / "jobs.tsv",
        "dry_tsv": W / "dry-runs.tsv",
        "dry_dir": W / "dry",
        "build_name": "p376-519-build",
        "prefix": "p376-519",
    },
    "wide": {
        "cells": [("p376-519-1t", "1"), ("p376-519-2t", "2"), ("p376-519-3t", "3")],
        "jobs": W / "jobs-wide.tsv",
        "dry_tsv": W / "dry-runs-wide.tsv",
        "dry_dir": W / "dry-wide",
        "build_name": "p376-519-build-wide",
        "prefix": "p376-519",
    },
}

BUILD_TLIMIT = "00:50:00"
CELL_TLIMIT = "00:55:00"


def base_cmd(name, args, extra, tlimit):
    exports = "ALL,P376_WORK_DIR=" + str(W) + ",P376_SLOT_DIR=" + str(S)
    cmd = ["sbatch", "--parsable", "-p", "perf", "-N", "1", "-n", "1", "-c", "16",
           "--exclusive", f"--time={tlimit}", f"--chdir={W / 'harness'}",
           f"--job-name={name}", f"--output={LOGS}/%j.out", f"--error={LOGS}/%j.err",
           "--export=" + exports]
    cmd += extra
    cmd += [str(SCRIPT), *args]
    return cmd


def chain_spec(chain):
    spec = CHAINS[chain]
    jobs = [(spec["build_name"], "build", ["build"], None, BUILD_TLIMIT)]
    prev = None
    for cell_id, threads in spec["cells"]:
        deps = [f"afterok:{spec['build_name']}"]
        if prev:
            deps.append(f"afterany:{prev}")
        jobs.append((cell_id, cell_id, ["cell", threads], ",".join(deps), CELL_TLIMIT))
        prev = cell_id
    return spec, jobs


def dry_run(chain, build_dep=None):
    spec, jobs = chain_spec(chain)
    if spec["jobs"].exists():
        sys.exit(f"refusing: {spec['jobs']} exists")
    spec["dry_dir"].mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    lines = ["step\tcell_id\tdependency\tstatus\tmessage"]
    failed = []
    for name, cell_id, args, dep, tlimit in jobs:
        extra = ["--test-only"]
        if name == spec["build_name"] and build_dep:
            dep = build_dep
            extra.append(f"--dependency={build_dep}")
        cmd = base_cmd(name, args, extra, tlimit)
        res = subprocess.run(cmd, text=True, capture_output=True)
        (spec["dry_dir"] / f"{name}.test-only.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n--- stdout ---\n{res.stdout}\n--- stderr ---\n{res.stderr}\n")
        ok = res.returncode == 0
        msg = (res.stderr or res.stdout).strip().replace("\n", " | ")
        lines.append("\t".join([name, cell_id, dep or "-", "PASS" if ok else "FAIL", msg]))
        print(f"dry-run {'PASS' if ok else 'FAIL'} {name}: {msg}", flush=True)
        if not ok:
            failed.append(name)
    spec["dry_tsv"].write_text("\n".join(lines) + "\n")
    if failed:
        sys.exit(f"refusing to submit: dry-run failed for {failed}")


def submit(chain, build_dep=None):
    spec, jobs = chain_spec(chain)
    if not spec["dry_tsv"].exists():
        sys.exit("refusing: no dry-runs file")
    rows = spec["dry_tsv"].read_text().splitlines()
    if any("\tFAIL\t" in r for r in rows) or len(rows) != 1 + len(jobs):
        sys.exit(f"refusing: dry runs not all PASS or wrong count ({len(rows)-1}/{len(jobs)})")
    if spec["jobs"].exists():
        sys.exit(f"refusing: {spec['jobs']} exists")
    LOGS.mkdir(parents=True, exist_ok=True)
    with spec["jobs"].open("w") as fh:
        fh.write("step\tcell_id\tjob_id\tdependency\targs\ttime_limit\tsubmitted_at\n")
    build_name, _, _, _, build_tlimit = jobs[0]
    build_extra = [f"--dependency={build_dep}"] if build_dep else []
    build_cmd = base_cmd(build_name, ["build"], build_extra, build_tlimit)
    res = subprocess.run(build_cmd, text=True, capture_output=True)
    (LOGS / f"submit-{build_name}.log").write_text(
        f"$ {' '.join(build_cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
    if res.returncode != 0:
        sys.exit(f"submit failed for build: {res.stderr}")
    build_jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
    if not build_jid.isdigit():
        sys.exit(f"no numeric job id for build: {res.stdout!r} {res.stderr!r}")
    now = datetime.datetime.now().isoformat(timespec="seconds")
    with spec["jobs"].open("a") as fh:
        fh.write("\t".join(["build", "build", build_jid, build_dep or "-", "build", build_tlimit, now]) + "\n")
    print(f"submitted build job {build_jid}", flush=True)
    prev = None
    for name, cell_id, args, _, tlimit in jobs[1:]:
        deps = [f"afterok:{build_jid}"]
        if prev:
            deps.append(f"afterany:{prev}")
        dep = ",".join(deps)
        cmd = base_cmd(name, args, [f"--dependency={dep}"], tlimit)
        res = subprocess.run(cmd, text=True, capture_output=True)
        (LOGS / f"submit-{name}.log").write_text(
            f"$ {' '.join(cmd)}\nrc={res.returncode}\n{res.stdout}\n{res.stderr}\n")
        if res.returncode != 0:
            sys.exit(f"submit failed for {name}: {res.stderr}")
        jid = (res.stdout or res.stderr).strip().split(";")[0].strip()
        if not jid.isdigit():
            sys.exit(f"no numeric job id for {name}: {res.stdout!r} {res.stderr!r}")
        now = datetime.datetime.now().isoformat(timespec="seconds")
        with spec["jobs"].open("a") as fh:
            fh.write("\t".join([name, cell_id, jid, dep, " ".join(args), tlimit, now]) + "\n")
        print(f"submitted {name} job {jid} dep {dep}", flush=True)
        prev = jid


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    chain = sys.argv[2] if len(sys.argv) > 2 else ""
    build_dep = sys.argv[3] if len(sys.argv) > 3 else None
    if chain not in CHAINS:
        sys.exit("usage: submit.py dry|submit all|primary|wide [build_dependency]")
    if mode == "dry":
        dry_run(chain, build_dep)
    elif mode == "submit":
        submit(chain, build_dep)
    else:
        sys.exit("usage: submit.py dry|submit all|primary|wide [build_dependency]")

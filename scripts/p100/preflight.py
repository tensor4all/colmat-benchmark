#!/usr/bin/env python3
"""Dry run before sbatch: validate arguments, pin reachability, and walltime."""
import argparse
import json
import pathlib
import subprocess
import sys


def reachable(repo: pathlib.Path, rev: str) -> tuple[bool, str]:
    p = subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", f"{rev}^{{commit}}"],
                       text=True, capture_output=True)
    if p.returncode != 0:
        return False, f"{rev} does not resolve in {repo}"
    sha = p.stdout.strip()
    b = subprocess.run(["git", "-C", str(repo), "branch", "-r", "--contains", sha],
                       text=True, capture_output=True)
    if b.returncode != 0 or "origin/HEAD ->" not in b.stdout and "origin/main" not in b.stdout:
        # origin/HEAD may not be set in clones; accept explicit default branch from refs
        d = subprocess.run(["git", "-C", str(repo), "symbolic-ref", "refs/remotes/origin/HEAD"],
                           text=True, capture_output=True)
        default = d.stdout.strip().rsplit("/", 1)[-1] if d.returncode == 0 else "main"
        if f"origin/{default}" not in b.stdout and f"origin/main" not in b.stdout:
            return False, f"{sha} is not reachable from origin/main in {repo}"
    return True, sha


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", choices=["colmat-fbench", "colmat-llt-281", "tcontract-159"], required=True)
    ap.add_argument("--repo", required=True, type=pathlib.Path)
    ap.add_argument("--upstream", type=pathlib.Path)
    ap.add_argument("--rev", default="HEAD")
    ap.add_argument("--walltime", required=True)
    ap.add_argument("--out", required=True, type=pathlib.Path)
    ap.add_argument("--families")
    ap.add_argument("--shapes")
    ap.add_argument("--threads", default="1,4,8,16")
    ap.add_argument("--sessions", type=int, default=1)
    a = ap.parse_args()
    # walltime HH:MM:SS <= 30m
    try:
        h, m, s = [int(x) for x in a.walltime.split(":")]
        sec = h * 3600 + m * 60 + s
    except Exception:
        print(f"DRY-RUN FAIL: invalid walltime {a.walltime}")
        return 2
    if not (0 < sec <= 1800):
        print(f"DRY-RUN FAIL: walltime {a.walltime} exceeds 30 minutes")
        return 2
    ok, info = reachable(a.repo, a.rev)
    if not ok:
        print(f"DRY-RUN FAIL: {info}")
        return 3
    if a.job == "colmat-fbench":
        if not a.upstream or not a.upstream.is_dir():
            print("DRY-RUN FAIL: upstream checkout missing")
            return 2
        if not a.families or not a.shapes:
            print("DRY-RUN FAIL: --families and --shapes are required")
            return 2
        oks, ups = reachable(a.upstream, "HEAD")
        if not oks:
            print(f"DRY-RUN FAIL: upstream: {ups}")
            return 3
        plan = {"job": a.job, "rev": info, "upstream": ups, "families": a.families,
                "shapes": a.shapes, "threads": a.threads, "out": str(a.out)}
    elif a.job == "colmat-llt-281":
        plan = {"job": a.job, "rev": info, "threads": a.threads, "out": str(a.out)}
    else:
        plan = {"job": a.job, "rev": info, "threads": a.threads, "sessions": a.sessions,
                "out": str(a.out)}
    if not a.repo.is_dir():
        print(f"DRY-RUN FAIL: repo missing {a.repo}")
        return 2
    plan["walltime"] = a.walltime
    plan["note"] = "dry-run only: no build or timing performed"
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

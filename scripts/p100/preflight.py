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
    d = subprocess.run(["git", "-C", str(repo), "symbolic-ref", "refs/remotes/origin/HEAD"],
                       text=True, capture_output=True)
    refs = [d.stdout.strip() if d.returncode == 0 and d.stdout.strip() else "refs/remotes/origin/main"]
    upstream = subprocess.run(["git", "-C", str(repo), "rev-parse", "--symbolic-full-name", "@{upstream}"],
                              text=True, capture_output=True)
    if upstream.returncode == 0 and upstream.stdout.strip():
        up = upstream.stdout.strip()
        refs.append(up if up.startswith("refs/") else f"refs/remotes/{up}")
    for ref in refs:
        anc = subprocess.run(["git", "-C", str(repo), "merge-base", "--is-ancestor", sha, ref])
        if anc.returncode == 0:
            return True, sha
    return False, f"{sha} is not reachable from {', '.join(refs)} in {repo}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--job", choices=["colmat-fbench", "colmat-llt-281", "tcontract-159", "dryrun"], required=True)
    ap.add_argument("--repo", required=True, type=pathlib.Path)
    ap.add_argument("--upstream", type=pathlib.Path)
    ap.add_argument("--rev", default="HEAD")
    ap.add_argument("--walltime", required=True)
    ap.add_argument("--out", required=True, type=pathlib.Path)
    ap.add_argument("--families")
    ap.add_argument("--shapes")
    ap.add_argument("--dtypes")
    ap.add_argument("--order", choices=["f", "c", "both"], default=None)
    ap.add_argument("--rows")
    ap.add_argument("--threads", default="1,4,8,16")
    ap.add_argument("--sessions", type=int, default=3)
    a = ap.parse_args()
    # Walltime HH:MM:SS, matching the evo2 perf ceiling in scripts/evo2/common.sh.
    try:
        h, m, s = [int(x) for x in a.walltime.split(":")]
        sec = h * 3600 + m * 60 + s
    except Exception:
        print(f"DRY-RUN FAIL: invalid walltime {a.walltime}")
        return 2
    if not (0 < sec <= 3600):
        print(f"DRY-RUN FAIL: walltime {a.walltime} must be positive and at most 60 minutes")
        return 2
    if not a.repo.is_dir():
        print(f"DRY-RUN FAIL: repo missing {a.repo}")
        return 2
    head = subprocess.run(["git", "-C", str(a.repo), "rev-parse", "HEAD"],
                          text=True, capture_output=True).stdout.strip()
    ok, info = reachable(a.repo, a.rev)
    if not ok:
        print(f"DRY-RUN FAIL: {info}")
        return 3
    if a.rev not in ("HEAD", head):
        print(f"DRY-RUN FAIL: --rev {a.rev} does not equal checkout HEAD {head}")
        return 3
    bad_threads = [x for x in a.threads.split(",") if x not in ("1", "4", "8", "16")]
    if bad_threads:
        print(f"DRY-RUN FAIL: unsupported thread budget(s) {bad_threads}; expected subset of 1,4,8,16")
        return 2
    if a.job == "colmat-fbench":
        if not a.upstream or not a.upstream.is_dir():
            print("DRY-RUN FAIL: upstream checkout missing")
            return 2
        if not a.families or not a.shapes:
            print("DRY-RUN FAIL: --families and --shapes are required")
            return 2
        try:
            for sh in a.shapes.split(","):
                parts = [int(p) for p in sh.split("x")]
                if len(parts) not in (1, 2, 3) or any(p <= 0 for p in parts):
                    raise ValueError
        except ValueError:
            print(f"DRY-RUN FAIL: invalid shape list {a.shapes}")
            return 2
        oks, ups = reachable(a.upstream, "HEAD")
        if not oks:
            print(f"DRY-RUN FAIL: upstream: {ups}")
            return 3
        plan = {"job": a.job, "rev": info, "upstream": ups, "families": a.families,
                "shapes": a.shapes, "threads": a.threads, "out": str(a.out)}
        if a.dtypes:
            plan["dtypes"] = a.dtypes
        if a.order:
            plan["order"] = a.order
        if a.rows:
            plan["rows"] = a.rows
    elif a.job == "colmat-llt-281":
        plan = {"job": a.job, "rev": info, "threads": a.threads, "out": str(a.out)}
    elif a.job == "dryrun":
        plan = {"job": a.job, "rev": info, "threads": a.threads, "out": str(a.out),
                "note": "dry-run only: synthetic cells through pinned.sh boundary sampler"}
    else:
        plan = {"job": a.job, "rev": info, "threads": a.threads, "sessions": a.sessions,
                "out": str(a.out)}
    plan["walltime"] = a.walltime
    plan["note"] = "dry-run only: no build or timing performed"
    print(json.dumps(plan, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

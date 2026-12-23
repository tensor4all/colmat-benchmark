#!/usr/bin/env python3
"""Estimate per-thread-count, per-size job walltimes from a run's leftover CSVs (#337).

Read-only: it opens `run<repeat>-<regime>-<threads>t.csv` files in one directory and prints a
markdown table. It publishes nothing.

Two numbers per (threads, regime):

* `model`: the submit preflight's own formula (scripts/submit/preflight_core.py) over the rows,
  averaged over the repeats present and scaled to `aa`.
* `observed`: wall seconds between successive CSV mtimes, averaged the same way. It includes
  what the model leaves out, and means something only where the mtimes are the job's own
  (read in place or copied with `cp -a`), and only for one job's directory: the gap is taken
  between successive CSVs of the whole directory.

The per-thread total row shows the per-thread-count job limit over the listed regimes (one
exclusive job per thread count, regimes inside that job).

A (threads, regime) pair with no CSV at all does not appear, so a thread total is a lower
bound unless every regime of the job is listed.
"""
import argparse
import csv
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "submit"))
import preflight_core as core  # noqa: E402

NAME = re.compile(r"^run(\d+)-(.+)-(\d+)t\.csv$")


def summarise(directory: pathlib.Path, profile: dict) -> list[dict]:
    wt = profile.get("walltime") or {}
    timing = wt.get("production_timing") or {}
    aa = int(timing.get("aa", 3))
    reps = int(timing.get("reps", 5))
    prime = float(timing.get("prime_ms", 250)) / 1000.0

    files = sorted(directory.glob("*.csv"), key=lambda p: (p.stat().st_mtime, p.name))
    groups: dict[tuple[int, str], dict] = {}
    previous = None
    for path in files:
        mtime = path.stat().st_mtime
        match = NAME.match(path.name)
        if match:
            group = groups.setdefault((int(match[3]), match[2]),
                                      {"model": [], "observed": [], "bad": 0})
            seconds = 0.0
            with path.open(newline="") as handle:
                for row in csv.DictReader(handle):
                    if row.get("status") == "skipped":
                        continue
                    try:
                        total_ms = float(row.get("total_ms") or "")
                    except ValueError:
                        total_ms = 0.0
                    if row.get("status") != "ok" or total_ms <= 0:
                        group["bad"] += 1
                        continue
                    seconds += prime + reps * total_ms / 1000.0
            group["model"].append(seconds)
            if previous is not None:
                group["observed"].append(mtime - previous)
        previous = mtime

    out = []
    for (threads, regime), group in sorted(groups.items()):
        observed = group["observed"]
        out.append({
            "threads": threads,
            "regime": regime,
            "csvs": len(group["model"]),
            "aa": aa,
            "bad": group["bad"],
            "model": sum(group["model"]) / len(group["model"]) * aa,
            "observed": sum(observed) / len(observed) * aa if observed else None,
        })
    return out


def table(rows: list[dict], profile: dict) -> str:
    def required(seconds):
        return core.format_duration(core.required_walltime_sec(profile, seconds))

    def plain(seconds):
        return "n/a" if seconds is None else core.format_duration(round(seconds))

    lines = ["| threads | size (regime) | run CSVs | bad rows | model, raw | model, job limit "
             "| observed, raw |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for threads in sorted({r["threads"] for r in rows}):
        mine = [r for r in rows if r["threads"] == threads]
        for r in mine:
            lines.append(f"| {threads} | {r['regime']} | {r['csvs']}/{r['aa']} | {r['bad']} "
                         f"| {plain(r['model'])} | {required(r['model'])} "
                         f"| {plain(r['observed'])} |")
        model = sum(r["model"] for r in mine)
        observed = (sum(r["observed"] for r in mine)
                    if all(r["observed"] is not None for r in mine) else None)
        lines.append(f"| {threads} | **total of listed** | {sum(r['csvs'] for r in mine)} "
                     f"| {sum(r['bad'] for r in mine)} | {plain(model)} | {required(model)} "
                     f"| {plain(observed)} |")
    return "\n".join(lines)


def main(argv=None) -> int:
    here = pathlib.Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("directory", type=pathlib.Path)
    parser.add_argument("--host-profile", type=pathlib.Path,
                        default=here / "submit" / "hosts" / "evo2.json")
    args = parser.parse_args(argv)
    profile = json.loads(args.host_profile.read_text())
    rows = summarise(args.directory, profile)
    if not rows:
        print(f"ERROR: no run<N>-<regime>-<T>t.csv under {args.directory}", file=sys.stderr)
        return 1
    print(table(rows, profile))
    return 0


if __name__ == "__main__":
    sys.exit(main())

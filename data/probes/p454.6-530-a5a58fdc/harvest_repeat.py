#!/usr/bin/env python3
"""Harvest the p454.6 repeat probe JSONL into repeat/rows.tsv and repeat/summary.tsv.

Usage: python3 harvest_repeat.py [WORK_DIR]
Reads <WORK_DIR>/repeat/probe/*.jsonl (default: this script's directory).
Writes repeat/rows.tsv, repeat/summary.tsv and repeat/summary.json.
"""
import json
import pathlib
import statistics
import sys

CELLS = [
    ("tridiag", "f64", 1024, 8),
    ("tridiag", "f64", 2048, 16),
    ("tridiag", "c64", 4096, 16),
    ("tridiag", "f64", 4096, 16),
]
LAUNCHES_PER_ARM = 7


def main():
    w = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent
    probe_dir = w / "repeat" / "probe"
    rows = []
    files = sorted(probe_dir.glob("*.jsonl")) if probe_dir.is_dir() else []
    for f in files:
        for line in f.read_text().splitlines():
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            r["_file"] = f.name
            rows.append(r)
    if not rows:
        sys.exit(f"no repeat probe records under {probe_dir}")

    out_dir = w / "repeat"
    out_dir.mkdir(parents=True, exist_ok=True)

    cols = [
        "label", "arm", "round", "job_id", "op", "dtype", "n", "threads",
        "cpus_allowed", "host", "nproc", "mhz_before", "mhz_after", "mhz_min",
        "mhz_max", "isa", "scratch_bytes", "max_abs_a", "residual",
        "residual_abs", "median_ns", "min_ns", "max_ns", "_file",
    ]
    with (out_dir / "rows.tsv").open("w") as fh:
        fh.write("\t".join(cols + ["samples_ns"]) + "\n")
        for r in sorted(rows, key=lambda x: (
                x["op"], x["dtype"], x["n"], x["threads"], x["arm"], x["round"], x["label"])):
            vals = []
            for c in cols:
                v = r.get(c, "")
                vals.append("" if v is None else str(v))
            vals.append(",".join(str(x) for x in r.get("samples_ns", [])))
            fh.write("\t".join(vals) + "\n")

    by_cell = {}
    for r in rows:
        key = (r["op"], r["dtype"], int(r["n"]), int(r["threads"]))
        by_cell.setdefault(key, []).append(r)

    summary = []
    missing = []
    for op, dt, n, t in CELLS:
        key = (op, dt, n, t)
        recs = by_cell.get(key, [])
        before = sorted([r for r in recs if r["arm"] == "before"], key=lambda r: r["round"])
        after = sorted([r for r in recs if r["arm"] == "after"], key=lambda r: r["round"])
        if len(before) != LAUNCHES_PER_ARM or len(after) != LAUNCHES_PER_ARM:
            missing.append({
                "op": op, "dtype": dt, "n": n, "threads": t,
                "before_rows": len(before), "after_rows": len(after),
            })

        def pooled(arm_rows):
            vals = []
            for r in arm_rows:
                vals.extend(r.get("samples_ns", []))
            return vals

        bv, av = pooled(before), pooled(after)
        b_med = statistics.median(bv) if bv else None
        a_med = statistics.median(av) if av else None
        ratio = (a_med / b_med) if (b_med and a_med) else None
        b_res = [r["residual"] for r in before]
        a_res = [r["residual"] for r in after]
        mhz = [r["mhz_min"] for r in recs if r.get("mhz_min")]
        cpus = sorted(set(r["cpus_allowed"] for r in recs))
        hosts = sorted(set(r["host"] for r in recs))
        jobs = sorted(set(r["job_id"] for r in recs))
        summary.append({
            "op": op, "dtype": dt, "n": n, "threads": t,
            "before_launches": len(before), "after_launches": len(after),
            "before_samples": len(bv), "after_samples": len(av),
            "before_median_ns": b_med, "after_median_ns": a_med,
            "after_over_before": ratio,
            "before_launch_medians_ns": ",".join(str(r["median_ns"]) for r in before),
            "after_launch_medians_ns": ",".join(str(r["median_ns"]) for r in after),
            "before_residual_min": min(b_res) if b_res else None,
            "before_residual_max": max(b_res) if b_res else None,
            "after_residual_min": min(a_res) if a_res else None,
            "after_residual_max": max(a_res) if a_res else None,
            "mhz_min": min(mhz) if mhz else None,
            "cpus_allowed": ";".join(cpus),
            "hosts": ";".join(hosts),
            "jobs": ";".join(jobs),
            "missing": False,
        })
    # Report any unexpected extra records for cells outside the four.
    extra = [k for k in by_cell if k not in set(CELLS)]

    scols = list(summary[0].keys()) if summary else []
    with (out_dir / "summary.tsv").open("w") as fh:
        fh.write("\t".join(scols) + "\n")
        for s in summary:
            fh.write("\t".join("" if s[c] is None else str(s[c]) for c in scols) + "\n")
    (out_dir / "summary.json").write_text(json.dumps({
        "campaign": "p454.6-colmat530-repeat",
        "rows": len(rows),
        "cells": len(summary),
        "missing": missing,
        "extra_cells": [list(k) for k in extra],
        "summary": summary,
    }, indent=2) + "\n")
    print(f"harvested {len(rows)} repeat probe records, {len(summary)} cells, missing cells={len(missing)}")
    if missing:
        print("missing:", json.dumps(missing))


if __name__ == "__main__":
    main()

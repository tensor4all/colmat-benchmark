#!/usr/bin/env python3
"""Harvest medians and colmat/MKL ratios from p324.3 run directories."""
import csv, glob, os, statistics, sys

base = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/work/p324.3-colmat82-qr/runs/p324-82-qr-mkl")
rows = {}
for run in sorted(glob.glob(os.path.join(base, "*", "run*.csv"))):
    if ".freq." in run:
        continue
    with open(run) as fh:
        for r in csv.DictReader(fh):
            if r.get("status") != "ok":
                continue
            key = (int(r["threads"]), r["row"])
            rows.setdefault(key, []).append(float(r["total_ms"]))
print("threads\tengine\tn\tmedian_ms")
med = {}
for (t, e), vals in sorted(rows.items()):
    med[(t, e)] = statistics.median(vals)
    print(f"{t}\t{e}\t{len(vals)}\t{med[(t,e)]:.6f}")
print("\nthreads\tcolmat_ms\tmkl_ms\tcolmat/mkl")
for t in sorted({t for t, _ in rows}):
    c = med.get((t, "colmat")); m = med.get((t, "lapack-mkl"))
    if c and m:
        print(f"{t}\t{c:.6f}\t{m:.6f}\t{c/m:.4f}")

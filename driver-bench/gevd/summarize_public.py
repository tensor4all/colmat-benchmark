#!/usr/bin/env python3
"""Summarize p326.1 base/head public-API GEVD cells from evo2 results.

Usage: summarize_public.py <results_root> [--out-dir DIR]

Reads <results_root>/<job_id>/rows.jsonl, keeps the `gevd-solve-old` arm
(the public `self_adjoint_generalized_eigen` at each binary's revision), and
prints/writes one row per (cell, role) and one combined row per cell.
"""
import argparse
import json
import math
from pathlib import Path
import statistics


def stats(xs):
    n = len(xs)
    mean = statistics.fmean(xs)
    sd = statistics.stdev(xs) if n > 1 else 0.0
    return {
        "samples": n,
        "min_ns": min(xs),
        "median_ns": statistics.median(xs),
        "max_ns": max(xs),
        "mean_ns": mean,
        "cv_pct": 100.0 * sd / mean if mean else 0.0,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results_root")
    ap.add_argument("--out-dir")
    args = ap.parse_args()
    root = Path(args.results_root)
    per_role = []
    per_cell = []
    for cell_path in sorted(root.glob("*/cell.json")):
        job = cell_path.parent.name
        cell = json.loads(cell_path.read_text())
        rows = [json.loads(line) for line in (cell_path.parent / "rows.jsonl").open()]
        row = cell["row"]
        by_role = {}
        for role, sha in (("base", cell["base_sha"]), ("head", cell["head_sha"])):
            xs = [
                r["ns"] for r in rows
                if r["role"] == role
                and r["primitive"] == "gevd-solve-old"
                and r["revisions"]["colmat-rs"] == sha
            ]
            if not xs:
                raise SystemExit(f"{job}: no public rows for {role}")
            s = stats(xs)
            meta = cell[role]
            rec = {
                "job_id": job,
                "role": role,
                "sha": sha,
                "fmt": cell["fmt"],
                "n": cell["n"],
                "threads": cell["threads"],
                "host": rows[0]["host"],
                "nproc": meta["nproc"],
                "measured_nproc": cell["threads"],
                "cpus": meta["cpus_effective"],
                "observer_cpus": row["observer"],
                "l3_local": row["l3_local"],
                "l3_domains_spanned": row["l3_domains_spanned"],
                "unobserved": not row["observer"],
                "mhz_median": meta["mhz_median"],
                "mhz_min": meta["mhz_min"],
                "mhz_max": meta["mhz_max"],
                "freq_verdict": meta["freq_verdict"],
                "residual": rows[0]["residual"] if rows else None,
                "wall_s": meta["wall_s"],
                **s,
            }
            by_role[role] = rec
            per_role.append(rec)
        base = by_role["base"]
        head = by_role["head"]
        per_cell.append({
            "job_id": job,
            "base_sha": cell["base_sha"],
            "head_sha": cell["head_sha"],
            "fmt": cell["fmt"],
            "n": cell["n"],
            "threads": cell["threads"],
            "host": base["host"],
            "nproc": base["nproc"],
            "cpus": base["cpus"],
            "observer_cpus": base["observer_cpus"],
            "l3_local": base["l3_local"],
            "l3_domains_spanned": base["l3_domains_spanned"],
            "unobserved": base["unobserved"],
            "base_mhz_median": base["mhz_median"],
            "head_mhz_median": head["mhz_median"],
            "base_median_ms": base["median_ns"] / 1e6,
            "head_median_ms": head["median_ns"] / 1e6,
            "head_over_base": head["median_ns"] / base["median_ns"],
            "base_min_ms": base["min_ns"] / 1e6,
            "base_max_ms": base["max_ns"] / 1e6,
            "base_cv_pct": base["cv_pct"],
            "base_samples": base["samples"],
            "head_min_ms": head["min_ns"] / 1e6,
            "head_max_ms": head["max_ns"] / 1e6,
            "head_cv_pct": head["cv_pct"],
            "head_samples": head["samples"],
            "base_residual": base["residual"],
            "head_residual": head["residual"],
            "freq_verdict": f"{base['freq_verdict']}/{head['freq_verdict']}",
        })
    per_role.sort(key=lambda r: (r["threads"], r["fmt"], r["n"], r["role"]))
    per_cell.sort(key=lambda r: (r["threads"], r["fmt"], r["n"]))
    if args.out_dir:
        out = Path(args.out_dir)
        out.mkdir(parents=True, exist_ok=True)
        for name, rows in (("rows.tsv", per_role), ("cells.tsv", per_cell)):
            fields = list(rows[0].keys())
            with (out / name).open("w") as f:
                print("\t".join(fields), file=f)
                for r in rows:
                    print("\t".join(str(r[k]) for k in fields), file=f)
    print("n\ttype\tthreads\tjob\tbase_ms\thead_ms\tratio\tbase_spread_ms\tbase_cv%\thead_spread_ms\thead_cv%\tbase_mhz\thead_mhz\tnproc\tcpus\tobserver")
    for r in per_cell:
        print(
            f"{r['n']}\t{r['fmt']}\t{r['threads']}\t{r['job_id']}"
            f"\t{r['base_median_ms']:.4f}\t{r['head_median_ms']:.4f}\t{r['head_over_base']:.4f}"
            f"\t{r['base_min_ms']:.4f}..{r['base_max_ms']:.4f}\t{r['base_cv_pct']:.2f}"
            f"\t{r['head_min_ms']:.4f}..{r['head_max_ms']:.4f}\t{r['head_cv_pct']:.2f}"
            f"\t{r['base_mhz_median']:.1f}\t{r['head_mhz_median']:.1f}"
            f"\t{r['nproc']}\t{r['cpus']}\t{r['observer_cpus'] or '(none)'}"
        )


if __name__ == "__main__":
    main()

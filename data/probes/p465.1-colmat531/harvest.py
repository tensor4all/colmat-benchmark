#!/usr/bin/env python3
"""Harvest p465.1 four-arm run directories into rows.tsv and case-ratios.tsv.

Usage (on the host where ~/work/p465.1-colmat531/results lives):
    python3 harvest.py --work-root "$HOME/work/p465.1-colmat531" \
        --out data/probes/p465.1-colmat531
"""
import argparse
import csv
import re
import statistics
from pathlib import Path

ARMS = ("a", "b", "c", "d")
ARM_SHA = {
    "a": "7b9ad9af145a9ee61eff22def10fdc9453562398",
    "b": "17e016a12fdee72c7e118c154890317147587075",
    "c": "ab8af9df84e730a7fffcbe39fb53e5db096a528d",
    "d": "d7a2df872abf0ea47468b1122e4ddd1b87609f47",
}
ROWS_COLS = [
    "cell", "job_id", "host", "nproc",
    "a_sha", "b_sha", "c_sha", "d_sha", "d_base_sha",
    "a_runs", "b_runs", "c_runs", "d_runs",
    "a_samples", "b_samples", "c_samples", "d_samples",
    "a_mhz_median", "b_mhz_median", "c_mhz_median", "d_mhz_median",
    "a_colmat_ms", "b_colmat_ms", "c_colmat_ms", "d_colmat_ms",
    "b_vs_a_pct", "c_vs_a_pct", "d_vs_a_pct", "c_vs_b_pct", "d_vs_c_pct",
    "a_faer_ms", "b_faer_ms", "c_faer_ms", "d_faer_ms",
    "b_faer_vs_a_pct", "c_faer_vs_a_pct", "d_faer_vs_a_pct",
    "allocation_ok", "frequency_ok",
]
CASE_COLS = [
    "cell", "regime", "family", "dtype", "order", "m", "n", "k", "batch",
    "threads", "engine",
    "a_ms", "b_ms", "c_ms", "d_ms",
    "b_vs_a_pct", "c_vs_a_pct", "d_vs_a_pct", "c_vs_b_pct", "d_vs_c_pct",
]


def section_flag(text, key):
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("  ") and not line.startswith("    ") and line.strip() == key + ":":
            for line2 in lines[i + 1:]:
                if line2.strip() and not line2.startswith("    "):
                    break
                m = re.match(r"^    ok:\s*(true|false)\s*$", line2)
                if m:
                    return m.group(1) == "true"
    return False


def read_meta(run_dir):
    text = (run_dir / "run.yaml").read_text()
    m = re.search(r"^  hostname:\s*(\S+)\s*$", text, re.M)
    host = m.group(1) if m else ""
    m = re.search(r"^  logical_cpus:\s*(\d+)\s*$", text, re.M)
    nproc = int(m.group(1)) if m else 0
    m = re.search(r"--job-id\s+(\S+)", text)
    job_from_yaml = m.group(1) if m else ""
    return {
        "host": host,
        "nproc": nproc,
        "allocation_ok": section_flag(text, "allocation"),
        "frequency_ok": section_flag(text, "frequency"),
        "job_id": job_from_yaml,
    }


def mhz_stats(run_dirs):
    vals = []
    for run_dir in run_dirs:
        for f in sorted(run_dir.glob("run[0-9]*-*.freq.csv")):
            with f.open(newline="") as fh:
                for row in csv.DictReader(fh):
                    v = int(row["freq_khz"])
                    if v != 2000000:
                        vals.append(v)
    if not vals:
        return 0.0
    return statistics.median(vals) / 1000.0


def read_samples(run_dir):
    """One invocation directory holds --aa process sets (run0, run1, ...). Return one
    (engine sums, case sums) pair per process set."""
    groups = {}
    for f in sorted(run_dir.glob("run[0-9]*-*.csv")):
        if f.name.endswith(".freq.csv"):
            continue
        m = re.match(r"run(\d+)-", f.name)
        if not m:
            continue
        rnd = int(m.group(1))
        engines, cases = groups.setdefault(rnd, ({}, {}))
        with f.open(newline="") as fh:
            for row in csv.DictReader(fh):
                if row.get("status") != "ok":
                    continue
                eng = row["row"]
                total = float(row["total_ms"])
                engines[eng] = engines.get(eng, 0.0) + total
                key = (
                    row["regime"], row["family"], row["dtype"], row["order"],
                    row["m"], row["n"], row["k"], row["batch"],
                    str(row.get("threads", "16")), eng,
                )
                cases[key] = cases.get(key, 0.0) + total
    return [groups[k] for k in sorted(groups)]


def run_dirs_for(arm_root):
    if not arm_root.is_dir():
        return []
    out = []
    for d in sorted(arm_root.glob("*")):
        if (d / "run.yaml").exists():
            out.append(d)
    return out


def median_or_zero(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else 0.0


def pct(base, val):
    return 100.0 * (val - base) / base if base else 0.0


def fmt_pct(v):
    s = f"{v:+.2f}"
    return "0.00" if s in ("+0.00", "-0.00") else s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-root", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    work = Path(args.work_root)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    cells = []
    with (work / "cells.tsv").open(newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            cells.append(row["cell"])
    job_ids = {}
    jobs_tsv = work / "jobs.tsv"
    if jobs_tsv.exists():
        with jobs_tsv.open(newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                job_ids[row["cell"]] = row["sbatch_job_id"]

    rows_out = []
    case_out = []
    for cell in cells:
        cell_root = work / "results" / cell
        arm_dirs = {arm: run_dirs_for(cell_root / arm) for arm in ARMS}
        missing = [arm for arm in ARMS if not arm_dirs[arm]]
        if missing:
            print(f"missing results for {cell}: arms {missing}")
            continue
        arm_eng = {arm: [] for arm in ARMS}
        arm_cases = {arm: [] for arm in ARMS}
        arm_meta = {arm: [read_meta(d) for d in arm_dirs[arm]] for arm in ARMS}
        arm_mhz = {arm: mhz_stats(arm_dirs[arm]) for arm in ARMS}
        for arm in ARMS:
            for d in arm_dirs[arm]:
                for eng, cases in read_samples(d):
                    arm_eng[arm].append(eng)
                    arm_cases[arm].append(cases)

        def eng_median(arm, engine):
            return median_or_zero([e.get(engine) for e in arm_eng[arm]])

        col = {arm: eng_median(arm, "colmat") for arm in ARMS}
        faer = {arm: eng_median(arm, "faer") for arm in ARMS}
        b_meta = arm_meta["a"][0]
        job_id = job_ids.get(cell) or b_meta["job_id"]
        allocation_ok = all(m["allocation_ok"] for arm in ARMS for m in arm_meta[arm])
        frequency_ok = all(m["frequency_ok"] for arm in ARMS for m in arm_meta[arm])
        rows_out.append({
            "cell": cell, "job_id": job_id,
            "host": b_meta["host"], "nproc": b_meta["nproc"],
            "a_sha": ARM_SHA["a"], "b_sha": ARM_SHA["b"],
            "c_sha": ARM_SHA["c"], "d_sha": ARM_SHA["d"],
            "d_base_sha": "1e5771e63b0e86a581743ff19c12836ff6454781",
            "a_runs": len(arm_dirs["a"]), "b_runs": len(arm_dirs["b"]),
            "c_runs": len(arm_dirs["c"]), "d_runs": len(arm_dirs["d"]),
            "a_samples": len(arm_eng["a"]), "b_samples": len(arm_eng["b"]),
            "c_samples": len(arm_eng["c"]), "d_samples": len(arm_eng["d"]),
            "a_mhz_median": f"{arm_mhz['a']:.3f}",
            "b_mhz_median": f"{arm_mhz['b']:.3f}",
            "c_mhz_median": f"{arm_mhz['c']:.3f}",
            "d_mhz_median": f"{arm_mhz['d']:.3f}",
            "a_colmat_ms": f"{col['a']:.6f}",
            "b_colmat_ms": f"{col['b']:.6f}",
            "c_colmat_ms": f"{col['c']:.6f}",
            "d_colmat_ms": f"{col['d']:.6f}",
            "b_vs_a_pct": fmt_pct(pct(col["a"], col["b"])),
            "c_vs_a_pct": fmt_pct(pct(col["a"], col["c"])),
            "d_vs_a_pct": fmt_pct(pct(col["a"], col["d"])),
            "c_vs_b_pct": fmt_pct(pct(col["b"], col["c"])),
            "d_vs_c_pct": fmt_pct(pct(col["c"], col["d"])),
            "a_faer_ms": f"{faer['a']:.6f}",
            "b_faer_ms": f"{faer['b']:.6f}",
            "c_faer_ms": f"{faer['c']:.6f}",
            "d_faer_ms": f"{faer['d']:.6f}",
            "b_faer_vs_a_pct": fmt_pct(pct(faer["a"], faer["b"])),
            "c_faer_vs_a_pct": fmt_pct(pct(faer["a"], faer["c"])),
            "d_faer_vs_a_pct": fmt_pct(pct(faer["a"], faer["d"])),
            "allocation_ok": str(allocation_ok),
            "frequency_ok": str(frequency_ok),
        })
        print(
            f"{cell}: colmat a={col['a']:.6f} b={col['b']:.6f} c={col['c']:.6f} d={col['d']:.6f} ms "
            f"(b/a {pct(col['a'], col['b']):+.2f}%, c/a {pct(col['a'], col['c']):+.2f}%, "
            f"d/a {pct(col['a'], col['d']):+.2f}%, d/c {pct(col['c'], col['d']):+.2f}%)"
        )

        keys = set()
        for arm in ARMS:
            for cases in arm_cases[arm]:
                keys.update(cases)
        for key in sorted(keys):
            regime, family, dtype, order, m, n, k, batch, threads, engine = key
            med = {
                arm: median_or_zero([c.get(key) for c in arm_cases[arm]])
                for arm in ARMS
            }
            case_out.append({
                "cell": cell, "regime": regime, "family": family, "dtype": dtype,
                "order": order, "m": m, "n": n, "k": k, "batch": batch,
                "threads": threads, "engine": engine,
                "a_ms": f"{med['a']:.6f}", "b_ms": f"{med['b']:.6f}",
                "c_ms": f"{med['c']:.6f}", "d_ms": f"{med['d']:.6f}",
                "b_vs_a_pct": fmt_pct(pct(med["a"], med["b"])),
                "c_vs_a_pct": fmt_pct(pct(med["a"], med["c"])),
                "d_vs_a_pct": fmt_pct(pct(med["a"], med["d"])),
                "c_vs_b_pct": fmt_pct(pct(med["b"], med["c"])),
                "d_vs_c_pct": fmt_pct(pct(med["c"], med["d"])),
            })

    with (out / "rows.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=ROWS_COLS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows_out)
    with (out / "case-ratios.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CASE_COLS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(case_out)
    print(f"wrote {len(rows_out)} rows and {len(case_out)} case ratios to {out}")


if __name__ == "__main__":
    main()

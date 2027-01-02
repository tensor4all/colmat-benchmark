#!/usr/bin/env python3
"""Harvest p281.6 before/after run directories into rows.tsv and case-ratios.tsv.

Usage (on the submission host, where ~/work/p281.6/results lives):
    python3 harvest.py --work-root "$HOME/work/p281.6" \
        --out data/probes/p281.6-colmat438-quiet-host
"""
import argparse
import csv
import glob
import re
import statistics
from pathlib import Path

COLS = [
    "before_sha", "after_sha", "cell", "suite", "vendor", "threads", "job_id",
    "host", "nproc",
    "before_mhz_min", "before_mhz_median", "before_mhz_mean", "before_mhz_samples",
    "after_mhz_min", "after_mhz_median", "after_mhz_mean", "after_mhz_samples",
    "colmat_before_ms", "colmat_after_ms", "colmat_pct", "faer_pct", "vendor_pct",
    "allocation_ok", "frequency_ok", "within_3pct",
]
CASE_COLS = [
    "before_sha", "after_sha", "cell", "vendor", "threads", "regime", "family",
    "dtype", "order", "m", "n", "k", "batch", "engine", "before_ms", "after_ms",
    "pct_change", "within_3pct",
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


def mhz_stats(run_dir):
    vals = []
    for f in sorted(run_dir.glob("run[0-9]-*.freq.csv")):
        with f.open(newline="") as fh:
            for row in csv.DictReader(fh):
                v = int(row["freq_khz"])
                if v != 2000000:
                    vals.append(v)
    if not vals:
        return (0.0, 0.0, 0.0, 0)
    return (min(vals) / 1000.0, statistics.median(vals) / 1000.0,
            sum(vals) / len(vals) / 1000.0, len(vals))


def read_arm(run_dir):
    rounds = {}
    cases = {}
    for f in sorted(run_dir.glob("run[0-9]-*.csv")):
        if f.name.endswith(".freq.csv"):
            continue
        m = re.match(r"run(\d+)-", f.name)
        rnd = int(m.group(1))
        sums = {}
        with f.open(newline="") as fh:
            for row in csv.DictReader(fh):
                if row.get("status") != "ok":
                    continue
                eng = row["row"]
                total = float(row["total_ms"])
                sums[eng] = sums.get(eng, 0.0) + total
                key = (
                    row["regime"], row["family"], row["dtype"], row["order"],
                    row["m"], row["n"], row["k"], row["batch"], eng,
                )
                cases.setdefault(key, {})[rnd] = total
        rounds[rnd] = sums
    engine_totals = {}
    if rounds:
        engines = sorted({e for s in rounds.values() for e in s})
        for eng in engines:
            engine_totals[eng] = statistics.median(
                rounds[r][eng] for r in sorted(rounds) if eng in rounds[r]
            )
    case_medians = {
        key: statistics.median(vals[r] for r in sorted(vals))
        for key, vals in cases.items()
    }
    return engine_totals, case_medians


def find_run_dir(cell_root, arm):
    candidates = []
    for d in sorted((cell_root / arm).glob("*")):
        if (d / "run.yaml").exists():
            candidates.append(d)
    if not candidates:
        return None
    return candidates[-1]


def pct(before, after):
    return 100.0 * (after - before) / before if before else 0.0


def fmt_plain(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s if s not in ("", "-0") else "0"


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
            cells.append(row)
    job_ids = {}
    jobs_tsv = work / "jobs.tsv"
    if jobs_tsv.exists():
        with jobs_tsv.open(newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                job_ids[row["cell"]] = row["sbatch_job_id"]

    rows_out = []
    case_out = []
    for cell in cells:
        name = cell["cell"]
        suite = cell["suite"]
        vendor = cell["vendor"]
        threads = cell["threads"]
        cell_root = work / "results" / suite / vendor / f"{threads}t"
        before_dir = find_run_dir(cell_root, "before")
        after_dir = find_run_dir(cell_root, "after")
        if before_dir is None or after_dir is None:
            print(f"missing results for {name}: before={before_dir} after={after_dir}")
            continue
        b_meta, a_meta = read_meta(before_dir), read_meta(after_dir)
        b_eng, b_cases = read_arm(before_dir)
        a_eng, a_cases = read_arm(after_dir)
        if "colmat" not in b_eng or "colmat" not in a_eng:
            print(f"missing colmat engine for {name}")
            continue
        vendor_eng = next((e for e in b_eng if e.startswith("lapack-")), None)
        b_mhz = mhz_stats(before_dir)
        a_mhz = mhz_stats(after_dir)
        col_pct = pct(b_eng["colmat"], a_eng["colmat"])
        faer_pct = pct(b_eng.get("faer", 0.0), a_eng.get("faer", 0.0)) if "faer" in b_eng and "faer" in a_eng else 0.0
        vendor_pct = pct(b_eng.get(vendor_eng, 0.0), a_eng.get(vendor_eng, 0.0)) if vendor_eng else 0.0
        job_id = job_ids.get(name) or b_meta["job_id"]
        rows_out.append({
            "before_sha": cell["before_sha"], "after_sha": cell["after_sha"],
            "cell": name, "suite": suite, "vendor": vendor, "threads": threads,
            "job_id": job_id, "host": b_meta["host"], "nproc": b_meta["nproc"],
            "before_mhz_min": f"{b_mhz[0]:.3f}",
            "before_mhz_median": f"{b_mhz[1]:.3f}",
            "before_mhz_mean": f"{b_mhz[2]:.4f}",
            "before_mhz_samples": b_mhz[3],
            "after_mhz_min": f"{a_mhz[0]:.3f}",
            "after_mhz_median": f"{a_mhz[1]:.3f}",
            "after_mhz_mean": f"{a_mhz[2]:.4f}",
            "after_mhz_samples": a_mhz[3],
            "colmat_before_ms": f"{b_eng['colmat']:.6f}",
            "colmat_after_ms": f"{a_eng['colmat']:.6f}",
            "colmat_pct": fmt_plain(col_pct),
            "faer_pct": fmt_plain(faer_pct),
            "vendor_pct": fmt_plain(vendor_pct),
            "allocation_ok": str(b_meta["allocation_ok"] and a_meta["allocation_ok"]),
            "frequency_ok": str(b_meta["frequency_ok"] and a_meta["frequency_ok"]),
            "within_3pct": str(abs(col_pct) <= 3.0),
        })
        for key in sorted(set(b_cases) & set(a_cases)):
            regime, family, dtype, order, m, n, k, batch, engine = key
            b_ms, a_ms = b_cases[key], a_cases[key]
            p = pct(b_ms, a_ms)
            case_out.append({
                "before_sha": cell["before_sha"], "after_sha": cell["after_sha"],
                "cell": name, "vendor": vendor, "threads": threads,
                "regime": regime, "family": family, "dtype": dtype, "order": order,
                "m": m, "n": n, "k": k, "batch": batch, "engine": engine,
                "before_ms": f"{b_ms:.6f}", "after_ms": f"{a_ms:.6f}",
                "pct_change": f"{p:+.2f}", "within_3pct": str(abs(p) <= 3.0),
            })
        print(f"{name}: colmat {b_eng['colmat']:.6f} -> {a_eng['colmat']:.6f} ms ({col_pct:+.2f}%)")

    with (out / "rows.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows_out)
    with (out / "case-ratios.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CASE_COLS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(case_out)
    print(f"wrote {len(rows_out)} rows and {len(case_out)} case ratios to {out}")


if __name__ == "__main__":
    main()

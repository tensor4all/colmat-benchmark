#!/usr/bin/env python3
"""Harvest p123.1 colmat-rs#419 evo2 B2 probe and LU/Cholesky guard results."""
from __future__ import annotations

import csv
import json
import pathlib
import re
import statistics
import sys

W = pathlib.Path.home() / "work/p123.1-colmat419"
H = W / "harness"
T = W / "toolkit"
sys.path.insert(0, str(T))
sys.path.insert(0, str(H / "scripts"))

import probe_grid  # noqa: E402
import probe_record  # noqa: E402
import yaml  # noqa: E402

CAND_SHA = "f62ce33db86be6751e3e5af2af8f556543c341da"
FAER_SHA = "0539947ffb757a739d7e703a7d2fa0c792a909c1"
HARNESS_SHA = "307a1145dfaae60219dbd0753673a5ae183da1f8"
TOOLKIT_SHA = "4d1ddd57e37a5748c0761515bbd9e92e73308748"

GRIDS = {
    "B2-trsm-upanel-234": H / "benchmarks/probes/b2-stride/B2-trsm-upanel-234.yaml",
    "B2-stride-270": H / "benchmarks/probes/b2-stride/B2-stride-270.yaml",
}


def load_jobs():
    rows = []
    with (W / "jobs.tsv").open() as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            rows.append(r)
    return rows


def harvest_b2(errors):
    out = []
    grid_objs = {k: probe_grid.load_probe_grid(v) for k, v in GRIDS.items()}
    roots = [
        ("B2-trsm-upanel-234", W / "results/B2-trsm-upanel-234"),
        ("B2-stride-270", W / "results/B2-stride-270"),
    ]
    for grid_id, root in roots:
        for cell_dir in sorted(p for p in root.glob("*") if p.is_dir()):
            mpath = cell_dir / "manifest.json"
            rpath = cell_dir / "records.jsonl"
            if not mpath.is_file() or not rpath.is_file():
                errors.append(f"{cell_dir}: missing manifest.json or records.jsonl")
                continue
            manifest = json.loads(mpath.read_text())
            if manifest.get("status") != "ok":
                errors.append(f"{cell_dir}: manifest status={manifest.get('status')!r}")
                continue
            if manifest.get("failed_cells"):
                errors.append(f"{cell_dir}: failed_cells non-empty")
                continue
            host = manifest.get("host") or {}
            power = host.get("power") or {}
            records = [json.loads(l) for l in rpath.read_text().splitlines() if l.strip()]
            if not records:
                errors.append(f"{cell_dir}: no records")
                continue
            for rec in records:
                errs = probe_record.validate_probe_record(rec, strict_binary_sha256=True, legacy=False)
                errs.extend(probe_grid.check_record_against_grid(rec, grid_objs[grid_id], legacy=False))
                if errs:
                    errors.append(f"{cell_dir}: " + "; ".join(errs))
                if rec["revisions"]["colmat"] != CAND_SHA:
                    errors.append(f"{cell_dir}: colmat rev {rec['revisions']['colmat']} != {CAND_SHA}")
                if rec["revisions"]["harness"] != HARNESS_SHA:
                    errors.append(f"{cell_dir}: harness rev {rec['revisions']['harness']} != {HARNESS_SHA}")
                timing = rec["timing"]
                reps = [float(x) for x in timing.get("rep_medians_ns") or []]
                rep_min = min(reps) if reps else None
                rep_max = max(reps) if reps else None
                freq = rec.get("frequency") or {}
                placement = rec.get("placement") or {}
                out.append({
                    "revision": rec["revisions"]["colmat"],
                    "harness": rec["revisions"]["harness"],
                    "grid_id": grid_id,
                    "cell": str(cell_dir.relative_to(root)),
                    "job_id": str(rec.get("slurm_job_id")),
                    "host": host.get("hostname", ""),
                    "nproc": host.get("logical_cpus", ""),
                    "smt": (power.get("smt") or {}).get("active", ""),
                    "governor": power.get("governor", ""),
                    "boost": power.get("cpufreq_boost", ""),
                    "mhz_min": round(float(rec["freq_active_peak_min_khz"]) / 1000.0, 3),
                    "mhz_mean": freq.get("freq_active_peak_mean_mhz", ""),
                    "mhz_max": round(float(freq.get("freq_active_peak_max_khz", 0)) / 1000.0, 3) if freq.get("freq_active_peak_max_khz") else "",
                    "primitive": rec["primitive"],
                    "order": (rec.get("flags") or {}).get("order", ""),
                    "shape": f"{rec['m']}x{rec['n']}x{rec['k']}",
                    "candidate": rec["candidate"],
                    "ld": (rec.get("flags") or {}).get("ld", ""),
                    "layout_class": rec["layout_class"],
                    "median_ns": timing["median_ns"],
                    "iqr_ns": timing["iqr_ns"],
                    "rep_min_ns": rep_min if rep_min is not None else "",
                    "rep_max_ns": rep_max if rep_max is not None else "",
                    "rep_spread_pct": round((rep_max - rep_min) / timing["median_ns"] * 100.0, 3) if reps and timing["median_ns"] else "",
                    "samples": timing["sample_count"],
                    "residual": rec.get("residual", ""),
                    "placement_mode": placement.get("mode", ""),
                    "cpus": placement.get("cpus", ""),
                    "freq_active_core_ok": rec.get("freq_active_core_ok", ""),
                    "binary_sha256": rec.get("binary_sha256", ""),
                    "cell_dir": str(cell_dir),
                })
    return out


def harvest_guards(jobs, errors):
    rows = []
    cell_rows = []
    root = H / "data/results/evo2-zen5-16c-smt-off/p123-419-guards"
    job_ids = {j["job_id"] for j in jobs if j["job_id"].isdigit()}
    expected = {}
    for j in jobs:
        for tok in (j.get("args") or "").split():
            if not tok.startswith("guard|"):
                continue
            _, family, shape, threads = tok.split("|")
            cell_id = f"guard-{family}-{shape}-{threads}t"
            expected[cell_id] = (family, shape, threads, j["job_id"])
    found = {}
    dirs = []
    if root.is_dir():
        for d in sorted(p for p in root.iterdir() if p.is_dir()):
            m = re.search(r"-j(\d+)$", d.name)
            if not m or m.group(1) not in job_ids:
                continue
            lm = re.search(r"p123\.1-419-(lu|cholesky)-(\d+)-(\d+)t-j(\d+)$", d.name)
            if not lm:
                errors.append(f"{d}: cannot parse guard cell from directory label")
                continue
            family, shape, threads, jid = lm.groups()
            cell_id = f"guard-{family}-{shape}-{threads}t"
            if cell_id not in expected:
                errors.append(f"{d}: unexpected guard cell {cell_id}")
                continue
            if expected[cell_id][3] != jid:
                errors.append(f"{d}: job id {jid} != jobs.tsv {expected[cell_id][3]}")
                continue
            found[cell_id] = found.get(cell_id, 0) + 1
            dirs.append((d, jid, cell_id, family, shape, threads))
    for cell_id, (_, _, _, _) in expected.items():
        if found.get(cell_id, 0) != 1:
            errors.append(f"guard cell {cell_id}: found {found.get(cell_id, 0)} run dir(s), expected 1")
    for d, jid, cell_id, family, shape, threads in dirs:
        run = yaml.safe_load((d / "run.yaml").read_text())
        if (run.get("library") or {}).get("commit") != CAND_SHA:
            errors.append(f"{d}: library commit {(run.get('library') or {}).get('commit')} != {CAND_SHA}")
        if (run.get("upstream") or {}).get("commit") != FAER_SHA:
            errors.append(f"{d}: upstream commit {(run.get('upstream') or {}).get('commit')} != {FAER_SHA}")
        if (run.get("harness") or {}).get("commit") != HARNESS_SHA:
            errors.append(f"{d}: harness commit {(run.get('harness') or {}).get('commit')} != {HARNESS_SHA}")
        if (run.get("harness") or {}).get("dirty"):
            errors.append(f"{d}: harness dirty")
        if (run.get("toolkit") or {}).get("commit") != TOOLKIT_SHA:
            errors.append(f"{d}: toolkit commit {(run.get('toolkit') or {}).get('commit')} != {TOOLKIT_SHA}")
        if (run.get("library") or {}).get("dirty"):
            errors.append(f"{d}: library dirty")
        alloc = ((run.get("threads") or {}).get("allocation") or {})
        if not alloc.get("ok"):
            errors.append(f"{d}: allocation not ok: {alloc.get('problems')}")
        host = run.get("host") or {}
        power = host.get("power") or {}
        th_obj = run.get("threads") or {}
        freq = th_obj.get("frequency") or {}
        fk = freq.get("freq_khz") or {}
        csvs = sorted(p for p in d.glob("run*-*.csv") if not p.name.endswith(".freq.csv"))
        if len(csvs) != 3:
            errors.append(f"{d}: expected 3 run CSVs, found {len(csvs)}")
        per_engine = {}
        meta = None
        for c in csvs:
            with c.open() as fh:
                for r in csv.DictReader(fh):
                    if r.get("note"):
                        continue
                    if r.get("status") != "ok":
                        errors.append(f"{c}: non-ok row {r.get('row')} status={r.get('status')}")
                        continue
                    key = r["row"]
                    meta = (r["family"], int(r["m"]), int(r["n"]), r["threads"], r["dtype"], r["order"])
                    per_engine.setdefault(key, []).append(float(r["total_ms"]))
        if meta is None:
            errors.append(f"{d}: no primary CSV rows")
            continue
        csv_family, m, n, th, dtype, order = meta
        if (csv_family, str(m), str(th)) != (family, shape, threads):
            errors.append(f"{d}: CSV cell {csv_family}/{m}/{th} != label {family}/{shape}/{threads}")
        for engine in ("colmat", "faer", "lapack-openblas"):
            vals = per_engine.get(engine) or []
            if len(vals) != 3:
                errors.append(f"{d}: engine {engine} has {len(vals)} runs (expected 3)")
            med = statistics.median(vals) if vals else None
            rows.append({
                "revision": CAND_SHA,
                "harness": HARNESS_SHA,
                "job_id": str(jid),
                "cell_id": cell_id,
                "host": host.get("hostname", ""),
                "nproc": host.get("logical_cpus", ""),
                "smt": (power.get("smt") or {}).get("active", ""),
                "governor": power.get("governor", ""),
                "boost": power.get("cpufreq_boost", ""),
                "mhz_min": round(float(fk["min"]) / 1000.0, 3) if fk.get("min") else "",
                "mhz_median": round(float(fk["median"]) / 1000.0, 3) if fk.get("median") else "",
                "mhz_mean": round(float(fk["mean"]) / 1000.0, 3) if fk.get("mean") else "",
                "family": csv_family,
                "shape": str(m),
                "dtype": dtype,
                "order": order,
                "threads": th,
                "engine": engine,
                "median_ms": med if med is not None else "",
                "min_ms": min(vals) if vals else "",
                "max_ms": max(vals) if vals else "",
                "spread_ms": (max(vals) - min(vals)) if vals else "",
                "run_medians_ms": ",".join(f"{v:.6f}" for v in vals),
                "frequency_below_floor": freq.get("frequency_below_floor", ""),
                "allocation_ok": alloc.get("ok", ""),
                "run_dir": str(d),
            })
        cv = per_engine.get("colmat") or []
        fv = per_engine.get("faer") or []
        cm = statistics.median(cv) if cv else None
        fm = statistics.median(fv) if fv else None
        cell_rows.append({
            "revision": CAND_SHA,
            "harness": HARNESS_SHA,
            "job_id": str(jid),
            "cell_id": cell_id,
            "host": host.get("hostname", ""),
            "nproc": host.get("logical_cpus", ""),
            "mhz_median": round(float(fk["median"]) / 1000.0, 3) if fk.get("median") else "",
            "family": csv_family,
            "shape": str(m),
            "threads": th,
            "colmat_median_ms": cm if cm is not None else "",
            "colmat_min_ms": min(cv) if cv else "",
            "colmat_max_ms": max(cv) if cv else "",
            "colmat_spread_ms": (max(cv) - min(cv)) if cv else "",
            "faer_median_ms": fm if fm is not None else "",
            "faer_min_ms": min(fv) if fv else "",
            "faer_max_ms": max(fv) if fv else "",
            "colmat_over_faer": (cm / fm) if cm and fm else "",
            "run_dir": str(d),
        })
    return rows, cell_rows

def write_tsv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main():
    errors = []
    jobs = load_jobs()
    b2 = harvest_b2(errors)
    guards, guard_cells = harvest_guards(jobs, errors)
    out = W / "harvest"
    out.mkdir(exist_ok=True)
    if b2:
        write_tsv(out / "rows_b2.tsv", b2, list(b2[0].keys()))
    if guards:
        write_tsv(out / "rows_guards.tsv", guards, list(guards[0].keys()))
    if guard_cells:
        write_tsv(out / "summary_guards.tsv", guard_cells, list(guard_cells[0].keys()))
    summary = {
        "revision": CAND_SHA,
        "upstream_faer": FAER_SHA,
        "harness": HARNESS_SHA,
        "toolkit": TOOLKIT_SHA,
        "b2_rows": len(b2),
        "guard_rows": len(guards),
        "guard_cells": len(guard_cells),
        "errors": errors,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Harvest the p411.1 colmat-rs#518 evo2 runs.

Reads run directories under runs/<suite>/<run>/run.yaml, writes rows.tsv,
rows.csv, summary.tsv, summary.json and table.md beside this script.
Per-cell arm values are medians over all AA samples of the arm's runs: six
arm runs (3 ABBA rounds: before, after, after, before, before, after) for 8T,
and the asymmetric 5-run 16T suites (3 before, 2 after; after:3 missing).
"""
import csv
import json
import pathlib
import re
import statistics
import yaml

ROOT = pathlib.Path(__file__).resolve().parent
RUNS = ROOT / "runs"
OUT_ROWS_TSV = ROOT / "rows.tsv"
OUT_ROWS_CSV = ROOT / "rows.csv"
OUT_SUMMARY_TSV = ROOT / "summary.tsv"
OUT_JSON = ROOT / "summary.json"
OUT_TABLE = ROOT / "table.md"

LABEL_RE = re.compile(r"p411\.1-518-(before|after)-(p411-518-[a-z0-9-]+)-(\d+)t-r([1-6])-j(\d+)")


def shape_of(fam, m, n, k):
    if fam == "gemm":
        return f"{m}x{k}x{n}"
    return f"{m}x{n}" if m != n else str(m)


def parse_run(d):
    m = LABEL_RE.search(d.name)
    if not m:
        return []
    y = yaml.safe_load((d / "run.yaml").read_text())
    arm, suite, th, round_no, job = m.groups()
    freq = y["threads"]["frequency"]
    alloc = y["threads"]["allocation"]
    freq_max_khz = freq["freq_khz"]["min"]
    for fp in sorted(d.glob("run*.freq.csv")):
        with fp.open(newline="") as fh:
            for fr in csv.DictReader(fh):
                try:
                    freq_max_khz = max(freq_max_khz, int(fr["freq_khz"]))
                except (KeyError, ValueError):
                    pass
    grouped, skipped, rowfreq = {}, {}, {}
    for p in sorted(d.glob("run*.csv")):
        if ".freq." in p.name:
            continue
        with p.open(newline="") as fh:
            for r in csv.DictReader(fh):
                shape = shape_of(r["family"], r["m"], r["n"], r.get("k", ""))
                key = (r["regime"], r["family"], r["order"], r.get("note", ""), r["row"],
                       shape, r["dtype"], r["threads"])
                if r["status"] == "ok":
                    grouped.setdefault(key, []).append(float(r["total_ms"]))
                    try:
                        rowfreq[key] = (int(r.get("freq_min_khz") or 0),
                                        float(r.get("freq_mean_khz") or 0.0))
                    except ValueError:
                        pass
                else:
                    skipped[key] = r["status"]
    out = []
    common = {
        "issue": "518",
        "colmat_sha": y["library"]["commit"],
        "upstream_faer_sha": y["upstream"]["commit"],
        "harness_sha": y["harness"]["commit"],
        "toolkit_sha": y["toolkit"]["commit"],
        "suite": y["suite_id"],
        "arm": arm,
        "round": int(round_no),
        "job_id": job,
        "host": y["host"]["hostname"],
        "nproc": y["host"]["logical_cpus"],
        "mhz_min": f"{freq['freq_khz']['min']/1000.0:.3f}",
        "mhz_median": f"{freq['freq_khz']['median']/1000.0:.3f}",
        "mhz_max": f"{freq_max_khz/1000.0:.3f}",
        "freq_below_floor": freq.get("frequency_below_floor"),
        "allocation_ok": alloc.get("ok"),
        "run_dir": str(d.relative_to(ROOT)),
    }
    for key, vals in grouped.items():
        regime, fam, order, note, backend, shape, dtype, th = key
        row = dict(common)
        rf = rowfreq.get(key, (0, 0.0))
        row.update({
            "cell_id": f"{fam}-{dtype}-{order}-{shape}-{th}t",
            "regime": regime,
            "threads": int(th),
            "shape": shape,
            "dtype": dtype,
            "order": order,
            "family": fam,
            "variant": note,
            "backend": backend,
            "measurement_status": "ok",
            "median_ms": f"{statistics.median(vals):.6f}",
            "min_ms": f"{min(vals):.6f}",
            "max_ms": f"{max(vals):.6f}",
            "aa_samples": len(vals),
            "samples_ms": ";".join(f"{v:.6f}" for v in vals),
            "cell_freq_min_khz": rf[0],
            "cell_freq_mean_khz": f"{rf[1]:.1f}",
        })
        out.append(row)
    for key, status in skipped.items():
        regime, fam, order, note, backend, shape, dtype, th = key
        row = dict(common)
        row.update({
            "cell_id": f"{fam}-{dtype}-{order}-{shape}-{th}t",
            "regime": regime,
            "threads": int(th), "shape": shape, "dtype": dtype, "order": order,
            "family": fam, "variant": note, "backend": backend,
            "measurement_status": status,
            "median_ms": "", "min_ms": "", "max_ms": "",
            "aa_samples": 0, "samples_ms": "",
            "cell_freq_min_khz": "", "cell_freq_mean_khz": "",
        })
        out.append(row)
    return out


all_rows = []
if RUNS.exists():
    for suite_dir in sorted(RUNS.iterdir()):
        if not suite_dir.is_dir():
            continue
        for d in sorted(suite_dir.iterdir()):
            if d.is_dir() and (d / "run.yaml").exists():
                all_rows.extend(parse_run(d))
all_rows.sort(key=lambda r: (r["cell_id"], r["backend"], r["variant"], r["arm"], r["round"]))

cols = ["colmat_sha", "issue", "upstream_faer_sha", "harness_sha", "toolkit_sha", "suite",
        "cell_id", "regime", "arm", "round", "job_id", "host", "nproc", "threads", "shape",
        "dtype", "order", "family", "variant", "backend", "measurement_status", "median_ms",
        "min_ms", "max_ms", "aa_samples", "samples_ms", "mhz_min", "mhz_median",
        "mhz_max", "freq_below_floor", "allocation_ok", "cell_freq_min_khz",
        "cell_freq_mean_khz", "run_dir"]
with OUT_ROWS_TSV.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(all_rows)
with OUT_ROWS_CSV.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    w.writerows(all_rows)


def samples_of(rows):
    vals = []
    for r in rows:
        vals.extend(float(x) for x in r["samples_ms"].split(";") if x)
    return vals


cells = sorted({(r["cell_id"], r["family"], r["shape"], r["dtype"], r["order"], r["threads"])
                for r in all_rows if r["measurement_status"] == "ok"})
summary = []
for cell_id, fam, shape, dtype, order, th in cells:
    def pick(backend, arm, variant=None):
        rs = [r for r in all_rows if r["measurement_status"] == "ok"
              and r["cell_id"] == cell_id and r["backend"] == backend and r["arm"] == arm]
        if variant is not None:
            rs = [r for r in rs if r["variant"] == variant]
        return rs
    variants = sorted({r["variant"] for r in all_rows if r["cell_id"] == cell_id
                       and r["measurement_status"] == "ok"})
    for variant in variants:
        b = pick("colmat", "before", variant)
        a = pick("colmat", "after", variant)
        if not b or not a:
            continue
        bv, av = samples_of(b), samples_of(a)
        bm, am = statistics.median(bv), statistics.median(av)
        row = {
            "issue": "518",
            "cell": cell_id,
            "variant": variant,
            "threads": int(th),
            "before_sha": b[0]["colmat_sha"],
            "after_sha": a[0]["colmat_sha"],
            "before_job_ids": ",".join(sorted({r["job_id"] for r in b}, key=int)),
            "after_job_ids": ",".join(sorted({r["job_id"] for r in a}, key=int)),
            "before_samples": len(bv),
            "after_samples": len(av),
            "before_median_ms": f"{bm:.6f}",
            "after_median_ms": f"{am:.6f}",
            "after_over_before": f"{am / bm:.4f}" if bm else "",
            "rounds": len({r["round"] for r in b} & {r["round"] for r in a}),
        }
        for backend in ("faer", "lapack-openblas"):
            bb = pick(backend, "before", variant)
            ba = pick(backend, "after", variant)
            bvv, avv = samples_of(bb), samples_of(ba)
            if bvv and avv:
                bbm, bam = statistics.median(bvv), statistics.median(avv)
                row[f"{backend}_before_median_ms"] = f"{bbm:.6f}"
                row[f"{backend}_after_median_ms"] = f"{bam:.6f}"
                row[f"{backend}_after_over_before"] = f"{bam / bbm:.4f}" if bbm else ""
            else:
                row[f"{backend}_before_median_ms"] = ""
                row[f"{backend}_after_median_ms"] = ""
                row[f"{backend}_after_over_before"] = ""
        summary.append(row)

summary_cols = ["issue", "cell", "variant", "threads", "before_sha", "after_sha",
                "before_job_ids", "after_job_ids", "before_samples", "after_samples",
                "before_median_ms", "after_median_ms", "after_over_before", "rounds",
                "faer_before_median_ms", "faer_after_median_ms", "faer_after_over_before",
                "lapack-openblas_before_median_ms", "lapack-openblas_after_median_ms",
                "lapack-openblas_after_over_before"]
with OUT_SUMMARY_TSV.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=summary_cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(summary)
OUT_JSON.write_text(json.dumps({
    "campaign": "p411.1-518-d357ce4c",
    "rows": len(all_rows),
    "summary": summary,
}, indent=2) + "\n")

lines = ["# p411.1 colmat-rs#518 summary", "",
         "| cell | variant | T | colmat before ms | colmat after ms | after/before | faer ratio | openblas ratio |",
         "|---|---|---:|---:|---:|---:|---:|---:|"]
for s in summary:
    lines.append(
        f"| {s['cell']} | {s['variant']} | {s['threads']} | {s['before_median_ms']} | "
        f"{s['after_median_ms']} | {s['after_over_before']} | "
        f"{s.get('faer_after_over_before','')} | {s.get('lapack-openblas_after_over_before','')} |")
OUT_TABLE.write_text("\n".join(lines) + "\n")
print(f"harvested {len(all_rows)} rows, {len(summary)} summary rows")

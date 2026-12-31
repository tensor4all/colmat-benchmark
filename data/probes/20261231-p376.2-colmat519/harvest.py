#!/usr/bin/env python3
"""Re-aggregate p376.2 colmat-rs#519 rows into summary.tsv and summary.json.

The recorded rows live in rows.tsv; the stage-probe rows are preserved from the
existing summary.json (there are no raw stage files in the probe directory).
Summary medians use only the core colmat/faer rows (`variant == ""`), i.e. 9 AA
samples per arm over the three rounds, matching p371.1's harvest.py.  The
api-inclusive variant is kept in rows.tsv and summary.json["rows"] only.
"""
import csv
import json
import pathlib
import statistics

ROOT = pathlib.Path(__file__).resolve().parent
ROWS_TSV = ROOT / "rows.tsv"
SUMMARY_TSV = ROOT / "summary.tsv"
SUMMARY_JSON = ROOT / "summary.json"

INT_FIELDS = {"round", "nproc", "threads", "aa_samples"}
BOOL_FIELDS = {"freq_below_floor", "allocation_ok"}
ROW_KEY_ORDER = [
    "issue", "colmat_sha", "upstream_faer_sha", "harness_sha", "toolkit_sha",
    "suite", "cell_id", "arm", "round", "job_id", "host", "nproc", "threads",
    "shape", "mhz_min", "mhz_median", "mhz_max", "freq_below_floor",
    "allocation_ok", "run_dir", "dtype", "order", "family", "variant", "backend",
    "measurement_status", "median_ms", "min_ms", "max_ms", "aa_samples",
    "samples_ms",
]


def parse_rows():
    rows = []
    with ROWS_TSV.open(newline="") as fh:
        for raw in csv.DictReader(fh, delimiter="\t"):
            row = {}
            for key in ROW_KEY_ORDER:
                val = raw[key]
                if key in INT_FIELDS:
                    val = int(val)
                elif key in BOOL_FIELDS:
                    val = val == "True"
                row[key] = val
            rows.append(row)
    return rows


def samples_of(rows):
    vals = []
    for r in rows:
        vals.extend(float(x) for x in r["samples_ms"].split(";") if x)
    return vals


def pick(rows, cell_id, backend, arm, variant=""):
    return [r for r in rows
            if r["measurement_status"] == "ok" and r["cell_id"] == cell_id
            and r["backend"] == backend and r["arm"] == arm
            and r["variant"] == variant]


def median_or_none(rows):
    vals = samples_of(rows)
    return statistics.median(vals) if vals else None


def build_summary(rows, stage_rows):
    stage_by_cell_arm = {}
    for r in stage_rows:
        stage_by_cell_arm.setdefault((r["cell_id"], r["arm"]), []).append(r)

    cell_order = []
    for r in rows:
        if r["cell_id"] not in cell_order:
            cell_order.append(r["cell_id"])

    summary = []
    for cell_id in cell_order:
        b = pick(rows, cell_id, "colmat", "before")
        c = pick(rows, cell_id, "colmat", "after")
        if not b or not c:
            continue
        b = sorted(b, key=lambda x: x["round"])
        c = sorted(c, key=lambda x: x["round"])
        bvals, cvals = samples_of(b), samples_of(c)
        bm, cm = statistics.median(bvals), statistics.median(cvals)
        bf = median_or_none(pick(rows, cell_id, "faer", "before"))
        cf = median_or_none(pick(rows, cell_id, "faer", "after"))
        bo = median_or_none(pick(rows, cell_id, "lapack-openblas", "before"))
        co = median_or_none(pick(rows, cell_id, "lapack-openblas", "after"))
        bmhz = [float(r["mhz_median"]) for r in b]
        cmhz = [float(r["mhz_median"]) for r in c]

        bs = stage_by_cell_arm.get((cell_id, "before"), [])
        cs = stage_by_cell_arm.get((cell_id, "after"), [])
        bdig = sorted({r["output_digest"] for r in bs})
        cdig = sorted({r["output_digest"] for r in cs})
        digest_before = bdig[0] if len(bdig) == 1 else ";".join(bdig)
        digest_after = cdig[0] if len(cdig) == 1 else ";".join(cdig)

        def stage_field(srows, key, agg):
            vals = [float(r[key]) for r in srows]
            return f"{agg(vals):.6f}" if vals else ""

        summary.append({
            "issue": b[0]["issue"],
            "cell": f"{cell_id}-{b[0]['order']}",
            "before_sha": b[0]["colmat_sha"],
            "after_sha": c[0]["colmat_sha"],
            "before_job_id": ",".join(sorted({r["job_id"] for r in b})),
            "after_job_id": ",".join(sorted({r["job_id"] for r in c})),
            "host": c[0]["host"],
            "nproc": c[0]["nproc"],
            "threads": c[0]["threads"],
            "shape": c[0]["shape"],
            "dtype": c[0]["dtype"],
            "order": c[0]["order"],
            "family": c[0]["family"],
            "backend": "colmat",
            "before_ms": f"{bm:.6f}",
            "after_ms": f"{cm:.6f}",
            "ratio": f"{cm / bm:.6f}",
            "before_min_ms": f"{min(bvals):.6f}",
            "before_max_ms": f"{max(bvals):.6f}",
            "after_min_ms": f"{min(cvals):.6f}",
            "after_max_ms": f"{max(cvals):.6f}",
            "before_samples": len(bvals),
            "after_samples": len(cvals),
            "before_round_medians_ms": ";".join(f"{float(r['median_ms']):.6f}" for r in b),
            "after_round_medians_ms": ";".join(f"{float(r['median_ms']):.6f}" for r in c),
            "before_mhz": f"{statistics.median(bmhz):.3f}",
            "after_mhz": f"{statistics.median(cmhz):.3f}",
            "before_mhz_min": f"{min(bmhz):.3f}",
            "before_mhz_max": f"{max(bmhz):.3f}",
            "after_mhz_min": f"{min(cmhz):.3f}",
            "after_mhz_max": f"{max(cmhz):.3f}",
            "faer_before_ms": f"{bf:.6f}" if bf is not None else "",
            "faer_after_ms": f"{cf:.6f}" if cf is not None else "",
            "faer_ratio": f"{cf / bf:.6f}" if bf and cf else "",
            "openblas_before_ms": f"{bo:.6f}" if bo is not None else "",
            "openblas_after_ms": f"{co:.6f}" if co is not None else "",
            "openblas_ratio": f"{co / bo:.6f}" if bo and co else "",
            "before_roots_min_ms": stage_field(bs, "roots_min_ms", min),
            "after_roots_min_ms": stage_field(cs, "roots_min_ms", min),
            "before_weights_min_ms": stage_field(bs, "weights_min_ms", min),
            "after_weights_min_ms": stage_field(cs, "weights_min_ms", min),
            "before_vectors_min_ms": stage_field(bs, "vectors_min_ms", min),
            "after_vectors_min_ms": stage_field(cs, "vectors_min_ms", min),
            "before_stage_whole_median_ms": stage_field(bs, "whole_median_ms", statistics.median),
            "after_stage_whole_median_ms": stage_field(cs, "whole_median_ms", statistics.median),
            "digest_before": digest_before,
            "digest_after": digest_after,
            "digest_match": digest_before == digest_after,
            "before_stage_samples": sum(int(r["samples"]) for r in bs),
            "after_stage_samples": sum(int(r["samples"]) for r in cs),
            "before_run_dirs": ";".join(r["run_dir"] for r in b),
            "after_run_dirs": ";".join(r["run_dir"] for r in c),
        })
    return summary


def main():
    existing = json.loads(SUMMARY_JSON.read_text())
    rows = parse_rows()
    if existing.get("rows") != rows:
        raise SystemExit("rows.tsv and summary.json['rows'] disagree")
    stage_rows = existing["stage_rows"]
    summary = build_summary(rows, stage_rows)

    sum_cols = list(summary[0].keys())
    with SUMMARY_TSV.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=sum_cols, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        w.writerows(summary)
    SUMMARY_JSON.write_text(json.dumps(
        {"rows": rows, "stage_rows": stage_rows, "summary": summary},
        indent=2) + "\n")
    print(f"wrote {SUMMARY_TSV.name} and {SUMMARY_JSON.name}: "
          f"{len(rows)} rows, {len(stage_rows)} stage rows, {len(summary)} cells")


if __name__ == "__main__":
    main()

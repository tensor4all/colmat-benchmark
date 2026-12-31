#!/usr/bin/env python3
"""Summarize p413.1 LU recursion-threshold probe records.

Reads W/probe/*.jsonl (or --probe-dir) and writes rows.tsv, summary.tsv and
summary.json into --out (default: the directory of this script).  Each summary
cell is one (threads, m, n, threshold_mode, requested_threshold) with before/after
medians pooled over the three ABBA rounds (15 samples per arm), the effective
threshold and leaf widths of each arm, and the default-threshold reference of the
same (threads, shape).
"""
import argparse
import csv
import json
import pathlib
import statistics

ROOT = pathlib.Path(__file__).resolve().parent
ARMS = ("before", "after")


def write_tsv(path, rows, fields):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(
            fh, fieldnames=fields, extrasaction="ignore", delimiter="\t", lineterminator="\n"
        )
        w.writeheader()
        for r in rows:
            w.writerow(r)


def stats(vals):
    return {
        "n": len(vals),
        "median": statistics.median(vals) if vals else None,
        "min": min(vals) if vals else None,
        "max": max(vals) if vals else None,
    }


def spread_pct(st):
    if st["median"]:
        return (st["max"] - st["min"]) / st["median"] * 100.0
    return None


def load_records(probe_dir, include_rehearsal):
    rows = []
    if not probe_dir.is_dir():
        return rows
    for p in sorted(probe_dir.glob("*.jsonl")):
        if not include_rehearsal and p.name.startswith("rehearsal"):
            continue
        for line in p.read_text().splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            if not include_rehearsal and rec.get("job_id") in ("manual", "rehearsal"):
                continue
            samples = rec.get("samples_ns", [])
            rec = dict(rec)
            rec["median_ms"] = rec["median_ns"] / 1e6
            rec["min_ms"] = rec["min_ns"] / 1e6
            rec["max_ms"] = rec["max_ns"] / 1e6
            rec["samples_ms"] = ",".join(f"{v / 1e6:.9f}" for v in samples)
            rec["leaf_widths"] = ",".join(map(str, rec.get("leaf_widths", [])))
            rec["leaf_widths_unique"] = ",".join(map(str, rec.get("leaf_widths_unique", [])))
            rec["threshold_mode"] = rec.get("threshold_mode", "explicit")
            rec["round"] = int(rec.get("round", 0))
            rec["threads"] = int(rec["threads"])
            rec["m"] = int(rec["m"])
            rec["n"] = int(rec["n"])
            rec["threshold"] = int(rec["threshold"])
            rec["requested_threshold"] = int(rec.get(
                "requested_threshold",
                0 if rec["threshold_mode"] == "default" else rec["threshold"],
            ))
            rows.append(rec)
    rows.sort(key=lambda r: (
        r["threads"], r["m"], r["n"], r["threshold_mode"], r["requested_threshold"],
        r["threshold"], r.get("arm", ""), r["round"], r.get("job_id", ""), r.get("label", ""),
    ))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default=str(ROOT))
    ap.add_argument("--probe-dir", default=None)
    ap.add_argument("--out", default=str(ROOT))
    ap.add_argument("--include-rehearsal", action="store_true")
    args = ap.parse_args()
    W = pathlib.Path(args.work)
    probe_dir = pathlib.Path(args.probe_dir) if args.probe_dir else W / "probe"
    OUT = pathlib.Path(args.out)
    OUT.mkdir(parents=True, exist_ok=True)

    rows = load_records(probe_dir, args.include_rehearsal)
    row_fields = [
        "arm", "round", "job_id", "threads", "m", "n", "threshold_mode",
        "requested_threshold", "threshold", "alignment", "start_mod_4096",
        "end_mod_4096", "median_ms", "min_ms", "max_ms", "samples_ms",
        "residual", "isa", "leaf_widths", "leaf_widths_unique", "leaf_count",
        "scratch_bytes", "label",
    ]
    if rows:
        write_tsv(OUT / "rows.tsv", rows, row_fields)

    pooled = {}
    records = {}
    residuals = {}
    leaf = {}
    thresholds = {}
    for r in rows:
        arm = r.get("arm", "")
        if arm not in ARMS:
            continue
        key = (
            r["threads"], r["m"], r["n"], r["threshold_mode"],
            r["requested_threshold"], arm,
        )
        vals = [float(v) for v in r["samples_ms"].split(",") if v]
        pooled.setdefault(key, []).extend(vals)
        records[key] = records.get(key, 0) + 1
        residuals.setdefault(key, []).append(float(r["residual"]))
        leaf[key] = (r["leaf_widths"], r["leaf_count"])
        thresholds.setdefault(key, set()).add(r["threshold"])

    def threshold_of(key):
        vals = sorted(thresholds.get(key, set()))
        if not vals:
            return None
        return vals[0] if len(vals) == 1 else ",".join(map(str, vals))

    cells = sorted({(k[0], k[1], k[2], k[3], k[4]) for k in pooled})
    summary = []
    for threads, m, n, mode, requested in cells:
        bk = (threads, m, n, mode, requested, "before")
        ak = (threads, m, n, mode, requested, "after")
        b = stats(pooled.get(bk, []))
        a = stats(pooled.get(ak, []))
        b_res = max(residuals.get(bk, [0.0]))
        a_res = max(residuals.get(ak, [0.0]))
        b_lf = leaf.get(bk) or ("", None)
        a_lf = leaf.get(ak) or ("", None)
        b_thr = threshold_of(bk)
        a_thr = threshold_of(ak)
        common_thr = b_thr if b_thr == a_thr else None
        row = {
            "threads": threads,
            "m": m,
            "n": n,
            "shape": f"{m}x{n}",
            "threshold_mode": mode,
            "requested_threshold": requested,
            "threshold": common_thr,
            "before_threshold": b_thr,
            "after_threshold": a_thr,
            "leaf_widths": b_lf[0] if b_lf[0] else a_lf[0],
            "leaf_count": b_lf[1] if b_lf[1] is not None else a_lf[1],
            "before_leaf_widths": b_lf[0],
            "before_leaf_count": b_lf[1],
            "after_leaf_widths": a_lf[0],
            "after_leaf_count": a_lf[1],
            "before_records": records.get(bk, 0),
            "after_records": records.get(ak, 0),
            "before_samples": b["n"],
            "before_ms": b["median"],
            "before_min_ms": b["min"],
            "before_max_ms": b["max"],
            "before_spread_pct": spread_pct(b),
            "before_residual_max": b_res,
            "after_samples": a["n"],
            "after_ms": a["median"],
            "after_min_ms": a["min"],
            "after_max_ms": a["max"],
            "after_spread_pct": spread_pct(a),
            "after_residual_max": a_res,
            "ratio_after_over_before": (a["median"] / b["median"]) if (a["median"] and b["median"]) else None,
            "after_improves_beyond_before_spread": (
                a["median"] < b["min"] if (a["median"] is not None and b["min"] is not None) else None
            ),
        }
        summary.append(row)

    # Default-threshold reference within each (threads, shape) and arm.
    by_ts = {(r["threads"], r["m"], r["n"]): r for r in summary if r["threshold_mode"] == "default"}
    for r in summary:
        ref = by_ts.get((r["threads"], r["m"], r["n"])) if r["threshold_mode"] != "default" else r
        r["default_before_ms"] = ref["before_ms"] if ref else None
        r["default_after_ms"] = ref["after_ms"] if ref else None
        r["before_over_default_before"] = (
            r["before_ms"] / ref["before_ms"] if (ref and r["before_ms"] and ref["before_ms"]) else None
        )
        r["after_over_default_after"] = (
            r["after_ms"] / ref["after_ms"] if (ref and r["after_ms"] and ref["after_ms"]) else None
        )

    if summary:
        write_tsv(OUT / "summary.tsv", summary, list(summary[0].keys()))

    prov = {}
    pp = W / "build" / "build-provenance.json"
    if pp.is_file():
        prov = json.loads(pp.read_text())
    (OUT / "summary.json").write_text(json.dumps({
        "rows": len(rows),
        "summary": summary,
        "provenance": prov,
    }, indent=2) + "\n")
    print(f"summarized {len(rows)} probe records into {len(summary)} summary cells ({OUT})")


if __name__ == "__main__":
    main()

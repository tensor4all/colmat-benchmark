#!/usr/bin/env python3
"""Harvest p378.3 colmat-rs#516 recursion_threshold sweep probe records and trace.

Reads W/probe/*.jsonl, W/trace/observed.tsv and the build/verify logs under W.
Writes rows.tsv, summary.tsv and summary.json next to this script.  No recursive
search is used on evo2; the known files are read by name.
"""
import argparse
import csv
import json
import pathlib
import re
import statistics

ROOT = pathlib.Path(__file__).resolve().parent
LABEL_RE = re.compile(
    r"p378\.3-516-(before|after)-(page_start|page_end)-(\d+)x(\d+)-t(\d+)-r(\d+)-j(\d+)"
)
SHAPES = [(38, 8), (39, 8), (34, 16), (36, 16), (39, 16), (50, 50), (64, 64), (128, 128)]
THRESHOLDS = [8, 12, 16, 24, 32]
ALIGNMENTS = ["page_start", "page_end"]


def read_probe(pdir, include_manual=False):
    rows = []
    if not pdir.is_dir():
        return rows
    pat = re.compile(
        r"p378\.3-516-(before|after)-(page_start|page_end)-(\d+)x(\d+)-t(\d+)-r(\d+)-j(\d+|manual)"
    ) if include_manual else LABEL_RE
    for p in sorted(pdir.glob("*.jsonl")):
        if not include_manual and p.name in ("rehearse.jsonl", "manual.jsonl"):
            continue
        for line in p.read_text().splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            m = pat.search(rec.get("label", ""))
            if not m:
                continue
            arm, align, mm, nn, thr, round_no, job = m.groups()
            samples = rec.get("samples_ns", [])
            rec.update({
                "arm": arm,
                "alignment": rec.get("alignment", align),
                "m": int(mm),
                "n": int(nn),
                "threshold": int(thr),
                "round": int(round_no),
                "job_id": job,
                "median_ms": rec["median_ns"] / 1e6,
                "min_ms": rec["min_ns"] / 1e6,
                "max_ms": rec["max_ns"] / 1e6,
                "samples_ms": ",".join(f"{v/1e6:.9f}" for v in samples),
            })
            rows.append(rec)
    return rows


def read_trace(path):
    out = {}
    if not path.is_file():
        return out
    with path.open(newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            key = (r["alignment"], int(r["m"]), int(r["n"]), int(r["threshold"]))
            out[key] = r
    return out


def write_tsv(path, rows, fields):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore", delimiter="\t")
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", default=str(pathlib.Path.home() / "work/p378.3-colmat516"))
    ap.add_argument("--out", default=str(ROOT))
    ap.add_argument("--include-manual", action="store_true")
    args = ap.parse_args()
    W = pathlib.Path(args.work)
    OUT = pathlib.Path(args.out)

    rows = read_probe(W / "probe", include_manual=args.include_manual)
    trace = read_trace(W / "trace/observed.tsv")

    fields = [
        "arm", "alignment", "start_mod_4096", "end_mod_4096",
        "m", "n", "threshold", "round", "job_id", "median_ms", "min_ms", "max_ms",
        "samples_ms", "residual", "isa", "leaf_widths", "leaf_widths_unique", "leaf_count", "label",
    ]
    if rows:
        for r in rows:
            r["leaf_widths"] = ",".join(map(str, r.get("leaf_widths", [])))
            r["leaf_widths_unique"] = ",".join(map(str, r.get("leaf_widths_unique", [])))
        write_tsv(OUT / "rows.tsv", rows, fields)

    # Pool all samples of the three ABBA rounds (each probe call has --reps 5).
    pooled = {}
    for r in rows:
        key = (r["alignment"], r["m"], r["n"], r["threshold"], r["arm"])
        vals = [float(v) for v in r["samples_ms"].split(",") if v]
        pooled.setdefault(key, []).extend(vals)

    # Base 460d103b at threshold 8 for each (alignment, shape).
    base8 = {}
    for (align, m, n, thr, arm), vals in pooled.items():
        if thr == 8 and arm == "before":
            base8[(align, m, n)] = stats(vals)

    summary = []
    for align in ALIGNMENTS:
        for m, n in SHAPES:
            b8 = base8.get((align, m, n))
            for thr in THRESHOLDS:
                b = stats(pooled.get((align, m, n, thr, "before"), []))
                a = stats(pooled.get((align, m, n, thr, "after"), []))
                tr = trace.get((align, m, n, thr))
                leaf = None
                if tr:
                    leaf = tr["leaf_widths"]
                else:
                    for r in rows:
                        if (
                            r["alignment"] == align
                            and r["m"] == m
                            and r["n"] == n
                            and r["threshold"] == thr
                            and r["arm"] == "after"
                        ):
                            leaf = r["leaf_widths"]
                            break
                row = {
                    "alignment": align,
                    "m": m, "n": n, "threshold": thr,
                    "start_mod_4096": int(tr["start_mod_4096"]) if tr else None,
                    "end_mod_4096": int(tr["end_mod_4096"]) if tr else None,
                    "leaf_widths": leaf,
                    "leaf_count": (len(leaf.split(",")) if leaf else None),
                    "eligible_count": (int(tr["eligible_count"]) if tr else None),
                    "before_n": b["n"], "before_ms": b["median"],
                    "before_min_ms": b["min"], "before_max_ms": b["max"],
                    "before_spread_pct": ((b["max"] - b["min"]) / b["median"] * 100.0) if b["median"] else None,
                    "after_n": a["n"], "after_ms": a["median"],
                    "after_min_ms": a["min"], "after_max_ms": a["max"],
                    "after_spread_pct": ((a["max"] - a["min"]) / a["median"] * 100.0) if a["median"] else None,
                    "ratio_after_over_before": (a["median"] / b["median"]) if (a["median"] and b["median"]) else None,
                    "after_improves_beyond_before_spread": (
                        a["median"] < b["min"] if (a["median"] is not None and b["min"] is not None) else None
                    ),
                    "special_kernel_ran_after": (
                        int(tr["kernel_ran"]) > 0 if tr else None
                    ),
                    "special_kernel_ran_count": (int(tr["kernel_ran"]) if tr else None),
                    "eligible_declined_count": (int(tr["eligible_declined"]) if tr else None),
                    "special_kernel_declined_count": (int(tr["kernel_declined"]) if tr else None),
                    "base8_ms": b8["median"] if b8 else None,
                    "before_over_base8": (b["median"] / b8["median"]) if (b["median"] and b8 and b8["median"]) else None,
                    "after_over_base8": (a["median"] / b8["median"]) if (a["median"] and b8 and b8["median"]) else None,
                    "after_vs_base8_improves_beyond_base8_spread": (
                        a["median"] < b8["min"] if (a["median"] is not None and b8 and b8["min"] is not None) else None
                    ),
                }
                summary.append(row)

    if summary:
        write_tsv(OUT / "summary.tsv", summary, list(summary[0].keys()))

    verify = {}
    for arm in ("before", "after"):
        p = W / "build" / f"verify-1t-{arm}.txt"
        if p.is_file():
            txt = p.read_text()
            verify[arm] = {
                "path": str(p),
                "ok_lines": sum(1 for l in txt.splitlines() if l.startswith("ok ")),
                "skip_lines": sum(1 for l in txt.splitlines() if l.startswith("skip ")),
                "all_within_tolerance": "all comparisons within tolerance" in txt,
            }
    prov = {}
    pp = W / "build/build-provenance.json"
    if pp.is_file():
        prov = json.loads(pp.read_text())
    (OUT / "summary.json").write_text(json.dumps({
        "rows": len(rows),
        "summary": summary,
        "verify": verify,
        "provenance": prov,
    }, indent=2) + "\n")
    print(f"harvested {len(rows)} probe rows, {len(summary)} summary cells, {len(trace)} trace cells")


if __name__ == "__main__":
    main()

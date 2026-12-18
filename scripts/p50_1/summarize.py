#!/usr/bin/env python3
"""Summarize p50.1 trsyl/trsyl3 switch measurements on evo2 into CSV and Markdown tables."""
from __future__ import annotations

import argparse
import csv
import pathlib
import statistics
import sys


def load_rows(path: pathlib.Path) -> list[dict]:
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def _float(val: str | None) -> float | None:
    if val is None or val == "":
        return None
    return float(val)


def summarize_grid(rows: list[dict]) -> list[dict]:
    """Group raw repeat rows by (dtype, order, m, n, threads) and pair unblocked/blocked/auto."""
    grouped: dict[tuple[str, str, int, int, int], dict[str, list[dict]]] = {}
    for row in rows:
        if row.get("status", "ok") != "ok":
            continue
        key = (
            row["dtype"],
            row["order"],
            int(row["m"]),
            int(row["n"]),
            int(row.get("threads_req") or row["threads"]),
        )
        note = row.get("note", "")
        grouped.setdefault(key, {}).setdefault(note, []).append(row)

    summary: list[dict] = []
    for key in sorted(grouped.keys(), key=lambda k: (k[0], k[1], k[4], k[2], k[3])):
        dtype, order, m, n, threads = key
        by_note = grouped[key]
        out: dict = {
            "dtype": dtype,
            "order": order,
            "m": m,
            "n": n,
            "min_mn": min(m, n),
            "threads": threads,
        }
        all_rows = [r for rs in by_note.values() for r in rs]
        first = all_rows[0]
        out["cpus"] = first.get("cpus", "")
        out["nproc"] = first.get("nproc", "")
        out["repo_rev"] = first.get("repo_rev", "")
        out["governor"] = first.get("governor", "")
        out["boost"] = first.get("boost", "")
        out["freq_source"] = first.get("freq_source", "")

        mhz_mins = [_float(r.get("mhz_min")) for r in all_rows]
        mhz_mins = [x for x in mhz_mins if x is not None]
        mhz_meds = [_float(r.get("mhz_median")) for r in all_rows]
        mhz_meds = [x for x in mhz_meds if x is not None]
        mhz_maxs = [_float(r.get("mhz_max")) for r in all_rows]
        mhz_maxs = [x for x in mhz_maxs if x is not None]
        verdicts = sorted({r.get("freq_verdict", "UNMEASURED") for r in all_rows})
        out["mhz_min"] = round(min(mhz_mins), 3) if mhz_mins else None
        out["mhz_median"] = round(statistics.median(mhz_meds), 3) if mhz_meds else None
        out["mhz_max"] = round(max(mhz_maxs), 3) if mhz_maxs else None
        out["freq_verdict"] = ",".join(verdicts)

        for method in ("unblocked", "blocked", "auto"):
            mrows = by_note.get(method, [])
            vals = [_float(r.get("median_ms") or r.get("best_ms") or r.get("total_ms")) for r in mrows]
            vals = [x for x in vals if x is not None]
            out[f"{method}_repeats"] = len(vals)
            out[f"{method}_median_ms"] = round(statistics.median(vals), 6) if vals else None
            out[f"{method}_min_ms"] = round(min(vals), 6) if vals else None
            out[f"{method}_max_ms"] = round(max(vals), 6) if vals else None

        u = out["unblocked_median_ms"]
        b = out["blocked_median_ms"]
        if u and b:
            ratio = b / u
            out["blocked_over_unblocked"] = round(ratio, 4)
            u_lo, u_hi = out["unblocked_min_ms"], out["unblocked_max_ms"]
            b_lo, b_hi = out["blocked_min_ms"], out["blocked_max_ms"]
            if b_hi < u_lo:
                out["winner"] = "blocked"
            elif u_hi < b_lo:
                out["winner"] = "unblocked"
            else:
                out["winner"] = "tie"
        else:
            out["blocked_over_unblocked"] = None
            out["winner"] = "incomplete"
        summary.append(out)
    return summary


def write_csv(path: pathlib.Path, rows: list[dict]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0].keys())
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def render_markdown_table(rows: list[dict]) -> str:
    lines = [
        "| m | n | min(m,n) | T | cpus | unblocked ms (min..max) | blocked ms (min..max) | auto ms | blocked/unblocked | winner | MHz min/med | verdict |",
        "|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|",
    ]
    for r in rows:
        u = f"{r['unblocked_median_ms']:.4f} ({r['unblocked_min_ms']:.4f}..{r['unblocked_max_ms']:.4f})" if r["unblocked_median_ms"] is not None else "n/a"
        b = f"{r['blocked_median_ms']:.4f} ({r['blocked_min_ms']:.4f}..{r['blocked_max_ms']:.4f})" if r["blocked_median_ms"] is not None else "n/a"
        a = f"{r['auto_median_ms']:.4f}" if r["auto_median_ms"] is not None else "n/a"
        ratio = f"{r['blocked_over_unblocked']:.3f}" if r["blocked_over_unblocked"] is not None else "n/a"
        mhz = f"{r['mhz_min']:.1f}/{r['mhz_median']:.1f}" if r["mhz_min"] is not None and r["mhz_median"] is not None else "UNMEASURED"
        lines.append(
            f"| {r['m']} | {r['n']} | {r['min_mn']} | {r['threads']} | {r['cpus']} | {u} | {b} | {a} | {ratio} | {r['winner']} | {mhz} | {r['freq_verdict']} |"
        )
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, type=pathlib.Path)
    ap.add_argument("--csv-out", required=True, type=pathlib.Path)
    ap.add_argument("--md-out", type=pathlib.Path)
    a = ap.parse_args(argv)
    rows = load_rows(a.input)
    summary = summarize_grid(rows)
    write_csv(a.csv_out, summary)
    if a.md_out:
        a.md_out.parent.mkdir(parents=True, exist_ok=True)
        a.md_out.write_text(render_markdown_table(summary) + "\n")
    print(f"summarized {len(rows)} raw rows into {len(summary)} grid cells -> {a.csv_out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

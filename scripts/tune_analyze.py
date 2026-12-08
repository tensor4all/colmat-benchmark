#!/usr/bin/env python3
"""Offline analysis for Stage 1 tuning runs (colmat-benchmark#152).

Reads saved `manifest.yaml` and `samples.jsonl` only (never re-measures), applies the
`scripts/pair_feature_arms.py` pairing rule to pick per-cell winners, detects crossovers
along every declared axis (shape `n`, team width, layout order, stride padding) and
throughput cliffs (such as the 512^3 cache-aliasing cliff), and prints the exact cells
that decided each crossover.

Usage:
    python3 scripts/tune_analyze.py <run_dir> [--baseline NAME] [--min-ratio R]
        [--cliff-ratio R] [--json out.json] [--compare <second_run_dir>]
"""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path
import statistics
import sys
from typing import Any

import yaml


def load_run(path: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    p = Path(path)
    if p.is_dir():
        manifest_path = p / "manifest.yaml"
        samples_path = p / "samples.jsonl"
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) if manifest_path.is_file() else {}
    else:
        samples_path = p
        manifest_path = p.parent / "manifest.yaml"
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) if manifest_path.is_file() else {}

    if not samples_path.is_file():
        raise FileNotFoundError(f"samples file not found: {samples_path}")
    records: list[dict[str, Any]] = []
    for lineno, line in enumerate(samples_path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"{samples_path}:{lineno}: invalid JSON: {exc}") from exc
    return manifest or {}, records


def summarize_values(values: list[float]) -> dict[str, Any]:
    med = statistics.median(values)
    lo = min(values)
    hi = max(values)
    spread = (hi - lo) / med if med > 0 else float("inf")
    return {
        "n": len(values),
        "median_ms": med,
        "min_ms": lo,
        "max_ms": hi,
        "spread": spread,
    }


def pair_compare(
    vals_a: list[float],
    vals_b: list[float],
    *,
    min_ratio: float = 1.0,
) -> dict[str, Any]:
    """Exact pairing rule from `scripts/pair_feature_arms.py`.

    Returns `verdict` in `{'b_wins', 'a_wins', 'flat'}` where:
      ratio = median(a) / median(b)  (> 1 means b is faster than a)
      b_wins iff (ratio - 1 > max(spread_a, spread_b)) and ranges do not overlap and ratio >= min_ratio
      a_wins iff (1/ratio - 1 > max(spread_a, spread_b)) and ranges do not overlap and 1/ratio >= min_ratio
    """
    sa = summarize_values(vals_a)
    sb = summarize_values(vals_b)
    mx, my = sa["median_ms"], sb["median_ms"]
    sp = max(sa["spread"], sb["spread"])
    ratio = mx / my if my > 0 else float("inf")
    overlap = not (sb["min_ms"] > sa["max_ms"] or sb["max_ms"] < sa["min_ms"])
    if ratio > 0 and (ratio - 1.0 > sp) and not overlap and ratio >= min_ratio:
        verdict = "b_wins"
    elif ratio > 0 and (1.0 / ratio - 1.0 > sp) and not overlap and (1.0 / ratio) >= min_ratio:
        verdict = "a_wins"
    else:
        verdict = "flat"
    return {
        "ratio_a_over_b": ratio,
        "spread_a": sa["spread"],
        "spread_b": sb["spread"],
        "max_spread": sp,
        "overlap": overlap,
        "verdict": verdict,
        "a": sa,
        "b": sb,
    }


def aggregate_series(
    records: list[dict[str, Any]],
    *,
    allow_single_aa: bool = False,
) -> tuple[list[float], str]:
    """Aggregate raw samples into process-set medians (`aa_index`).

    Between-process spread requires at least 2 distinct `aa_index` process sets; a single
    process set is refused unless `allow_single_aa=True` is explicitly requested.
    """
    by_aa: dict[int, list[float]] = collections.defaultdict(list)
    for rec in records:
        by_aa[int(rec.get("aa_index", 0))].append(float(rec["time_ms"]))
    if len(by_aa) >= 2:
        return [statistics.median(by_aa[k]) for k in sorted(by_aa)], "between_process_sets"
    if not allow_single_aa:
        raise ValueError(
            "between-process spread requires at least 2 process sets (aa_index); "
            "got 1 (pass --allow-within-process-spread to fall back to individual reps)"
        )
    only = next(iter(by_aa.values()))
    return list(only), "within_process_reps"


def cell_winner(
    cand_values: dict[str, list[float]],
    *,
    min_ratio: float,
) -> tuple[str, dict[str, dict[str, Any]]]:
    """A candidate wins a cell iff it beats every other valid candidate under `pair_compare`."""
    names = sorted(cand_values)
    summaries = {c: summarize_values(cand_values[c]) for c in names}
    if len(names) < 2:
        return (names[0] if names else "none"), summaries

    ranked = sorted(names, key=lambda c: summaries[c]["median_ms"])
    best = ranked[0]
    beats_all = True
    for other in ranked[1:]:
        cmp = pair_compare(cand_values[other], cand_values[best], min_ratio=min_ratio)
        if cmp["verdict"] != "b_wins":
            beats_all = False
            break
    return (best if beats_all else "flat"), summaries


def find_ordered_crossovers(
    items: list[dict[str, Any]],
    *,
    axis_field: str,
    winner_field: str = "winner",
) -> list[dict[str, Any]]:
    """Find every clear winner transition along a sorted 1D axis, retaining deciding cells."""
    ordered = sorted(items, key=lambda it: it[axis_field])
    crossovers: list[dict[str, Any]] = []
    last_decided_idx: int | None = None
    for idx, item in enumerate(ordered):
        w = item[winner_field]
        if w in ("flat", "none", None):
            continue
        if last_decided_idx is not None:
            prev = ordered[last_decided_idx]
            if prev[winner_field] != w:
                deciding = ordered[last_decided_idx : idx + 1]
                crossovers.append(
                    {
                        "from_winner": prev[winner_field],
                        "to_winner": w,
                        "from_value": prev[axis_field],
                        "to_value": item[axis_field],
                        "deciding_cells": [
                            {
                                axis_field: c[axis_field],
                                "shape": c.get("shape"),
                                "threads": c.get("threads"),
                                "winner": c[winner_field],
                                "fastest": c.get("fastest"),
                                "ratio_vs_runner_up": c.get("ratio_vs_runner_up"),
                                "medians_ms": {
                                    k: round(v["median_ms"], 6)
                                    for k, v in (c.get("candidates") or {}).items()
                                },
                                "spreads": {
                                    k: round(v["spread"], 4)
                                    for k, v in (c.get("candidates") or {}).items()
                                },
                            }
                            for c in deciding
                        ],
                    }
                )
        last_decided_idx = idx
    return crossovers


def detect_throughput_cliffs(
    square_series: dict[tuple[Any, ...], list[dict[str, Any]]],
    *,
    cliff_drop_ratio: float,
) -> list[dict[str, Any]]:
    """Flag interior square shapes whose GFLOP/s dips below both neighbors beyond spread."""
    cliffs: list[dict[str, Any]] = []
    for key, points in sorted(square_series.items()):
        pts = sorted(points, key=lambda p: p["n"])
        if len(pts) < 3:
            continue
        for i in range(1, len(pts) - 1):
            prev_p, cur_p, next_p = pts[i - 1], pts[i], pts[i + 1]
            # Convert each time sample into GFLOP/s = 2*n^3 / (ms * 1e6).
            g_prev = [2.0 * (prev_p["n"] ** 3) / (t * 1e6) for t in prev_p["values"] if t > 0]
            g_cur = [2.0 * (cur_p["n"] ** 3) / (t * 1e6) for t in cur_p["values"] if t > 0]
            g_next = [2.0 * (next_p["n"] ** 3) / (t * 1e6) for t in next_p["values"] if t > 0]
            if not (g_prev and g_cur and g_next):
                continue
            med_prev = statistics.median(g_prev)
            med_cur = statistics.median(g_cur)
            med_next = statistics.median(g_next)
            neighbor_min = min(med_prev, med_next)
            drop_ratio = neighbor_min / med_cur if med_cur > 0 else float("inf")
            non_overlap_prev = max(g_cur) < min(g_prev)
            non_overlap_next = max(g_cur) < min(g_next)
            if drop_ratio >= cliff_drop_ratio and non_overlap_prev and non_overlap_next:
                cand, order, stride_name, ld_pad, threads = key
                cliffs.append(
                    {
                        "candidate": cand,
                        "order": order,
                        "stride_name": stride_name,
                        "ld_pad": ld_pad,
                        "threads": threads,
                        "cliff_n": cur_p["n"],
                        "drop_ratio_vs_min_neighbor": round(drop_ratio, 4),
                        "deciding_cells": [
                            {
                                "n": prev_p["n"],
                                "gflops_median": round(med_prev, 3),
                                "median_ms": round(statistics.median(prev_p["values"]), 6),
                            },
                            {
                                "n": cur_p["n"],
                                "gflops_median": round(med_cur, 3),
                                "median_ms": round(statistics.median(cur_p["values"]), 6),
                            },
                            {
                                "n": next_p["n"],
                                "gflops_median": round(med_next, 3),
                                "median_ms": round(statistics.median(next_p["values"]), 6),
                            },
                        ],
                    }
                )
    return cliffs


def analyze_run(
    manifest: dict[str, Any],
    records: list[dict[str, Any]],
    *,
    baseline: str | None = None,
    min_ratio: float | None = None,
    cliff_drop_ratio: float | None = None,
    allow_single_aa: bool = False,
) -> dict[str, Any]:
    grid = manifest.get("grid") or {}
    noise_cfg = grid.get("noise_rule") or {}
    eff_min_ratio = float(min_ratio if min_ratio is not None else noise_cfg.get("min_ratio", 1.0))
    eff_cliff_ratio = float(
        cliff_drop_ratio if cliff_drop_ratio is not None else noise_cfg.get("cliff_drop_ratio", 1.15)
    )

    if baseline is None:
        for cand in grid.get("candidates") or []:
            if isinstance(cand, dict) and cand.get("baseline"):
                baseline = str(cand["name"])
                break

    # Partition records by cell key and candidate.
    cell_ok: dict[tuple[Any, ...], dict[str, list[dict[str, Any]]]] = collections.defaultdict(
        lambda: collections.defaultdict(list)
    )
    cell_dropped: dict[tuple[Any, ...], dict[str, str]] = collections.defaultdict(dict)
    all_cells: set[tuple[Any, ...]] = set()
    all_candidates: set[str] = set()

    for rec in records:
        key = (
            rec["primitive"],
            rec["dtype"],
            rec.get("group", ""),
            int(rec["m"]),
            int(rec["k"]),
            int(rec["n"]),
            rec["order"],
            rec.get("stride_name", f"pad{rec.get('ld_pad', 0)}"),
            int(rec.get("ld_pad", 0)),
            int(rec["requested_width"]),
        )
        cand = str(rec["candidate"])
        all_cells.add(key)
        all_candidates.add(cand)
        if rec.get("status") == "ok" and rec.get("verified", True) and rec.get("time_ms") is not None:
            cell_ok[key][cand].append(rec)
        else:
            cell_dropped[key][cand] = f"{rec.get('status')}: {rec.get('note', '')}".strip(": ")

    if baseline is None and all_candidates:
        baseline = sorted(all_candidates)[0]

    # Per-cell evaluation across candidate builds.
    evaluated_cells: list[dict[str, Any]] = []
    # Also keep raw aggregated series per (cell_key, cand) for stride/width/cliff analyses.
    agg_values: dict[tuple[tuple[Any, ...], str], list[float]] = {}
    spread_bases: set[str] = set()

    for key in sorted(all_cells):
        prim, dtype, group, m, k, n, order, stride_name, ld_pad, threads = key
        dropped = dict(cell_dropped.get(key) or {})
        valid_vals: dict[str, list[float]] = {}
        for cand, recs in sorted(cell_ok.get(key, {}).items()):
            if cand in dropped:
                continue
            vals, basis = aggregate_series(recs, allow_single_aa=allow_single_aa)
            spread_bases.add(basis)
            valid_vals[cand] = vals
            agg_values[(key, cand)] = vals

        winner, summaries = cell_winner(valid_vals, min_ratio=eff_min_ratio)
        ranked = sorted(summaries, key=lambda c: summaries[c]["median_ms"])
        fastest = ranked[0] if ranked else None
        ratio_vs_runner_up = None
        if len(ranked) >= 2 and summaries[ranked[0]]["median_ms"] > 0:
            ratio_vs_runner_up = round(
                summaries[ranked[1]]["median_ms"] / summaries[ranked[0]]["median_ms"], 4
            )

        pairwise_vs_baseline: dict[str, Any] = {}
        if baseline and baseline in valid_vals:
            for cand in sorted(valid_vals):
                if cand == baseline:
                    continue
                pairwise_vs_baseline[cand] = pair_compare(
                    valid_vals[baseline], valid_vals[cand], min_ratio=eff_min_ratio
                )

        evaluated_cells.append(
            {
                "primitive": prim,
                "dtype": dtype,
                "group": group,
                "shape": f"{m}x{k}x{n}",
                "m": m,
                "k": k,
                "n": n,
                "is_square": m == k == n,
                "order": order,
                "stride_name": stride_name,
                "ld_pad": ld_pad,
                "threads": threads,
                "winner": winner,
                "fastest": fastest,
                "ratio_vs_runner_up": ratio_vs_runner_up,
                "candidates": summaries,
                "dropped": dropped,
                "vs_baseline": pairwise_vs_baseline,
            }
        )

    # 1. Candidate-build crossovers along square shape `n`.
    by_n_series: dict[tuple[Any, ...], list[dict[str, Any]]] = collections.defaultdict(list)
    for cell in evaluated_cells:
        if cell["is_square"] and len(cell["candidates"]) >= 2:
            series_key = (
                cell["primitive"],
                cell["dtype"],
                cell["order"],
                cell["stride_name"],
                cell["ld_pad"],
                cell["threads"],
            )
            by_n_series[series_key].append(cell)

    shape_crossovers: list[dict[str, Any]] = []
    for skey, items in sorted(by_n_series.items()):
        prim, dtype, order, stride_name, ld_pad, threads = skey
        for xover in find_ordered_crossovers(items, axis_field="n"):
            shape_crossovers.append(
                {
                    "axis": "square_n",
                    "fixed": {
                        "primitive": prim,
                        "dtype": dtype,
                        "order": order,
                        "stride_name": stride_name,
                        "ld_pad": ld_pad,
                        "threads": threads,
                    },
                    **xover,
                }
            )

    # 2. Candidate-build crossovers along team width `threads`.
    by_t_series: dict[tuple[Any, ...], list[dict[str, Any]]] = collections.defaultdict(list)
    for cell in evaluated_cells:
        if len(cell["candidates"]) >= 2:
            series_key = (
                cell["primitive"],
                cell["dtype"],
                cell["group"],
                cell["shape"],
                cell["order"],
                cell["stride_name"],
                cell["ld_pad"],
            )
            by_t_series[series_key].append(cell)

    thread_crossovers: list[dict[str, Any]] = []
    for skey, items in sorted(by_t_series.items()):
        prim, dtype, group, shape, order, stride_name, ld_pad = skey
        for xover in find_ordered_crossovers(items, axis_field="threads"):
            thread_crossovers.append(
                {
                    "axis": "threads",
                    "fixed": {
                        "primitive": prim,
                        "dtype": dtype,
                        "group": group,
                        "shape": shape,
                        "order": order,
                        "stride_name": stride_name,
                        "ld_pad": ld_pad,
                    },
                    **xover,
                }
            )

    # 3. Order sensitivity (f vs c winner differences).
    by_order: dict[tuple[Any, ...], dict[str, dict[str, Any]]] = collections.defaultdict(dict)
    for cell in evaluated_cells:
        if len(cell["candidates"]) >= 2:
            okey = (
                cell["primitive"],
                cell["dtype"],
                cell["group"],
                cell["shape"],
                cell["stride_name"],
                cell["ld_pad"],
                cell["threads"],
            )
            by_order[okey][cell["order"]] = cell
    order_differences: list[dict[str, Any]] = []
    for okey, omap in sorted(by_order.items()):
        if "f" in omap and "c" in omap:
            wf, wc = omap["f"]["winner"], omap["c"]["winner"]
            if wf != wc and "flat" not in (wf, wc):
                prim, dtype, group, shape, stride_name, ld_pad, threads = okey
                order_differences.append(
                    {
                        "fixed": {
                            "primitive": prim,
                            "dtype": dtype,
                            "group": group,
                            "shape": shape,
                            "stride_name": stride_name,
                            "ld_pad": ld_pad,
                            "threads": threads,
                        },
                        "f_winner": wf,
                        "c_winner": wc,
                    }
                )

    # 4. Stride sensitivity: same candidate, contiguous (ld_pad=0) vs padded (ld_pad>0).
    by_stride_cand: dict[tuple[Any, ...], dict[tuple[str, int], list[float]]] = collections.defaultdict(dict)
    for (ckey, cand), vals in agg_values.items():
        prim, dtype, group, m, k, n, order, stride_name, ld_pad, threads = ckey
        skey = (cand, prim, dtype, group, m, k, n, order, threads)
        by_stride_cand[skey][(stride_name, ld_pad)] = vals

    stride_effects: list[dict[str, Any]] = []
    for skey, smap in sorted(by_stride_cand.items()):
        cand, prim, dtype, group, m, k, n, order, threads = skey
        contig = next(((sn, lp, v) for (sn, lp), v in smap.items() if lp == 0), None)
        if contig is None:
            continue
        c_name, _, c_vals = contig
        for (p_name, lp), p_vals in sorted(smap.items()):
            if lp == 0:
                continue
            cmp = pair_compare(c_vals, p_vals, min_ratio=eff_min_ratio)
            if cmp["verdict"] != "flat":
                stride_effects.append(
                    {
                        "candidate": cand,
                        "shape": f"{m}x{k}x{n}",
                        "m": m,
                        "k": k,
                        "n": n,
                        "order": order,
                        "threads": threads,
                        "contiguous": c_name,
                        "padded": p_name,
                        "ld_pad": lp,
                        "winner": p_name if cmp["verdict"] == "b_wins" else c_name,
                        "ratio_contig_over_padded": round(cmp["ratio_a_over_b"], 4),
                        "contiguous_median_ms": round(cmp["a"]["median_ms"], 6),
                        "padded_median_ms": round(cmp["b"]["median_ms"], 6),
                    }
                )

    # 5. Forced-width crossovers per candidate build along square `n` (1T vs 2T vs 4T vs 8T).
    by_width_cell: dict[tuple[Any, ...], dict[str, list[float]]] = collections.defaultdict(dict)
    for (ckey, cand), vals in agg_values.items():
        prim, dtype, group, m, k, n, order, stride_name, ld_pad, threads = ckey
        if m == k == n:
            wkey = (cand, prim, dtype, order, stride_name, ld_pad, n)
            by_width_cell[wkey][f"{threads}T"] = vals

    width_series: dict[tuple[Any, ...], list[dict[str, Any]]] = collections.defaultdict(list)
    for wkey, wvals in sorted(by_width_cell.items()):
        if len(wvals) < 2:
            continue
        cand, prim, dtype, order, stride_name, ld_pad, n = wkey
        winner, summaries = cell_winner(wvals, min_ratio=eff_min_ratio)
        ranked = sorted(summaries, key=lambda c: summaries[c]["median_ms"])
        ratio_ru = (
            round(summaries[ranked[1]]["median_ms"] / summaries[ranked[0]]["median_ms"], 4)
            if len(ranked) >= 2 and summaries[ranked[0]]["median_ms"] > 0
            else None
        )
        width_series[(cand, prim, dtype, order, stride_name, ld_pad)].append(
            {
                "n": n,
                "shape": f"{n}x{n}x{n}",
                "winner": winner,
                "fastest": ranked[0],
                "ratio_vs_runner_up": ratio_ru,
                "candidates": summaries,
            }
        )

    width_crossovers: list[dict[str, Any]] = []
    for skey, items in sorted(width_series.items()):
        cand, prim, dtype, order, stride_name, ld_pad = skey
        for xover in find_ordered_crossovers(items, axis_field="n"):
            width_crossovers.append(
                {
                    "axis": "forced_width_over_square_n",
                    "fixed": {
                        "candidate": cand,
                        "primitive": prim,
                        "dtype": dtype,
                        "order": order,
                        "stride_name": stride_name,
                        "ld_pad": ld_pad,
                    },
                    **xover,
                }
            )

    # 6. Throughput cliffs along square `n`.
    sq_points: dict[tuple[Any, ...], list[dict[str, Any]]] = collections.defaultdict(list)
    for (ckey, cand), vals in agg_values.items():
        prim, dtype, group, m, k, n, order, stride_name, ld_pad, threads = ckey
        if prim == "gemm" and m == k == n:
            sq_points[(cand, order, stride_name, ld_pad, threads)].append({"n": n, "values": vals})
    throughput_cliffs = detect_throughput_cliffs(sq_points, cliff_drop_ratio=eff_cliff_ratio)

    return {
        "schema_version": 1,
        "run_id": manifest.get("run_id"),
        "grid_id": grid.get("id"),
        "profile": manifest.get("profile"),
        "baseline": baseline,
        "noise_rule": {
            "method": "pair_feature_arms",
            "min_ratio": eff_min_ratio,
            "cliff_drop_ratio": eff_cliff_ratio,
            "spread_basis": sorted(spread_bases),
        },
        "summary": {
            "total_cells": len(evaluated_cells),
            "candidates": sorted(all_candidates),
            "dropped_cells_total": sum(len(c["dropped"]) for c in evaluated_cells),
            "shape_crossovers": len(shape_crossovers),
            "thread_crossovers": len(thread_crossovers),
            "width_crossovers": len(width_crossovers),
            "stride_effects": len(stride_effects),
            "throughput_cliffs": len(throughput_cliffs),
        },
        "cells": evaluated_cells,
        "crossovers": {
            "square_n": shape_crossovers,
            "threads": thread_crossovers,
            "forced_width": width_crossovers,
            "order_differences": order_differences,
        },
        "stride_effects": stride_effects,
        "throughput_cliffs": throughput_cliffs,
    }


def compare_reproducibility(first: dict[str, Any], second: dict[str, Any]) -> dict[str, Any]:
    """Check whether a second run finds every crossover within the band observed in the first."""
    def index_xovers(report: dict[str, Any]) -> dict[tuple[Any, ...], list[dict[str, Any]]]:
        idx: dict[tuple[Any, ...], list[dict[str, Any]]] = collections.defaultdict(list)
        for bucket in ("square_n", "threads", "forced_width"):
            for x in report["crossovers"][bucket]:
                key = (
                    bucket,
                    tuple(sorted(x["fixed"].items())),
                    x["from_winner"],
                    x["to_winner"],
                )
                idx[key].append(x)
        return idx

    i1 = index_xovers(first)
    i2 = index_xovers(second)
    checks: list[dict[str, Any]] = []
    all_reproduced = True
    for key in sorted(set(i1) | set(i2)):
        bucket, fixed_items, fw, tw = key
        l1, l2 = i1.get(key, []), i2.get(key, [])
        if not l1 or not l2:
            all_reproduced = False
            checks.append(
                {
                    "bucket": bucket,
                    "fixed": dict(fixed_items),
                    "transition": f"{fw} -> {tw}",
                    "reproduced": False,
                    "reason": "missing in second run" if l1 else "only in second run",
                }
            )
            continue
        x1, x2 = l1[0], l2[0]
        # Intervals [from_value, to_value] overlap or touch => crossover sits in the same spread band.
        lo1, hi1 = x1["from_value"], x1["to_value"]
        lo2, hi2 = x2["from_value"], x2["to_value"]
        overlaps = not (hi2 < lo1 or hi1 < lo2)
        if not overlaps:
            all_reproduced = False
        checks.append(
            {
                "bucket": bucket,
                "fixed": dict(fixed_items),
                "transition": f"{fw} -> {tw}",
                "first_band": [lo1, hi1],
                "second_band": [lo2, hi2],
                "reproduced": overlaps,
                "reason": "bands overlap" if overlaps else "crossover shifted outside first run's band",
            }
        )
    return {
        "first_run": first.get("run_id"),
        "second_run": second.get("run_id"),
        "all_reproduced": all_reproduced,
        "checks": checks,
    }


def format_report(report: dict[str, Any], comparison: dict[str, Any] | None = None) -> str:
    lines: list[str] = []
    s = report["summary"]
    lines.append(
        f"Tuning analysis: grid={report.get('grid_id')} run={report.get('run_id')} "
        f"profile={report.get('profile')} baseline={report.get('baseline')}"
    )
    lines.append(
        f"Cells: {s['total_cells']}  candidates: {', '.join(s['candidates'])}  "
        f"dropped: {s['dropped_cells_total']}  rule: {report['noise_rule']['method']} "
        f"(min_ratio={report['noise_rule']['min_ratio']}, "
        f"spread={','.join(report['noise_rule']['spread_basis']) or 'none'})"
    )

    dropped_rows = [c for c in report["cells"] if c["dropped"]]
    if dropped_rows:
        lines.append("\nDropped candidates (failed correctness or run):")
        for c in dropped_rows:
            for cname, reason in sorted(c["dropped"].items()):
                lines.append(
                    f"  {cname} {c['shape']} {c['order']} {c['stride_name']} {c['threads']}T: {reason}"
                )

    lines.append("\nPer-cell winners:")
    lines.append(
        f"  {'group':14} {'shape':14} {'ord':3} {'stride':10} {'T':>3}  {'winner':22} {'ratio':>7}  medians(ms)"
    )
    for c in report["cells"]:
        med_str = ", ".join(
            f"{k}={v['median_ms']:.4g}±{v['spread']*100:.1f}%"
            for k, v in sorted(c["candidates"].items())
        )
        r_str = f"{c['ratio_vs_runner_up']:.3f}x" if c["ratio_vs_runner_up"] is not None else "-"
        lines.append(
            f"  {c['group']:14} {c['shape']:14} {c['order']:3} {c['stride_name']:10} "
            f"{c['threads']:3}  {c['winner']:22} {r_str:>7}  {med_str}"
        )

    def fmt_xover_section(title: str, items: list[dict[str, Any]], axis_label: str) -> None:
        lines.append(f"\n{title} ({len(items)}):")
        if not items:
            lines.append("  (none)")
            return
        for x in items:
            fixed = ", ".join(f"{k}={v}" for k, v in sorted(x["fixed"].items()))
            lines.append(
                f"  [{fixed}] {x['from_winner']} -> {x['to_winner']} "
                f"between {axis_label}={x['from_value']} and {axis_label}={x['to_value']}"
            )
            for dc in x["deciding_cells"]:
                meds = ", ".join(f"{k}={v:.4g}ms" for k, v in sorted(dc["medians_ms"].items()))
                lines.append(
                    f"    deciding {axis_label}={dc.get(axis_label)} winner={dc['winner']} ({meds})"
                )

    fmt_xover_section("Crossovers along square n (candidate builds)", report["crossovers"]["square_n"], "n")
    fmt_xover_section("Crossovers along team width (candidate builds)", report["crossovers"]["threads"], "threads")
    fmt_xover_section("Crossovers along square n (forced team widths)", report["crossovers"]["forced_width"], "n")

    lines.append(f"\nStride sensitivity (contiguous vs padded, {len(report['stride_effects'])}):")
    if not report["stride_effects"]:
        lines.append("  (none)")
    else:
        for se in report["stride_effects"]:
            lines.append(
                f"  {se['candidate']} {se['shape']} {se['order']} {se['threads']}T: "
                f"{se['winner']} wins ({se['contiguous']}={se['contiguous_median_ms']:.4g}ms vs "
                f"{se['padded']}={se['padded_median_ms']:.4g}ms, ratio={se['ratio_contig_over_padded']:.3f}x)"
            )

    lines.append(f"\nThroughput cliffs ({len(report['throughput_cliffs'])}):")
    if not report["throughput_cliffs"]:
        lines.append("  (none)")
    else:
        for cl in report["throughput_cliffs"]:
            cells_desc = " -> ".join(
                f"n={dc['n']}:{dc['gflops_median']:.1f}GF/s" for dc in cl["deciding_cells"]
            )
            lines.append(
                f"  {cl['candidate']} {cl['order']} {cl['stride_name']} {cl['threads']}T "
                f"cliff at n={cl['cliff_n']} (drop {cl['drop_ratio_vs_min_neighbor']:.2f}x): {cells_desc}"
            )

    if comparison is not None:
        lines.append(
            f"\nReproducibility check ({comparison['first_run']} vs {comparison['second_run']}): "
            f"{'PASS' if comparison['all_reproduced'] else 'DIFF'}"
        )
        for ch in comparison["checks"]:
            band = (
                f"{ch.get('first_band')} vs {ch.get('second_band')}"
                if "first_band" in ch
                else ch["reason"]
            )
            lines.append(
                f"  [{'OK' if ch['reproduced'] else 'FAIL'}] {ch['bucket']} {ch['fixed']} "
                f"{ch['transition']}: {band} ({ch['reason']})"
            )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("run", type=Path, help="Saved tuning run directory (or samples.jsonl)")
    ap.add_argument("--baseline", default=None, help="Baseline candidate name")
    ap.add_argument("--min-ratio", type=float, default=None, help="Override minimum ratio floor (>= 1.0)")
    ap.add_argument("--cliff-ratio", type=float, default=None, help="Override throughput cliff drop ratio")
    ap.add_argument("--compare", type=Path, default=None, help="Second saved run directory for reproducibility check")
    ap.add_argument("--strict-compare", action="store_true", help="Exit 1 if --compare finds shifted/missing crossovers")
    ap.add_argument("--json", type=Path, default=None, help="Write structured JSON report to this path")
    ap.add_argument(
        "--allow-within-process-spread",
        action="store_true",
        help="Allow falling back to individual reps when only 1 aa_index process set exists",
    )
    args = ap.parse_args(argv)

    try:
        m1, r1 = load_run(args.run)
        report = analyze_run(
            m1,
            r1,
            baseline=args.baseline,
            min_ratio=args.min_ratio,
            cliff_drop_ratio=args.cliff_ratio,
            allow_single_aa=args.allow_within_process_spread,
        )
        comparison = None
        if args.compare is not None:
            m2, r2 = load_run(args.compare)
            report2 = analyze_run(
                m2,
                r2,
                baseline=args.baseline,
                min_ratio=args.min_ratio,
                cliff_drop_ratio=args.cliff_ratio,
                allow_single_aa=args.allow_within_process_spread,
            )
            comparison = compare_reproducibility(report, report2)
            report["reproducibility"] = comparison
    except (OSError, ValueError, KeyError, yaml.YAMLError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(format_report(report, comparison), end="")
    if args.json is not None:
        args.json.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.strict_compare and comparison is not None and not comparison["all_reproduced"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

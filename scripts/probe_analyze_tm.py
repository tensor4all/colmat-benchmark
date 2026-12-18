#!/usr/bin/env python3
"""Read-only analyzer for probe classes T1, T1c, T2, T3, T4p (#269) and M (#271).

Reads validated `colmat-probe/1` JSONL files (and legacy `colmat-tune/1` runs via
`scripts/probe_record.py`), applies the repository's `pair_feature_arms_v1` rule
(`scripts/tune_analyze.py`), and produces reproducible text + JSON reports for the
Done-when criteria of #269 and #271:

  - `t1-sync`      : T1 team sync overhead (create, empty_dispatch, barrier) per width & L3 domain
  - `t1c-paired`   : T1c paired before/after comparison (e.g. threadteam-rs#102 vs #114)
  - `t2-crossover` : T2 tile_grid vs job_grid crossover finder + TILED_CEILING (480^3/512^3)
  - `t3-regret`    : T3 width-choice regret ratio (cost-model width vs forced-width best)
  - `t4p-policy`   : T4p Close vs Spread vs Auto width-aware placement boundary
  - `m-state`      : M member vector state (colmat-rs#238), first call, and per-process spread
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import pathlib
import statistics
import sys
from typing import Any

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_grid  # noqa: E402
import probe_record  # noqa: E402
import tune_analyze  # noqa: E402


class ProbeAnalysisError(ValueError):
    """Raised when input probe records fail validation or required fields are missing."""


def _fmt_ns(ns: float | None) -> str:
    if ns is None or not math.isfinite(ns):
        return "-"
    if ns >= 1e6:
        return f"{ns / 1e6:.3f} ms"
    if ns >= 1e3:
        return f"{ns / 1e3:.2f} us"
    return f"{ns:.1f} ns"


def _rep_series(rec: dict[str, Any]) -> list[float]:
    timing = rec.get("timing")
    if not isinstance(timing, dict):
        raise ProbeAnalysisError("record has no timing mapping")
    reps = timing.get("rep_medians_ns")
    if isinstance(reps, list) and reps:
        return [float(x) for x in reps]
    med = timing.get("median_ns")
    if isinstance(med, (int, float)) and med > 0:
        return [float(med)]
    raise ProbeAnalysisError("record timing has neither rep_medians_ns nor positive median_ns")


def _median_ns(rec: dict[str, Any]) -> float:
    timing = rec.get("timing") or {}
    med = timing.get("median_ns")
    if isinstance(med, (int, float)) and med > 0:
        return float(med)
    return float(statistics.median(_rep_series(rec)))


def _spread(xs: list[float]) -> float | None:
    if len(xs) < 2:
        return None
    med = float(statistics.median(xs))
    if med <= 0:
        return None
    return (max(xs) - min(xs)) / med


def _target_name(rec: dict[str, Any]) -> str:
    return str(rec.get("primitive") or rec.get("driver") or "unknown")


def load_validated_records(
    path: pathlib.Path,
    *,
    expected_class: str | None = None,
    grid_path: pathlib.Path | None = None,
    probe_class_override: str | None = None,
    host_class: str | None = None,
) -> list[dict[str, Any]]:
    """Load and fail-closed validate records via `probe_record.validate_probe_path`."""
    records, errors = probe_record.validate_probe_path(
        pathlib.Path(path),
        probe_class=probe_class_override,
        host_class=host_class,
        aggregate=True,
    )
    if errors:
        raise ProbeAnalysisError(
            f"validation failed for {path} ({len(errors)} error(s)): {errors[0]}"
        )
    if grid_path is not None:
        source_schema = probe_record.detect_probe_source_schema(pathlib.Path(path))
        is_legacy = source_schema in probe_record.LEGACY_SCHEMAS
        grid = probe_grid.load_probe_grid(pathlib.Path(grid_path))
        for idx, rec in enumerate(records, 1):
            gerrs = probe_grid.check_record_against_grid(rec, grid, legacy=is_legacy)
            if gerrs:
                raise ProbeAnalysisError(
                    f"grid check failed for {path}[{idx}] against {grid_path}: {gerrs[0]}"
                )
    if expected_class is not None:
        filtered = [r for r in records if r.get("class") == expected_class]
        if not filtered:
            seen = sorted({str(r.get("class")) for r in records})
            raise ProbeAnalysisError(
                f"{path}: expected class {expected_class!r}, found {seen}"
            )
        return filtered
    return records


# x86_64 XINUSE upper-vector bitmask matching fbench/src/probe_common.rs:
# bit 2 = YMM_Hi128, bit 5 = opmask (k0-k7), bit 6 = ZMM_Hi256, bit 7 = Hi16_ZMM.
XINUSE_UPPER_MASK = (1 << 2) | (1 << 5) | (1 << 6) | (1 << 7)


def _extract_meta(rec: dict[str, Any]) -> dict[str, Any]:
    meta = rec.get("meta")
    return meta if isinstance(meta, dict) else {}


def _extract_flags(rec: dict[str, Any]) -> dict[str, Any]:
    flags = rec.get("flags")
    return flags if isinstance(flags, dict) else {}


def _extract_xinuse_state(rec: dict[str, Any]) -> tuple[int | None, bool | None]:
    """Read `(xinuse, upper_vector_dirty)` from PR #284 `flags` or legacy `meta`."""
    flags = _extract_flags(rec)
    meta = _extract_meta(rec)
    xinuse = flags.get("xinuse")
    if xinuse is None:
        xinuse = meta.get("xinuse")
    if not isinstance(xinuse, int) or isinstance(xinuse, bool):
        xinuse = None

    dirty = flags.get("upper_vector_dirty")
    if dirty is None:
        dirty = meta.get("xinuse_upper_dirty")
    if not isinstance(dirty, bool):
        dirty = bool(xinuse & XINUSE_UPPER_MASK) if xinuse is not None else None
    return xinuse, dirty


# ---------------------------------------------------------------------------
# T1: Team sync overhead per width and placement domain (#269)
# ---------------------------------------------------------------------------


def analyze_t1_sync(
    records: list[dict[str, Any]],
    *,
    base_records: list[dict[str, Any]] | None = None,
    min_sets: int = 2,
    require_non_overlapping: bool = True,
    min_ratio_margin: float = 0.0,
) -> dict[str, Any]:
    """Summarize T1 team sync overhead (`create`, `empty_dispatch`, `barrier`) per width & L3 domain."""

    def _placement_l3(rec: dict[str, Any]) -> str:
        pl = rec.get("placement")
        if isinstance(pl, dict) and pl.get("l3_domain") is not None:
            return str(pl["l3_domain"])
        return "unknown"

    def _placement_node(rec: dict[str, Any]) -> str:
        pl = rec.get("placement")
        if isinstance(pl, dict) and pl.get("node") is not None:
            return str(pl["node"])
        return "unknown"

    grouped: dict[tuple[str, int, str, str], dict[str, Any]] = {}
    for rec in records:
        if rec.get("class") != "T1":
            continue
        sync_op = str(rec.get("knob_value") or rec.get("candidate") or "")
        key = (_target_name(rec), int(rec["width_requested"]), _placement_l3(rec), sync_op)
        grouped[key] = rec

    rows: list[dict[str, Any]] = []
    by_op: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    for (prim, width, l3_domain, sync_op), rec in sorted(grouped.items()):
        reps = _rep_series(rec)
        med = _median_ns(rec)
        row = {
            "primitive": prim,
            "width_requested": width,
            "width_effective": int(rec.get("width_effective") or width),
            "l3_domain": l3_domain,
            "node": _placement_node(rec),
            "sync_op": sync_op,
            "median_ns": med,
            "spread": _spread(reps),
            "sets": len(reps),
        }
        rows.append(row)
        by_op[sync_op].append(row)

    # Detect single-L3 vs multi-L3 domain transitions per sync_op when multiple l3_domain labels exist.
    domain_jumps: list[dict[str, Any]] = []
    for sync_op, op_rows in sorted(by_op.items()):
        op_rows_sorted = sorted(op_rows, key=lambda r: r["width_requested"])
        for prev, curr in zip(op_rows_sorted, op_rows_sorted[1:]):
            if prev["l3_domain"] != curr["l3_domain"] and prev["l3_domain"] != "unknown" and curr["l3_domain"] != "unknown":
                ratio = curr["median_ns"] / prev["median_ns"] if prev["median_ns"] > 0 else math.inf
                domain_jumps.append(
                    {
                        "sync_op": sync_op,
                        "from_width": prev["width_requested"],
                        "from_l3_domain": prev["l3_domain"],
                        "from_median_ns": prev["median_ns"],
                        "to_width": curr["width_requested"],
                        "to_l3_domain": curr["l3_domain"],
                        "to_median_ns": curr["median_ns"],
                        "ratio": ratio,
                    }
                )

    paired: list[dict[str, Any]] = []
    if base_records is not None:
        base_map: dict[tuple[str, int, str, str], dict[str, Any]] = {}
        for rec in base_records:
            if rec.get("class") != "T1":
                continue
            sync_op = str(rec.get("knob_value") or rec.get("candidate") or "")
            key = (_target_name(rec), int(rec["width_requested"]), _placement_l3(rec), sync_op)
            base_map[key] = rec
        for key in sorted(set(base_map) | set(grouped)):
            prim, width, l3_domain, sync_op = key
            brec = base_map.get(key)
            crec = grouped.get(key)
            if brec is None or crec is None:
                paired.append(
                    {
                        "primitive": prim,
                        "width_requested": width,
                        "l3_domain": l3_domain,
                        "sync_op": sync_op,
                        "verdict": "unmatched",
                        "base_median_ns": _median_ns(brec) if brec else None,
                        "candidate_median_ns": _median_ns(crec) if crec else None,
                        "speedup": None,
                        "comparison": None,
                    }
                )
                continue
            cmp_res = tune_analyze.compare_pair(
                _rep_series(brec),
                _rep_series(crec),
                min_sets=min_sets,
                require_non_overlapping=require_non_overlapping,
                min_ratio_margin=min_ratio_margin,
            )
            b_med = _median_ns(brec)
            c_med = _median_ns(crec)
            speedup = b_med / c_med if c_med > 0 else math.inf
            if cmp_res["winner"] == "b":
                verdict = "improved"
            elif cmp_res["winner"] == "a":
                verdict = "regressed"
            else:
                verdict = cmp_res["verdict"]
            paired.append(
                {
                    "primitive": prim,
                    "width_requested": width,
                    "l3_domain": l3_domain,
                    "sync_op": sync_op,
                    "verdict": verdict,
                    "base_median_ns": b_med,
                    "candidate_median_ns": c_med,
                    "speedup": speedup,
                    "comparison": cmp_res,
                }
            )

    dispatch_rows = [r for r in rows if r["sync_op"] == "empty_dispatch"]
    max_dispatch = max(dispatch_rows, key=lambda r: r["median_ns"]) if dispatch_rows else None
    return {
        "analysis": "T1-team-sync",
        "summary": {
            "cells": len(rows),
            "widths": sorted({r["width_requested"] for r in rows}),
            "l3_domains": sorted({r["l3_domain"] for r in rows}),
            "domain_jumps": len(domain_jumps),
            "max_empty_dispatch_ns": max_dispatch["median_ns"] if max_dispatch else None,
            "paired_improved": sum(1 for p in paired if p["verdict"] == "improved"),
            "paired_regressed": sum(1 for p in paired if p["verdict"] == "regressed"),
        },
        "rows": rows,
        "domain_jumps": domain_jumps,
        "paired": paired,
    }


# ---------------------------------------------------------------------------
# T3: Width-choice regret ratio (#269)
# ---------------------------------------------------------------------------


def analyze_t3_regret(
    records: list[dict[str, Any]],
    *,
    cost_model_choices: dict[str, int] | None = None,
    min_sets: int = 2,
    require_non_overlapping: bool = True,
    min_ratio_margin: float = 0.0,
) -> dict[str, Any]:
    """Compute per-cell width-choice regret ratios against the forced-width best.

    For each cell `(primitive, dtype, m, n, k, layout_class, width_requested)`:
      - `best_forced_width`: width_effective (<= width_requested) with lowest median_ns.
      - `chosen_width`: lookup in `cost_model_choices` if supplied (keys:
        `"{m}x{n}x{k}:{layout_class}:{width_requested}"` or `"{m}x{n}x{k}:{width_requested}"`),
        else explicit `auto`/`cost-model` candidate if present, else `width_requested`.
      - `regret_ratio = chosen_median_ns / best_forced_median_ns` (>= 1.0).
    """
    grouped: dict[tuple[Any, ...], list[dict[str, Any]]] = collections.defaultdict(list)
    for rec in records:
        if rec.get("class") != "T3":
            continue
        key = (
            _target_name(rec),
            str(rec.get("dtype") or "f64"),
            int(rec["m"]),
            int(rec["n"]),
            int(rec["k"]),
            str(rec.get("layout_class") or "col-major"),
            int(rec["width_requested"]),
        )
        grouped[key].append(rec)

    cells: list[dict[str, Any]] = []
    by_group: dict[str, list[float]] = collections.defaultdict(list)

    for key in sorted(grouped):
        prim, dtype, m, n, k, layout_class, w_req = key
        recs = grouped[key]
        shape_group = str(recs[0].get("shape_group") or "")
        by_width: dict[int, dict[str, Any]] = {}
        explicit_auto: dict[str, Any] | None = None
        for r in recs:
            cand = str(r.get("candidate") or "")
            kv = r.get("knob_value")
            if cand in ("auto", "cost-model", "cost_model") or kv in ("auto", "cost_model"):
                explicit_auto = r
                continue
            w_eff = int(r["width_effective"])
            by_width[w_eff] = r

        if not by_width:
            continue

        ranked = sorted(by_width.items(), key=lambda kv: _median_ns(kv[1]))
        best_w, best_rec = ranked[0]
        best_med = _median_ns(best_rec)
        best_reps = _rep_series(best_rec)

        chosen_source = "width_requested"
        chosen_rec: dict[str, Any] | None = None
        chosen_w: int | None = None

        if cost_model_choices is not None:
            for lookup in (
                f"{m}x{n}x{k}:{layout_class}:{w_req}",
                f"{m}x{n}x{k}:{w_req}",
                f"{m}x{n}x{k}",
            ):
                if lookup in cost_model_choices:
                    w_pred = int(cost_model_choices[lookup])
                    if w_pred in by_width:
                        chosen_w = w_pred
                        chosen_rec = by_width[w_pred]
                        chosen_source = "cost_model_map"
                    break

        if chosen_rec is None and explicit_auto is not None:
            chosen_rec = explicit_auto
            chosen_w = int(explicit_auto["width_effective"])
            chosen_source = "auto_candidate"
        elif chosen_rec is None:
            if w_req in by_width:
                chosen_w = w_req
                chosen_rec = by_width[w_req]
            else:
                chosen_w = max(by_width)
                chosen_rec = by_width[chosen_w]
                chosen_source = "max_measured_width"

        chosen_med = _median_ns(chosen_rec)
        chosen_reps = _rep_series(chosen_rec)
        regret_ratio = chosen_med / best_med if best_med > 0 else math.inf

        if chosen_rec is best_rec:
            cmp_res = {
                "verdict": "optimal",
                "winner": None,
                "ratio": 1.0,
                "max_spread": _spread(best_reps),
                "ranges_overlap": True,
            }
            decisive_regret = False
        else:
            cmp_res = tune_analyze.compare_pair(
                chosen_reps,
                best_reps,
                min_sets=min_sets,
                require_non_overlapping=require_non_overlapping,
                min_ratio_margin=min_ratio_margin,
            )
            decisive_regret = cmp_res["winner"] == "b"

        cell = {
            "primitive": prim,
            "dtype": dtype,
            "m": m,
            "n": n,
            "k": k,
            "layout_class": layout_class,
            "shape_group": shape_group,
            "width_requested": w_req,
            "chosen_source": chosen_source,
            "chosen_width": chosen_w,
            "chosen_median_ns": chosen_med,
            "best_forced_width": best_w,
            "best_forced_median_ns": best_med,
            "regret_ratio": regret_ratio,
            "decisive_regret": decisive_regret,
            "verdict": "regret" if decisive_regret else ("optimal" if chosen_w == best_w else cmp_res["verdict"]),
            "comparison": cmp_res,
            "widths_ns": {str(w): _median_ns(r) for w, r in sorted(by_width.items())},
        }
        cells.append(cell)
        by_group[shape_group or "ungrouped"].append(regret_ratio)

    regrets = [c["regret_ratio"] for c in cells]
    decisive_cells = [c for c in cells if c["decisive_regret"]]
    worst = max(cells, key=lambda c: c["regret_ratio"]) if cells else None
    group_summary = {
        g: {
            "cells": len(vals),
            "median_regret_ratio": float(statistics.median(vals)),
            "max_regret_ratio": float(max(vals)),
        }
        for g, vals in sorted(by_group.items())
    }
    return {
        "analysis": "T3-width-choice-regret",
        "summary": {
            "cells": len(cells),
            "decisive_regret_cells": len(decisive_cells),
            "median_regret_ratio": float(statistics.median(regrets)) if regrets else None,
            "max_regret_ratio": float(max(regrets)) if regrets else None,
            "worst_cell": (
                f"{worst['m']}x{worst['n']}x{worst['k']} {worst['layout_class']} @{worst['width_requested']}T "
                f"(chosen={worst['chosen_width']}T vs best={worst['best_forced_width']}T, {worst['regret_ratio']:.3f}x)"
                if worst
                else None
            ),
            "by_shape_group": group_summary,
        },
        "cells": cells,
    }


# ---------------------------------------------------------------------------
# T2: Decomposition crossover finder + TILED_CEILING boundary (#269)
# ---------------------------------------------------------------------------


def _t2_order_family(rec: dict[str, Any]) -> str:
    """Group unpadded power-of-2 shapes (col-major-pow2) with col-major for square-N scans."""
    lc = str(rec.get("layout_class") or "col-major")
    if lc in ("col-major", "col-major-pow2"):
        return "f"
    if lc in ("row-major", "row-major-pow2"):
        return "c"
    return lc


def analyze_t2_crossover(
    records: list[dict[str, Any]],
    *,
    min_sets: int = 2,
    require_non_overlapping: bool = True,
    min_ratio_margin: float = 0.0,
) -> dict[str, Any]:
    """Compare `tile_grid` vs `job_grid` (and `depth_split`) and find crossovers automatically."""
    grouped: dict[tuple[Any, ...], dict[str, dict[str, Any]]] = collections.defaultdict(dict)
    for rec in records:
        if rec.get("class") != "T2":
            continue
        key = (
            _target_name(rec),
            str(rec.get("dtype") or "f64"),
            int(rec["m"]),
            int(rec["n"]),
            int(rec["k"]),
            _t2_order_family(rec),
            int(rec["width_requested"]),
        )
        sched = str(rec.get("knob_value") or rec.get("candidate") or "")
        grouped[key][sched] = rec

    cells: list[dict[str, Any]] = []
    sq_slices: dict[tuple[Any, ...], list[tuple[int, dict[str, Any]]]] = collections.defaultdict(list)
    ceiling_boundary: list[dict[str, Any]] = []

    for key in sorted(grouped):
        prim, dtype, m, n, k, order_fam, w_req = key
        scheds = grouped[key]
        tile_rec = scheds.get("tile_grid")
        job_rec = scheds.get("job_grid")
        depth_rec = scheds.get("depth_split")
        sample_rec = tile_rec or job_rec or depth_rec
        layout_class = str(sample_rec.get("layout_class") or "col-major") if sample_rec else order_fam

        cmp_tj = None
        winner = None
        status = "missing_arm"
        ratio_job_over_tile = None
        if tile_rec is not None and job_rec is not None:
            cmp_tj = tune_analyze.compare_pair(
                _rep_series(tile_rec),
                _rep_series(job_rec),
                min_sets=min_sets,
                require_non_overlapping=require_non_overlapping,
                min_ratio_margin=min_ratio_margin,
            )
            t_med = _median_ns(tile_rec)
            j_med = _median_ns(job_rec)
            ratio_job_over_tile = j_med / t_med if t_med > 0 else math.inf
            if cmp_tj["winner"] == "a":
                winner = "tile_grid"
                status = "win"
            elif cmp_tj["winner"] == "b":
                winner = "job_grid"
                status = "win"
            else:
                status = cmp_tj["verdict"]

        cell = {
            "primitive": prim,
            "dtype": dtype,
            "m": m,
            "n": n,
            "k": k,
            "order": order_fam,
            "layout_class": layout_class,
            "width_requested": w_req,
            "status": status,
            "winner": winner,
            "tile_grid_ns": _median_ns(tile_rec) if tile_rec else None,
            "job_grid_ns": _median_ns(job_rec) if job_rec else None,
            "depth_split_ns": _median_ns(depth_rec) if depth_rec else None,
            "job_over_tile_ratio": ratio_job_over_tile,
            "comparison_tile_vs_job": cmp_tj,
        }
        cells.append(cell)
        if m == n == k:
            sq_slices[(prim, dtype, order_fam, w_req)].append((n, cell))
            if n in (480, 512):
                ceiling_boundary.append(cell)

    crossovers: list[dict[str, Any]] = []
    for skey, pts in sorted(sq_slices.items()):
        pts.sort(key=lambda x: x[0])
        last_n: int | None = None
        last_cell: dict[str, Any] | None = None
        intervening: list[int] = []
        for n_val, cell in pts:
            if cell["status"] == "win":
                if last_cell is not None and cell["winner"] != last_cell["winner"]:
                    crossovers.append(
                        {
                            "primitive": skey[0],
                            "dtype": skey[1],
                            "order": skey[2],
                            "layout_class": skey[2],
                            "width_requested": skey[3],
                            "from_schedule": last_cell["winner"],
                            "to_schedule": cell["winner"],
                            "from_n": last_n,
                            "to_n": n_val,
                            "intervening_n": list(intervening),
                        }
                    )
                last_n = n_val
                last_cell = cell
                intervening = []
            elif last_cell is not None:
                intervening.append(n_val)

    return {
        "analysis": "T2-team-decomposition-crossover",
        "summary": {
            "cells": len(cells),
            "crossovers_found": len(crossovers),
            "ceiling_boundary_cells": len(ceiling_boundary),
        },
        "crossovers": crossovers,
        "tiled_ceiling_480_512": ceiling_boundary,
        "cells": cells,
    }


# ---------------------------------------------------------------------------
# T1c: Paired pre/post contention comparison (#269)
# ---------------------------------------------------------------------------


def analyze_t1c_paired(
    base_records: list[dict[str, Any]],
    cand_records: list[dict[str, Any]],
    *,
    min_sets: int = 2,
    require_non_overlapping: bool = True,
    min_ratio_margin: float = 0.0,
) -> dict[str, Any]:
    """Compare pre-fix (base) vs post-fix (candidate) T1c records per (width, contention_mode)."""

    def _index(recs: list[dict[str, Any]]) -> dict[tuple[str, int, str], dict[str, Any]]:
        out: dict[tuple[str, int, str], dict[str, Any]] = {}
        for r in recs:
            if r.get("class") != "T1c":
                continue
            k = (_target_name(r), int(r["width_requested"]), str(r.get("knob_value") or ""))
            out[k] = r
        return out

    base_map = _index(base_records)
    cand_map = _index(cand_records)
    all_keys = sorted(set(base_map) | set(cand_map))

    pairs: list[dict[str, Any]] = []
    for k in all_keys:
        prim, width, mode = k
        brec = base_map.get(k)
        crec = cand_map.get(k)
        if brec is None or crec is None:
            pairs.append(
                {
                    "primitive": prim,
                    "width_requested": width,
                    "contention_mode": mode,
                    "verdict": "unmatched",
                    "base_median_ns": _median_ns(brec) if brec else None,
                    "candidate_median_ns": _median_ns(crec) if crec else None,
                    "speedup": None,
                    "comparison": None,
                }
            )
            continue
        cmp_res = tune_analyze.compare_pair(
            _rep_series(brec),
            _rep_series(crec),
            min_sets=min_sets,
            require_non_overlapping=require_non_overlapping,
            min_ratio_margin=min_ratio_margin,
        )
        b_med = _median_ns(brec)
        c_med = _median_ns(crec)
        speedup = b_med / c_med if c_med > 0 else math.inf
        if cmp_res["winner"] == "b":
            verdict = "improved"
        elif cmp_res["winner"] == "a":
            verdict = "regressed"
        else:
            verdict = cmp_res["verdict"]
        b_stages = (brec.get("timing") or {}).get("stages_ns")
        c_stages = (crec.get("timing") or {}).get("stages_ns")
        pairs.append(
            {
                "primitive": prim,
                "width_requested": width,
                "contention_mode": mode,
                "spinners": _extract_flags(crec).get("spinners"),
                "verdict": verdict,
                "base_median_ns": b_med,
                "candidate_median_ns": c_med,
                "base_stages_ns": dict(b_stages) if isinstance(b_stages, dict) else None,
                "candidate_stages_ns": dict(c_stages) if isinstance(c_stages, dict) else None,
                "speedup": speedup,
                "comparison": cmp_res,
            }
        )

    return {
        "analysis": "T1c-team-contention-paired",
        "summary": {
            "matched_cells": sum(1 for p in pairs if p["verdict"] != "unmatched"),
            "improved": sum(1 for p in pairs if p["verdict"] == "improved"),
            "regressed": sum(1 for p in pairs if p["verdict"] == "regressed"),
            "flat": sum(1 for p in pairs if p["verdict"] == "flat"),
        },
        "pairs": pairs,
    }


# ---------------------------------------------------------------------------
# T4p: Placement policy boundary (#269)
# ---------------------------------------------------------------------------


def analyze_t4p_policy(
    records: list[dict[str, Any]],
    *,
    min_sets: int = 2,
    require_non_overlapping: bool = True,
    min_ratio_margin: float = 0.0,
) -> dict[str, Any]:
    """Compare Close vs Spread vs Auto placement policies and derive width-aware boundary."""
    grouped: dict[tuple[Any, ...], dict[str, dict[str, Any]]] = collections.defaultdict(dict)
    for rec in records:
        if rec.get("class") != "T4p":
            continue
        key = (
            _target_name(rec),
            str(rec.get("dtype") or "f64"),
            int(rec["m"]),
            int(rec["n"]),
            int(rec["k"]),
            str(rec.get("layout_class") or "col-major"),
            int(rec["width_requested"]),
        )
        pl = rec.get("placement") if isinstance(rec.get("placement"), dict) else {}
        policy = str(rec.get("knob_value") or pl.get("policy") or rec.get("candidate") or "").lower()
        grouped[key][policy] = rec

    cells: list[dict[str, Any]] = []
    by_shape: dict[tuple[Any, ...], list[tuple[int, dict[str, Any]]]] = collections.defaultdict(list)

    for key in sorted(grouped):
        prim, dtype, m, n, k, layout_class, w_req = key
        pols = grouped[key]
        close_rec = pols.get("close")
        spread_rec = pols.get("spread")
        auto_rec = pols.get("auto")

        cmp_cs = None
        winner = None
        status = "missing_arm"
        close_over_spread = None
        if close_rec is not None and spread_rec is not None:
            cmp_cs = tune_analyze.compare_pair(
                _rep_series(close_rec),
                _rep_series(spread_rec),
                min_sets=min_sets,
                require_non_overlapping=require_non_overlapping,
                min_ratio_margin=min_ratio_margin,
            )
            c_med = _median_ns(close_rec)
            s_med = _median_ns(spread_rec)
            close_over_spread = c_med / s_med if s_med > 0 else math.inf
            if cmp_cs["winner"] == "a":
                winner = "close"
                status = "win"
            elif cmp_cs["winner"] == "b":
                winner = "spread"
                status = "win"
            else:
                status = cmp_cs["verdict"]

        auto_regret = None
        if auto_rec is not None and (close_rec is not None or spread_rec is not None):
            best_cs = min(
                _median_ns(r) for r in (close_rec, spread_rec) if r is not None
            )
            auto_regret = _median_ns(auto_rec) / best_cs if best_cs > 0 else math.inf

        cell = {
            "primitive": prim,
            "dtype": dtype,
            "m": m,
            "n": n,
            "k": k,
            "layout_class": layout_class,
            "width_requested": w_req,
            "status": status,
            "winner": winner,
            "close_ns": _median_ns(close_rec) if close_rec else None,
            "spread_ns": _median_ns(spread_rec) if spread_rec else None,
            "auto_ns": _median_ns(auto_rec) if auto_rec else None,
            "close_over_spread_ratio": close_over_spread,
            "auto_regret_ratio": auto_regret,
            "comparison_close_vs_spread": cmp_cs,
        }
        cells.append(cell)
        by_shape[(prim, dtype, m, n, k, layout_class)].append((w_req, cell))

    boundaries: list[dict[str, Any]] = []
    for skey, pts in sorted(by_shape.items()):
        pts.sort(key=lambda x: x[0])
        last_w: int | None = None
        last_cell: dict[str, Any] | None = None
        for w_val, cell in pts:
            if cell["status"] == "win":
                if last_cell is not None and cell["winner"] != last_cell["winner"]:
                    boundaries.append(
                        {
                            "primitive": skey[0],
                            "dtype": skey[1],
                            "shape": f"{skey[2]}x{skey[3]}x{skey[4]}",
                            "layout_class": skey[5],
                            "from_policy": last_cell["winner"],
                            "to_policy": cell["winner"],
                            "from_width": last_w,
                            "to_width": w_val,
                        }
                    )
                last_w = w_val
                last_cell = cell

    return {
        "analysis": "T4p-placement-policy-boundary",
        "summary": {
            "cells": len(cells),
            "close_wins": sum(1 for c in cells if c["winner"] == "close"),
            "spread_wins": sum(1 for c in cells if c["winner"] == "spread"),
            "flat": sum(1 for c in cells if c["status"] == "flat"),
            "width_boundaries": len(boundaries),
        },
        "boundaries": boundaries,
        "cells": cells,
    }


# ---------------------------------------------------------------------------
# M: Member vector state, first call, and per-process spread (#271)
# ---------------------------------------------------------------------------


def _eval_member_state_single(
    records: list[dict[str, Any]],
    *,
    min_sets: int,
    require_non_overlapping: bool,
    min_ratio_margin: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    grouped: dict[tuple[str, int], dict[str, dict[str, Any]]] = collections.defaultdict(dict)
    for rec in records:
        if rec.get("class") != "M":
            continue
        key = (_target_name(rec), int(rec["width_requested"]))
        phase = str(rec.get("knob_value") or rec.get("candidate") or "")
        grouped[key][phase] = rec

    member_rows: list[dict[str, Any]] = []
    first_call_rows: list[dict[str, Any]] = []

    for (prim, width), phases in sorted(grouped.items()):
        clean_rec = phases.get("clean")
        leader_rec = phases.get("after_leader_gemm")
        member_rec = phases.get("after_member_gemm")
        first_rec = phases.get("first_call")

        if member_rec is not None and (clean_rec is not None or leader_rec is not None):
            ref_rec = clean_rec if clean_rec is not None else leader_rec
            assert ref_rec is not None
            cmp_mc = tune_analyze.compare_pair(
                _rep_series(ref_rec),
                _rep_series(member_rec),
                min_sets=min_sets,
                require_non_overlapping=require_non_overlapping,
                min_ratio_margin=min_ratio_margin,
            )
            m_med = _median_ns(member_rec)
            r_med = _median_ns(ref_rec)
            l_med = _median_ns(leader_rec) if leader_rec is not None else None
            member_xinuse, xinuse_dirty = _extract_xinuse_state(member_rec)
            leader_xinuse, leader_dirty = (
                _extract_xinuse_state(leader_rec) if leader_rec is not None else (None, None)
            )
            penalty_detected = (cmp_mc["winner"] == "a") or (xinuse_dirty is True)
            member_rows.append(
                {
                    "primitive": prim,
                    "width_requested": width,
                    "clean_ns": _median_ns(clean_rec) if clean_rec else None,
                    "after_leader_ns": l_med,
                    "after_member_ns": m_med,
                    "member_over_ref_ratio": m_med / r_med if r_med > 0 else math.inf,
                    "member_over_leader_ratio": (m_med / l_med) if (l_med and l_med > 0) else None,
                    "xinuse": member_xinuse,
                    "xinuse_upper_dirty": xinuse_dirty,
                    "leader_xinuse": leader_xinuse,
                    "leader_xinuse_upper_dirty": leader_dirty,
                    "penalty_detected": penalty_detected,
                    "verdict": "penalty" if penalty_detected else "clean",
                    "comparison_ref_vs_member": cmp_mc,
                }
            )

        if first_rec is not None and clean_rec is not None:
            cmp_fc = tune_analyze.compare_pair(
                _rep_series(clean_rec),
                _rep_series(first_rec),
                min_sets=min_sets,
                require_non_overlapping=require_non_overlapping,
                min_ratio_margin=min_ratio_margin,
            )
            c_med = _median_ns(clean_rec)
            f_med = _median_ns(first_rec)
            first_call_rows.append(
                {
                    "primitive": prim,
                    "width_requested": width,
                    "steady_ns": c_med,
                    "first_call_ns": f_med,
                    "overhead_ms": (f_med - c_med) / 1e6,
                    "first_over_steady_ratio": f_med / c_med if c_med > 0 else math.inf,
                    "decisive_overhead": cmp_fc["winner"] == "a",
                    "comparison_steady_vs_first": cmp_fc,
                }
            )

    return member_rows, first_call_rows


def analyze_m_state(
    records: list[dict[str, Any]],
    *,
    base_records: list[dict[str, Any]] | None = None,
    process_runs: list[tuple[str, list[dict[str, Any]]]] | None = None,
    outlier_ratio: float = 1.5,
    min_sets: int = 2,
    require_non_overlapping: bool = True,
    min_ratio_margin: float = 0.0,
) -> dict[str, Any]:
    """Analyze class-M member vector state, first-call overhead, and per-process spread."""
    member_rows, first_call_rows = _eval_member_state_single(
        records,
        min_sets=min_sets,
        require_non_overlapping=require_non_overlapping,
        min_ratio_margin=min_ratio_margin,
    )

    paired_fix: list[dict[str, Any]] = []
    if base_records is not None:
        base_member, _ = _eval_member_state_single(
            base_records,
            min_sets=min_sets,
            require_non_overlapping=require_non_overlapping,
            min_ratio_margin=min_ratio_margin,
        )
        base_idx = {(r["primitive"], r["width_requested"]): r for r in base_member}
        cand_idx = {(r["primitive"], r["width_requested"]): r for r in member_rows}
        for key in sorted(set(base_idx) | set(cand_idx)):
            b = base_idx.get(key)
            c = cand_idx.get(key)
            fixed = bool(b and c and b["penalty_detected"] and not c["penalty_detected"])
            paired_fix.append(
                {
                    "primitive": key[0],
                    "width_requested": key[1],
                    "base_penalty": b["penalty_detected"] if b else None,
                    "base_member_over_ref_ratio": b["member_over_ref_ratio"] if b else None,
                    "candidate_penalty": c["penalty_detected"] if c else None,
                    "candidate_member_over_ref_ratio": c["member_over_ref_ratio"] if c else None,
                    "penalty_eliminated": fixed,
                }
            )

    # Per-process spread across explicit process_runs (or grouped by slurm_job_id / process_id).
    proc_cells: dict[tuple[str, str, int], list[dict[str, Any]]] = collections.defaultdict(list)
    if process_runs:
        for label, precs in process_runs:
            for r in precs:
                if r.get("class") != "M":
                    continue
                ckey = (_target_name(r), str(r.get("knob_value") or ""), int(r["width_requested"]))
                proc_cells[ckey].append({"process": label, "median_ns": _median_ns(r)})
    else:
        for idx, r in enumerate(records):
            if r.get("class") != "M":
                continue
            meta = _extract_meta(r)
            proc_id = meta.get("process_id") or r.get("process_id") or r.get("slurm_job_id")
            if proc_id is None:
                continue
            ckey = (_target_name(r), str(r.get("knob_value") or ""), int(r["width_requested"]))
            proc_cells[ckey].append({"process": str(proc_id), "median_ns": _median_ns(r)})

    process_spread: list[dict[str, Any]] = []
    for (prim, phase, width), entries in sorted(proc_cells.items()):
        if len(entries) < 2:
            continue
        vals = [e["median_ns"] for e in entries]
        med = float(statistics.median(vals))
        lo, hi = min(vals), max(vals)
        rel_spread = (hi - lo) / med if med > 0 else math.inf
        outliers = [
            {
                "process": e["process"],
                "median_ns": e["median_ns"],
                "ratio_vs_median": e["median_ns"] / med if med > 0 else math.inf,
            }
            for e in entries
            if med > 0 and (e["median_ns"] / med) >= outlier_ratio
        ]
        process_spread.append(
            {
                "primitive": prim,
                "state_phase": phase,
                "width_requested": width,
                "process_count": len(entries),
                "min_ns": lo,
                "median_ns": med,
                "max_ns": hi,
                "relative_spread": rel_spread,
                "outliers": outliers,
                "per_process": entries,
            }
        )

    return {
        "analysis": "M-machine-state",
        "summary": {
            "member_state_cells": len(member_rows),
            "member_penalties_detected": sum(1 for r in member_rows if r["penalty_detected"]),
            "first_call_cells": len(first_call_rows),
            "process_spread_cells": len(process_spread),
            "paired_fix_verified": bool(paired_fix) and all(p["penalty_eliminated"] for p in paired_fix),
        },
        "member_state": member_rows,
        "first_call": first_call_rows,
        "paired_fix": paired_fix,
        "process_spread": process_spread,
    }


# ---------------------------------------------------------------------------
# Report formatting and CLI
# ---------------------------------------------------------------------------


def format_report(result: dict[str, Any]) -> str:
    kind = result.get("analysis")
    lines = [f"=== {kind} ==="]

    if kind == "T1-team-sync":
        s = result["summary"]
        lines.append(
            f"cells={s['cells']} widths={s['widths']} l3_domains={s['l3_domains']} "
            f"domain_jumps={s['domain_jumps']} max_empty_dispatch={_fmt_ns(s['max_empty_dispatch_ns'])}"
        )
        for r in result["rows"]:
            sp = f"{r['spread'] * 100:.1f}%" if r["spread"] is not None else "-"
            lines.append(
                f"  @{r['width_requested']}T l3={r['l3_domain']} {r['sync_op']}: "
                f"median={_fmt_ns(r['median_ns'])} spread={sp} (sets={r['sets']})"
            )
        for dj in result["domain_jumps"]:
            lines.append(
                f"  domain_jump [{dj['sync_op']}]: @{dj['from_width']}T (l3={dj['from_l3_domain']}, "
                f"{_fmt_ns(dj['from_median_ns'])}) -> @{dj['to_width']}T (l3={dj['to_l3_domain']}, "
                f"{_fmt_ns(dj['to_median_ns'])}) ratio={dj['ratio']:.2f}x"
            )
        for p in result["paired"]:
            sp = f"{p['speedup']:.2f}x" if p["speedup"] is not None else "-"
            lines.append(
                f"  paired @{p['width_requested']}T l3={p['l3_domain']} {p['sync_op']}: "
                f"base={_fmt_ns(p['base_median_ns'])} -> cand={_fmt_ns(p['candidate_median_ns'])} "
                f"speedup={sp} [{p['verdict']}]"
            )
    elif kind == "T3-width-choice-regret":
        s = result["summary"]
        lines.append(
            f"cells={s['cells']} decisive_regret={s['decisive_regret_cells']} "
            f"median_regret={s['median_regret_ratio']:.3f}x max_regret={s['max_regret_ratio']:.3f}x"
            if s["median_regret_ratio"] is not None
            else f"cells={s['cells']}"
        )
        if s.get("worst_cell"):
            lines.append(f"worst_cell={s['worst_cell']}")
        for c in result["cells"]:
            lines.append(
                f"  {c['m']}x{c['n']}x{c['k']} {c['layout_class']} @{c['width_requested']}T: "
                f"chosen={c['chosen_width']}T ({_fmt_ns(c['chosen_median_ns'])}) vs "
                f"best={c['best_forced_width']}T ({_fmt_ns(c['best_forced_median_ns'])}) "
                f"regret={c['regret_ratio']:.3f}x [{c['verdict']}]"
            )
    elif kind == "T2-team-decomposition-crossover":
        s = result["summary"]
        lines.append(
            f"cells={s['cells']} crossovers={s['crossovers_found']} "
            f"ceiling_480_512={s['ceiling_boundary_cells']}"
        )
        for xo in result["crossovers"]:
            lines.append(
                f"  crossover [{xo['layout_class']} @{xo['width_requested']}T]: "
                f"{xo['from_schedule']} -> {xo['to_schedule']} between n={xo['from_n']} and n={xo['to_n']}"
            )
        for c in result["tiled_ceiling_480_512"]:
            lines.append(
                f"  ceiling {c['n']}^3 {c['layout_class']} @{c['width_requested']}T: "
                f"tile_grid={_fmt_ns(c['tile_grid_ns'])} job_grid={_fmt_ns(c['job_grid_ns'])} "
                f"winner={c['winner'] or c['status']}"
            )
    elif kind == "T1c-team-contention-paired":
        s = result["summary"]
        lines.append(
            f"matched={s['matched_cells']} improved={s['improved']} "
            f"regressed={s['regressed']} flat={s['flat']}"
        )
        for p in result["pairs"]:
            sp = f"{p['speedup']:.2f}x" if p["speedup"] is not None else "-"
            stage_note = ""
            if p.get("base_stages_ns") or p.get("candidate_stages_ns"):
                stage_note = f" stages(base={p.get('base_stages_ns')}, cand={p.get('candidate_stages_ns')})"
            lines.append(
                f"  @{p['width_requested']}T {p['contention_mode']}: "
                f"base={_fmt_ns(p['base_median_ns'])} -> cand={_fmt_ns(p['candidate_median_ns'])} "
                f"speedup={sp} [{p['verdict']}]{stage_note}"
            )
    elif kind == "T4p-placement-policy-boundary":
        s = result["summary"]
        lines.append(
            f"cells={s['cells']} close_wins={s['close_wins']} spread_wins={s['spread_wins']} "
            f"flat={s['flat']} boundaries={s['width_boundaries']}"
        )
        for b in result["boundaries"]:
            lines.append(
                f"  boundary [{b['shape']} {b['layout_class']}]: "
                f"{b['from_policy']} -> {b['to_policy']} between {b['from_width']}T and {b['to_width']}T"
            )
    elif kind == "M-machine-state":
        s = result["summary"]
        lines.append(
            f"member_cells={s['member_state_cells']} penalties={s['member_penalties_detected']} "
            f"first_call_cells={s['first_call_cells']} process_spread_cells={s['process_spread_cells']} "
            f"paired_fix_verified={s['paired_fix_verified']}"
        )
        for r in result["member_state"]:
            lines.append(
                f"  member {r['primitive']} @{r['width_requested']}T: "
                f"clean={_fmt_ns(r['clean_ns'])} leader={_fmt_ns(r['after_leader_ns'])} "
                f"member={_fmt_ns(r['after_member_ns'])} ratio={r['member_over_ref_ratio']:.3f}x [{r['verdict']}]"
            )
        for r in result["first_call"]:
            lines.append(
                f"  first_call {r['primitive']} @{r['width_requested']}T: "
                f"steady={_fmt_ns(r['steady_ns'])} first={_fmt_ns(r['first_call_ns'])} "
                f"overhead={r['overhead_ms']:.3f} ms ({r['first_over_steady_ratio']:.2f}x)"
            )
        for r in result["process_spread"]:
            lines.append(
                f"  spread {r['primitive']}/{r['state_phase']} @{r['width_requested']}T "
                f"(P={r['process_count']}): min={_fmt_ns(r['min_ns'])} med={_fmt_ns(r['median_ns'])} "
                f"max={_fmt_ns(r['max_ns'])} rel_spread={r['relative_spread'] * 100:.1f}% "
                f"outliers={len(r['outliers'])}"
            )
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)

    def _add_common(p: argparse.ArgumentParser) -> None:
        p.add_argument("--grid", type=pathlib.Path, default=None, help="optional declared probe grid YAML for membership check")
        p.add_argument("--min-sets", type=int, default=2, help="minimum outer sets per candidate (default: 2)")
        p.add_argument("--min-ratio-margin", type=float, default=0.0, help="minimum ratio-1 margin (default: 0.0)")
        p.add_argument("--json", dest="json_out", type=pathlib.Path, default=None, help="write structured JSON report")

    p_t1 = sub.add_parser("t1-sync", help="T1 team sync overhead per width and L3 domain (#269)")
    p_t1.add_argument("input", type=pathlib.Path, help="T1 colmat-probe/1 JSONL path")
    p_t1.add_argument("--base", type=pathlib.Path, default=None, help="optional baseline T1 JSONL for paired comparison")
    _add_common(p_t1)

    p_t3 = sub.add_parser("t3-regret", help="T3 width-choice regret ratio analysis (#269)")
    p_t3.add_argument("input", type=pathlib.Path, help="colmat-probe/1 JSONL or legacy colmat-tune/1 run path")
    p_t3.add_argument("--cost-model-json", type=pathlib.Path, default=None, help="optional JSON map of cell -> predicted width")
    p_t3.add_argument("--host-class", default=None, help="override host_class for legacy colmat-tune/1 inputs")
    _add_common(p_t3)

    p_t2 = sub.add_parser("t2-crossover", help="T2 decomposition crossover finder + TILED_CEILING (#269)")
    p_t2.add_argument("input", type=pathlib.Path, help="T2 colmat-probe/1 JSONL path")
    _add_common(p_t2)

    p_t1c = sub.add_parser("t1c-paired", help="T1c paired pre/post contention comparison (#269)")
    p_t1c.add_argument("--base", type=pathlib.Path, required=True, help="pre-fix T1c colmat-probe/1 JSONL")
    p_t1c.add_argument("--candidate", type=pathlib.Path, required=True, help="post-fix T1c colmat-probe/1 JSONL")
    _add_common(p_t1c)

    p_t4p = sub.add_parser("t4p-policy", help="T4p Close vs Spread vs Auto boundary analysis (#269)")
    p_t4p.add_argument("input", type=pathlib.Path, help="T4p colmat-probe/1 JSONL path")
    _add_common(p_t4p)

    p_m = sub.add_parser("m-state", help="M member vector state, first call, and per-process spread (#271)")
    p_m.add_argument("input", type=pathlib.Path, help="M colmat-probe/1 JSONL path")
    p_m.add_argument("--base", type=pathlib.Path, default=None, help="optional pre-fix M colmat-probe/1 JSONL for paired check")
    p_m.add_argument("--process-run", action="append", default=[], type=pathlib.Path, help="additional per-process M JSONL file (repeatable)")
    p_m.add_argument("--outlier-ratio", type=float, default=1.5, help="process outlier threshold vs cross-process median (default: 1.5)")
    _add_common(p_m)

    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "t1-sync":
            recs = load_validated_records(args.input, expected_class="T1", grid_path=args.grid)
            base_recs = (
                load_validated_records(args.base, expected_class="T1", grid_path=args.grid)
                if args.base
                else None
            )
            res = analyze_t1_sync(
                recs,
                base_records=base_recs,
                min_sets=args.min_sets,
                min_ratio_margin=args.min_ratio_margin,
            )
        elif args.command == "t3-regret":
            recs = load_validated_records(
                args.input,
                expected_class="T3",
                grid_path=args.grid,
                probe_class_override="T3",
                host_class=args.host_class,
            )
            cm = (
                json.loads(args.cost_model_json.read_text(encoding="utf-8"))
                if args.cost_model_json
                else None
            )
            res = analyze_t3_regret(
                recs,
                cost_model_choices=cm,
                min_sets=args.min_sets,
                min_ratio_margin=args.min_ratio_margin,
            )
        elif args.command == "t2-crossover":
            recs = load_validated_records(args.input, expected_class="T2", grid_path=args.grid)
            res = analyze_t2_crossover(
                recs,
                min_sets=args.min_sets,
                min_ratio_margin=args.min_ratio_margin,
            )
        elif args.command == "t1c-paired":
            base_recs = load_validated_records(args.base, expected_class="T1c", grid_path=args.grid)
            cand_recs = load_validated_records(args.candidate, expected_class="T1c", grid_path=args.grid)
            res = analyze_t1c_paired(
                base_recs,
                cand_recs,
                min_sets=args.min_sets,
                min_ratio_margin=args.min_ratio_margin,
            )
        elif args.command == "t4p-policy":
            recs = load_validated_records(args.input, expected_class="T4p", grid_path=args.grid)
            res = analyze_t4p_policy(
                recs,
                min_sets=args.min_sets,
                min_ratio_margin=args.min_ratio_margin,
            )
        elif args.command == "m-state":
            recs = load_validated_records(args.input, expected_class="M", grid_path=args.grid)
            base_recs = (
                load_validated_records(args.base, expected_class="M", grid_path=args.grid)
                if args.base
                else None
            )
            proc_runs: list[tuple[str, list[dict[str, Any]]]] | None = None
            if args.process_run:
                proc_runs = [(args.input.name, recs)]
                for p in args.process_run:
                    proc_runs.append((p.name, load_validated_records(p, expected_class="M", grid_path=args.grid)))
            res = analyze_m_state(
                recs,
                base_records=base_recs,
                process_runs=proc_runs,
                outlier_ratio=args.outlier_ratio,
                min_sets=args.min_sets,
                min_ratio_margin=args.min_ratio_margin,
            )
        else:
            raise ProbeAnalysisError(f"unknown command {args.command!r}")
    except ProbeAnalysisError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    sys.stdout.write(format_report(res))
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

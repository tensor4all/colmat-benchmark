#!/usr/bin/env python3
"""Aggregate and verify per-cell B2 stride-sensitivity probe runs (#270/#281).

Reads per-cell Slurm output directories (1 cell = 1 exclusive Slurm job), validates every
`colmat-probe/1` record fail-closed against `probe_record.validate_probe_record` and
`probe_grid.check_record_against_grid`, verifies full grid coverage with zero missing or
duplicate `(cell, candidate)` entries, and writes:
  - `records/<grid_id>.jsonl` (combined validated records per grid)
  - `cells.csv` (one row per record, leading with full colmat pin SHA, job id and the host/guard fields)
  - `REPORT.md` (human-readable summary including aliasing ratios and per-row evidence)

Host/guard fields (`host`, `nproc`, `smt`, `governor`, `boost`, `scaling_max_freq_khz`) are reported only
when the record or its cell manifest carries them, else `not recorded`; `--require-guard` makes an absent
field fatal. Frequency mean/raw/idle fields come only from a record's own `frequency` block.
`--records-dir` re-renders `cells.csv`/`REPORT.md` from tracked records without rewriting them.
"""
from __future__ import annotations

import argparse
import csv
import json
import pathlib
import statistics
import sys
from collections import defaultdict
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_b2_stride  # noqa: E402
import probe_grid  # noqa: E402
import probe_record  # noqa: E402


def _load_jsonl(path: pathlib.Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


# Host / guard fields reported per row. Each is taken only from a field the data actually carries
# (the record's own `host` mapping first, then the cell manifest's `host` mapping); an absent field
# is reported as `not recorded`. Nothing is filled in from `host_class`, a profile name or a default.
GUARD_FIELDS: tuple[str, ...] = ("host", "nproc", "smt", "governor", "boost", "scaling_max_freq_khz")
NOT_RECORDED = "not recorded"

_GUARD_SOURCES: dict[str, tuple[tuple[str, ...], ...]] = {
    "host": (("hostname",), ("host",)),
    "nproc": (("logical_cpus",), ("nproc",)),
    "smt": (("smt_active",), ("smt",), ("smt", "active")),
    "governor": (("power", "governor"), ("governor",)),
    "boost": (("power", "cpufreq_boost"), ("cpufreq_boost",), ("boost",)),
    "scaling_max_freq_khz": (("power", "scaling_max_freq_khz"), ("scaling_max_freq_khz",)),
}


def _dig(obj: Any, path: tuple[str, ...]) -> Any:
    for key in path:
        if not isinstance(obj, dict) or key not in obj:
            return None
        obj = obj[key]
    return obj


def _extract_guard(manifest: dict[str, Any], rec: dict[str, Any]) -> dict[str, Any]:
    """Return {field: value or None} for GUARD_FIELDS from the record, then the manifest. No fallback."""
    sources = [rec.get("host"), manifest.get("host")]
    out: dict[str, Any] = {}
    for field in GUARD_FIELDS:
        val = None
        for src in sources:
            if not isinstance(src, dict):
                continue
            for path in _GUARD_SOURCES[field]:
                cand = _dig(src, path)
                if cand is not None and not isinstance(cand, (dict, list)) and str(cand) != "":
                    val = cand
                    break
            if val is not None:
                break
        out[field] = val
    return out


def _extract_freq(rec: dict[str, Any]) -> dict[str, Any]:
    """Frequency evidence for one record.

    `freq_active_peak_min_khz` is a required record field. Everything else (mean, raw min/max,
    idle-min readings) comes only from the record's own `frequency` block; when that block is absent
    those fields are None. A mean is never synthesized from the min.
    """
    freq = rec.get("frequency") if isinstance(rec.get("frequency"), dict) else None
    min_khz = rec.get("freq_active_peak_min_khz")
    if min_khz is None and freq is not None:
        min_khz = freq.get("freq_active_peak_min_khz")
    out: dict[str, Any] = {
        "has_frequency": freq is not None,
        "min_mhz": round(float(min_khz) / 1000.0, 2) if isinstance(min_khz, (int, float)) else None,
        "mean_mhz": None,
        "raw_min_khz": None,
        "raw_max_khz": None,
        "idle_min_freq_khz": None,
        "idle_min_freq_readings": None,
    }
    if freq is None:
        return out
    mean_mhz = freq.get("freq_active_peak_mean_mhz")
    if mean_mhz is None and isinstance(freq.get("rep_peaks_khz"), list) and freq["rep_peaks_khz"]:
        mean_mhz = statistics.fmean(freq["rep_peaks_khz"]) / 1000.0
    out["mean_mhz"] = round(float(mean_mhz), 2) if isinstance(mean_mhz, (int, float)) else None
    for key in ("raw_min_khz", "raw_max_khz", "idle_min_freq_khz", "idle_min_freq_readings"):
        if isinstance(freq.get(key), int) and not isinstance(freq.get(key), bool):
            out[key] = freq[key]
    return out


def _leading_dim(rec: dict[str, Any]) -> int:
    flags = rec.get("flags") or {}
    if isinstance(flags.get("ld"), int):
        return int(flags["ld"])
    order = str(flags.get("order") or "f").lower()
    pad = int(flags.get("ld_pad", rec.get("knob_value", 0)))
    base = int(rec["n"]) if order in ("c", "row", "row-major") else int(rec["m"])
    return base + pad


def _expected_keys(grid: dict[str, Any]) -> set[tuple[Any, ...]]:
    out: set[tuple[Any, ...]] = set()
    for cell in probe_grid.expand_probe_cells(grid):
        for cand in cell["candidates"]:
            out.add(
                (
                    cell["primitive"],
                    cell["order"],
                    cell["m"],
                    cell["n"],
                    cell["k"],
                    cand["name"],
                    cand["knob_value"],
                )
            )
    return out


def _record_key(rec: dict[str, Any]) -> tuple[Any, ...]:
    order = (rec.get("flags") or {}).get("order")
    return (
        rec.get("primitive"),
        order,
        rec.get("m"),
        rec.get("n"),
        rec.get("k"),
        rec.get("candidate"),
        rec.get("knob_value"),
    )


def aggregate_grid(
    grid_path: pathlib.Path,
    cell_dirs: list[pathlib.Path],
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    """Aggregate per-cell raw output directories (`manifest.json` + `records.jsonl`)."""
    sources: list[tuple[str, dict[str, Any], list[dict[str, Any]]]] = []
    errors: list[str] = []
    for cdir in sorted(cell_dirs):
        mpath = cdir / "manifest.json"
        rpath = cdir / "records.jsonl"
        if not mpath.is_file() or not rpath.is_file():
            errors.append(f"{cdir}: missing manifest.json or records.jsonl")
            continue
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
        if manifest.get("status") != "ok":
            errors.append(f"{cdir}: manifest status={manifest.get('status')!r} (expected 'ok')")
            continue
        if manifest.get("failed_cells"):
            errors.append(f"{cdir}: manifest has non-empty failed_cells")
            continue
        cell_recs = _load_jsonl(rpath)
        if not cell_recs:
            errors.append(f"{cdir}: records.jsonl is empty")
            continue
        sources.append((f"{cdir}/records.jsonl", manifest, cell_recs))
    return _aggregate_sources(grid_path, sources, errors)


def aggregate_tracked_records(
    grid_path: pathlib.Path,
    records_path: pathlib.Path,
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    """Aggregate an already-combined, tracked `records/<grid_id>.jsonl` (no manifest available).

    Only what the records themselves carry is reported; manifest-only fields are `not recorded`.
    """
    errors: list[str] = []
    sources: list[tuple[str, dict[str, Any], list[dict[str, Any]]]] = []
    if not records_path.is_file():
        errors.append(f"{records_path}: missing")
    else:
        recs = _load_jsonl(records_path)
        if not recs:
            errors.append(f"{records_path}: empty")
        else:
            sources.append((str(records_path), {}, recs))
    return _aggregate_sources(grid_path, sources, errors)


def _aggregate_sources(
    grid_path: pathlib.Path,
    sources: list[tuple[str, dict[str, Any], list[dict[str, Any]]]],
    errors: list[str],
) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    grid = probe_grid.load_probe_grid(grid_path)
    expected = _expected_keys(grid)
    seen: dict[tuple[Any, ...], str] = {}
    records: list[dict[str, Any]] = []
    flat_rows: list[dict[str, Any]] = []

    for label, manifest, cell_recs in sources:
        for idx, rec in enumerate(cell_recs, 1):
            errs = probe_record.validate_probe_record(rec, strict_binary_sha256=True, legacy=False)
            errs.extend(probe_grid.check_record_against_grid(rec, grid, legacy=False))
            if errs:
                errors.append(f"{label}[{idx}]: " + "; ".join(errs))
                continue
            key = _record_key(rec)
            if key in seen:
                errors.append(f"{label}: duplicate key {key} (already seen in {seen[key]})")
                continue
            seen[key] = label
            records.append(rec)

            guard = _extract_guard(manifest, rec)
            fq = _extract_freq(rec)
            med_ns = float(rec["timing"]["median_ns"])
            iqr_ns = float(rec["timing"]["iqr_ns"])
            fl = probe_b2_stride.flops_for_cell(rec["primitive"], int(rec["m"]), int(rec["n"]), int(rec["k"]))
            gflops = (fl / med_ns) if med_ns > 0 else 0.0
            ld = _leading_dim(rec)
            row: dict[str, Any] = {
                "rev": rec["revisions"]["colmat"],
                "harness_rev": rec["revisions"]["harness"],
                "grid_id": grid["id"],
                "job_id": str(rec["slurm_job_id"]),
            }
            for field in GUARD_FIELDS:
                row[field] = NOT_RECORDED if guard[field] is None else str(guard[field])
            row.update(
                {
                    "host_class": rec["host_class"],
                    "observed_cpus": str((rec.get("placement") or {}).get("cpus") or ""),
                    "placement_mode": str((rec.get("placement") or {}).get("mode") or "")
                    + ("+pinning-skipped" if (rec.get("placement") or {}).get("pinning") == "skipped" else ""),
                    "frequency_block": "yes" if fq["has_frequency"] else "no",
                    "freq_active_peak_min_mhz": f"{fq['min_mhz']:.2f}" if fq["min_mhz"] is not None else "",
                    "freq_active_peak_mean_mhz": f"{fq['mean_mhz']:.2f}" if fq["mean_mhz"] is not None else "",
                    "raw_min_khz": fq["raw_min_khz"] if fq["raw_min_khz"] is not None else "",
                    "raw_max_khz": fq["raw_max_khz"] if fq["raw_max_khz"] is not None else "",
                    "idle_min_freq_khz": fq["idle_min_freq_khz"] if fq["idle_min_freq_khz"] is not None else "",
                    "idle_min_freq_readings": (
                        fq["idle_min_freq_readings"] if fq["idle_min_freq_readings"] is not None else ""
                    ),
                    "primitive": rec["primitive"],
                    "order": (rec.get("flags") or {}).get("order") or "",
                    "shape": f"{rec['m']}x{rec['n']}x{rec['k']}",
                    "candidate": rec["candidate"],
                    "ld_pad": int(rec["knob_value"]),
                    "ld": ld,
                    "layout_class": rec["layout_class"],
                    "median_ns": f"{med_ns:.1f}",
                    "gflops": f"{gflops:.2f}",
                    "iqr_ns": f"{iqr_ns:.1f}",
                    "samples": int(rec["timing"]["sample_count"]),
                    "binary_sha256": rec["binary_sha256"],
                    "status": rec.get("status", "ok"),
                }
            )
            flat_rows.append(row)

    missing = expected - set(seen.keys())
    if missing:
        errors.append(f"grid {grid['id']}: missing {len(missing)} expected record(s): {sorted(missing)[:5]}")
    extra = set(seen.keys()) - expected
    if extra:
        errors.append(f"grid {grid['id']}: unexpected {len(extra)} record(s): {sorted(extra)[:5]}")
    if errors:
        raise RuntimeError("B2 aggregation failed:\n  " + "\n  ".join(errors))

    flat_rows.sort(
        key=lambda r: (
            r["grid_id"],
            r["primitive"],
            r["order"],
            tuple(int(x) for x in r["shape"].split("x")),
            int(r["ld"]),
            r["candidate"],
        )
    )
    records.sort(
        key=lambda r: (
            r["primitive"],
            (r.get("flags") or {}).get("order") or "",
            int(r["m"]),
            int(r["n"]),
            int(r["k"]),
            _leading_dim(r),
            r["candidate"],
        )
    )
    return grid, records, flat_rows


def _guard_summary(all_rows: list[dict[str, Any]]) -> list[str]:
    """One line per guard field: the distinct recorded values and how many rows carry the field."""
    total = len(all_rows)
    out: list[str] = []
    for field in GUARD_FIELDS:
        vals = sorted({r[field] for r in all_rows if r[field] != NOT_RECORDED})
        n = sum(1 for r in all_rows if r[field] != NOT_RECORDED)
        if n == 0:
            out.append(f"  - `{field}`: not recorded (0/{total} rows)")
        else:
            shown = ", ".join(f"`{v}`" for v in vals)
            out.append(f"  - `{field}`: {shown} ({n}/{total} rows)" + ("" if n == total else f"; not recorded in {total - n}"))
    return out


def missing_guard_fields(all_rows: list[dict[str, Any]], required: list[str]) -> list[str]:
    """Errors for every required guard field that some row does not carry."""
    errs: list[str] = []
    for field in required:
        jobs = sorted({r["job_id"] for r in all_rows if r[field] == NOT_RECORDED}, key=lambda j: (len(j), j))
        if jobs:
            errs.append(f"guard field {field!r} not recorded for job(s) {', '.join(jobs)}")
    return errs


def frequency_coverage(all_rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Per-job frequency evidence. Every record of a job carries the same job-level `frequency`
    block, so totals are taken once per job, never summed over records."""
    per_job: dict[str, dict[str, Any]] = {}
    without: set[str] = set()
    for r in all_rows:
        if r["frequency_block"] != "yes":
            without.add(r["job_id"])
            continue
        per_job.setdefault(r["job_id"], r)
    key = lambda j: (len(j), j)  # noqa: E731
    idle_total = sum(
        int(r["idle_min_freq_readings"]) for r in per_job.values() if str(r["idle_min_freq_readings"]).isdigit()
    )
    raw_max = [int(r["raw_max_khz"]) for r in per_job.values() if str(r["raw_max_khz"]).isdigit()]
    return {
        "jobs_with": sorted(per_job, key=key),
        "jobs_without": sorted(without - set(per_job), key=key),
        "rows_with": sum(1 for r in all_rows if r["frequency_block"] == "yes"),
        "idle_total": idle_total,
        "raw_max_khz": max(raw_max) if raw_max else None,
        "idle_min_freq_khz": sorted(
            {int(r["idle_min_freq_khz"]) for r in per_job.values() if str(r["idle_min_freq_khz"]).isdigit()}
        ),
    }


def _render_report(
    grids_data: list[tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]],
    *,
    raw_source: str,
    build_job_id: str | None = None,
) -> str:
    all_rows = [r for _, _, rows in grids_data for r in rows]
    colmat_revs = sorted({r["rev"] for r in all_rows})
    harness_revs = sorted({r["harness_rev"] for r in all_rows})
    host_classes = sorted({r["host_class"] for r in all_rows})
    jobs = sorted({int(r["job_id"]) for r in all_rows})
    min_mhz_vals = [float(r["freq_active_peak_min_mhz"]) for r in all_rows if r["freq_active_peak_min_mhz"]]
    cov = frequency_coverage(all_rows)

    lines: list[str] = [
        "# B2 Stride Sensitivity Probes on `evo2` (2026-12-20)",
        "",
        f"- **colmat pin SHA (record `revisions.colmat`):** `{'`, `'.join(colmat_revs)}`",
        f"- **harness SHA (record `revisions.harness`):** `{'`, `'.join(harness_revs)}`",
        f"- **host_class (record field):** `{'`, `'.join(host_classes)}`",
        "- **Host / guard fields per row** (from the record's or the cell manifest's `host` mapping only; "
        "a field neither carries is `not recorded`, never filled in):",
        *_guard_summary(all_rows),
        f"- **Slurm jobs:** {len(jobs)} distinct `slurm_job_id` value(s) (`{min(jobs)}..{max(jobs)}`), one per cell; "
        "the allocation flags (e.g. `--exclusive`) are not recorded in the records"
        + (f"; prebuild Slurm job `{build_job_id}` (given to the aggregator, not in the records)" if build_job_id else ""),
        f"- **Active-core peak MHz (record `freq_active_peak_min_khz`, {len(min_mhz_vals)}/{len(all_rows)} rows):** "
        f"lowest per-cell minimum `{min(min_mhz_vals):.2f} MHz`, highest per-cell minimum `{max(min_mhz_vals):.2f} MHz` "
        "(every record passes the `2850 MHz` floor check of `probe_record.validate_probe_record`)",
    ]
    if cov["raw_max_khz"] is not None:
        lines.append(
            f"- **Highest active-core reading** (`frequency.raw_max_khz`, {len(cov['jobs_with'])} job(s) with a "
            f"`frequency` block): `{cov['raw_max_khz'] / 1000.0:.2f} MHz`"
        )
    lines.extend([f"- **Raw evidence on `evo2` (not tracked):** `{raw_source}`", ""])
    if cov["jobs_with"]:
        excluded = (
            f" Jobs without a `frequency` block ({len(cov['jobs_without'])}: "
            f"`{'`, `'.join(cov['jobs_without'])}`) record only `freq_active_peak_min_khz`; their mean, raw min/max "
            "and idle-reading counts are not recorded and are left blank in `cells.csv`, not included in this total."
            if cov["jobs_without"]
            else ""
        )
        lines.extend(
            [
                f"> **Frequency note:** `{cov['idle_total']}` sampled readings at `scaling_min_freq`"
                + (
                    " = " + ", ".join(f"`{v:,} kHz`" for v in cov["idle_min_freq_khz"]) + " (`frequency.idle_min_freq_khz`)"
                    if cov["idle_min_freq_khz"]
                    else ""
                )
                + "; counts from `frequency.idle_min_freq_readings`, taken once per job, "
                f"across the {len(cov['jobs_with'])} job(s) "
                f"whose records carry a `frequency` block ({cov['rows_with']}/{len(all_rows)} records).{excluded} "
                "Every cell verdict uses the active-core peak (`freq_active_peak_min_khz`).",
                "",
            ]
        )
    else:
        lines.extend(["> **Frequency note:** no record carries a `frequency` block; only `freq_active_peak_min_khz` is recorded.", ""])

    # Highlight colmat-rs#234 U-panel reproduction if present.
    for grid, _, rows in grids_data:
        if grid["id"] == "B2-trsm-upanel-234":
            lines.extend(["## `colmat-rs#234` U-panel `trsm_unit_lower` (`b=16`) aliasing summary", ""])
            by_order: dict[str, dict[int, dict[str, Any]]] = defaultdict(dict)
            for r in rows:
                by_order[r["order"]][int(r["ld"])] = r
            lines.extend(
                [
                    "| rev | job | order | ld=512 ns | ld=520 ns | 512/520 slowdown | ld=1024 ns | ld=1032 ns | 1024/1032 slowdown | ld=1023 ns | ld=1025 ns |",
                    "|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|",
                ]
            )
            for order in sorted(by_order):
                m = by_order[order]
                t512, t520 = float(m[512]["median_ns"]), float(m[520]["median_ns"])
                t1024, t1032 = float(m[1024]["median_ns"]), float(m[1032]["median_ns"])
                t1023, t1025 = float(m[1023]["median_ns"]), float(m[1025]["median_ns"])
                lines.append(
                    f"| `{m[512]['rev']}` | `{m[512]['job_id']}` | `{order}` | "
                    f"{t512:.1f} | {t520:.1f} | **{t512 / t520:.2f}x** | "
                    f"{t1024:.1f} | {t1032:.1f} | **{t1024 / t1032:.2f}x** | "
                    f"{t1023:.1f} | {t1025:.1f} |"
                )
            lines.append("")

    # Per-grid aliasing pairs (pad-0 vs pad-8) and full per-row tables.
    for grid, _, rows in grids_data:
        cell_jobs = sorted({int(r["job_id"]) for r in rows})
        by_cell: dict[tuple[str, str, str], dict[str, dict[str, Any]]] = defaultdict(dict)
        for r in rows:
            by_cell[(r["primitive"], r["order"], r["shape"])][r["candidate"]] = r
        paired_cells = [
            (key, cands)
            for key, cands in sorted(
                by_cell.items(),
                key=lambda kv: (kv[0][0], kv[0][1], tuple(int(x) for x in kv[0][2].split("x"))),
            )
            if "pad-0" in cands and "pad-8" in cands
        ]
        if paired_cells:
            lines.extend(
                [
                    f"## Grid `{grid['id']}` aliasing summary (`pad-0` vs `pad-8`, {len(paired_cells)} cells)",
                    "",
                    "| rev | job | primitive | order | shape | ld (pad-0) | pad-0 ns | ld (pad-8) | pad-8 ns | pad-0/pad-8 ratio |",
                    "|---|---:|---|---|---|---:|---:|---:|---:|---:|",
                ]
            )
            for (prim, order, shape), cands in paired_cells:
                r0, r8 = cands["pad-0"], cands["pad-8"]
                t0, t8 = float(r0["median_ns"]), float(r8["median_ns"])
                ratio = (t0 / t8) if t8 > 0 else 0.0
                ratio_str = f"**{ratio:.3f}x**" if ratio >= 1.05 else f"{ratio:.3f}x"
                lines.append(
                    f"| `{r0['rev']}` | `{r0['job_id']}` | `{prim}` | `{order}` | `{shape}` | "
                    f"{r0['ld']} | {t0:.1f} | {r8['ld']} | {t8:.1f} | {ratio_str} |"
                )
            lines.append("")

        lines.extend(
            [
                f"## Grid `{grid['id']}` ({len(cell_jobs)} cell jobs, {len(rows)} records)",
                "",
                "| rev | job | host | nproc | cpus | active_MHz | primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples |",
                "|---|---:|---|---:|---|---:|---|---|---|---|---:|---|---:|---:|---:|---:|",
            ]
        )
        for r in rows:
            lines.append(
                f"| `{r['rev']}` | `{r['job_id']}` | `{r['host']}` | {r['nproc']} | `{r['observed_cpus']}` | "
                f"{r['freq_active_peak_min_mhz']} | `{r['primitive']}` | `{r['order']}` | `{r['shape']}` | "
                f"`{r['candidate']}` | {r['ld']} | `{r['layout_class']}` | {r['median_ns']} | {r['gflops']} | "
                f"{r['iqr_ns']} | {r['samples']} |"
            )
        lines.append("")

    return "\n".join(lines)


CSV_FIELDS: list[str] = [
    "rev",
    "harness_rev",
    "grid_id",
    "job_id",
    *GUARD_FIELDS,
    "host_class",
    "observed_cpus",
    "placement_mode",
    "frequency_block",
    "freq_active_peak_min_mhz",
    "freq_active_peak_mean_mhz",
    "raw_min_khz",
    "raw_max_khz",
    "idle_min_freq_khz",
    "idle_min_freq_readings",
    "primitive",
    "order",
    "shape",
    "candidate",
    "ld_pad",
    "ld",
    "layout_class",
    "median_ns",
    "gflops",
    "iqr_ns",
    "samples",
    "binary_sha256",
    "status",
]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--raw-root", help="directory containing <grid_id>/<cell_dir>/ outputs (manifest + records)")
    src.add_argument(
        "--records-dir",
        help="directory containing tracked <grid_id>.jsonl records (re-render only; records are not rewritten)",
    )
    ap.add_argument("--out-dir", required=True, help="output directory for REPORT.md, cells.csv, records/")
    ap.add_argument(
        "--grid",
        action="append",
        required=True,
        help="grid YAML path (repeatable, e.g. benchmarks/probes/b2-stride/B2-stride-270.yaml)",
    )
    ap.add_argument("--raw-source", default="~/work/cb-probes-2026-12-20/raw", help="human-readable raw source path")
    ap.add_argument("--build-job-id", default=None, help="optional Slurm build job id")
    ap.add_argument(
        "--require-guard",
        default="",
        help=f"comma-separated guard fields every row must carry, or 'all' ({', '.join(GUARD_FIELDS)}); "
        "exit 1 without writing anything if any row lacks one",
    )
    args = ap.parse_args(argv)

    if args.require_guard.strip() == "all":
        required = list(GUARD_FIELDS)
    else:
        required = [x.strip() for x in args.require_guard.split(",") if x.strip()]
    unknown = [f for f in required if f not in GUARD_FIELDS]
    if unknown:
        ap.error(f"unknown --require-guard field(s) {unknown}; known: {list(GUARD_FIELDS)}")

    out_dir = pathlib.Path(args.out_dir).resolve()
    grids_data: list[tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]] = []
    all_rows: list[dict[str, Any]] = []

    for graw in args.grid:
        gpath = pathlib.Path(graw).resolve()
        grid = probe_grid.load_probe_grid(gpath)
        if args.raw_root:
            gdir = pathlib.Path(args.raw_root).resolve() / grid["id"]
            if not gdir.is_dir():
                raise SystemExit(f"ERROR: missing grid raw directory: {gdir}")
            cell_dirs = sorted(p for p in gdir.iterdir() if p.is_dir())
            g_obj, recs, rows = aggregate_grid(gpath, cell_dirs)
        else:
            rpath = pathlib.Path(args.records_dir).resolve() / f"{grid['id']}.jsonl"
            g_obj, recs, rows = aggregate_tracked_records(gpath, rpath)
        grids_data.append((g_obj, recs, rows))
        all_rows.extend(rows)

    guard_errs = missing_guard_fields(all_rows, required)
    if guard_errs:
        print("ERROR: required guard evidence missing:\n  " + "\n  ".join(guard_errs), file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    if args.raw_root:
        rec_out_dir = out_dir / "records"
        rec_out_dir.mkdir(parents=True, exist_ok=True)
        for g_obj, recs, _ in grids_data:
            (rec_out_dir / f"{g_obj['id']}.jsonl").write_text(
                "\n".join(json.dumps(r, sort_keys=True) for r in recs) + "\n",
                encoding="utf-8",
            )

    csv_path = out_dir / "cells.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
        w.writeheader()
        w.writerows(all_rows)

    report = _render_report(grids_data, raw_source=args.raw_source, build_job_id=args.build_job_id)
    (out_dir / "REPORT.md").write_text(report, encoding="utf-8")
    print(f"OK: aggregated {len(all_rows)} validated B2 record(s) across {len(grids_data)} grid(s) into {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

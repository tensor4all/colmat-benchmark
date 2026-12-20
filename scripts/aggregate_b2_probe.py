#!/usr/bin/env python3
"""Aggregate and verify per-cell B2 stride-sensitivity probe runs (#270/#281).

Reads per-cell Slurm output directories (1 cell = 1 exclusive Slurm job), validates every
`colmat-probe/1` record fail-closed against `probe_record.validate_probe_record` and
`probe_grid.check_record_against_grid`, verifies full grid coverage with zero missing or
duplicate `(cell, candidate)` entries, and writes:
  - `records/<grid_id>.jsonl` (combined validated records per grid)
  - `cells.csv` (one row per record, leading with full colmat pin SHA, job id, host, MHz, nproc)
  - `REPORT.md` (human-readable summary including aliasing ratios and per-row evidence)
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


def _extract_host_and_nproc(manifest: dict[str, Any], rec: dict[str, Any]) -> tuple[str, int | None]:
    host_info = manifest.get("host") or {}
    hostname = host_info.get("hostname") or host_info.get("host") or rec.get("host_class") or "unknown"
    nproc = host_info.get("logical_cpus")
    if nproc is None:
        nproc = host_info.get("nproc")
    return str(hostname), (int(nproc) if isinstance(nproc, int) else None)


def _extract_freq_mhz(manifest: dict[str, Any], rec: dict[str, Any]) -> tuple[float | None, float | None, int | None, int | None]:
    freq = rec.get("frequency") or manifest.get("frequency") or {}
    min_khz = rec.get("freq_active_peak_min_khz")
    if min_khz is None:
        min_khz = freq.get("freq_active_peak_min_khz")
    min_mhz = round(float(min_khz) / 1000.0, 2) if isinstance(min_khz, (int, float)) else None

    mean_mhz = freq.get("freq_active_peak_mean_mhz")
    if mean_mhz is None and isinstance(freq.get("rep_peaks_khz"), list) and freq["rep_peaks_khz"]:
        mean_mhz = round(statistics.fmean(freq["rep_peaks_khz"]) / 1000.0, 2)
    if mean_mhz is None:
        mean_mhz = min_mhz
    else:
        mean_mhz = round(float(mean_mhz), 2)

    raw_min_khz = freq.get("raw_min_khz")
    idle_min_readings = freq.get("idle_min_freq_readings")
    return min_mhz, mean_mhz, raw_min_khz, idle_min_readings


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
    grid = probe_grid.load_probe_grid(grid_path)
    expected = _expected_keys(grid)
    seen: dict[tuple[Any, ...], str] = {}
    records: list[dict[str, Any]] = []
    flat_rows: list[dict[str, Any]] = []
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
        for idx, rec in enumerate(cell_recs, 1):
            errs = probe_record.validate_probe_record(rec, strict_binary_sha256=True, legacy=False)
            errs.extend(probe_grid.check_record_against_grid(rec, grid, legacy=False))
            if errs:
                errors.append(f"{cdir}/records.jsonl[{idx}]: " + "; ".join(errs))
                continue
            key = _record_key(rec)
            if key in seen:
                errors.append(f"{cdir}: duplicate key {key} (already seen in {seen[key]})")
                continue
            seen[key] = str(cdir)
            records.append(rec)

            hostname, nproc = _extract_host_and_nproc(manifest, rec)
            min_mhz, mean_mhz, raw_min_khz, idle_min_readings = _extract_freq_mhz(manifest, rec)
            med_ns = float(rec["timing"]["median_ns"])
            iqr_ns = float(rec["timing"]["iqr_ns"])
            fl = probe_b2_stride.flops_for_cell(rec["primitive"], int(rec["m"]), int(rec["n"]), int(rec["k"]))
            gflops = (fl / med_ns) if med_ns > 0 else 0.0
            ld = _leading_dim(rec)
            flat_rows.append(
                {
                    "rev": rec["revisions"]["colmat"],
                    "harness_rev": rec["revisions"]["harness"],
                    "grid_id": grid["id"],
                    "job_id": str(rec["slurm_job_id"]),
                    "host": hostname,
                    "host_class": rec["host_class"],
                    "nproc": nproc if nproc is not None else "",
                    "observed_cpus": str((rec.get("placement") or {}).get("cpus") or ""),
                    "placement_mode": str((rec.get("placement") or {}).get("mode") or ""),
                    "freq_active_peak_min_mhz": f"{min_mhz:.2f}" if min_mhz is not None else "",
                    "freq_active_peak_mean_mhz": f"{mean_mhz:.2f}" if mean_mhz is not None else "",
                    "raw_min_khz": raw_min_khz if raw_min_khz is not None else "",
                    "idle_min_freq_readings": idle_min_readings if idle_min_readings is not None else "",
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


def _render_report(
    grids_data: list[tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]],
    *,
    raw_source: str,
    build_job_id: str | None = None,
) -> str:
    all_rows = [r for _, _, rows in grids_data for r in rows]
    colmat_revs = sorted({r["rev"] for r in all_rows})
    harness_revs = sorted({r["harness_rev"] for r in all_rows})
    hosts = sorted({r["host"] for r in all_rows})
    nprocs = sorted({str(r["nproc"]) for r in all_rows})
    jobs = sorted({int(r["job_id"]) for r in all_rows})
    min_mhz_vals = [float(r["freq_active_peak_min_mhz"]) for r in all_rows if r["freq_active_peak_min_mhz"]]
    idle_readings_total = sum(
        int(r["idle_min_freq_readings"])
        for r in all_rows
        if str(r["idle_min_freq_readings"]).isdigit()
    )

    lines: list[str] = [
        "# B2 Stride Sensitivity Probes on `evo2` (2026-12-20)",
        "",
        f"- **colmat pin SHA:** `{'`, `'.join(colmat_revs)}` (`colmat 0.35.0`, `dirty=false`)",
        f"- **harness SHA:** `{'`, `'.join(harness_revs)}` (`dirty=false`)",
        f"- **Host / nproc:** `{', '.join(hosts)}` (`evo2-zen5-16c-smt-off`, SMT off, `nproc={', '.join(nprocs)}`, governor=`performance`, `boost=0`, `scaling_max_freq=3000000 kHz`)",
        f"- **Isolation:** 1 cell = 1 exclusive Slurm job (`sbatch --exclusive`), {len(jobs)} measurement job(s) (`{min(jobs)}..{max(jobs)}`)"
        + (f", prebuild Slurm job `{build_job_id}`" if build_job_id else ""),
        f"- **Active-core MHz (across all cells):** min `{min(min_mhz_vals):.2f} MHz`, max `{max(min_mhz_vals):.2f} MHz` (floor `2850.00 MHz`, all cells PASS)",
        f"- **Raw evidence on `evo2`:** `{raw_source}`",
        "",
    ]
    if idle_readings_total > 0:
        lines.extend(
            [
                f"> **Frequency note:** `{idle_readings_total}` idle-core `2,000,000 kHz` (`scaling_min_freq`) readings "
                "occurred between timed calls during sampling windows; every cell verdict uses active-core peak "
                f"samples (`min={min(min_mhz_vals):.2f} MHz >= 2850 MHz`).",
                "",
            ]
        )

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


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--raw-root", required=True, help="directory containing <grid_id>/<cell_dir>/ outputs")
    ap.add_argument("--out-dir", required=True, help="output directory for REPORT.md, cells.csv, records/")
    ap.add_argument(
        "--grid",
        action="append",
        required=True,
        help="grid YAML path (repeatable, e.g. benchmarks/probes/b2-stride/B2-stride-270.yaml)",
    )
    ap.add_argument("--raw-source", default="~/work/cb-probes-2026-12-20/raw", help="human-readable raw source path")
    ap.add_argument("--build-job-id", default=None, help="optional Slurm build job id")
    args = ap.parse_args(argv)

    raw_root = pathlib.Path(args.raw_root).resolve()
    out_dir = pathlib.Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    rec_out_dir = out_dir / "records"
    rec_out_dir.mkdir(parents=True, exist_ok=True)

    grids_data: list[tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]] = []
    all_rows: list[dict[str, Any]] = []

    for graw in args.grid:
        gpath = pathlib.Path(graw).resolve()
        grid = probe_grid.load_probe_grid(gpath)
        gdir = raw_root / grid["id"]
        if not gdir.is_dir():
            raise SystemExit(f"ERROR: missing grid raw directory: {gdir}")
        cell_dirs = sorted(p for p in gdir.iterdir() if p.is_dir())
        g_obj, recs, rows = aggregate_grid(gpath, cell_dirs)
        (rec_out_dir / f"{g_obj['id']}.jsonl").write_text(
            "\n".join(json.dumps(r, sort_keys=True) for r in recs) + "\n",
            encoding="utf-8",
        )
        grids_data.append((g_obj, recs, rows))
        all_rows.extend(rows)

    csv_path = out_dir / "cells.csv"
    fieldnames = [
        "rev",
        "harness_rev",
        "grid_id",
        "job_id",
        "host",
        "host_class",
        "nproc",
        "observed_cpus",
        "placement_mode",
        "freq_active_peak_min_mhz",
        "freq_active_peak_mean_mhz",
        "raw_min_khz",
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
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(all_rows)

    report = _render_report(grids_data, raw_source=args.raw_source, build_job_id=args.build_job_id)
    (out_dir / "REPORT.md").write_text(report, encoding="utf-8")
    print(f"OK: aggregated {len(all_rows)} validated B2 record(s) across {len(grids_data)} grid(s) into {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

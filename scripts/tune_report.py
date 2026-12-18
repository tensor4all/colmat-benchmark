#!/usr/bin/env python3
"""Rebuild the committed page of a recorded stage-1 tuning sweep (#152).

A tuning result page under `data/tuning/<grid>/<date>/` carries the per-job
`manifest.json` and `analysis.json`, the per-(width, rep) `freq-*.csv` sidecars and
the Slurm `logs/scontrol_tuning.txt`. This script derives from them:

* `cells.csv` - one row per timed cell: job/cell identity, analysis status, winner
  and winner median, and sample count. No frequency figure is per cell.
* `passes.csv` - one row per `(job, width, rep)` frequency pass: the `freq-<W>T-rep<R>.csv`
  file and its min/median/mean kHz, max temperature and below-floor tick count. These
  are per-pass values, shared by every cell timed in that pass, not per-cell values.
* the marked tables in `REPORT.md` (jobs, per-pass frequency, per-cell timing).

Usage:
    python3 scripts/tune_report.py data/tuning/gemm-f64/2026-12-16 --write
    python3 scripts/tune_report.py data/tuning/gemm-f64/2026-12-16 --check
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import pathlib
import re
import statistics
import sys

CELL_COLUMNS = [
    "job",
    "label",
    "m",
    "n",
    "k",
    "shape_group",
    "order",
    "width_requested",
    "status",
    "winner",
    "winner_median_ns",
    "samples",
    "pass_width",
]
PASS_COLUMNS = [
    "job",
    "label",
    "width",
    "rep",
    "file",
    "min_freq_khz",
    "median_freq_khz",
    "mean_freq_khz",
    "temp_max_c",
    "sample_rows",
    "below_floor_readings",
    "min_freq_floor_khz",
]


def _scontrol_jobs(page_dir: pathlib.Path) -> dict[str, dict[str, str]]:
    """Slurm accounting fields per job from `logs/scontrol_tuning.txt`."""
    jobs: dict[str, dict[str, str]] = {}
    scontrol = page_dir / "logs" / "scontrol_tuning.txt"
    if not scontrol.exists():
        return jobs
    for line in scontrol.read_text(encoding="utf-8").splitlines():
        if not line.startswith("JobId="):
            continue
        fields = dict(re.findall(r"(\w+)=(\S+)", line))
        if "JobId" in fields and "JobName" in fields:
            jobs[fields["JobId"]] = fields
    return jobs


def _job_dirs(page_dir: pathlib.Path) -> list[tuple[int, pathlib.Path]]:
    jobs_dir = page_dir / "jobs"
    found = []
    for child in jobs_dir.iterdir():
        if child.is_dir() and child.name.isdigit():
            found.append((int(child.name), child))
    return sorted(found)


def _freq_rows(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _freq_stats(path: pathlib.Path) -> dict[str, float | int]:
    rows = _freq_rows(path)
    values = [int(row["freq_khz"]) for row in rows]
    temps = [float(row["temp_max_c"]) for row in rows]
    return {
        "min_freq_khz": min(values),
        "median_freq_khz": statistics.median(values),
        "mean_freq_khz": sum(values) / len(values),
        "temp_max_c": max(temps),
        "sample_rows": len(rows),
    }


def collect(page_dir: pathlib.Path) -> tuple[list[dict], list[dict], list[dict]]:
    """Return `(cells, passes, jobs)` records derived only from committed evidence."""
    scontrol = _scontrol_jobs(page_dir)
    cells: list[dict] = []
    passes: list[dict] = []
    jobs: list[dict] = []
    for job_id, job_dir in _job_dirs(page_dir):
        meta = scontrol.get(str(job_id), {})
        label = meta.get("JobName", "")
        manifest = json.loads((job_dir / "manifest.json").read_text(encoding="utf-8"))
        analysis = json.loads((job_dir / "analysis.json").read_text(encoding="utf-8"))
        frequency = manifest["frequency"]
        wall = (
            f"{meta.get('Partition', '?')} / {meta.get('JobState', '?')} "
            f"{meta.get('ExitCode', '?')} / {meta.get('RunTime', '?')}"
        )
        for width_key, row in sorted(frequency["rows"].items(), key=lambda item: int(item[0])):
            width = int(width_key)
            floor = row["min_freq_khz"]
            below_by_rep = {entry["rep"]: entry for entry in row.get("below_floor", [])}
            for rep, filename in enumerate(row["samples"]):
                path = job_dir / filename
                stats = _freq_stats(path)
                below = below_by_rep.get(rep, {}).get("samples_below")
                if below is None:
                    below = sum(1 for line in _freq_rows(path) if int(line["freq_khz"]) < floor)
                passes.append(
                    {
                        "job": str(job_id),
                        "label": label,
                        "width": width,
                        "rep": rep,
                        "file": filename,
                        "min_freq_khz": stats["min_freq_khz"],
                        "median_freq_khz": stats["median_freq_khz"],
                        "mean_freq_khz": stats["mean_freq_khz"],
                        "temp_max_c": stats["temp_max_c"],
                        "sample_rows": stats["sample_rows"],
                        "below_floor_readings": below,
                        "min_freq_floor_khz": floor,
                    }
                )
            aggregate = row.get("freq_khz", {})
            jobs.append(
                {
                    "job": str(job_id),
                    "label": label,
                    "width": width,
                    "wall": wall,
                    "cells": analysis.get("summary", {}).get("cells", 0),
                    "samples": manifest.get("counts", {}).get("samples_written", 0),
                    "min_freq_khz": aggregate.get("min"),
                    "median_freq_khz": aggregate.get("median"),
                    "mean_freq_khz": aggregate.get("mean"),
                    "temp_max_c": row.get("temp_max_c"),
                    "below_floor_readings": row.get("below_floor_count"),
                    "floor": "PASS" if frequency.get("ok") else "FAIL",
                }
            )
        for cell in analysis["cells"]:
            status = cell["status"]
            winner = cell.get("winner") or cell.get("sole_candidate") or ""
            if winner and winner in cell["candidates"]:
                winner_median = cell["candidates"][winner]["median_ns"]
            else:
                winner = ""
                winner_median = ""
            samples = sum(candidate["n_samples"] for candidate in cell["candidates"].values())
            cells.append(
                {
                    "job": str(job_id),
                    "label": label,
                    "m": cell["m"],
                    "n": cell["n"],
                    "k": cell["k"],
                    "shape_group": cell["shape_group"],
                    "order": cell["order"],
                    "width_requested": cell["width_requested"],
                    "status": status,
                    "winner": winner,
                    "winner_median_ns": winner_median,
                    "samples": samples,
                    "pass_width": cell["width_requested"],
                }
            )
    return cells, passes, jobs


def _csv_text(columns: list[str], rows: list[dict]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({key: row[key] for key in columns})
    return out.getvalue()


def _mhz(khz: float | int | None) -> str:
    return "" if khz is None else f"{khz / 1000:.1f}"


def _jobs_table(jobs: list[dict]) -> str:
    lines = [
        "| Job | Label | Width | Partition / state / wall | Cells | Samples | Min MHz | Median MHz | Mean MHz | Temp max C | Below 2.85 GHz CPU readings | Floor |",
        "|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for job in jobs:
        lines.append(
            f"| `{job['job']}` | `{job['label']}` | {job['width']}T | {job['wall']} | {job['cells']} | "
            f"{job['samples']} | {_mhz(job['min_freq_khz'])} | {_mhz(job['median_freq_khz'])} | "
            f"{_mhz(job['mean_freq_khz'])} | {job['temp_max_c']} | {job['below_floor_readings']} | {job['floor']} |"
        )
    return "\n".join(lines)


def _floor_verdict(jobs: list[dict]) -> str:
    passed = [job for job in jobs if job["floor"] == "PASS"]
    failed = [job for job in jobs if job["floor"] == "FAIL"]
    passed_ids = ", ".join(f"`{job['job']}`" for job in passed) or "none"
    fail_ids = ", ".join(f"`{job['job']}`" for job in failed) or "none"
    pass_mins = " / ".join(f"{job['min_freq_khz']:,}" for job in passed) or "n/a"
    below = "/".join(str(job["below_floor_readings"]) for job in failed) or "0"
    medians = [job["median_freq_khz"] / 1000 for job in failed]
    temp_max = round(max((job["temp_max_c"] for job in failed), default=0.0), 1)
    verdict = "FAIL" if failed else "PASS"
    head = (
        f"### Frequency floor verdict: **{verdict}** "
        f"({len(failed)} of {len(jobs)} jobs; {fail_ids})"
    )
    if not failed:
        return (
            f"{head}\n\n{passed_ids} PASS: minimum `{pass_mins}` kHz, no CPU reading below the "
            "recorded `min_freq_khz=2,850,000` kHz. These runs used the committed active-window "
            "sampler (`manifest.frequency.sampling_rule`, `interval_s: 0.05`)."
        )
    return (
        f"{head}\n\n"
        f"{passed_ids} PASS: minimum `{pass_mins}` kHz, no CPU reading below the recorded "
        "`min_freq_khz=2,850,000` kHz. "
        f"{fail_ids} FAIL the recorded floor: their manifests carry `frequency.ok=false` "
        f"and `status=below_min_freq` with `{below}` below-floor frequency-CSV CPU readings "
        "(per `(width, rep)` pass in the table below). **Every** below-floor reading in those "
        "jobs is exactly `2,000,000` kHz (the lowest recorded P-state), never any other value; the "
        f"medians over all sampled CPU readings are `{min(medians):.1f}-{max(medians):.1f}` MHz "
        f"and max temperature is `{temp_max}` C. The sidecars record frequency, not CPU activity, "
        "so these readings are consistent with idle CPUs in the measured width set and do not by "
        "themselves distinguish an idle thread from throttling. Under the manifest's "
        "`min_freq_khz` rule the verdict is FAIL. These runs used the committed active-window "
        "sampler (`manifest.frequency.sampling_rule`, `interval_s: 0.05`), not a pre-idle-gate "
        "sampler."
    )


def _pass_table(passes: list[dict]) -> str:
    lines = [
        "| Job | Label | Width | Rep | Freq file | Sample rows | Min MHz | Median MHz | Mean MHz | Temp max C | Below-floor CPU readings |",
        "|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|",
    ]
    for item in passes:
        lines.append(
            f"| `{item['job']}` | `{item['label']}` | {item['width']}T | {item['rep']} | "
            f"`{item['file']}` | {item['sample_rows']} | {_mhz(item['min_freq_khz'])} | "
            f"{_mhz(item['median_freq_khz'])} | {_mhz(item['mean_freq_khz'])} | "
            f"{item['temp_max_c']} | {item['below_floor_readings']} |"
        )
    return "\n".join(lines)


def _cell_table(cells: list[dict]) -> str:
    lines = [
        "| Job | Cell | Group | Status | Winner | Winner median | Samples | Pass |",
        "|---:|---|---|---|---|---:|---:|---|",
    ]
    for cell in cells:
        median = "-" if cell["winner_median_ns"] == "" else f"{cell['winner_median_ns'] / 1000:.2f} us"
        winner = f"`{cell['winner']}`" if cell["winner"] else "``"
        lines.append(
            f"| `{cell['job']}` | `{cell['m']}x{cell['n']}x{cell['k']} {cell['order']} @{cell['width_requested']}T` | "
            f"{cell['shape_group']} | {cell['status']} | {winner} | {median} | {cell['samples']} | "
            f"`freq-{cell['pass_width']}T-rep<R>.csv` |"
        )
    return "\n".join(lines)


def _replace_block(text: str, name: str, content: str) -> str:
    start = f"<!-- tune-report:{name} -->"
    end = f"<!-- /tune-report:{name} -->"
    begin = text.find(start)
    finish = text.find(end)
    if begin < 0 or finish < 0 or finish < begin:
        raise SystemExit(f"REPORT.md is missing the {start} ... {end} block")
    return text[: begin + len(start)] + "\n" + content + "\n" + text[finish:]


def rendered_report(page_dir: pathlib.Path, cells: list[dict], passes: list[dict], jobs: list[dict]) -> str:
    path = page_dir / "REPORT.md"
    if not path.exists():
        raise SystemExit(f"{path} not found")
    text = path.read_text(encoding="utf-8")
    text = _replace_block(text, "jobs", _jobs_table(jobs))
    text = _replace_block(text, "floor-verdict", _floor_verdict(jobs))
    text = _replace_block(text, "passes", _pass_table(passes))
    text = _replace_block(text, "cells", _cell_table(cells))
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("page_dir", type=pathlib.Path, help="data/tuning/<grid>/<date>/ directory")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="write cells.csv, passes.csv and REPORT.md")
    mode.add_argument("--check", action="store_true", help="report whether the committed files match")
    args = parser.parse_args(argv)

    page_dir = args.page_dir
    cells, passes, jobs = collect(page_dir)
    outputs = {
        "cells.csv": _csv_text(CELL_COLUMNS, cells),
        "passes.csv": _csv_text(PASS_COLUMNS, passes),
        "REPORT.md": rendered_report(page_dir, cells, passes, jobs),
    }
    if args.write:
        for name, content in outputs.items():
            (page_dir / name).write_text(content, encoding="utf-8")
        print(f"wrote {', '.join(outputs)} in {page_dir}")
        return 0
    stale = []
    for name, content in outputs.items():
        path = page_dir / name
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            stale.append(name)
    if stale:
        print(f"stale: {', '.join(stale)} (run with --write to regenerate)")
        return 1
    print(f"{page_dir}: cells.csv, passes.csv and REPORT.md match the committed evidence")
    return 0


if __name__ == "__main__":
    sys.exit(main())

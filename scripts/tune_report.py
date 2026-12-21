#!/usr/bin/env python3
"""Rebuild the committed page of a recorded stage-1 tuning sweep (#152).

A tuning result page under `data/tuning/<grid>/<date>/` carries the per-job
`manifest.json` and `analysis.json`, the per-(width, rep) `freq-*.csv` sidecars and
the Slurm `logs/scontrol_tuning.txt` and job logs (for jobs without an scontrol
record, completion requires `tune_sweep: rc=0` and a `post` power check `ok`).
This script derives from them:

* `cells.csv` - one row per timed cell: job/cell identity, analysis status, winner
  and winner median, sample count, selection rule and retained flat timing statistics.
  Active-format pages also include the frequency verdict, shared active-frequency
  statistics and source, per-row `observed_cpus`/`host_logical_cpus` (from
  `manifest.host.logical_cpus`) and active scaling_cur_freq in MHz, and a placement flag.
* `passes.csv` - one row per `(job, width, rep)` frequency pass: the `freq-<W>T-rep<R>.csv`
  file and its min/median/mean kHz, max temperature and below-floor tick count. The
  active format also records active/idle row counts, active min/mean kHz, active
  below-floor count and verdict, `observed_cpus`/`host_logical_cpus`, and a placement flag.
  Frequency statistics are shared by every cell timed in the pass, not measured per cell.
* the marked tables in `REPORT.md` (jobs, per-pass frequency, per-cell timing).

Job, cell, and pass rows start with `rev`, the full measured colmat commit
from that job's `manifest.json`. Generation fails if the revision is missing
or invalid.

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
from collections import Counter

from cpu_sets import parse_cpu_list

CELL_COLUMNS = [
    "rev",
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
    "selection",
    "retained_samples",
]
ACTIVE_CELL_COLUMNS = """rev job label cell_id m n k shape_group order threads status winner selection
median_ns seconds gflops samples mhz_min_khz mhz_mean_khz active_rows temp_max_c floor_khz
frequency_source verdict retained_samples placement_flag observed_cpus host_logical_cpus
active_scaling_cur_freq_min_mhz active_scaling_cur_freq_mean_mhz""".split()
ACTIVE_PASS_COLUMNS = """rev job label width rep file sample_rows active_rows idle_2000000_rows
min_freq_khz median_freq_khz mean_freq_khz active_min_freq_khz active_mean_freq_khz temp_max_c
below_floor_readings below_floor_active_readings min_freq_floor_khz frequency_ok_active placement_flag
observed_cpus host_logical_cpus""".split()
LEGACY_FLOOR = "<!-- tune-report:legacy-recorded-floor -->"
PASS_COLUMNS = [
    "rev",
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
    for record in re.split(r"(?m)^(?=JobId=)", scontrol.read_text(encoding="utf-8")):
        fields = dict(re.findall(r"(\w+)=(\S+)", record))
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


def _log_evidence(page_dir: pathlib.Path, job_id: int) -> dict:
    """Completion evidence from a job log when no Slurm scontrol record exists."""
    logs_dir = page_dir / "logs"
    matches = sorted(logs_dir.glob(f"{job_id}-*.log")) if logs_dir.is_dir() else []
    if logs_dir.is_dir() and (logs_dir / f"{job_id}.log").is_file():
        matches.append(logs_dir / f"{job_id}.log")
    job_log = page_dir / "jobs" / str(job_id) / f"{job_id}.log"
    if not matches and job_log.is_file():
        matches.append(job_log)
    if not matches:
        return {"present": False, "completed": False, "label": "",
                "wall": "log missing"}
    path = matches[0]
    text = path.read_text(encoding="utf-8", errors="replace")
    rc_ok = re.search(r"(?m)^tune_sweep: rc=0(?:\s|$)", text) is not None
    post_ok = re.search(r"(?m)^evo2 power check \(post\): ok(?:\s|$)", text) is not None
    wall_match = re.search(r"(?m)^tune_sweep: rc=0\b.*?\bwall=(\S+)", text)
    duration = wall_match.group(1) if wall_match else "?"
    label = path.stem[len(str(job_id)) + 1:] if path.stem.startswith(f"{job_id}-") else ""
    return {
        "present": True,
        "completed": rc_ok and post_ok,
        "label": label,
        "wall": f"log {path.name} / rc={'0' if rc_ok else 'fail'} / "
                f"post-power={'ok' if post_ok else 'fail'} / {duration}",
    }


def _observed_cpus(job_dir: pathlib.Path, width: int, rep: int | None = None) -> str:
    """Read the measured CPU set from the affinity sidecar of a pass."""
    pattern = (f"affinity-{width}T-rep{rep}.txt" if rep is not None
               else f"affinity-{width}T-rep*.txt")
    for path in sorted(job_dir.glob(pattern)):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("observed_cpus:"):
                return line.split(":", 1)[1].strip()
    return ""


def _freq_rows(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _freq_stats(path: pathlib.Path, floor: int, *, width: int = 1) -> tuple[dict, Counter[int]]:
    rows = _freq_rows(path)
    values = [int(row["freq_khz"]) for row in rows]
    temps = [float(row["temp_max_c"]) for row in rows]
    return {
        "min_freq_khz": min(values, default=None),
        "median_freq_khz": statistics.median(values) if values else None,
        "mean_freq_khz": sum(values) / len(values) if values else None,
        "temp_max_c": max(temps, default=None),
        "sample_rows": len(rows),
        "active_values": [v for v in values if width == 1 or v != 2_000_000],
    }, Counter(value for value in values if value < floor)


def select_flat(cell: dict, pass_khz: list[int | None]) -> tuple[str, list[dict]]:
    """Select the lowest candidate median, retaining every pass statistic inline."""
    if cell["status"] != "flat":
        raise ValueError("fastest_of_flat requires a flat analysis verdict")
    candidates = cell["candidates"]
    winner = min(candidates, key=lambda name: (candidates[name]["median_ns"], name))
    evidence = [
        {"candidate": name, "rep": rep, "set_ns": value, "active_min_khz": khz}
        for name, candidate in sorted(candidates.items())
        for rep, (value, khz) in enumerate(zip(candidate["set_values_ns"], pass_khz, strict=True))
    ]
    return winner, evidence


def _placement(manifest: dict, width: str) -> dict[str, str]:
    """Compare width-level read-back, which tuning manifests share across repetitions."""
    declared = manifest.get("cpu_sets", {}).get(width, {})
    measured = declared.get("measured") or ""
    observer = declared.get("observer") or ""
    observed = manifest.get("observed_affinity", {}).get(width, {}).get("observed_cpus") or ""
    observed_set = set(parse_cpu_list(observed))
    flags = []
    if measured and observed_set - set(parse_cpu_list(measured)):
        flags.append("outside-measured")
    # The observer reservation must exclude every CPU the measured process can use.
    if observed_set.intersection(parse_cpu_list(observer)):
        flags.append("observer-overlap")
    return {"placement_flag": ", ".join(flags), "measured": measured,
            "observer": observer, "observed": observed}


def _manifest_rev(manifest_path: pathlib.Path) -> tuple[dict | None, str | None, str | None]:
    """Return `(manifest, rev, None)`, or `(None, None, reason)` when no 40-hex rev resolves."""
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None, None, "no manifest.json"
    except (OSError, ValueError) as exc:
        return None, None, f"manifest.json is not valid JSON ({exc})"
    if not isinstance(manifest, dict):
        return None, None, f"manifest.json is a JSON {type(manifest).__name__}, not an object"
    revisions = manifest.get("revisions")
    if revisions is None:
        return None, None, "manifest.json has no revisions block (legacy manifest)"
    colmat = revisions.get("colmat") if isinstance(revisions, dict) else None
    rev = colmat.get("commit") if isinstance(colmat, dict) else None
    if not isinstance(rev, str) or not re.fullmatch(r"[0-9a-fA-F]{40}", rev):
        return None, None, "manifest.json revisions.colmat.commit is not a 40-hex rev"
    return manifest, rev, None


def collect(page_dir: pathlib.Path, *, legacy_floor: bool = False) -> tuple[list[dict], list[dict], list[dict]]:
    """Return `(cells, passes, jobs)` records derived only from committed evidence."""
    scontrol = _scontrol_jobs(page_dir)
    cells: list[dict] = []
    passes: list[dict] = []
    jobs: list[dict] = []
    for job_id, job_dir in _job_dirs(page_dir):
        meta = scontrol.get(str(job_id), {})
        log = _log_evidence(page_dir, job_id)
        manifest_path = job_dir / "manifest.json"
        # Accounting-only jobs (such as cancelled job 285) have no manifest and no measurements.
        manifest, rev, problem = _manifest_rev(manifest_path)
        if problem:
            # No row is emitted without a manifest-backed rev, and no placeholder is invented:
            # the job is named and left out, and the rest of the page is still reported.
            print(f"skipping jobs/{job_id}: {problem}")
            continue
        analysis = json.loads((job_dir / "analysis.json").read_text(encoding="utf-8"))
        frequency = manifest["frequency"]
        if meta:
            label = meta.get("JobName", "")
            completed = meta.get("JobState") == "COMPLETED" and meta.get("ExitCode") == "0:0"
            wall = (
                f"{meta.get('Partition', '?')} / {meta.get('JobState', '?')} "
                f"{meta.get('ExitCode', '?')} / {meta.get('RunTime', '?')}"
            )
            evidence_source = "scontrol"
        else:
            label = log["label"]
            completed = log["completed"]
            wall = log["wall"]
            evidence_source = "log" if log["present"] else "missing"
        host_logical_cpus = manifest.get("host", {}).get("logical_cpus", "")
        pass_khz: dict[int, list[int | None]] = {}
        width_jobs = {}
        for width_key, row in sorted(frequency["rows"].items(), key=lambda item: int(item[0])):
            width = int(width_key)
            placement = _placement(manifest, width_key)
            floor = row["min_freq_khz"]
            below_floor_values: Counter[int] = Counter()
            active_values: list[int] = []
            pass_khz[width] = []
            rep_observed: list[str] = []
            for rep, filename in enumerate(row["samples"]):
                path = job_dir / filename
                stats, rep_below = _freq_stats(path, floor, width=width)
                active = stats["active_values"]
                active_values.extend(active)
                active_min = min(active, default=None)
                pass_khz[width].append(active_min)
                below_floor_values.update(rep_below)
                observed = _observed_cpus(job_dir, width, rep)
                rep_observed.append(observed)
                passes.append(
                    {
                        "rev": rev,
                        "job": str(job_id),
                        "label": label,
                        "width": width,
                        "rep": rep,
                        "file": filename,
                        "min_freq_khz": stats["min_freq_khz"],
                        "median_freq_khz": stats["median_freq_khz"],
                        "mean_freq_khz": stats["mean_freq_khz"],
                        "active_rows": len(active),
                        "idle_2000000_rows": stats["sample_rows"] - len(active),
                        "active_min_freq_khz": active_min,
                        "active_mean_freq_khz": statistics.mean(active) if active else None,
                        "below_floor_active_readings": sum(value < floor for value in active),
                        "frequency_ok_active": active_min is not None and active_min >= floor,
                        "temp_max_c": stats["temp_max_c"],
                        "sample_rows": stats["sample_rows"],
                        "below_floor_readings": sum(rep_below.values()),
                        "min_freq_floor_khz": floor,
                        "placement_flag": placement["placement_flag"],
                        "observed_cpus": observed,
                        "host_logical_cpus": host_logical_cpus,
                    }
                )
            observed_cpus = (
                rep_observed[0]
                if rep_observed and all(value == rep_observed[0] for value in rep_observed)
                else ""
            )
            aggregate = row.get("freq_khz", {})
            active_min = min(active_values, default=None)
            active_mean = statistics.mean(active_values) if active_values else None
            active_below = Counter(v for v in active_values if v < floor)
            if not completed or active_below:
                verdict = "FAIL"
            else:
                verdict = "PASS" if active_values else "no_mhz"
            jobs.append(
                {
                    "rev": rev,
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
                    "below_floor_values": below_floor_values,
                    "min_freq_floor_khz": floor,
                    "interval_s": frequency["interval_s"],
                    "floor": ("PASS" if frequency.get("ok") else "FAIL") if legacy_floor else verdict,
                    "active_min_khz": active_min,
                    "active_mean_khz": active_mean,
                    "active_rows": len(active_values),
                    "active_below": active_below,
                    "observed_cpus": observed_cpus,
                    "host_logical_cpus": host_logical_cpus,
                    "evidence_source": evidence_source,
                    **placement,
                }
            )
            width_jobs[width] = jobs[-1]
        analyzed = analysis["cells"]
        if not legacy_floor:
            analyzed = sorted(analyzed, key=lambda c: (c["m"], c["n"], c["k"], c["order"], c["width_requested"]))
        for cell in analyzed:
            status = cell["status"]
            width = cell["width_requested"]
            winner = cell.get("winner") or cell.get("sole_candidate") or ""
            selection = {"win": "winner", "single": "sole_candidate"}.get(status, "")
            retained = []
            if status == "flat":
                readings = pass_khz.get(width) or [None] * manifest["grid"]["repetitions"]
                winner, retained = select_flat(cell, readings)
                selection = "fastest_of_flat"
            if winner and winner in cell["candidates"]:
                winner_median = cell["candidates"][winner]["median_ns"]
            else:
                winner = ""
                winner_median = ""
            samples = sum(candidate["n_samples"] for candidate in cell["candidates"].values())
            job = width_jobs.get(width, {})
            mean = job.get("active_mean_khz")
            cells.append(
                {
                    "rev": rev,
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
                    "pass_width": width,
                    "selection": selection,
                    "retained_samples": json.dumps(retained, separators=(",", ":")) if retained else "",
                    "cell_id": f"{cell['m']}x{cell['n']}x{cell['k']} {cell['order']} @{width}T",
                    "threads": width,
                    "median_ns": winner_median,
                    "seconds": f"{winner_median / 1e9:.9f}" if winner_median else "",
                    "gflops": f"{2 * cell['m'] * cell['n'] * cell['k'] / winner_median:.3f}" if winner_median else "",
                    "mhz_min_khz": job.get("active_min_khz"),
                    "mhz_mean_khz": f"{mean:.1f}" if mean is not None else "",
                    "active_rows": job.get("active_rows", 0),
                    "temp_max_c": job.get("temp_max_c"),
                    "floor_khz": job.get("min_freq_floor_khz"),
                    "frequency_source": f"jobs/{job_id}/freq-{width}T-rep<R>.csv active rows",
                    "verdict": job.get("floor", "no_mhz" if completed else "FAIL"),
                    "placement_flag": job.get("placement_flag", ""),
                    "observed_cpus": job.get("observed_cpus", ""),
                    "host_logical_cpus": job.get("host_logical_cpus", ""),
                    "active_scaling_cur_freq_min_mhz": (
                        f"{job['active_min_khz'] / 1000:.3f}"
                        if job.get("active_min_khz") is not None else ""),
                    "active_scaling_cur_freq_mean_mhz": (
                        f"{mean / 1000:.3f}" if mean is not None else ""),
                }
            )
    return cells, passes, jobs


def _csv_text(columns: list[str], rows: list[dict]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        values = {key: row[key] for key in columns}
        if columns == ACTIVE_PASS_COLUMNS:
            for key in ("mean_freq_khz", "active_mean_freq_khz"):
                if values[key] is not None:
                    values[key] = f"{values[key]:.3f}"
        writer.writerow(values)
    return out.getvalue()


def _mhz(khz: float | int | None) -> str:
    return "" if khz is None else f"{khz / 1000:.1f}"


def _placement_column(lines: list[str], rows: list[dict]) -> str:
    if any(row["placement_flag"] for row in rows):
        lines[0] += " Placement flag |"
        lines[1] += "---|"
        for i, row in enumerate(rows, start=2):
            lines[i] += f" {row['placement_flag'] or '—'} |"
    return "\n".join(lines)


def _placement_summary(jobs: list[dict], cells: list[dict]) -> str:
    counts = Counter((cell["job"], cell["pass_width"]) for cell in cells if cell["placement_flag"])
    details = [
        f"job `{job['job']}` ({job['width']}T: declared measured `{job['measured'] or 'not recorded'}`, "
        f"observed `{job['observed']}`, declared observer `{job['observer'] or 'not recorded'}`; "
        f"{job['placement_flag']}; {counts[job['job'], job['width']]} cells)"
        for job in jobs if job["placement_flag"]
    ]
    if not details:
        return ""
    return (f"**Placement warning — {sum(counts.values())} affected cells:** "
            + "; ".join(details) + ". Placement flags are separate from the frequency verdict.")


def _jobs_table(jobs: list[dict], *, active: bool = False) -> str:
    if active:
        lines = [
            "| rev | Job | Label | Width | Evidence / state / wall | Cells | Samples | Raw min MHz | Raw median MHz | Raw mean MHz | Temp max C | Raw below-floor CPU readings | Verdict | Observed CPUs | Host logical CPUs | Placement flag |",
            "|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---:|---|",
        ]
        for job in jobs:
            observed = f"`{job['observed_cpus']}`" if job.get("observed_cpus") else ""
            lines.append(
                f"| `{job['rev']}` | `{job['job']}` | `{job['label']}` | {job['width']}T | {job['wall']} | {job['cells']} | "
                f"{job['samples']} | {_mhz(job['min_freq_khz'])} | {_mhz(job['median_freq_khz'])} | "
                f"{_mhz(job['mean_freq_khz'])} | {job['temp_max_c']} | {sum(job['below_floor_values'].values())} | "
                f"{job['floor']} | {observed} | {job.get('host_logical_cpus', '')} | {job['placement_flag'] or '—'} |"
            )
        return "\n".join(lines)
    lines = [
        "| rev | Job | Label | Width | Partition / state / wall | Cells | Samples | Raw min MHz | Raw median MHz | Raw mean MHz | Temp max C | Raw below-floor CPU readings | Verdict |",
        "|---|---:|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for job in jobs:
        lines.append(
            f"| `{job['rev']}` | `{job['job']}` | `{job['label']}` | {job['width']}T | {job['wall']} | {job['cells']} | "
            f"{job['samples']} | {_mhz(job['min_freq_khz'])} | {_mhz(job['median_freq_khz'])} | "
            f"{_mhz(job['mean_freq_khz'])} | {job['temp_max_c']} | {sum(job['below_floor_values'].values())} | {job['floor']} |"
        )
    return _placement_column(lines, jobs)


def _floor_verdict(jobs: list[dict]) -> str:
    failed = {job["job"] for job in jobs if job["floor"] == "FAIL"}
    fail_ids = ", ".join(f"`{job}`" for job in sorted(failed, key=int)) or "none"
    verdict = "FAIL" if failed else "PASS"
    job_count = len({job["job"] for job in jobs})
    settings = sorted({(job["min_freq_floor_khz"], job["interval_s"]) for job in jobs})
    recorded = "; ".join(
        f"`min_freq_khz={floor:,}` kHz at `interval_s: {interval}`"
        for floor, interval in settings
    )
    below: Counter[int] = Counter()
    for job in jobs:
        below.update(job["below_floor_values"])
    readings = ", ".join(f"{count:,} at `{khz:,}` kHz" for khz, count in sorted(below.items()))
    return (
        f"### Frequency floor verdict: **{verdict}** ({len(failed)} of {job_count} jobs failed; {fail_ids})\n\n"
        f"Recorded sampler settings from `manifest.frequency`: {recorded}. "
        "See `manifest.frequency.sampling_rule` for the sampling window. "
        "The verdict uses the recorded `frequency.ok` flags. "
        f"Below-floor CPU readings from the frequency sidecars: {readings or 'none'}. "
        "The sidecars record frequency, not CPU activity, so they cannot distinguish an idle "
        "thread from throttling."
    )


def _pass_table(passes: list[dict], *, active: bool = False) -> str:
    if active:
        lines = [
            "| rev | Job | Label | Width | Rep | Freq file | Sample rows | Min MHz | Median MHz | Mean MHz | Active min MHz | Active mean MHz | Temp max C | Below-floor CPU readings | Active below-floor | Verdict | Observed CPUs | Host logical CPUs |",
            "|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---:|",
        ]
        for item in passes:
            observed = f"`{item['observed_cpus']}`" if item.get("observed_cpus") else ""
            lines.append(
                f"| `{item['rev']}` | `{item['job']}` | `{item['label']}` | {item['width']}T | {item['rep']} | "
                f"`{item['file']}` | {item['sample_rows']} | {_mhz(item['min_freq_khz'])} | "
                f"{_mhz(item['median_freq_khz'])} | {_mhz(item['mean_freq_khz'])} | "
                f"{_mhz(item['active_min_freq_khz'])} | {_mhz(item['active_mean_freq_khz'])} | "
                f"{item['temp_max_c']} | {item['below_floor_readings']} | "
                f"{item['below_floor_active_readings']} | "
                f"{'PASS' if item['frequency_ok_active'] else 'FAIL'} | {observed} | {item.get('host_logical_cpus', '')} |"
            )
        return _placement_column(lines, passes)
    lines = [
        "| rev | Job | Label | Width | Rep | Freq file | Sample rows | Min MHz | Median MHz | Mean MHz | Temp max C | Below-floor CPU readings |",
        "|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|",
    ]
    for item in passes:
        lines.append(
            f"| `{item['rev']}` | `{item['job']}` | `{item['label']}` | {item['width']}T | {item['rep']} | "
            f"`{item['file']}` | {item['sample_rows']} | {_mhz(item['min_freq_khz'])} | "
            f"{_mhz(item['median_freq_khz'])} | {_mhz(item['mean_freq_khz'])} | "
            f"{item['temp_max_c']} | {item['below_floor_readings']} |"
        )
    return _placement_column(lines, passes)


def _cell_table(cells: list[dict], *, active: bool = False) -> str:
    if active:
        lines = [
            "| rev | Job | Cell | Group | Status | Selected candidate | Selected median | Samples | Pass | Verdict | Observed CPUs | Host logical CPUs | Active min MHz | Active mean MHz | Retained flat statistics (candidate / repetition) |",
            "|---|---:|---|---|---|---|---:|---:|---|---|---|---:|---:|---:|---|",
        ]
    else:
        lines = [
            "| rev | Job | Cell | Group | Status | Selected candidate | Selected median | Samples | Pass | Retained flat statistics (candidate / repetition) |",
            "|---|---:|---|---|---|---|---:|---:|---|---|",
        ]
    for cell in cells:
        median = "-" if cell["winner_median_ns"] == "" else f"{cell['winner_median_ns'] / 1000:.2f} us"
        winner = f"`{cell['winner']}`" if cell["winner"] else "``"
        evidence = "; ".join(
            f"{r['candidate']}/r{r['rep']}: {r['set_ns']} ns @ {r['active_min_khz']} kHz"
            if r['active_min_khz'] is not None else f"{r['candidate']}/r{r['rep']}: {r['set_ns']} ns @ not recorded"
            for r in json.loads(cell["retained_samples"] or "[]")
        ) or "—"
        base = (
            f"| `{cell['rev']}` | `{cell['job']}` | `{cell['m']}x{cell['n']}x{cell['k']} {cell['order']} @{cell['width_requested']}T` | "
            f"{cell['shape_group']} | {cell['status']} | {winner} | {median} | {cell['samples']} | "
            f"`freq-{cell['pass_width']}T-rep<R>.csv` |"
        )
        if active:
            observed = f"`{cell['observed_cpus']}`" if cell.get("observed_cpus") else ""
            lines.append(
                f"{base} {cell['verdict']} | {observed} | {cell.get('host_logical_cpus', '')} | "
                f"{cell.get('active_scaling_cur_freq_min_mhz', '')} | "
                f"{cell.get('active_scaling_cur_freq_mean_mhz', '')} | {evidence} |"
            )
        else:
            lines.append(f"{base} {evidence} |")
    return _placement_column(lines, cells)


def _replace_block(text: str, name: str, content: str) -> str:
    start = f"<!-- tune-report:{name} -->"
    end = f"<!-- /tune-report:{name} -->"
    begin = text.find(start)
    finish = text.find(end)
    if begin < 0 or finish < 0 or finish < begin:
        raise SystemExit(f"REPORT.md is missing the {start} ... {end} block")
    return text[: begin + len(start)] + "\n" + content + "\n" + text[finish:]


def _job_ranges(job_ids: list[str]) -> str:
    nums = sorted({int(job) for job in job_ids})
    if not nums:
        return "none"
    groups: list[tuple[int, int]] = []
    start = prev = nums[0]
    for value in nums[1:]:
        if value == prev + 1:
            prev = value
            continue
        groups.append((start, prev))
        start = prev = value
    groups.append((start, prev))
    return ", ".join(
        f"`{start}`" if start == end else f"`{start}`-`{end}`"
        for start, end in groups
    )


def _active_floor_verdict(cells: list[dict], passes: list[dict] | None = None,
                          jobs: list[dict] | None = None) -> str:
    counts = Counter(cell["verdict"] for cell in cells)
    jobs = jobs or []
    job_ids = {job["job"] for job in jobs} if jobs else {cell["job"] for cell in cells}
    scontrol_ids = [job["job"] for job in jobs if job.get("evidence_source") == "scontrol"]
    log_ids = [job["job"] for job in jobs if job.get("evidence_source") == "log"]
    text = (
        f"**{counts['PASS']} PASS / {counts['FAIL']} FAIL / {counts['no_mhz']} no_mhz** "
        f"across {len(job_ids)} jobs and {len(cells)} cells."
    )
    if log_ids:
        log_range = _job_ranges(log_ids)
        scontrol_range = _job_ranges(scontrol_ids)
        text += (
            f" No scontrol records exist for jobs {log_range}; their completion evidence is "
            f"`log rc=0 / post-power-ok`, and scontrol evidence covers {scontrol_range} only."
            f" PASS requires completed job evidence (`rc=0` and `ok` post power check for jobs "
            f"{log_range}; `COMPLETED 0:0` scontrol evidence for jobs {scontrol_range}) and "
            "active readings at or above the manifest floor."
        )
        text += (
            " The identical 2,000,000 kHz reading is retained in the committed raw sidecars and "
            "excluded only when computing active statistics for multi-thread jobs."
        )
        if passes:
            log_set = set(log_ids)
            new_passes = [item for item in passes
                          if item["job"] in log_set and item.get("active_min_freq_khz") is not None]
            if new_passes:
                lowest = min(new_passes, key=lambda item: (
                    item["active_min_freq_khz"], int(item["job"]), item["rep"]))
                new_cells = sum(1 for cell in cells if cell["job"] in log_set)
                floor = lowest["min_freq_floor_khz"]
                relation = "above" if lowest["active_min_freq_khz"] >= floor else "below"
                text += (
                    f" For the {new_cells} new cells (jobs {log_range}), the global active "
                    f"minimum is {lowest['active_min_freq_khz'] / 1000:.3f} MHz "
                    f"(job `{lowest['job']}`, rep {lowest['rep']}), {relation} the "
                    f"{floor:,} kHz floor."
                )
        text += (
            " Raw and active statistics are retained in `passes.csv`; each row also records "
            "the observed CPUs (`observed_cpus`), the Host logical CPUs (CSV field "
            "`host_logical_cpus`, from `manifest.host.logical_cpus`), and active "
            "scaling_cur_freq in MHz in `cells.csv`."
        )
    else:
        text += (
            " PASS requires completed job evidence (`COMPLETED 0:0` scontrol evidence) and "
            "active readings at or above the manifest floor."
            " The identical 2,000,000 kHz reading is retained in the committed raw sidecars and "
            "excluded only when computing active statistics for multi-thread jobs."
        )
        if jobs and all(job.get("cells") == 1 for job in jobs):
            if passes:
                active_passes = [item for item in passes if item.get("active_min_freq_khz") is not None]
                if active_passes:
                    lowest = min(active_passes, key=lambda item: (
                        item["active_min_freq_khz"], int(item["job"]), item["rep"]))
                    floor = lowest["min_freq_floor_khz"]
                    relation = "above" if lowest["active_min_freq_khz"] >= floor else "below"
                    text += (
                        f" The global active minimum is {lowest['active_min_freq_khz'] / 1000:.3f} MHz "
                        f"(job `{lowest['job']}`, rep {lowest['rep']}), {relation} the "
                        f"{floor:,} kHz floor."
                    )
            text += (
                " Raw and active statistics are retained in `passes.csv` (one cell per job); "
                "each row also records the observed CPUs (`observed_cpus`), the Host logical CPUs "
                "(CSV field `host_logical_cpus`, from `manifest.host.logical_cpus`), and active "
                "scaling_cur_freq in MHz in `cells.csv`."
            )
        else:
            text += (
                " Raw and active statistics are retained in `passes.csv`; they are shared pass "
                "readings, not per-cell measurements."
            )
    return text


def rendered_report(page_dir: pathlib.Path, cells: list[dict], passes: list[dict], jobs: list[dict]) -> str:
    path = page_dir / "REPORT.md"
    if not path.exists():
        raise SystemExit(f"{path} not found")
    text = path.read_text(encoding="utf-8")
    legacy = LEGACY_FLOOR in text
    summary = _placement_summary(jobs, cells)
    job_table = _jobs_table(jobs, active=not legacy)
    text = _replace_block(text, "jobs", f"{summary}\n\n{job_table}" if summary else job_table)
    verdict = _floor_verdict(jobs) if legacy else _active_floor_verdict(cells, passes, jobs)
    text = _replace_block(text, "floor-verdict", verdict)
    text = _replace_block(text, "passes", _pass_table(passes, active=not legacy))
    text = _replace_block(text, "cells", _cell_table(cells, active=not legacy))
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("page_dir", type=pathlib.Path, help="data/tuning/<grid>/<date>/ directory")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="write cells.csv, passes.csv and REPORT.md")
    mode.add_argument("--check", action="store_true", help="report whether the committed files match")
    args = parser.parse_args(argv)

    page_dir = args.page_dir
    legacy_floor = LEGACY_FLOOR in (page_dir / "REPORT.md").read_text(encoding="utf-8")
    cells, passes, jobs = collect(page_dir, legacy_floor=legacy_floor)
    outputs = {
        "cells.csv": _csv_text(CELL_COLUMNS if legacy_floor else ACTIVE_CELL_COLUMNS, cells),
        "passes.csv": _csv_text(PASS_COLUMNS if legacy_floor else ACTIVE_PASS_COLUMNS, passes),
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

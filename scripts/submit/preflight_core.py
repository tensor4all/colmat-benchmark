#!/usr/bin/env python3
"""Shared submission preflight core (evo2 entry point; reusable by ohtaka).

The host profile supplies everything host-specific: the grid declaration,
library/pin checks, sbatch argv construction, the validator hook, the Slurm
query commands and the record directory.  The core owns the fail-closed order:

  pin reachability -> required-argument validation -> walltime estimate (one job per
  thread count, covering all selected regimes)
  -> one smoke cell (auto-selected from the grid) -> smoke accounting verdict
  -> same-validator smoke verdict -> chained production submissions.

No real Slurm call is made by the tests; every external command comes from the
host profile.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib
import json
import math
import os
import pathlib
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from typing import Any, Callable

try:
    import yaml
except ImportError:  # pragma: no cover - CI installs requirements.txt
    yaml = None

try:
    import evo2_submit_guard as submit_guard
except ImportError:  # pragma: no cover
    from . import evo2_submit_guard as submit_guard


EXIT_OK = 0
EXIT_USAGE = 2
EXIT_PIN = 3
EXIT_WALLTIME = 4
EXIT_SMOKE = 5
EXIT_VALIDATOR = 6
EXIT_SUBMIT = 7
EXIT_TOOLKIT = 8
EXIT_PRODUCTION = 9

CHAIN_DEPENDENCY_KIND = "afterany"
MIN_QUEUED_VALID_CELLS = 2

CELL_STATUS_UNSUBMITTED = "unsubmitted"
CELL_STATUS_QUEUED = "queued"
CELL_STATUS_RUNNING = "running"
CELL_STATUS_COMPLETED = "completed"
CELL_STATUS_NOT_RUN = "not run"
CELL_STATUS_FAILED = "failed"

_WAITING_SLURM_STATES = {
    "PENDING", "CONFIGURING", "SUSPENDED", "REQUEUED", "RESIZING",
    "REQUEUE_HOLD", "POWER_UP_NODE",
}
_RUNNING_SLURM_STATES = {"RUNNING", "COMPLETING"}
_NOT_RUN_SLURM_STATES = {
    "REFUSED", "MISSING", "NOT_FOUND", "UNKNOWN",
    "CANCELLED", "REVOKED", "DEADLINE", "BOOT_FAIL", "SPECIAL_EXIT", "PREEMPTED",
}


def chain_dependency(previous_id: str | None) -> str | None:
    """Return the chain dependency for a successor cell (`afterany:<id>` or None)."""
    prev = str(previous_id or "").strip()
    return f"{CHAIN_DEPENDENCY_KIND}:{prev}" if prev else None


def production_cell_id(job: dict[str, Any]) -> str:
    """Stable identifier for one production cell (`<suite>:<vendor>:<threads>t`)."""
    return f"{job['suite']}:{job['vendor']}:{job['threads']}t"


def make_cell_record(
    job: dict[str, Any],
    *,
    status: str,
    slurm_state: str | None = None,
    job_id: str | None = None,
    dependency: str | None = None,
    reason: str | None = None,
    produced_row: bool | None = None,
) -> dict[str, Any]:
    return {
        "cell_id": production_cell_id(job),
        "suite": str(job["suite"]),
        "cell": str(job["cell"]),
        "vendor": str(job["vendor"]),
        "threads": str(job["threads"]),
        "regimes": str(job.get("regimes") or ""),
        "walltime": job.get("walltime"),
        "job_id": job_id,
        "dependency": dependency,
        "status": status,
        "slurm_state": slurm_state,
        "produced_row": produced_row,
        "reason": reason,
    }


def summarize_chain_record(
    cells: list[dict[str, Any]],
    *,
    min_queued: int = MIN_QUEUED_VALID_CELLS,
) -> dict[str, Any]:
    unsubmitted = sum(1 for c in cells if c.get("status") == CELL_STATUS_UNSUBMITTED)
    queued = sum(1 for c in cells if c.get("status") == CELL_STATUS_QUEUED)
    running = sum(1 for c in cells if c.get("status") == CELL_STATUS_RUNNING)
    completed = sum(1 for c in cells if c.get("status") == CELL_STATUS_COMPLETED)
    not_run = sum(1 for c in cells if c.get("status") == CELL_STATUS_NOT_RUN)
    failed = sum(1 for c in cells if c.get("status") == CELL_STATUS_FAILED)
    submitted = sum(1 for c in cells if c.get("job_id"))
    unstarted_valid = unsubmitted + queued
    if unsubmitted > 0:
        required_queued = min(min_queued, unstarted_valid)
        queue_depth_ok = queued >= required_queued
    elif len(cells) > 0 and completed == 0 and running == 0 and failed == 0:
        required_queued = min(min_queued, len(cells))
        queue_depth_ok = queued >= required_queued
    else:
        required_queued = 0
        queue_depth_ok = True
    return {
        "total": len(cells),
        "submitted": submitted,
        "unsubmitted": unsubmitted,
        "queued": queued,
        "running": running,
        "completed": completed,
        "not_run": not_run,
        "failed": failed,
        "required_queued": required_queued,
        "queue_depth_ok": queue_depth_ok,
    }


def build_chain_record(
    cells: list[dict[str, Any]],
    *,
    smoke_job_id: str | None = None,
    min_queued: int = MIN_QUEUED_VALID_CELLS,
) -> dict[str, Any]:
    return {
        "schema_version": 1,
        "dependency_kind": CHAIN_DEPENDENCY_KIND,
        "min_queued_valid_cells": int(min_queued),
        "smoke_job_id": smoke_job_id,
        "cells": cells,
        "summary": summarize_chain_record(cells, min_queued=min_queued),
    }


def write_chain_record(path: pathlib.Path, record: dict[str, Any]) -> None:
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as handle:
            temp = pathlib.Path(handle.name)
            json.dump(record, handle, indent=2, sort_keys=True)
            handle.write("\n")
        temp.replace(path)
    except OSError as exc:
        fail(EXIT_USAGE, f"cannot write run record {path}: {exc}")
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


class PreflightError(Exception):
    def __init__(self, code: int, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


def fail(code: int, message: str) -> None:
    raise PreflightError(code, message)


def expand_env(value: str) -> str:
    return os.path.expandvars(os.path.expanduser(str(value)))


def resolve_path(value: str, base: pathlib.Path) -> pathlib.Path:
    p = pathlib.Path(expand_env(value))
    return p if p.is_absolute() else (base / p).resolve()


def format_duration(seconds: int) -> str:
    seconds = max(0, int(seconds))
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def round_up_seconds(seconds: float, step: int) -> int:
    if step <= 1:
        return int(math.ceil(seconds))
    return int(math.ceil(seconds / step) * step)


def command_list(value: Any, placeholders: dict[str, str] | None = None) -> list[str]:
    if isinstance(value, str):
        items = [value]
    elif isinstance(value, list):
        items = [str(v) for v in value]
    else:
        fail(EXIT_USAGE, f"invalid command specification: {value!r}")
    placeholders = placeholders or {}
    out = []
    for item in items:
        text = expand_env(item)
        for key, val in placeholders.items():
            text = text.replace("{" + key + "}", str(val))
        out.append(text)
    return out


def read_pin_token(path: pathlib.Path) -> str:
    if not path.is_file():
        fail(EXIT_PIN, f"pin file not found: {path}")
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line
    fail(EXIT_PIN, f"pin file is empty: {path}")


def _template(value: Any, placeholders: dict[str, str]) -> str:
    text = str(value)
    for key, val in placeholders.items():
        text = text.replace("{" + key + "}", str(val))
    return text


def _git_sha(repo: pathlib.Path, rev: str, name: str) -> str:
    try:
        resolved = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "--verify", f"{rev}^{{commit}}"],
            text=True, capture_output=True,
        )
    except OSError as exc:
        fail(EXIT_PIN, f"{name}: cannot run git in {repo}: {exc}")
    if resolved.returncode != 0:
        fail(EXIT_PIN, f"{name}: {rev!r} does not resolve to a commit in {repo}: "
                       f"{resolved.stderr.strip()}")
    return resolved.stdout.strip()


def _pin_command(argv: list[str], context: str) -> str:
    try:
        result = subprocess.run(argv, text=True, capture_output=True)
    except OSError as exc:
        fail(EXIT_PIN, f"{context}: {exc}")
    if result.returncode != 0:
        fail(EXIT_PIN, f"{context}: {result.stderr.strip() or 'command failed'}")
    return result.stdout.strip()


def _require_reachable(repo: pathlib.Path, pin: str, url: str, name: str) -> None:
    match = re.fullmatch(r"(?:https://github\.com/|git@github\.com:)([\w.-]+/[\w.-]+?)(?:\.git)?", url)
    context = f"{name}: repo={url} pin={pin}"
    if not match:
        fail(EXIT_PIN, f"{context} branch=<unknown>: expected a GitHub repository URL")
    branch = _pin_command(["gh", "api", f"repos/{match[1]}", "--jq", ".default_branch"],
                          f"{context} branch=<unknown>: cannot read default branch")
    git = ["git", "--no-replace-objects", "-C", str(repo)]
    context += f" branch={branch or '<unknown>'}"
    if not branch or branch == "null":
        fail(EXIT_PIN, f"{context}: no default branch")
    _pin_command(git + ["fetch", "--no-tags", url, branch], context)
    if _pin_command(git + ["cat-file", "-t", pin], context) != "commit":
        fail(EXIT_PIN, f"{context}: pin object is not a commit")
    _pin_command(git + ["merge-base", "--is-ancestor", pin, "FETCH_HEAD"],
                 f"{context}: not reachable from the default branch")


def check_one_pin(check: dict, repo_root: pathlib.Path,
                  placeholders: dict[str, str] | None = None) -> str:
    placeholders = {"repo_root": str(repo_root), **(placeholders or {})}
    name = _template(check.get("name", "pin"), placeholders)
    repo = resolve_path(_template(check.get("repo", "."), placeholders), repo_root)
    if not (repo / ".git").exists():
        fail(EXIT_PIN, f"{name}: repository checkout not found: {repo}")
    if "rev" in check:
        rev = _template(check["rev"], placeholders)
        sha = _git_sha(repo, rev, name)
        if check.get("matches_repo"):
            other = resolve_path(_template(check["matches_repo"], placeholders), repo_root)
            other_rev = _template(check.get("matches_rev", "HEAD"), placeholders)
            other_sha = _git_sha(other, other_rev, name)
            if sha != other_sha:
                fail(EXIT_PIN, f"{name}: {repo} {rev} ({sha}) does not match "
                               f"{other} {other_rev} ({other_sha})")
    elif "pin_file" in check:
        pin_path = resolve_path(_template(check["pin_file"], placeholders), repo_root)
        rev = read_pin_token(pin_path)
        sha = _git_sha(repo, rev, name)
        if check.get("equals_head"):
            head = _git_sha(repo, "HEAD", name)
            if head != sha:
                fail(EXIT_PIN, f"{name}: {repo} HEAD ({head}) is not the pinned commit "
                               f"{rev} ({sha})")
            rev = "HEAD"
    else:
        fail(EXIT_USAGE, f"{name}: pin check needs 'rev' or 'pin_file'")
    url = _pin_command(["git", "-C", str(repo), "config", "--get", "remote.origin.url"],
                       f"{name}: repo={repo} pin={sha} branch=<unknown>: cannot read origin")
    _require_reachable(repo, sha, url, name)
    return sha


def check_pins(profile: dict, repo_root: pathlib.Path) -> list[str]:
    checks = (profile.get("library") or {}).get("pin_checks") or []
    if not checks:
        fail(EXIT_USAGE, "host profile library.pin_checks is empty")
    resolved = [check_one_pin(check, repo_root) for check in checks]
    requirements = repo_root / "requirements.txt"
    if not requirements.is_file():
        fail(EXIT_PIN, f"toolkit pin file not found: {requirements}")
    pins = re.findall(r"^\s*(?:-e )?git\+(https://github\.com/[\w.-]+/[\w.-]+)"
                      r"@([0-9a-f]{40})#egg=campaign-toolkit\s*$",
                      requirements.read_text(), re.MULTILINE)
    if len(pins) != 1:
        fail(EXIT_PIN, f"expected one full campaign-toolkit Git pin in {requirements}")
    url, pin = pins[0]
    _require_reachable(repo_root, pin, url, "campaign-toolkit")
    return [*resolved, pin]


def check_toolkit_import(profile: dict, repo_root: pathlib.Path) -> tuple[str, str]:
    """Fail closed unless the placement interpreter can import the pinned toolkit and resolve placement."""
    target_profile = profile.get("target_profile")
    if not target_profile:
        fail(EXIT_USAGE, "host profile target_profile is empty")
    python_cmd = command_list((profile.get("toolkit") or {}).get("python") or sys.executable)
    if len(python_cmd) != 1 or not pathlib.Path(python_cmd[0]).is_absolute():
        fail(EXIT_TOOLKIT, "toolkit.python must name one absolute interpreter path")
    probe = """\
import sys
from campaign_toolkit import allocation, descriptor
descriptor.set_root(sys.argv[1])
name = sys.argv[2]
for declared in descriptor.current().profiles():
    if declared.get("name") == name:
        value = declared.get("placement", "allocated")
        if value not in allocation.PLACEMENTS:
            raise SystemExit(f"profile {name!r} declares invalid placement {value!r}")
        print(value)
        break
else:
    raise SystemExit(f"profile {name!r} is not declared by {sys.argv[1]}")
"""
    argv = python_cmd + ["-c", probe, str(repo_root), target_profile]
    try:
        result = subprocess.run(argv, text=True, capture_output=True)
    except OSError as exc:
        fail(EXIT_TOOLKIT, f"cannot run campaign_toolkit placement gate under "
                           f"{' '.join(python_cmd)}: {exc}")
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        fail(EXIT_TOOLKIT, f"campaign_toolkit import/placement gate failed under "
                           f"{' '.join(python_cmd)}: {detail}")
    placement = result.stdout.strip().splitlines()[-1].strip() if result.stdout.strip() else ""
    if not placement:
        fail(EXIT_TOOLKIT, f"campaign_toolkit import/placement gate printed no placement under "
                           f"{' '.join(python_cmd)}")
    return python_cmd[0], placement


def load_yaml(path: pathlib.Path, what: str) -> dict:
    if yaml is None:
        fail(EXIT_USAGE, "PyYAML is required to read the grid declaration")
    if not path.is_file():
        fail(EXIT_USAGE, f"{what} not found: {path}")
    try:
        data = yaml.safe_load(path.read_text())
    except Exception as exc:
        fail(EXIT_USAGE, f"cannot parse {what} {path}: {exc}")
    if not isinstance(data, dict):
        fail(EXIT_USAGE, f"{what} {path} is not a mapping")
    return data


def shape_work(shape: str, family: str) -> int:
    """Size key that ranks grid cells for smoke selection. Not a time model: see scaling_work."""
    parts = [int(p) for p in str(shape).split("x")]
    if len(parts) == 1:
        d = parts[0]
        return d * d * d if family == "gemm" else d * d
    return math.prod(parts)


def scaling_work(shape: str) -> int:
    """Operation-count order of one cell, used to scale a donor's time to another shape.

    Every measured dense family is cubic in the dimension, so an area count would
    under-estimate a larger shape: `d` is `d^3`, `MxN` is `M*N*min(M,N)`, and a `gemm`
    triple `MxKxN` is `M*K*N`.
    """
    parts = [int(p) for p in str(shape).split("x")]
    if len(parts) == 1:
        return parts[0] ** 3
    if len(parts) == 2:
        return parts[0] * parts[1] * min(parts)
    return math.prod(parts)


def suite_grid(repo_root: pathlib.Path, suite_meta: dict, target_profile: str, vendor: str) -> dict:
    suite_path = resolve_path(suite_meta["file"], repo_root)
    suite = load_yaml(suite_path, f"suite {suite_meta.get('suite', suite_meta.get('id', ''))}")
    runs = suite.get("runs") or []
    if not runs:
        fail(EXIT_USAGE, f"suite {suite_path} declares no runs")
    run = runs[0]
    threads = ((run.get("profile_threads") or {}).get(target_profile)
               or run.get("threads") or [])
    dtypes = run.get("dtypes") or []
    orders = run.get("order") or [""]
    groups = suite.get("family_groups") or {}
    vendor_families = (run.get("vendor_families") or {}).get(vendor)
    populations = run.get("populations") or []
    engines = [str(e) for e in (run.get("engines") or [])]
    expected_engines: list[str] = []
    if engines:
        campaign_path = repo_root / "benchmarks" / "campaign.yaml"
        if campaign_path.is_file():
            campaign = load_yaml(campaign_path, "campaign descriptor")
            providers = set(campaign.get("vendor_providers") or [])
            engine_map = campaign.get("engines") or {}
            expected_engines = [
                e for e in engines
                if engine_map.get(e) not in providers or engine_map.get(e) == vendor
            ]
        else:
            expected_engines = [
                e for e in engines if not e.startswith("lapack-") or e.endswith("-" + vendor)
            ]
    candidates: list[dict] = []
    for pi, pop in enumerate(populations):
        regime = str(pop.get("regime"))
        families: list[str] = []
        for group in pop.get("groups") or []:
            for family in groups.get(group) or []:
                if vendor_families is not None and family not in vendor_families:
                    continue
                if family not in families:
                    families.append(family)
        for fi, family in enumerate(families):
            for ni, shape in enumerate(pop.get("n") or []):
                for di, dtype in enumerate(dtypes):
                    for oi, order in enumerate(orders):
                        for ti, nthreads in enumerate(threads):
                            work = shape_work(str(shape), family)
                            candidates.append({
                                "regime": regime,
                                "family": family,
                                "shape": str(shape),
                                "dtype": str(dtype),
                                "order": str(order),
                                "threads": str(nthreads),
                                "work": work,
                                "sort_key": (work, int(nthreads), pi, fi, ni, di, oi, ti),
                            })
    if not candidates:
        fail(EXIT_USAGE, f"suite {suite_path} declares no grid cells for vendor {vendor}")
    candidates.sort(key=lambda c: c["sort_key"])
    return {"engines": expected_engines, "candidates": candidates}


def cell_label(cell: dict) -> str:
    return (f"{cell.get('regime')}/{cell.get('family')}/{cell.get('shape')}/"
            f"{cell.get('dtype')}/{cell.get('order')}/{cell.get('threads')}T")


def matching_runs(history_dir: pathlib.Path, target_profile: str, suite: str,
                  vendor: str) -> list[tuple[pathlib.Path, dict]]:
    if not history_dir.is_dir():
        return []
    matches = []
    for run_yaml in history_dir.rglob("run.yaml"):
        try:
            data = yaml.safe_load(run_yaml.read_text())
        except Exception:
            continue
        if not isinstance(data, dict):
            continue
        if data.get("target_profile") != target_profile or data.get("suite_id") != suite:
            continue
        if (data.get("vendor") or {}).get("name") != vendor:
            continue
        timestamp = str(data.get("timestamp") or "")
        matches.append((timestamp, run_yaml.stat().st_mtime, str(run_yaml), run_yaml, data))
    matches.sort(key=lambda item: (item[0], item[1], item[2]), reverse=True)
    return [(item[3], item[4]) for item in matches]


def record_grid_units(manifest: dict) -> set[tuple[str, str, str, str, str, str]]:
    spec = manifest.get("run_spec") or {}
    counts = (manifest.get("threads") or {}).get("counts") or []
    dtypes = spec.get("dtypes") or []
    orders = spec.get("order") or [""]
    units = set()
    for pop in spec.get("populations") or []:
        for family in pop.get("families") or []:
            for shape in pop.get("n") or []:
                for dtype in dtypes:
                    for order in orders:
                        for threads in counts:
                            units.add((str(pop.get("regime")), str(family), str(shape),
                                       str(dtype), str(order), str(threads)))
    return units


def parse_shape(row: dict) -> str:
    m, n, k = row.get("m", ""), row.get("n", ""), row.get("k", "")
    if k:
        return f"{m}x{k}x{n}"
    return str(n) if m == n else f"{m}x{n}"


def estimate_from_records(profile: dict, repo_root: pathlib.Path, suite: str, vendor: str,
                          grid_candidates: list[dict], expected_engines: list[str]
                          ) -> tuple[list[dict], list[str]]:
    record_cfg = profile.get("record_dir") or {}
    history = resolve_path(record_cfg.get("history", "data/results"), repo_root)
    target_profile = profile["target_profile"]
    expected_units = {
        (c["regime"], c["family"], c["shape"], c["dtype"], c["order"], c["threads"])
        for c in grid_candidates
    }
    candidates = matching_runs(history, target_profile, suite, vendor)
    if not candidates:
        fail(EXIT_WALLTIME, f"cannot estimate walltime for suite={suite} vendor={vendor}: "
                            f"no recorded run under {history} matches "
                            f"{target_profile}/{suite}/{vendor}")
    ranked = [(path, manifest, expected_units - record_grid_units(manifest))
              for path, manifest in candidates]
    # matching_runs is newest-first and sorted() is stable, so complete records
    # (0 missing units) come first newest-first, followed by partial records by
    # fewest missing units first, newest-first on ties.
    ordered = sorted(ranked, key=lambda r: len(r[2]))
    best_reason = ""
    for run_yaml, manifest, missing_spec in ordered:
        spec = manifest.get("run_spec") or {}
        measured_units = expected_units - missing_spec
        if expected_engines:
            missing_engines = set(expected_engines) - set(spec.get("engines") or [])
            if missing_engines:
                best_reason = best_reason or (
                    f"{run_yaml} does not cover the production engine(s) "
                    f"{sorted(missing_engines)}"
                )
                continue
        result_files = [str(n) for n in (manifest.get("result_files") or [])]
        run_files = [n for n in result_files if re.match(r"^run\d+-.*\.csv$", n)]
        run0_files = [n for n in run_files if n.startswith("run0-")]
        selected = run0_files or run_files
        if not selected:
            best_reason = best_reason or f"{run_yaml} names no run CSV result files"
            continue
        policy = manifest.get("timing_policy") or {}
        production_timing = (profile.get("walltime") or {}).get("production_timing") or {}
        prime_ms = float(production_timing.get(
            "prime_ms", policy.get("minimum_untimed_priming_ms", 250)))
        reps = int(production_timing.get(
            "reps", policy.get("repetitions", 5)))
        aa = int(production_timing.get(
            "aa", (manifest.get("run_spec") or {}).get("aa", 1)))
        run_dir = run_yaml.parent
        units: dict[tuple[str, str, str, str, str, str], dict] = {}
        seen_cells: set[tuple[tuple[str, str, str, str, str, str], str]] = set()
        seen_units: set[tuple[str, str, str, str, str, str]] = set()
        seq = 0
        error = ""
        for name in selected:
            csv_path = run_dir / name
            try:
                if not csv_path.is_file():
                    error = f"{run_yaml} names missing CSV {name}"
                    break
                with csv_path.open(encoding="utf-8", newline="") as handle:
                    for row in csv.DictReader(handle):
                        unit = (row.get("regime", ""), row.get("family", ""), parse_shape(row),
                                row.get("dtype", ""), row.get("order", ""), row.get("threads", ""))
                        engine = row.get("row", "")
                        status = row.get("status", "")
                        if unit not in units:
                            units[unit] = dict(zip(
                                ("regime", "family", "shape", "dtype", "order", "threads"), unit),
                                seconds=0.0, seq=seq)
                            seq += 1
                        if status == "skipped":
                            seen_cells.add((unit, engine))
                            seen_units.add(unit)
                            continue
                        if status != "ok":
                            error = (f"{run_yaml}: row {unit}/{engine} "
                                     f"has status {status!r}")
                            break
                        try:
                            total_ms = float(row.get("total_ms") or "")
                        except (TypeError, ValueError):
                            total_ms = float("nan")
                        if not math.isfinite(total_ms) or total_ms <= 0:
                            error = f"{run_yaml}: ok row for {unit}/{engine} has invalid total_ms"
                            break
                        seen_cells.add((unit, engine))
                        seen_units.add(unit)
                        cell_sec = aa * (prime_ms / 1000.0 + reps * total_ms / 1000.0)
                        units[unit]["seconds"] += cell_sec
            except (OSError, UnicodeError, csv.Error) as exc:
                error = f"{run_yaml}: cannot read CSV {name}: {exc}"
                break
            if error:
                break
        if error:
            best_reason = best_reason or error
            continue
        if expected_engines:
            missing_cells = {(unit, engine) for unit in measured_units
                             for engine in expected_engines} - seen_cells
            if missing_cells:
                best_reason = best_reason or (
                    f"{run_yaml} has no CSV row for {len(missing_cells)} "
                    f"grid-unit/engine cell(s), e.g. {sorted(missing_cells)[0]}"
                )
                continue
        missing_units = measured_units - seen_units
        if missing_units:
            best_reason = best_reason or (
                f"{run_yaml} has no CSV row for {len(missing_units)} "
                f"grid unit(s), e.g. {sorted(missing_units)[0]}"
            )
            continue
        if missing_spec:
            donors = {}
            for unit in record_grid_units(manifest) & seen_units:
                cell = units[unit]
                if cell["seconds"] <= 0 or any(
                    (unit, engine) not in seen_cells for engine in expected_engines
                ):
                    continue
                donors.setdefault((unit[0], unit[1], unit[3]), []).append(unit)
            missing_donors = [unit for unit in missing_spec
                              if (unit[0], unit[1], unit[3]) not in donors]
            if missing_donors:
                count = len(missing_donors)
                affected = f"{count} affected unit(s)"
                if count < len(expected_units):
                    affected += f" ({count} of {len(expected_units)} selected units)"
                best_reason = best_reason or (
                    f"{run_yaml} has no measured donor for {min(missing_donors)} "
                    f"({affected}; no timed unit with the same regime, family and dtype; "
                    f"skipped rows carry no time)"
                )
                continue
            for unit in sorted(missing_spec):
                regime, family, shape, dtype, order, threads = unit
                pool = donors[(regime, family, dtype)]
                # Prefer the same thread count and order, then the same thread count.
                pool = ([d for d in pool if (d[5], d[4]) == (threads, order)]
                        or [d for d in pool if d[5] == threads] or pool)
                # Slowest donor; ties go to the smaller shape (larger extrapolation).
                donor = max(pool, key=lambda d: (units[d]["seconds"], -scaling_work(d[2])))
                # A donor on more threads is slowed by the thread ratio (linear-scaling bound).
                seconds = (units[donor]["seconds"]
                           * max(1, scaling_work(shape) / scaling_work(donor[2]))
                           * max(1, int(donor[5]) / int(threads)))
                units[unit] = dict(regime=regime, family=family, shape=shape, dtype=dtype,
                                   order=order, threads=threads, seq=seq, imputed=True,
                                   seconds=seconds)
                seq += 1
        cells = [cell for unit, cell in units.items() if unit in expected_units]
        if not cells or sum(c["seconds"] for c in cells) <= 0:
            best_reason = best_reason or f"{run_yaml} has no positive timed rows for the grid"
            continue
        order: dict[str, int] = {}
        for candidate in grid_candidates:
            order.setdefault(candidate["regime"], len(order))
        cells.sort(key=lambda c: (order.get(c["regime"], len(order)), c["seq"]))
        try:
            evidence = [str(run_yaml), hashlib.sha256(run_yaml.read_bytes()).hexdigest()]
            evidence.extend(hashlib.sha256((run_dir / name).read_bytes()).hexdigest()
                            for name in selected)
        except OSError as exc:
            best_reason = best_reason or f"{run_yaml}: cannot read record files: {exc}"
            continue
        if missing_spec:
            evidence.append("bootstrap:" + json.dumps(sorted(missing_spec)))
        return cells, evidence
    reason = best_reason or "no record covers the production grid"
    fail(EXIT_WALLTIME, f"cannot estimate walltime for suite={suite} vendor={vendor}: "
                        f"no usable record covers the production grid; "
                        f"best candidate: {reason}")


def required_walltime_sec(profile: dict, raw_cell_seconds: float) -> int:
    wt = profile.get("walltime") or {}
    safety = float(wt.get("safety_factor", 2.0))
    fixed = int(wt.get("fixed_overhead_sec", 3600))
    step = int(wt.get("round_up_sec", 300))
    return round_up_seconds(fixed + safety * raw_cell_seconds, step)


def split_plan(profile: dict, suite: str, vendor: str, cells: list[dict]) -> list[str]:
    wt = profile.get("walltime") or {}
    max_sec = int(wt.get("max_sec", 43200))
    lines: list[str] = []
    chunks: list[list[dict]] = []
    current: list[dict] = []
    current_raw = 0.0
    for cell in cells:
        single = required_walltime_sec(profile, cell["seconds"])
        if single > max_sec:
            source = (" (bootstrap estimate, not a measurement of this cell)"
                      if cell.get("imputed") else "")
            fail(EXIT_WALLTIME, f"{suite}/{vendor} cell {cell_label(cell)} alone requires "
                                f"{format_duration(single)}{source}, exceeding the partition "
                                f"maximum {format_duration(max_sec)}")
        trial_raw = current_raw + cell["seconds"]
        trial = required_walltime_sec(profile, trial_raw)
        if current and trial > max_sec:
            chunks.append(current)
            current = [cell]
            current_raw = cell["seconds"]
        else:
            current.append(cell)
            current_raw = trial_raw
    if current:
        chunks.append(current)
    offset = 0
    for index, chunk in enumerate(chunks, 1):
        need = required_walltime_sec(profile, sum(c["seconds"] for c in chunk))
        end = offset + len(chunk)
        kept = [cell_label(c) for c in chunk]
        deferred = [cell_label(c) for c in cells[end:]]
        lines.append(
            f"split_plan suite={suite} vendor={vendor} job={index} "
            f"cells={len(chunk)} imputed={sum(bool(c.get('imputed')) for c in chunk)} "
            f"walltime={format_duration(need)} "
            f"keep={json.dumps(kept, separators=(',', ':'))} "
            f"defer={json.dumps(deferred, separators=(',', ':'))}"
        )
        offset = end
    return lines


DEFAULT_CAMPAIGN_DIR = "colmat-evo2"


def observed_hostname() -> str:
    """Local hostname checked against the bench host table (patchable in offline tests)."""
    return socket.gethostname()


def apply_bench_host(profile: dict, host_arg: str | None = None) -> dict | None:
    """Apply the toolkit bench host table entry selected by --host or the profile.

    A profile without a host and no --host keeps its own work_root, so fixture and ohtaka
    profiles are unchanged.  When a host is selected (by --host or profile["host"]), the
    host table entry takes precedence over any sbatch.work_root in the profile: the work
    root is derived from the host's work_root and campaign.  The local hostname must match
    the selected host entry or the run stops with EXIT_USAGE.  With the default evo2 entry
    the work root is the same ``$HOME/work/colmat-evo2`` path and every generated sbatch
    argv stays byte-identical.
    """
    if host_arg is not None:
        host_name = str(host_arg).strip()
        if not host_name:
            fail(EXIT_USAGE, "--host must not be empty")
    else:
        host_name = profile.get("host")
        if not host_name:
            return None
    try:
        from campaign_toolkit import hosts as bench_hosts
    except ImportError as exc:
        fail(EXIT_TOOLKIT, f"cannot import campaign_toolkit.hosts: {exc}")
    except RuntimeError as exc:
        # HostError (a RuntimeError) raised while hosts._load_table() runs at import.
        fail(EXIT_USAGE, f"cannot load campaign_toolkit host table: {exc}")
    try:
        host = bench_hosts.resolve_host(host_name)
    except bench_hosts.HostError as exc:
        fail(EXIT_USAGE, str(exc))
    try:
        observed = observed_hostname()
    except OSError as exc:
        fail(EXIT_USAGE, f"cannot determine the local hostname: {exc}")
    try:
        bench_hosts.check_hostname(host, observed)
    except bench_hosts.HostError as exc:
        fail(EXIT_USAGE, str(exc))
    campaign = profile.get("campaign") or DEFAULT_CAMPAIGN_DIR
    sb = profile.setdefault("sbatch", {})
    sb["work_root"] = bench_hosts.work_dir(host, campaign)
    profile["host"] = host.name
    profile["host_work_root"] = bench_hosts.work_root(host)
    return host


def job_checkout(profile: dict, repo_root: pathlib.Path, cell: str, vendor: str) -> str:
    sb = profile["sbatch"]
    work_root = expand_env(sb.get("work_root", ""))
    if not work_root:
        fail(EXIT_USAGE, "host profile sbatch.work_root is empty")
    work_root_path = pathlib.Path(work_root)
    if not work_root_path.is_absolute():
        work_root_path = (repo_root / work_root_path).resolve()
    return expand_env(sb.get("checkout_template", "")).format(
        work_root=str(work_root_path), cell=cell, vendor=vendor)


def _reject_afterok_dependency(dep: str) -> None:
    if re.search(r"(?:^|[,?;])afterok(?::|$)", dep.strip().lower()):
        fail(
            EXIT_USAGE,
            f"refusing forbidden afterok dependency {dep!r}; "
            f"production chains must use {CHAIN_DEPENDENCY_KIND}",
        )


def build_sbatch_argv(profile: dict, named: dict,
                      extra_script_args: list[str] | None = None) -> tuple[list[str], str]:
    required = ("cell", "vendor", "suite", "checkout", "walltime", "script", "job_name")
    missing = [key for key in required if not str(named.get(key, "")).strip()]
    if missing:
        fail(EXIT_USAGE, "missing required sbatch argument(s): " + ", ".join(missing))
    sb = profile["sbatch"]
    allowed_cells = sb.get("allowed_cells")
    if allowed_cells and named["cell"] not in allowed_cells:
        fail(EXIT_USAGE, f"invalid cell {named['cell']!r}; allowed: {allowed_cells}")
    allowed_vendors = (profile.get("grid") or {}).get("vendors") or sb.get("allowed_vendors")
    if allowed_vendors and named["vendor"] not in allowed_vendors:
        fail(EXIT_USAGE, f"invalid vendor {named['vendor']!r}; allowed: {allowed_vendors}")
    program = command_list(sb.get("program", "sbatch"))
    base_args = [expand_env(str(item)) for item in sb.get("base_args") or []]
    # One exclusive job per cell (#337): the measurement needs the whole node, so a profile
    # that lost the flag is refused here instead of submitting a shared-node job.
    if "--exclusive" not in base_args:
        fail(EXIT_USAGE, "host profile sbatch.base_args must contain --exclusive")
    for idx, arg in enumerate(base_args):
        if arg.startswith("--dependency="):
            _reject_afterok_dependency(arg.split("=", 1)[1])
        elif arg in {"--dependency", "-d"} and idx + 1 < len(base_args):
            _reject_afterok_dependency(base_args[idx + 1])
        elif arg.startswith("-d") and len(arg) > 2:
            _reject_afterok_dependency(arg[2:])
    argv = [*program, *base_args]
    checkout = str(named["checkout"])
    argv.append(f"--chdir={checkout}")
    argv.append(f"--job-name={named['job_name']}")
    argv.append(f"--time={named['walltime']}")
    if named.get("dependency"):
        dep = str(named["dependency"]).strip()
        _reject_afterok_dependency(dep)
        argv.append(f"--dependency={dep}")
    argv.append(str(named["script"]))
    argv.append(str(named["cell"]))
    argv.append(str(named["vendor"]))
    if extra_script_args:
        argv.append("--")
        argv.extend(str(a) for a in extra_script_args)
    return argv, checkout


def submit_sbatch(profile: dict, named: dict,
                  extra_script_args: list[str] | None = None,
                  env_overrides: dict[str, str] | None = None) -> str:
    argv, cwd = build_sbatch_argv(profile, named, extra_script_args)
    if not pathlib.Path(cwd).is_dir():
        fail(EXIT_USAGE, f"job checkout directory does not exist: {cwd}")
    env = dict(os.environ)
    # The recorder pin is this job's thread row's observer set, or none: an exported value in
    # the submitter's shell would otherwise reach a job whose row declares no observer.
    observer_env = (profile.get("smoke") or {}).get("observer_env")
    if observer_env:
        env.pop(str(observer_env), None)
    env.update(env_overrides or {})
    env.pop("SBATCH_DEPENDENCY", None)
    env["EVO2_WALLTIME_ESTIMATE"] = str(named["walltime"])
    try:
        result = subprocess.run(argv, cwd=cwd, env=env, text=True, capture_output=True)
    except OSError as exc:
        fail(EXIT_SUBMIT, f"cannot run sbatch {' '.join(argv)}: {exc}")
    if result.returncode != 0:
        fail(EXIT_SUBMIT, f"sbatch failed (rc={result.returncode}): {' '.join(argv)}\n"
                          f"{result.stderr.strip()}")
    line = next((ln.strip() for ln in result.stdout.splitlines() if ln.strip()), "")
    if not line:
        fail(EXIT_SUBMIT, f"sbatch returned no job id for {' '.join(argv)}")
    job_id = line.split(";", 1)[0].strip()
    if not re.fullmatch(r"[0-9A-Za-z_.-]+", job_id):
        fail(EXIT_SUBMIT, f"sbatch returned an invalid job id {job_id!r}")
    return job_id


DISABLED_ACCOUNTING_STORAGE_TYPES = {"(null)", "none", "accounting_storage/none"}


def _scontrol_command(profile: dict) -> list[str] | None:
    slurm = profile.get("slurm") or {}
    configured = slurm.get("scontrol_command")
    if configured:
        return command_list(configured)
    accounting = command_list(slurm.get("accounting_command", "sacct"))
    if accounting == ["sacct"] and shutil.which("scontrol"):
        return ["scontrol"]
    return None


def partition_from_base_args(profile: dict) -> str | None:
    sb = profile.get("sbatch") or {}
    base_args = [expand_env(str(item)) for item in sb.get("base_args") or []]
    try:
        partition, _, _ = submit_guard.extract_sbatch_partition_and_time(base_args)
    except submit_guard.GuardError as exc:
        fail(EXIT_USAGE, exc.message)
    return partition


def check_jobs_against_partition_limit(
    profile: dict,
    walltimes: list[str],
    *,
    partition_time_limit: str | None = None,
    query_live: bool = True,
) -> None:
    """Verify every requested walltime fits within the target partition's TimeLimit.

    Fails closed when the partition cannot be resolved or when neither an offline
    `partition_time_limit` nor a working `scontrol` query is available.
    """
    partition = partition_from_base_args(profile)
    if not partition:
        fail(
            EXIT_USAGE,
            "cannot determine target partition from host profile sbatch.base_args; "
            "declare --partition=<name> or -p <name>",
        )
    override = str(partition_time_limit).strip() if partition_time_limit is not None else ""
    if override:
        limit_spec = override
    else:
        if not query_live:
            fail(
                EXIT_WALLTIME,
                f"cannot verify partition {partition!r} TimeLimit without live scontrol; "
                f"pass --partition-time-limit <SPEC> for offline use",
            )
        scontrol_cmd = _scontrol_command(profile)
        if not scontrol_cmd:
            fail(
                EXIT_WALLTIME,
                f"cannot query partition {partition!r} TimeLimit: no scontrol configured or on PATH; "
                f"pass --partition-time-limit <SPEC> when Slurm is absent",
            )
        try:
            limit_raw, _ = submit_guard.query_partition_timelimit(
                partition, scontrol_cmd=scontrol_cmd
            )
        except submit_guard.GuardError as exc:
            fail(EXIT_WALLTIME, exc.message)
        limit_spec = limit_raw
    for wt in walltimes:
        try:
            submit_guard.check_partition_time_limit(
                partition, wt, partition_time_limit=limit_spec
            )
        except submit_guard.GuardError as exc:
            fail(EXIT_WALLTIME, exc.message)


def accounting_storage_disabled(profile: dict) -> tuple[bool, list[str] | None]:
    """Inspect `scontrol show config` for disabled accounting storage.

    Returns (True, scontrol_cmd) when AccountingStorageType is disabled (e.g.
    `(null)` or `accounting_storage/none`), (False, None) when accounting
    storage is enabled or scontrol probing does not apply. Fails closed
    (EXIT_SMOKE) if scontrol fails or omits AccountingStorageType.
    """
    scontrol_cmd = _scontrol_command(profile)
    if not scontrol_cmd:
        return False, None
    argv = [*scontrol_cmd, "show", "config"]
    try:
        result = subprocess.run(argv, text=True, capture_output=True)
    except OSError as exc:
        fail(EXIT_SMOKE, f"cannot run scontrol show config ({' '.join(argv)}): {exc}")
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        fail(EXIT_SMOKE, f"scontrol show config failed (rc={result.returncode}): {detail}")
    match = re.search(r"^\s*AccountingStorageType\s*=\s*(\S+)\s*$",
                      result.stdout, re.MULTILINE)
    if not match:
        fail(EXIT_SMOKE, "scontrol show config output did not declare AccountingStorageType")
    if match.group(1).strip().lower() in DISABLED_ACCOUNTING_STORAGE_TYPES:
        return True, scontrol_cmd
    return False, None


def _parse_scontrol_job_line(stdout: str, job_id: str) -> tuple[str, str]:
    matched_line = None
    for raw_line in stdout.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        id_match = re.search(r"(?:^|\s)JobId=(\S+)", line)
        if id_match and id_match.group(1) == job_id:
            matched_line = line
            break
    if matched_line is None:
        fail(EXIT_SMOKE, f"scontrol show job -o returned no parseable row for job {job_id}")
    state_match = re.search(r"(?:^|\s)JobState=(\S+)", matched_line)
    exit_match = re.search(r"(?:^|\s)ExitCode=(\S+)", matched_line)
    if not state_match or not state_match.group(1):
        fail(EXIT_SMOKE, f"scontrol show job -o output for job {job_id} is missing JobState")
    if not exit_match or not re.fullmatch(r"\d+:\d+", exit_match.group(1)):
        bad = exit_match.group(1) if exit_match else None
        fail(EXIT_SMOKE, f"scontrol show job -o output for job {job_id} has invalid or "
                         f"missing ExitCode {bad!r}")
    return state_match.group(1).upper(), exit_match.group(1)


def scontrol_status(profile: dict, scontrol_cmd: list[str], job_id: str) -> tuple[str, str]:
    slurm = profile.get("slurm") or {}
    args = slurm.get("scontrol_job_args") or ["show", "job", "-o", "{job_id}"]
    placeholders = {"job_id": job_id}
    argv = [*scontrol_cmd, *command_list(args, placeholders)]
    try:
        result = subprocess.run(argv, text=True, capture_output=True)
    except OSError as exc:
        fail(EXIT_SMOKE, f"cannot run scontrol show job for job {job_id}: {exc}")
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        fail(EXIT_SMOKE, f"scontrol show job failed for job {job_id} (rc={result.returncode}): "
                         f"{detail}")
    return _parse_scontrol_job_line(result.stdout, job_id)


def accounting_status(
    profile: dict, job_id: str, *, include_reason: bool = False,
) -> tuple[str | None, str | None, str | None]:
    slurm = profile.get("slurm") or {}
    command = slurm.get("accounting_command", "sacct")
    args = slurm.get("accounting_args") or [
        "-j", "{job_id}", "--format=JobID,State,ExitCode", "-P", "-X", "-n"
    ]
    placeholders = {"job_id": job_id}
    argv = command_list(command, placeholders)
    argv.extend(command_list(args, placeholders))
    if include_reason:
        argv.append("--format=JobID,State,ExitCode,Reason%40")
    try:
        result = subprocess.run(argv, text=True, capture_output=True)
    except OSError as exc:
        fail(EXIT_SMOKE, f"cannot run accounting command for job {job_id}: {exc}")
    if result.returncode != 0:
        fail(EXIT_SMOKE, f"accounting command failed for job {job_id} (rc={result.returncode}): "
                         f"{result.stderr.strip()}")
    for line in result.stdout.splitlines():
        fields = [f.strip() for f in line.strip().split("|")]
        if len(fields) >= 3 and fields[0] == job_id:
            reason = fields[3] if len(fields) >= 4 else None
            return fields[1].upper(), fields[2], reason or None
    return None, None, None


def judge_smoke(profile: dict, job_id: str,
                backend: tuple[bool, list[str] | None] | None = None) -> None:
    slurm = profile.get("slurm") or {}
    interval = float(slurm.get("poll_interval_sec", 30))
    timeout = float(slurm.get("smoke_timeout_sec", 86400))
    use_scontrol, scontrol_cmd = (
        accounting_storage_disabled(profile) if backend is None else backend
    )
    started = time.monotonic()
    waiting = {"PENDING", "RUNNING", "CONFIGURING", "COMPLETING", "SUSPENDED",
               "REQUEUED", "RESIZING", "REQUEUE_HOLD", "POWER_UP_NODE"}
    while True:
        if use_scontrol:
            assert scontrol_cmd is not None
            state, exitcode = scontrol_status(profile, scontrol_cmd, job_id)
        else:
            state, exitcode, _ = accounting_status(profile, job_id)
        if state in waiting or (not use_scontrol and state is None and exitcode is None):
            if time.monotonic() - started >= timeout:
                fail(EXIT_SMOKE, f"smoke job {job_id} did not finish within {int(timeout)}s "
                                 f"(last state {state or 'no accounting row'})")
            if interval > 0:
                time.sleep(interval)
            continue
        if state == "COMPLETED":
            if exitcode and re.fullmatch(r"0(?::0)?", exitcode.strip()):
                return
            fail(EXIT_SMOKE, f"smoke job {job_id} COMPLETED with non-zero exit code {exitcode!r}")
        fail(EXIT_SMOKE, f"smoke job {job_id} ended in state {state!r} (exit {exitcode!r})")


def _parse_scontrol_job_fields(
    stdout: str, job_id: str
) -> tuple[str | None, str | None, str | None] | None:
    """Parse `(JobState, ExitCode, Reason)` for `job_id`, or None if absent."""
    matched_line = None
    for raw_line in stdout.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        id_match = re.search(r"(?:^|\s)JobId=(\S+)", line)
        if id_match and id_match.group(1) == job_id:
            matched_line = line
            break
    if matched_line is None:
        return None
    state_match = re.search(r"(?:^|\s)JobState=(\S+)", matched_line)
    exit_match = re.search(r"(?:^|\s)ExitCode=(\S+)", matched_line)
    reason_match = re.search(r"(?:^|\s)Reason=(\S+)", matched_line)
    state = state_match.group(1).upper() if state_match and state_match.group(1) else None
    exitcode = exit_match.group(1) if exit_match and exit_match.group(1) else None
    reason = reason_match.group(1) if reason_match and reason_match.group(1) else None
    if reason and reason.lower() == "none":
        reason = None
    return state, exitcode, reason


def query_job_state(
    profile: dict[str, Any],
    job_id: str,
    backend: tuple[bool, list[str] | None] | None = None,
    *,
    defer_accounting_miss: bool = False,
) -> tuple[str, str | None, str | None]:
    """Query Slurm for a production job's `(state, exit_code, reason)`.

    Unlike `judge_smoke`, a missing/purged job is reported as `("MISSING", None, detail)`
    so reconciliation marks the cell `"not run"` instead of aborting the chain.
    """
    use_scontrol, scontrol_cmd = (
        accounting_storage_disabled(profile) if backend is None else backend
    )
    if use_scontrol:
        assert scontrol_cmd is not None
        slurm = profile.get("slurm") or {}
        args = slurm.get("scontrol_job_args") or ["show", "job", "-o", "{job_id}"]
        argv = [*scontrol_cmd, *command_list(args, {"job_id": job_id})]
        try:
            result = subprocess.run(argv, text=True, capture_output=True)
        except OSError as exc:
            return "MISSING", None, f"cannot run scontrol show job for job {job_id}: {exc}"
        if result.returncode != 0:
            detail = (result.stderr or result.stdout or "").strip()
            return "MISSING", None, detail or f"scontrol show job returned rc={result.returncode}"
        parsed = _parse_scontrol_job_fields(result.stdout, job_id)
        if parsed is None or not parsed[0]:
            return "MISSING", None, f"scontrol show job -o returned no row for job {job_id}"
        return parsed[0], parsed[1], parsed[2]
    try:
        state, exitcode, reason = accounting_status(profile, job_id, include_reason=True)
    except PreflightError as exc:
        return ("ACCOUNTING_PENDING" if defer_accounting_miss else "MISSING", None, exc.message)
    if not state:
        return ("ACCOUNTING_PENDING" if defer_accounting_miss else "MISSING",
                None, f"no accounting row for job {job_id}")
    return state, exitcode, reason


def _live_command(profile: dict, name: str) -> list[str]:
    slurm = profile.get("slurm") or {}
    if configured := slurm.get(f"{name}_command"):
        return command_list(configured)
    for value, program in (
        ((profile.get("sbatch") or {}).get("program", "sbatch"), "sbatch"),
        (slurm.get("scontrol_command", "scontrol"), "scontrol"),
        (slurm.get("accounting_command", "sacct"), "sacct"),
    ):
        argv = command_list(value)
        if len(argv) > 1 and pathlib.Path(argv[-1]).name == program:
            return [*argv[:-1], name]
    return [name]


def _unknown_job(detail: str) -> bool:
    return "invalid job id specified" in detail.lower()


def _live_job_state(profile: dict, job_id: str) -> tuple[str, str | None, str | None]:
    state, code, detail = query_job_state(
        profile, job_id, backend=(True, _live_command(profile, "scontrol")),
    )
    if state != "MISSING":
        return state, code, detail
    absent = _unknown_job(detail or "")
    argv = [*_live_command(profile, "squeue"), "-h", "-j", job_id, "-o", "%i,%T,%r"]
    try:
        result = subprocess.run(argv, text=True, capture_output=True, check=False)
    except OSError:
        pass
    else:
        if result.returncode == 0:
            for line in result.stdout.splitlines():
                fields = line.strip().split(",", 2)
                if len(fields) == 3 and fields[0] == job_id and fields[1]:
                    if _slurm_base_state(fields[1]) == "COMPLETED":
                        return "ACCOUNTING_PENDING", None, "squeue does not report the exit code"
                    return fields[1].upper(), None, fields[2]
            absent |= not result.stdout.strip()
        else:
            absent |= _unknown_job(result.stderr or result.stdout)
    if absent:
        return "MISSING", None, f"job {job_id} not found in live Slurm state"
    return "ACCOUNTING_PENDING", None, detail


def _dependency_hold(state: str, reason: str | None) -> bool:
    return (_slurm_base_state(state) == "PENDING"
            and (reason or "").strip().strip("()") == "DependencyNeverSatisfied")


def _cancel_held_job(profile: dict, job_id: str) -> tuple[str, str | None, str | None]:
    # A pending hold is not terminal in Slurm; afterany successors still wait.
    argv = [*_live_command(profile, "scancel"), "--state=PENDING", job_id]
    try:
        result = subprocess.run(argv, text=True, capture_output=True, check=False)
    except OSError as exc:
        fail(EXIT_PRODUCTION, f"cannot cancel held Slurm job {job_id}: {exc}")
    state, code, reason = _live_job_state(profile, job_id)
    if result.returncode:
        detail = (result.stderr or result.stdout).strip()
        if not _unknown_job(detail) and _dependency_hold(state, reason):
            fail(EXIT_PRODUCTION, f"cannot cancel held Slurm job {job_id} "
                                  f"(scancel rc={result.returncode}): {detail}")
    if _slurm_base_state(state) == "CANCELLED" and not reason:
        reason = "Slurm job held with DependencyNeverSatisfied"
    return state, code, reason


_ACCOUNTING_GRACE_SEC = 60


def _slurm_base_state(state: str | None) -> str:
    fields = (state or "").upper().split(maxsplit=1)
    return fields[0].rstrip("+") if fields else ""


def _slurm_state_is_active(slurm_state: str | None) -> bool:
    return _slurm_base_state(slurm_state) in _WAITING_SLURM_STATES | _RUNNING_SLURM_STATES


def _normalize_row_check(result: Any) -> tuple[bool | None, bool]:
    if isinstance(result, tuple) and len(result) == 2:
        return result[0], bool(result[1])
    return result, False


def job_record_dir(profile: dict[str, Any], job: dict[str, Any]) -> pathlib.Path:
    target_profile = profile.get("target_profile")
    record_template = (profile.get("record_dir") or {}).get("job_template")
    if not target_profile or not record_template:
        fail(EXIT_USAGE, "host profile must declare target_profile and record_dir.job_template")
    return pathlib.Path(record_template.format(
        checkout=job["checkout"],
        target_profile=target_profile,
        suite=job["suite"],
        vendor=job["vendor"],
    ))


def inspect_job_record_row(
    record_dir: pathlib.Path,
    job_id: str,
    *,
    expected_suite: str | None = None,
    expected_vendor: str | None = None,
    expected_threads: str | None = None,
    before: set[str] | None = None,
) -> tuple[bool, bool, pathlib.Path | None]:
    """Check whether `job_id` wrote a matching record `run.yaml` with at least one row.

    Returns `(produced_row, has_failed_row, run_yaml_path)`:
      - `produced_row` is True iff an unambiguous `*-j<job_id>/run.yaml` exists under
        `record_dir`, parses as a mapping matching the cell's identity (when declared),
        and at least one referenced run CSV contains a matching measurement row.
      - `has_failed_row` is True iff `produced_row` is True and the manifest records
        `failed_cells`, `threads.allocation.ok == False`, or any matching CSV row has a
        non-ok/non-skipped status (such as `failed`).
    """
    after = list_run_yamls(record_dir)
    candidates = after - before if before is not None else after
    matches = sorted(
        pathlib.Path(p) for p in candidates
        if pathlib.Path(p).parent.name.endswith(f"-j{job_id}")
    )
    if len(matches) != 1:
        return False, False, None
    run_yaml = matches[0]
    try:
        text = run_yaml.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return False, False, run_yaml
    try:
        data = yaml.safe_load(text) if yaml is not None else json.loads(text)
    except Exception:
        return False, False, run_yaml
    if not isinstance(data, dict):
        return False, False, run_yaml

    if expected_suite is not None and data.get("suite_id"):
        if str(data["suite_id"]).strip() != str(expected_suite).strip():
            return False, False, run_yaml
    vendor_meta = data.get("vendor")
    if expected_vendor is not None and isinstance(vendor_meta, dict) and vendor_meta.get("name"):
        if str(vendor_meta["name"]).strip() != str(expected_vendor).strip():
            return False, False, run_yaml
    threads_meta = data.get("threads")
    if expected_threads is not None and isinstance(threads_meta, dict):
        counts = threads_meta.get("counts")
        if isinstance(counts, list) and counts:
            if str(expected_threads).strip() not in {str(t).strip() for t in counts}:
                return False, False, run_yaml

    manifest_failed = bool(data.get("failed_cells"))
    if isinstance(threads_meta, dict):
        alloc = threads_meta.get("allocation")
        if isinstance(alloc, dict) and alloc.get("ok") is False:
            manifest_failed = True

    result_files = [
        str(name) for name in (data.get("result_files") or [])
        if re.fullmatch(r"run\d+-[^/\\]+\.csv", str(name)) and not str(name).endswith(".freq.csv")
    ]
    if not result_files:
        return False, False, run_yaml

    ok_rows = 0
    skipped_rows = 0
    failed_rows = 0
    for name in result_files:
        csv_path = run_yaml.parent / name
        if not csv_path.is_file():
            continue
        try:
            with csv_path.open(encoding="utf-8", newline="") as handle:
                reader = csv.DictReader(handle)
                fieldnames = [f.strip() for f in (reader.fieldnames or []) if f and f.strip()]
                if not fieldnames:
                    continue
                has_threads = "threads" in fieldnames
                has_status = "status" in fieldnames
                for row in reader:
                    if not any(
                        any((item or "").strip() for item in v)
                        if isinstance(v, list)
                        else (v or "").strip()
                        for v in row.values()
                    ):
                        continue
                    if expected_threads is not None and has_threads:
                        if (row.get("threads") or "").strip() != str(expected_threads).strip():
                            continue
                    if has_status:
                        row_status = (row.get("status") or "").strip().lower()
                        if row_status == "ok":
                            ok_rows += 1
                        elif row_status == "skipped":
                            skipped_rows += 1
                        else:
                            failed_rows += 1
                    else:
                        ok_rows += 1
        except (OSError, UnicodeError, csv.Error):
            continue

    total_rows = ok_rows + skipped_rows + failed_rows
    if total_rows <= 0:
        return False, False, run_yaml
    return True, bool(manifest_failed or failed_rows > 0), run_yaml


def classify_cell_status(
    slurm_state: str | None,
    exit_code: str | None = None,
    *,
    slurm_reason: str | None = None,
    produced_row: bool | None = None,
    has_failed_row: bool = False,
) -> tuple[str, str | None]:
    """Classify a cell into the run-record status taxonomy.

    A pending cell (including DependencyNeverSatisfied) is queued. Refused,
    cancelled, missing, and terminal jobs without a row are marked `"not run"`.
    """
    raw_state = (slurm_state or "").strip().upper()
    base = _slurm_base_state(raw_state)
    if not base or base in _NOT_RUN_SLURM_STATES:
        if base == "REFUSED":
            return CELL_STATUS_NOT_RUN, slurm_reason or "cell refused before running"
        if not base or base in {"MISSING", "NOT_FOUND", "UNKNOWN"}:
            return CELL_STATUS_NOT_RUN, slurm_reason or "job missing from Slurm state"
        return CELL_STATUS_NOT_RUN, slurm_reason or f"Slurm job ended in state {raw_state}"
    if base in _WAITING_SLURM_STATES:
        return CELL_STATUS_QUEUED, None
    if base in _RUNNING_SLURM_STATES:
        return CELL_STATUS_RUNNING, None
    if base == "COMPLETED":
        if exit_code is not None and re.fullmatch(r"0(?::0)?", str(exit_code).strip()):
            if produced_row is False:
                return CELL_STATUS_NOT_RUN, "Slurm job COMPLETED without producing a row"
            if has_failed_row:
                return CELL_STATUS_FAILED, "Slurm job COMPLETED with failed timing cell(s)"
            return CELL_STATUS_COMPLETED, None
    # Terminal non-zero / failed Slurm state (e.g. FAILED, TIMEOUT, OUT_OF_MEMORY, NODE_FAIL).
    if produced_row is False:
        return CELL_STATUS_NOT_RUN, f"Slurm job {raw_state} (exit {exit_code}) did not produce a row"
    if has_failed_row:
        return CELL_STATUS_FAILED, f"Slurm job {raw_state} (exit {exit_code}) with failed timing cell(s)"
    return CELL_STATUS_FAILED, f"Slurm job {raw_state} (exit {exit_code})"


def reconcile_chain_record(
    profile: dict[str, Any],
    record: dict[str, Any],
    *,
    backend: tuple[bool, list[str] | None] | None = None,
    row_checker: Callable[[dict[str, Any]], Any] | None = None,
    record_path: pathlib.Path | None = None,
) -> dict[str, Any]:
    """Refresh every cell in a chain run record from Slurm state without dropping cells.

    Cells that were refused before running stay `"not run"`. Submitted cells that are
    cancelled, missing, or ended without producing a row are marked `"not run"`.
    """
    cells = [dict(c) for c in record.get("cells") or []]
    resolved_backend = backend
    for cell in cells:
        job_id = cell.get("job_id")
        if not job_id:
            # Never drop or reclassify a refused or unsubmitted cell.
            continue
        if resolved_backend is None:
            resolved_backend = accounting_storage_disabled(profile)
        slurm_state, exit_code, slurm_reason = query_job_state(
            profile, str(job_id), backend=resolved_backend, defer_accounting_miss=True,
        )
        # A one-shot refresh cannot establish that an accounting miss has expired.
        if slurm_state == "ACCOUNTING_PENDING":
            continue
        is_active = _slurm_state_is_active(slurm_state)
        if is_active:
            produced_row = None
            has_failed_row = False
        elif row_checker is not None:
            produced_row, has_failed_row = _normalize_row_check(row_checker(cell))
        else:
            produced_row, has_failed_row = cell.get("produced_row"), False
        if (
            slurm_state == "MISSING"
            and cell.get("status") == CELL_STATUS_COMPLETED
            and produced_row is not False
        ):
            # A job that was already recorded as completed and later purged past MinJobAge
            # remains completed rather than reverting to "not run".
            continue
        status, reason = classify_cell_status(
            slurm_state,
            exit_code,
            slurm_reason=slurm_reason,
            produced_row=produced_row,
            has_failed_row=has_failed_row,
        )
        cell["slurm_state"] = slurm_state
        cell["produced_row"] = produced_row
        cell["status"] = status
        cell["reason"] = reason
    min_queued = int(record.get("min_queued_valid_cells") or MIN_QUEUED_VALID_CELLS)
    updated = build_chain_record(
        cells,
        smoke_job_id=record.get("smoke_job_id"),
        min_queued=min_queued,
    )
    if record_path is not None:
        write_chain_record(record_path, updated)
    return updated


def wait_and_reconcile_chain(
    profile: dict[str, Any],
    record: dict[str, Any],
    *,
    backend: tuple[bool, list[str] | None] | None = None,
    row_checker: Callable[[dict[str, Any]], Any] | None = None,
    record_path: pathlib.Path | None = None,
    timeout_sec: float | None = None,
    poll_interval_sec: float | None = None,
    refill: Callable[[dict[str, Any]], dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Poll submitted production jobs until every one reaches a terminal verdict.

    Uses the already-selected Slurm backend (`scontrol show job -o` when accounting
    storage is disabled, else `sacct`) and checks row presence via `row_checker` as each
    job reaches a terminal Slurm state. Updates `record_path` atomically on every state
    change and at completion. Never aborts early on a middle-job failure so downstream
    `afterany` jobs are also reconciled to their terminal states.
    """
    slurm = profile.get("slurm") or {}
    interval = (
        float(slurm.get("poll_interval_sec", 30))
        if poll_interval_sec is None else float(poll_interval_sec)
    )
    timeout = (
        float(slurm.get("production_timeout_sec", slurm.get("smoke_timeout_sec", 86400)))
        if timeout_sec is None else float(timeout_sec)
    )
    resolved_backend = accounting_storage_disabled(profile) if backend is None else backend
    cells = [dict(c) for c in record.get("cells") or []]
    min_queued = int(record.get("min_queued_valid_cells") or MIN_QUEUED_VALID_CELLS)
    started = time.monotonic()
    accounting_misses: dict[str, float] = {}

    while True:
        active_indices = [
            idx for idx, cell in enumerate(cells)
            if cell.get("job_id") and cell.get("status") in {CELL_STATUS_QUEUED, CELL_STATUS_RUNNING}
        ]
        changed = False
        for idx in active_indices:
            cell = cells[idx]
            job_id = str(cell["job_id"])
            slurm_state, exit_code, slurm_reason = query_job_state(
                profile, job_id, backend=resolved_backend,
                defer_accounting_miss=True,
            )
            if slurm_state == "ACCOUNTING_PENDING":
                now = time.monotonic()
                if now - accounting_misses.setdefault(job_id, now) < _ACCOUNTING_GRACE_SEC:
                    continue
                live = _live_job_state(profile, job_id)
            else:
                accounting_misses.pop(job_id, None)
                live = (_live_job_state(profile, job_id)
                        if _dependency_hold(slurm_state, slurm_reason) else None)
            if live is not None:
                slurm_state, exit_code, slurm_reason = live
                if _dependency_hold(slurm_state, slurm_reason):
                    slurm_state, exit_code, slurm_reason = _cancel_held_job(profile, job_id)
            if slurm_state == "ACCOUNTING_PENDING":
                continue
            is_active = _slurm_state_is_active(slurm_state)
            if is_active:
                produced_row = None
                has_failed_row = False
            elif row_checker is not None:
                produced_row, has_failed_row = _normalize_row_check(row_checker(cell))
            else:
                produced_row, has_failed_row = cell.get("produced_row"), False

            status, reason = classify_cell_status(
                slurm_state,
                exit_code,
                slurm_reason=slurm_reason,
                produced_row=produced_row,
                has_failed_row=has_failed_row,
            )
            previous = (
                cell.get("slurm_state"),
                cell.get("produced_row"),
                cell.get("status"),
                cell.get("reason"),
            )
            if previous != (slurm_state, produced_row, status, reason):
                cell["slurm_state"] = slurm_state
                cell["produced_row"] = produced_row
                cell["status"] = status
                cell["reason"] = reason
                changed = True
                if not is_active:
                    print(
                        f"reconciled production cell={cell['cell_id']} job={job_id} "
                        f"slurm_state={slurm_state} produced_row={produced_row} "
                        f"status={status}",
                        file=sys.stderr,
                        flush=True,
                    )

        current = build_chain_record(
            cells,
            smoke_job_id=record.get("smoke_job_id"),
            min_queued=min_queued,
        )
        submitted = False
        if refill is not None and any(c["status"] == CELL_STATUS_UNSUBMITTED for c in cells):
            accepted_before = sum(bool(c.get("job_id")) for c in cells)
            updated = refill(current)
            cells = updated["cells"]
            changed |= updated != current
            current = updated
            submitted = sum(bool(c.get("job_id")) for c in cells) > accepted_before
        if changed and record_path is not None:
            write_chain_record(record_path, current)

        still_active = [
            cell for cell in cells
            if cell.get("job_id") and cell.get("status") in {CELL_STATUS_QUEUED, CELL_STATUS_RUNNING}
        ]
        if not still_active:
            if record_path is not None:
                write_chain_record(record_path, current)
            return current

        if time.monotonic() - started >= timeout:
            if record_path is not None:
                write_chain_record(record_path, current)
            pending_desc = ", ".join(
                f"{c['cell_id']}(job={c['job_id']},state={c['slurm_state']})"
                for c in still_active
            )
            where = f" (run record: {record_path})" if record_path else ""
            fail(
                EXIT_PRODUCTION,
                f"production chain did not reach a terminal verdict within {int(timeout)}s: "
                f"{pending_desc}{where}",
            )
        # Verify a fresh batch immediately rather than assuming sbatch left it queued.
        if interval > 0 and not submitted:
            time.sleep(interval)


def top_up_chain(
    profile: dict[str, Any],
    record: dict[str, Any],
    planned_jobs: dict[str, dict[str, Any]],
    *,
    min_queued: int = MIN_QUEUED_VALID_CELLS,
    backend: tuple[bool, list[str] | None] | None = None,
    row_checker: Callable[[dict[str, Any]], bool | None] | None = None,
    record_path: pathlib.Path | None = None,
    validator_fn: Callable[[dict[str, Any]], None] | None = None,
    refresh: bool = True,
) -> dict[str, Any]:
    """Maintain at least `min_queued` valid cells queued while unsubmitted work remains.

    Reconciles active Slurm jobs, skips any invalid or refused cell by marking it
    `"not run"`, and submits subsequent valid cells with `afterany` chaining until
    at least `min_queued` valid cells are queued (or no unsubmitted cells remain).
    """
    if min_queued < 1:
        fail(EXIT_USAGE, f"min_queued must be >= 1, got {min_queued}")
    updated = reconcile_chain_record(
        profile, record, backend=backend, row_checker=row_checker, record_path=None
    ) if refresh else record
    cells = [dict(c) for c in updated["cells"]]
    # Attach new submissions only to the last still-active Slurm job; completed/purged
    # predecessors must not be passed as a Slurm dependency.
    last_active_id: str | None = None
    for cell in cells:
        if cell.get("job_id") and cell.get("status") in {CELL_STATUS_QUEUED, CELL_STATUS_RUNNING}:
            last_active_id = str(cell["job_id"])
    queued_valid = sum(1 for c in cells if c.get("status") == CELL_STATUS_QUEUED)
    for cell in cells:
        if queued_valid >= min_queued:
            break
        if cell.get("status") != CELL_STATUS_UNSUBMITTED:
            continue
        job = planned_jobs.get(cell["cell_id"])
        if job is None:
            cell["status"] = CELL_STATUS_NOT_RUN
            cell["slurm_state"] = "REFUSED"
            cell["reason"] = f"missing job specification for {cell['cell_id']}"
            continue
        try:
            if validator_fn is not None:
                validator_fn(job)
            named = dict(job["named"])
            dep = chain_dependency(last_active_id)
            if dep:
                named["dependency"] = dep
            else:
                named.pop("dependency", None)
            job_id = submit_sbatch(
                profile, named, job.get("extra"), env_overrides=job.get("env")
            )
        except PreflightError as exc:
            cell["status"] = CELL_STATUS_NOT_RUN
            cell["slurm_state"] = "REFUSED"
            cell["reason"] = exc.message
            cell["job_id"] = None
            cell["dependency"] = None
            continue
        cell["job_id"] = job_id
        cell["dependency"] = dep
        cell["status"] = CELL_STATUS_QUEUED
        cell["slurm_state"] = "PENDING"
        cell["reason"] = None
        last_active_id = job_id
        queued_valid += 1
    result = build_chain_record(
        cells,
        smoke_job_id=updated.get("smoke_job_id"),
        min_queued=min_queued,
    )
    if record_path is not None:
        write_chain_record(record_path, result)
    return result


def list_run_yamls(directory: pathlib.Path) -> set[str]:
    if not directory.is_dir():
        return set()
    return {str(p.resolve()) for p in directory.rglob("run.yaml")}


def validate_record(profile: dict, repo_root: pathlib.Path, profile_dir: pathlib.Path,
                    record_path: pathlib.Path) -> list[str]:
    validator = profile.get("validator") or {}
    placeholders = {
        "record": str(record_path),
        "repo_root": str(repo_root),
        "profile_dir": str(profile_dir),
    }
    if "command" in validator:
        argv = command_list(validator["command"], placeholders)
        try:
            result = subprocess.run(argv, cwd=str(repo_root), text=True, capture_output=True)
        except OSError as exc:
            return [f"cannot run validator {' '.join(argv)}: {exc}"]
        if result.returncode != 0:
            output = (result.stderr or result.stdout or "").strip()
            return [output or f"validator exited {result.returncode}"]
        return []
    if "module" in validator:
        module_name = validator["module"]
        for entry in validator.get("pythonpath") or []:
            path = expand_env(entry)
            if not os.path.isabs(path):
                path = str((profile_dir / path).resolve())
            if path not in sys.path:
                sys.path.insert(0, path)
        descriptor_root = validator.get("descriptor_root")
        if descriptor_root:
            try:
                resolved_root = str(descriptor_root).replace("{repo_root}", str(repo_root))
                from campaign_toolkit import descriptor
                descriptor.set_root(resolve_path(resolved_root, repo_root))
            except Exception as exc:
                return [f"cannot set validator descriptor root: {exc}"]
        try:
            module = importlib.import_module(module_name)
            func = getattr(module, validator.get("function", "validate"))
            errors = func(str(record_path))
        except Exception as exc:
            return [f"validator raised {type(exc).__name__}: {exc}"]
        if errors is None:
            return []
        if isinstance(errors, bool):
            return [] if errors else ["validator returned False"]
        return [str(e) for e in errors]
    fail(EXIT_USAGE, "host profile validator needs 'command' or 'module'")


def smoke_candidates(profile: dict, candidates: list[dict]) -> list[dict]:
    selector = (profile.get("smoke") or {}).get("threads", "min")
    if selector == "min":
        value = min(int(c["threads"]) for c in candidates)
        return [c for c in candidates if int(c["threads"]) == value]
    if selector == "max":
        value = max(int(c["threads"]) for c in candidates)
        return [c for c in candidates if int(c["threads"]) == value]
    allowed = {item.strip() for item in str(selector).split(",") if item.strip()}
    filtered = [c for c in candidates if str(c["threads"]) in allowed]
    if not filtered:
        fail(EXIT_USAGE, f"host profile smoke.threads={selector!r} matches no grid cell")
    return filtered


def smoke_observer_cpus(profile: dict, repo_root: pathlib.Path,
                        target_profile: str, threads: str) -> str | None:
    path = resolve_path(profile.get("profiles_file") or "benchmarks/profiles.yaml", repo_root)
    if not path.is_file():
        return None
    data = load_yaml(path, "profiles declaration")
    entry = next((p for p in data.get("profiles") or []
                  if isinstance(p, dict) and p.get("name") == target_profile), None)
    if not entry:
        return None
    rows = entry.get("thread_rows") or []
    if not rows:
        return None
    for row in rows:
        if str(row.get("threads")) == str(threads):
            observer = str(row.get("observer") or "").strip()
            return observer or None
    fail(EXIT_USAGE, f"profile {target_profile!r} declares no thread row for "
                     f"smoke threads={threads}")


def select_smoke(profile: dict, jobs: list[dict],
                 profiles_by_suite: dict[str, dict]) -> tuple[dict, dict]:
    best: tuple[tuple, dict, dict] | None = None
    for job_index, job in enumerate(jobs):
        grid = profiles_by_suite[job["suite"]]["grids"][job["vendor"]]
        pool = smoke_candidates(profile, grid["candidates"])
        candidate = pool[0]
        key = (candidate["work"], int(candidate["threads"]), job_index) + candidate["sort_key"][2:]
        if best is None or key < best[0]:
            best = (key, job, candidate)
    assert best is not None
    return best[1], best[2]


def normalize_selection(values: list[str], allowed: list[str], kind: str) -> list[str]:
    selected: list[str] = []
    for raw in values:
        for item in str(raw).split(","):
            item = item.strip()
            if not item:
                continue
            if item == "all":
                for entry in allowed:
                    if entry not in selected:
                        selected.append(entry)
                continue
            if item not in allowed:
                fail(EXIT_USAGE, f"unknown {kind} {item!r}; allowed: {', '.join(allowed)} (or all)")
            if item not in selected:
                selected.append(item)
    if not selected:
        fail(EXIT_USAGE, f"at least one {kind} is required")
    return selected


def run(argv: list[str], profile_path: pathlib.Path) -> int:
    profile_dir = profile_path.resolve().parent
    try:
        profile = json.loads(profile_path.read_text())
    except (OSError, json.JSONDecodeError) as exc:
        fail(EXIT_USAGE, f"cannot read host profile {profile_path}: {exc}")
    repo_root = resolve_path(profile.get("repo_root", "."), profile_dir)
    grid_cfg = profile.get("grid") or {}
    suites_cfg = grid_cfg.get("suites") or {}
    allowed_suites = list(grid_cfg.get("suites_order") or suites_cfg.keys())
    vendors_cfg = grid_cfg.get("vendors") or []
    if not allowed_suites or not vendors_cfg:
        fail(EXIT_USAGE, "host profile grid must declare suites and vendors")
    for suite in allowed_suites:
        meta = suites_cfg.get(suite)
        if not isinstance(meta, dict):
            fail(EXIT_USAGE, f"host profile grid has no metadata for suite {suite!r}")
        meta.setdefault("suite", suite)

    parser = argparse.ArgumentParser(
        prog="submit-evo2",
        description="Fail-closed preflight, smoke verdict and chained Slurm submission "
                    "(one exclusive job per suite, vendor and thread count).",
    )
    parser.add_argument("--suite", action="append", required=True,
                        help="suite id, comma separated, or 'all'")
    parser.add_argument("--skip-suite", action="append", choices=allowed_suites, default=[],
                        help="exclude a suite id from the selection (repeatable)")
    parser.add_argument("--host", default=None,
                        help="bench host short name from campaign_toolkit/hosts.yaml "
                             "(default: the profile's host, evo2)")
    parser.add_argument("--vendor", action="append", required=True,
                        help="vendor arm, comma separated, or 'all'")
    parser.add_argument("--regimes", default=None,
                        help="measure only these declared regimes (comma separated)")
    parser.add_argument("--dry-run", action="store_true",
                        help="check pins, placement and walltime; never submit even the smoke")
    parser.add_argument("--dry-run-receipt", type=pathlib.Path, required=True,
                        help="write on successful dry run; require a match before submission")
    parser.add_argument("--smoke-job", default=None,
                        help="reuse an already-queued smoke job id instead of submitting a duplicate")
    parser.add_argument("--partition-time-limit", default=None,
                        help="offline override for the target partition's TimeLimit "
                             "(e.g. 00:30:00) when Slurm is absent")
    parser.add_argument("--run-record", type=pathlib.Path, default=None,
                        help="path to write the JSON chain run record (default on live "
                             "submission: <dry-run-receipt>.run.json)")
    parser.add_argument("--min-queued", type=int, default=MIN_QUEUED_VALID_CELLS,
                        help="minimum valid cells required to stay queued overnight for a "
                             f"multi-cell chain (default: {MIN_QUEUED_VALID_CELLS})")
    args = parser.parse_args(argv)
    apply_bench_host(profile, args.host)
    if args.smoke_job is not None and not re.fullmatch(r"[0-9A-Za-z_.-]+", args.smoke_job):
        fail(EXIT_USAGE, f"invalid --smoke-job id {args.smoke_job!r}")
    if args.min_queued < 1:
        fail(EXIT_USAGE, f"--min-queued must be >= 1, got {args.min_queued}")
    suites = [suite for suite in normalize_selection(args.suite, allowed_suites, "suite")
              if suite not in args.skip_suite]
    if not suites:
        fail(EXIT_USAGE, "--skip-suite leaves no suites selected")
    vendors = normalize_selection(args.vendor, vendors_cfg, "vendor")

    # Refuse ambient checkout/path overrides that would make the job run another tree than
    # the one whose pin was checked (Slurm exports the submitter environment by default).
    for name in profile.get("sbatch", {}).get("refuse_env") or []:
        if os.environ.get(str(name)):
            fail(EXIT_USAGE, f"refusing ambient {name}={os.environ.get(str(name))!r}: "
                             f"it would redirect the job away from the checked checkout")

    # 1. Every campaign pin must be reachable from its repository's default branch.
    pins = check_pins(profile, repo_root)

    target_profile = profile.get("target_profile")
    if not target_profile:
        fail(EXIT_USAGE, "host profile target_profile is empty")
    # 1a. Placement resolution must run under an interpreter that can import the pinned toolkit.
    interpreter, placement = check_toolkit_import(profile, repo_root)
    job_env = {"EVO2_PYTHON": interpreter}
    sb = profile.get("sbatch") or {}
    script = sb.get("script")
    if not script:
        fail(EXIT_USAGE, "host profile sbatch.script is empty")
    base_args = [expand_env(str(item)) for item in sb.get("base_args") or []]
    if "--exclusive" not in base_args:
        fail(EXIT_USAGE, "host profile sbatch.base_args must contain --exclusive")
    partition = partition_from_base_args(profile)
    if not partition:
        fail(
            EXIT_USAGE,
            "cannot determine target partition from host profile sbatch.base_args; "
            "declare --partition=<name> or -p <name>",
        )
    record_template = (profile.get("record_dir") or {}).get("job_template")
    if not record_template:
        fail(EXIT_USAGE, "host profile record_dir.job_template is empty")
    allowed_cells = sb.get("allowed_cells")

    requested = [r.strip() for r in (args.regimes or "").split(",") if r.strip()]
    # Build per-suite grids for the requested vendors.
    suite_state: dict[str, dict] = {}
    for suite in suites:
        meta = suites_cfg[suite]
        if not meta.get("cell"):
            fail(EXIT_USAGE, f"host profile grid.suites[{suite}] is missing required 'cell'")
        if not meta.get("file"):
            fail(EXIT_USAGE, f"host profile grid.suites[{suite}] is missing required 'file'")
        if allowed_cells and meta["cell"] not in allowed_cells:
            fail(EXIT_USAGE, f"cell {meta['cell']!r} for suite {suite!r} is not in {allowed_cells}")
        # Without --regimes a suite measures the profile's default set, if it declares one.
        defaults = meta.get("default_regimes") or []
        if not isinstance(defaults, list) or not all(isinstance(r, str) for r in defaults):
            fail(EXIT_USAGE, f"host profile grid.suites[{suite}].default_regimes must be a list "
                             f"of regime names")
        regimes = requested or defaults
        if regimes and not requested:
            print(f"default_regimes suite={suite} regimes={','.join(regimes)}", file=sys.stderr)
        grids = {}
        for vendor in vendors:
            grids[vendor] = suite_grid(repo_root, {**meta, "suite": suite}, target_profile, vendor)
            if regimes:
                declared = {c["regime"] for c in grids[vendor]["candidates"]}
                if set(regimes) - declared:
                    fail(EXIT_USAGE, f"suite {suite!r} declares no regime(s) "
                                     f"{sorted(set(regimes) - declared)}")
                grids[vendor]["candidates"] = [
                    c for c in grids[vendor]["candidates"] if c["regime"] in regimes]
        suite_state[suite] = {"meta": meta, "grids": grids}

    suite_vendor_jobs: list[dict[str, Any]] = []
    for suite in suites:
        meta = suite_state[suite]["meta"]
        for vendor in vendors:
            checkout = job_checkout(profile, repo_root, meta["cell"], vendor)
            named = {
                "cell": meta["cell"],
                "vendor": vendor,
                "suite": suite,
                "checkout": checkout,
                "script": script,
                "job_name": f"{sb.get('job_name_prefix', 'colmat')}-{meta['cell']}-{vendor}",
            }
            suite_vendor_jobs.append({
                "suite": suite,
                "vendor": vendor,
                "cell": meta["cell"],
                "checkout": checkout,
                "script": script,
                "named": named,
            })

    # Per-cell evaluation: one invalid cell is marked "not run" and never holds unrelated cells.
    max_sec = int((profile.get("walltime") or {}).get("max_sec", 43200))
    observer_env = (profile.get("smoke") or {}).get("observer_env")
    shortage_plans: list[str] = []
    oversized_imputed = 0
    cell_entries: list[dict[str, Any]] = []

    def mark_refused(entry: dict[str, Any], exc: PreflightError) -> None:
        if entry["error"] is None:
            entry["error"] = exc
        entry["valid"] = False
        entry["record"]["status"] = CELL_STATUS_NOT_RUN
        entry["record"]["slurm_state"] = "REFUSED"
        entry["record"]["reason"] = exc.message

    def _refused_thread_entries(
        base_job: dict[str, Any], grid: dict[str, Any], exc: PreflightError
    ) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        regimes_by_thread: dict[str, list[str]] = {}
        for cand in grid["candidates"]:
            regimes_by_thread.setdefault(str(cand["threads"]), [])
            if cand["regime"] not in regimes_by_thread[str(cand["threads"])]:
                regimes_by_thread[str(cand["threads"])].append(cand["regime"])
        for threads in sorted(regimes_by_thread, key=int):
            selected = ",".join(regimes_by_thread[threads])
            cell_job = {
                **base_job,
                "threads": threads,
                "regimes": selected,
                "walltime": None,
                "named": {**base_job["named"],
                          "job_name": f"{base_job['named']['job_name']}-{threads}t"},
            }
            out.append({
                "job": cell_job,
                "argv": None,
                "fingerprint": None,
                "valid": False,
                "error": exc,
                "record": make_cell_record(
                    cell_job,
                    status=CELL_STATUS_NOT_RUN,
                    slurm_state="REFUSED",
                    reason=exc.message,
                ),
            })
        return out

    # 1b & 2. Per-checkout pins, walltime estimates, observer CPUs, static sbatch args & checkouts.
    for base_job in suite_vendor_jobs:
        grid = suite_state[base_job["suite"]]["grids"][base_job["vendor"]]
        placeholders = {
            "repo_root": str(repo_root), "checkout": base_job["checkout"],
            "cell": base_job["cell"], "vendor": base_job["vendor"], "suite": base_job["suite"],
        }
        job_pins: list[str] = []
        try:
            for check in (profile.get("library") or {}).get("job_pin_checks") or []:
                job_pins.append(check_one_pin(check, repo_root, placeholders))
        except PreflightError as exc:
            cell_entries.extend(_refused_thread_entries(base_job, grid, exc))
            continue

        try:
            cells, evidence = estimate_from_records(
                profile, repo_root, base_job["suite"], base_job["vendor"],
                grid["candidates"], grid.get("engines") or [],
            )
        except PreflightError as exc:
            cell_entries.extend(_refused_thread_entries(base_job, grid, exc))
            continue

        longest = 0
        sv_entries: list[tuple[dict[str, Any], list[dict[str, Any]], int]] = []
        for threads in sorted({c["threads"] for c in grid["candidates"]}, key=int):
            mine = [c for c in cells if c["threads"] == threads]
            selected = ",".join(dict.fromkeys(c["regime"] for c in mine))
            need = required_walltime_sec(profile, sum(c["seconds"] for c in mine))
            cell_job = {
                **base_job,
                "job_pins": job_pins,
                "threads": threads,
                "regimes": selected,
                # A single thread row must not replace the full run's page.
                "extra": ["--threads", threads, "--regimes", selected, "--no-publish"],
                "timing_evidence": evidence,
                "walltime": format_duration(need),
                "named": {**base_job["named"], "walltime": format_duration(need),
                          "job_name": f"{base_job['named']['job_name']}-{threads}t"},
            }
            entry = {
                "job": cell_job,
                "argv": None,
                "fingerprint": None,
                "valid": True,
                "error": None,
                "record": make_cell_record(
                    cell_job, status=CELL_STATUS_UNSUBMITTED,
                ),
            }
            longest = max(longest, need)
            sv_entries.append((entry, mine, need))
        imputed = sum(bool(c.get("imputed")) for c in cells)
        if imputed:
            print(f"bootstrap_estimate suite={base_job['suite']} vendor={base_job['vendor']} "
                  f"source={evidence[0]} imputed={imputed} of {len(cells)} "
                  f"walltime={format_duration(longest)}")
        for entry, mine, need in sv_entries:
            if need > max_sec:
                cell_imputed = sum(bool(c.get("imputed")) for c in mine)
                try:
                    plans = split_plan(profile, base_job["suite"], base_job["vendor"], mine)
                except PreflightError as exc:
                    mark_refused(entry, exc)
                else:
                    oversized_imputed += cell_imputed
                    shortage_plans.extend(plans)
                    source = (f" (includes bootstrap estimates for {cell_imputed} units)"
                              if cell_imputed else "")
                    mark_refused(
                        entry,
                        PreflightError(
                            EXIT_WALLTIME,
                            f"estimated walltime exceeds the partition maximum "
                            f"{format_duration(max_sec)}{source}; split plan printed to stdout, "
                            f"nothing submitted",
                        ),
                    )
                cell_entries.append(entry)
                continue
            cell_job = entry["job"]
            try:
                cell_job["env"] = dict(job_env)
                if observer_env:
                    observer = smoke_observer_cpus(
                        profile, repo_root, target_profile, cell_job["threads"]
                    )
                    if observer:
                        cell_job["env"][str(observer_env)] = observer
                argv_pair = build_sbatch_argv(profile, cell_job["named"], cell_job["extra"])
                if not pathlib.Path(argv_pair[1]).is_dir():
                    fail(EXIT_USAGE, f"job checkout directory does not exist: {argv_pair[1]}")
                if args.partition_time_limit:
                    try:
                        submit_guard.check_partition_time_limit(
                            partition, cell_job["walltime"],
                            partition_time_limit=args.partition_time_limit,
                        )
                    except submit_guard.GuardError as gexc:
                        fail(EXIT_WALLTIME, gexc.message)
                entry["argv"] = argv_pair
            except PreflightError as exc:
                mark_refused(entry, exc)
            cell_entries.append(entry)

    def _first_refusal(entries: list[dict[str, Any]]) -> PreflightError | None:
        for entry in entries:
            if entry["error"] is not None:
                return entry["error"]
        return None

    def _write_record_if_requested(
        entries: list[dict[str, Any]], *, smoke_job_id: str | None = None, force: bool = False
    ) -> pathlib.Path | None:
        target = args.run_record
        if target is None and force and args.dry_run_receipt.parent.is_dir():
            target = args.dry_run_receipt.with_name(args.dry_run_receipt.name + ".run.json")
        if target is None:
            return None
        record = build_chain_record(
            [e["record"] for e in entries],
            smoke_job_id=smoke_job_id,
            min_queued=args.min_queued,
        )
        write_chain_record(target, record)
        return target

    valid_entries = [e for e in cell_entries if e["valid"]]
    if not valid_entries:
        for line in shortage_plans:
            print(line)
        _write_record_if_requested(cell_entries)
        err = _first_refusal(cell_entries)
        if err is not None:
            raise err
        fail(EXIT_USAGE, "no production cells selected")

    smoke_walltime = format_duration(int((profile.get("walltime") or {}).get("smoke_sec", 3600)))
    if args.partition_time_limit:
        try:
            submit_guard.check_partition_time_limit(
                partition, smoke_walltime, partition_time_limit=args.partition_time_limit,
            )
        except submit_guard.GuardError as exc:
            fail(EXIT_WALLTIME, exc.message)

    def _build_smoke_plan(active_entries: list[dict[str, Any]]):
        s_job, s_cell = select_smoke(
            profile,
            [e["job"] for e in active_entries],
            {s: {"grids": suite_state[s]["grids"]} for s in suites},
        )
        s_named = {
            "cell": s_job["cell"],
            "vendor": s_job["vendor"],
            "suite": s_job["suite"],
            "checkout": s_job["checkout"],
            "script": s_job["script"],
            "walltime": smoke_walltime,
            "job_name": (f"{sb.get('job_name_prefix', 'colmat')}-smoke-"
                         f"{s_job['cell']}-{s_job['vendor']}"),
        }
        if s_cell["order"] not in ("c", "f"):
            fail(EXIT_USAGE, f"smoke requires one c or f layout: {cell_label(s_cell)}")
        s_passthrough = [
            "--layout", s_cell["order"],
            "--regimes", s_cell["regime"],
            "--families", s_cell["family"],
            "--shapes", s_cell["shape"],
            "--dtypes", s_cell["dtype"],
            "--threads", s_cell["threads"],
        ]
        s_passthrough.extend(
            str(a) for a in (profile.get("smoke") or {}).get("extra_passthrough", [])
        )
        build_sbatch_argv(profile, s_named, s_passthrough)
        s_record_dir = pathlib.Path(record_template.format(
            checkout=s_job["checkout"], target_profile=target_profile,
            suite=s_job["suite"], vendor=s_job["vendor"]))
        s_env = dict(job_env)
        if observer_env:
            observer = smoke_observer_cpus(profile, repo_root, target_profile, s_cell["threads"])
            if observer:
                s_env[str(observer_env)] = observer
        return s_job, s_cell, s_named, s_passthrough, s_record_dir, s_env

    # 3. Carve the smoke cell mechanically from the valid grid cells.
    smoke_job, smoke_cell, smoke_named, passthrough, smoke_record_dir, smoke_env = (
        _build_smoke_plan(valid_entries)
    )

    receipt = args.dry_run_receipt
    inherited = {key: value for key, value in os.environ.items()
                 if key.startswith(("EVO2_", "PINNED_", "FBENCH_", "MKL", "AOCL",
                                    "OPENBLAS", "SBATCH_", "LD_", "PYTHON"))
                 or key in {"PATH", "BENCHMARK_ALLOW_BUSY_HOST"}}
    shared = [str(repo_root), profile, pins, placement, smoke_walltime, inherited, job_env]
    # One receipt line per valid job: a job is submitted only if its own dry run passed,
    # and one invalid cell does not alter an unrelated cell's fingerprint.
    for entry in valid_entries:
        job = entry["job"]
        entry["fingerprint"] = hashlib.sha256(json.dumps(
            [shared, suite_state[job["suite"]], job, entry["argv"]], sort_keys=True
        ).encode()).hexdigest()

    if args.dry_run:
        temp = None
        try:
            with tempfile.NamedTemporaryFile(mode="w", dir=receipt.parent, delete=False) as handle:
                temp = pathlib.Path(handle.name)
                handle.write("".join(e["fingerprint"] + "\n" for e in valid_entries))
            temp.replace(receipt)
        except OSError as exc:
            fail(EXIT_USAGE, f"cannot write dry-run receipt {receipt}: {exc}")
        finally:
            if temp is not None:
                temp.unlink(missing_ok=True)
        _write_record_if_requested(cell_entries)
        refused_entries = [e for e in cell_entries if not e["valid"]]
        if refused_entries:
            for line in shortage_plans:
                print(line)
            for entry in refused_entries:
                rec = entry["record"]
                print(f"not_run cell={rec['cell_id']} reason={rec['reason']}", file=sys.stderr)
            err = _first_refusal(refused_entries)
            assert err is not None
            raise err
        print(f"dry_run smoke={cell_label(smoke_cell)} walltime={smoke_walltime}")
        for entry in valid_entries:
            job = entry["job"]
            print(f"dry_run suite={job['suite']} vendor={job['vendor']} "
                  f"threads={job['threads']} regimes={job['regimes']} "
                  f"walltime={job['walltime']}")
        return EXIT_OK

    def require_dry_run(job: dict, fingerprint: str) -> None:
        try:
            passed = receipt.read_text().split()
        except OSError:
            passed = []
        if fingerprint not in passed:
            fail(EXIT_USAGE, f"no matching passing dry-run receipt at {receipt} for "
                             f"suite={job['suite']} vendor={job['vendor']} "
                             f"threads={job['threads']} regimes={job['regimes']}; "
                             f"run with --dry-run first")

    for entry in valid_entries:
        try:
            require_dry_run(entry["job"], entry["fingerprint"])
        except PreflightError as exc:
            mark_refused(entry, exc)

    required_min_queued = min(args.min_queued, len(cell_entries))
    valid_entries = [e for e in cell_entries if e["valid"]]
    if len(valid_entries) < required_min_queued:
        _write_record_if_requested(cell_entries)
        err = _first_refusal(cell_entries)
        if err is not None:
            raise err
        fail(
            EXIT_USAGE,
            f"only {len(valid_entries)} valid cell(s) remain; overnight chain requires "
            f"at least {required_min_queued} valid queued cells",
        )

    smoke_backend = accounting_storage_disabled(profile)
    if not args.partition_time_limit:
        scontrol_cmd = _scontrol_command(profile)
        if not scontrol_cmd:
            fail(
                EXIT_WALLTIME,
                f"cannot query partition {partition!r} TimeLimit: no scontrol configured or on PATH; "
                f"pass --partition-time-limit <SPEC> when Slurm is absent",
            )
        try:
            live_limit_raw, _ = submit_guard.query_partition_timelimit(
                partition, scontrol_cmd=scontrol_cmd
            )
        except submit_guard.GuardError as exc:
            fail(EXIT_WALLTIME, exc.message)
        try:
            submit_guard.check_partition_time_limit(
                partition, smoke_walltime, partition_time_limit=live_limit_raw
            )
        except submit_guard.GuardError as exc:
            fail(EXIT_WALLTIME, exc.message)
        for entry in valid_entries:
            try:
                submit_guard.check_partition_time_limit(
                    partition, entry["job"]["walltime"], partition_time_limit=live_limit_raw
                )
            except submit_guard.GuardError as exc:
                mark_refused(entry, PreflightError(EXIT_WALLTIME, exc.message))

    valid_entries = [e for e in cell_entries if e["valid"]]
    if len(valid_entries) < required_min_queued:
        _write_record_if_requested(cell_entries)
        err = _first_refusal(cell_entries)
        if err is not None:
            raise err
        fail(
            EXIT_WALLTIME,
            f"only {len(valid_entries)} valid cell(s) fit partition {partition!r} TimeLimit; "
            f"overnight chain requires at least {required_min_queued} valid queued cells",
        )

    # Re-select smoke from surviving valid cells in case the initial smoke cell was refused.
    smoke_job, smoke_cell, smoke_named, passthrough, smoke_record_dir, smoke_env = (
        _build_smoke_plan(valid_entries)
    )
    before = list_run_yamls(smoke_record_dir)

    if args.smoke_job:
        smoke_id = args.smoke_job
        print(f"reusing smoke suite={smoke_job['suite']} vendor={smoke_job['vendor']} "
              f"cell={cell_label(smoke_cell)} job={smoke_id} walltime={smoke_walltime}",
              file=sys.stderr, flush=True)
    else:
        smoke_id = submit_sbatch(profile, smoke_named, passthrough,
                                 env_overrides=smoke_env or None)
        print(f"submitted smoke suite={smoke_job['suite']} vendor={smoke_job['vendor']} "
              f"cell={cell_label(smoke_cell)} job={smoke_id} walltime={smoke_walltime}",
              file=sys.stderr, flush=True)

    # 4. Smoke verdict: job COMPLETED (exit 0), THEN the same production validator accepts its output.
    judge_smoke(profile, smoke_id, backend=smoke_backend)
    after = list_run_yamls(smoke_record_dir)
    candidates = after if args.smoke_job else after - before
    matches = [pathlib.Path(p) for p in candidates
               if pathlib.Path(p).parent.name.endswith(f"-j{smoke_id}")]
    if len(matches) != 1:
        fail(EXIT_VALIDATOR, f"smoke job {smoke_id} requires exactly one matching run.yaml "
                             f"under {smoke_record_dir}; found {len(matches)}")
    smoke_run, = matches
    errors = validate_record(profile, repo_root, profile_dir, smoke_run)
    if errors:
        fail(EXIT_VALIDATOR, f"smoke job {smoke_id} output {smoke_run} failed the validator: "
                             f"{errors[0]}")

    # 5. The completed smoke is gated by job verdict (sacct or scontrol) + validation, not afterok:
    # this cluster refuses dependencies on already-completed jobs. Production rows chain with
    # afterany; a refused/invalid cell is marked "not run" and never stalls later cells.
    prod_record_dirs: dict[str, pathlib.Path] = {}
    before_by_dir: dict[pathlib.Path, set[str]] = {}
    for entry in cell_entries:
        rdir = job_record_dir(profile, entry["job"])
        prod_record_dirs[entry["record"]["cell_id"]] = rdir
        if rdir not in before_by_dir:
            before_by_dir[rdir] = list_run_yamls(rdir)

    planned_jobs = {e["record"]["cell_id"]: e["job"] for e in valid_entries}
    fingerprints = {e["job"]["named"]["job_name"]: e["fingerprint"] for e in valid_entries}
    run_record_path = _write_record_if_requested(cell_entries, smoke_job_id=smoke_id, force=True)

    def _refill(record: dict[str, Any]) -> dict[str, Any]:
        return top_up_chain(
            profile, record, planned_jobs, min_queued=required_min_queued,
            validator_fn=lambda job: require_dry_run(job, fingerprints[job["named"]["job_name"]]),
            refresh=False,
        )

    initial_record = build_chain_record(
        [e["record"] for e in cell_entries],
        smoke_job_id=smoke_id,
        min_queued=args.min_queued,
    )

    def _check_production_row(cell: dict[str, Any]) -> tuple[bool, bool]:
        rdir = prod_record_dirs[cell["cell_id"]]
        produced, has_failed, _ = inspect_job_record_row(
            rdir,
            str(cell["job_id"]),
            expected_suite=cell.get("suite"),
            expected_vendor=cell.get("vendor"),
            expected_threads=cell.get("threads"),
            before=before_by_dir.get(rdir),
        )
        return produced, has_failed

    final_record = wait_and_reconcile_chain(
        profile,
        initial_record,
        backend=smoke_backend,
        row_checker=_check_production_row,
        record_path=run_record_path,
        refill=_refill,
    )
    accepted = sum(bool(rec["job_id"]) for rec in final_record["cells"])
    if accepted < required_min_queued:
        where = f" (run record: {run_record_path})" if run_record_path else ""
        fail(EXIT_SUBMIT, f"only {accepted} production submission(s) accepted; "
                          f"overnight chain requires at least {required_min_queued} valid queued cells{where}")
    abnormal_submitted = [
        rec for rec in final_record["cells"]
        if rec.get("job_id") and rec.get("status") != CELL_STATUS_COMPLETED
    ]
    if abnormal_submitted:
        details = "; ".join(
            f"{rec['cell_id']} job={rec['job_id']} status={rec['status']!r} "
            f"slurm_state={rec['slurm_state']} produced_row={rec['produced_row']}"
            + (f" ({rec['reason']})" if rec.get("reason") else "")
            for rec in abnormal_submitted
        )
        where = f" (run record: {run_record_path})" if run_record_path else ""
        fail(
            EXIT_PRODUCTION,
            f"production chain ended with {len(abnormal_submitted)} abnormal cell(s): "
            f"{details}{where}",
        )

    # 6. Success-only, parseable stdout lines.
    print(f"smoke_job_id={smoke_id}")
    for rec in final_record["cells"]:
        if rec["job_id"]:
            print(f"production_job_id={rec['job_id']}")
        elif rec["status"] == CELL_STATUS_NOT_RUN:
            print(f"not_run_cell={rec['cell_id']}")
    return EXIT_OK


def main(argv: list[str] | None = None, profile_path: str | pathlib.Path | None = None) -> int:
    here = pathlib.Path(__file__).resolve().parent
    if profile_path is None:
        profile_path = pathlib.Path(
            os.environ.get("EVO2_SUBMIT_PROFILE", here / "hosts" / "evo2.json"))
    profile_path = pathlib.Path(profile_path)
    try:
        if not profile_path.is_file():
            fail(EXIT_USAGE, f"host profile not found: {profile_path}")
        return run(sys.argv[1:] if argv is None else argv, profile_path)
    except PreflightError as exc:
        print(f"ERROR: {exc.message}", file=sys.stderr)
        return exc.code


if __name__ == "__main__":
    sys.exit(main())

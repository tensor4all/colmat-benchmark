#!/usr/bin/env python3
"""Shared evo2 Slurm submission preflight guard.

Enforces two rules before any `sbatch` call:
  1. Partition TimeLimit guard: refuses a requested `--time` above the target
     partition's `MaxTime` (read from `scontrol show partition <partition>` on
     the host, or supplied offline via `--partition-time-limit <SPEC>`).
  2. One-cell-first guard: default is one job; refuses submitting more than one
     job at once or submitting a follow-up cell after an earlier submission
     unless `--after-row <path>` points to a present, complete, valid row from
     the previous cell, or `--allow-batch` is explicitly passed (printing the
     rule it bypasses).
     A new campaign requires explicit `--init-campaign` (first cell only)
     whenever `--jobs-tsv` is missing or records no prior cell entries —
     including empty, header-only, comment-only, or build-verify-only ledgers.

Usable both as an importable Python module and as a standalone CLI:
  scripts/submit/evo2_submit_guard.py check --partition perf --time 00:30:00 ...
  scripts/submit/evo2_submit_guard.py sbatch --jobs-tsv work/jobs.tsv -- -p perf -t 00:30:00 ...
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import pathlib
import re
import shlex
import subprocess
import sys
from typing import Any, Sequence

try:
    import yaml
except ImportError:  # pragma: no cover - stdlib fallback when PyYAML is absent
    yaml = None

EXIT_OK = 0
EXIT_REFUSED = 2

ONE_CELL_RULE = (
    "submit one cell first and verify its row is complete and valid "
    "before submitting further cells"
)

_TIMING_COLUMNS = ("total_ms", "time_ms", "median_ms", "median_ns", "per_item_us")
_RUN_CSV_RE = re.compile(r"^run\d+-.*\.csv$")
_STRUCTURED_CELL_RE = re.compile(r"^([^:\s]+):([^:\s]+):(\d+)t$")
_RUN_DIR_JOB_RE = re.compile(r".*-j(\d+)$")

# sbatch options that consume a separate argument token (subset covering evo2 scripts).
_SBATCH_OPTS_WITH_ARG = {
    "-A", "--account", "--array", "-a", "--begin", "-b", "--chdir", "-D",
    "-c", "--cpus-per-task", "--comment", "--constraint", "-C", "--dependency", "-d",
    "-e", "--error", "--export", "-J", "--job-name", "--mem", "--mem-per-cpu",
    "-N", "--nodes", "-n", "--ntasks", "--ntasks-per-node", "-o", "--output",
    "-p", "--partition", "-q", "--qos", "--reservation", "-t", "--time",
    "--time-min", "-w", "--nodelist", "-x", "--exclude", "--gres",
}


class GuardError(Exception):
    def __init__(self, message: str, code: int = EXIT_REFUSED):
        super().__init__(message)
        self.message = message
        self.code = code


def format_duration(seconds: int) -> str:
    seconds = max(0, int(seconds))
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def parse_slurm_time_sec(raw: str, *, allow_unlimited: bool = False) -> int | None:
    """Parse a Slurm duration string into positive integer seconds.

    Supports M, M:S, H:M:S, D-H, D-H:M, D-H:M:S.
    When `allow_unlimited=True`, returns None for UNLIMITED / INFINITE.
    Raises GuardError on empty, zero, malformed, or disallowed unbounded values.
    """
    text = str(raw or "").strip()
    if not text:
        raise GuardError("Slurm time limit is empty")
    upper = text.upper()
    if upper in {"UNLIMITED", "INFINITE"}:
        if allow_unlimited:
            return None
        raise GuardError(f"requested --time {raw!r} must be a bounded positive Slurm duration")
    if upper in {"NOT_SET", "PARTITION_LIMIT", "NONE"}:
        raise GuardError(f"Slurm time value {raw!r} is not a bounded duration")

    patterns = (
        (r"^(\d+)$", lambda m: int(m[1]) * 60),
        (r"^(\d+):(\d{1,2})$", lambda m: (
            int(m[1]) * 60 + int(m[2]) if int(m[2]) < 60 else -1)),
        (r"^(\d+):(\d{1,2}):(\d{1,2})$", lambda m: (
            int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
            if int(m[2]) < 60 and int(m[3]) < 60 else -1)),
        (r"^(\d+)-(\d{1,2})$", lambda m: (
            int(m[1]) * 86400 + int(m[2]) * 3600 if int(m[2]) < 24 else -1)),
        (r"^(\d+)-(\d{1,2}):(\d{1,2})$", lambda m: (
            int(m[1]) * 86400 + int(m[2]) * 3600 + int(m[3]) * 60
            if int(m[2]) < 24 and int(m[3]) < 60 else -1)),
        (r"^(\d+)-(\d{1,2}):(\d{1,2}):(\d{1,2})$", lambda m: (
            int(m[1]) * 86400 + int(m[2]) * 3600 + int(m[3]) * 60 + int(m[4])
            if int(m[2]) < 24 and int(m[3]) < 60 and int(m[4]) < 60 else -1)),
    )
    for pattern, compute in patterns:
        match = re.fullmatch(pattern, text)
        if match:
            total = compute(match)
            if total > 0:
                return total
            break
    raise GuardError(
        f"invalid Slurm duration {raw!r}; expected a positive duration such as HH:MM:SS"
    )


def parse_scontrol_partition_timelimit(
    stdout: str, partition: str | None = None
) -> tuple[str, int | None]:
    """Extract (raw_limit, limit_seconds_or_None) from `scontrol show partition` output."""
    text = (stdout or "").strip()
    if not text:
        raise GuardError(
            f"scontrol show partition {partition or '<unknown>'} returned empty output"
        )

    blocks = re.split(r"(?=(?:^|\s)PartitionName=)", text)
    blocks = [b.strip() for b in blocks if b.strip()]
    selected_block: str | None = None
    if partition:
        named_blocks = [b for b in blocks if re.search(r"(?:^|\s)PartitionName=\S+", b)]
        if named_blocks:
            for block in named_blocks:
                m = re.search(r"(?:^|\s)PartitionName=(\S+)", block)
                if m and m.group(1) == partition:
                    selected_block = block
                    break
            if selected_block is None:
                raise GuardError(
                    f"scontrol show partition output does not contain PartitionName={partition}"
                )
        else:
            selected_block = text
    else:
        selected_block = blocks[0]

    match = re.search(r"(?:^|\s)MaxTime=(\S+)", selected_block)
    if not match:
        match = re.search(r"(?:^|\s)TimeLimit=(\S+)", selected_block)
    if not match:
        raise GuardError(
            f"scontrol show partition {partition or ''} output does not declare MaxTime"
        )
    raw = match.group(1).strip()
    limit_sec = parse_slurm_time_sec(raw, allow_unlimited=True)
    return raw, limit_sec


def query_partition_timelimit(
    partition: str,
    *,
    scontrol_cmd: Sequence[str] | None = None,
    scontrol_output_file: str | pathlib.Path | None = None,
) -> tuple[str, int | None]:
    """Read partition TimeLimit from a fixture file or `scontrol show partition <partition>`."""
    part = str(partition or "").strip()
    if not part:
        raise GuardError("partition name is empty; cannot check partition TimeLimit")

    if scontrol_output_file is not None:
        path = pathlib.Path(scontrol_output_file)
        if not path.is_file():
            raise GuardError(f"scontrol partition fixture file not found: {path}")
        return parse_scontrol_partition_timelimit(path.read_text(encoding="utf-8"), part)

    if scontrol_cmd is None:
        cmd = [os.environ.get("SCONTROL_BIN") or "scontrol"]
    else:
        cmd = [str(c) for c in scontrol_cmd]
    argv = [*cmd, "show", "partition", part]
    try:
        result = subprocess.run(argv, text=True, capture_output=True)
    except OSError as exc:
        raise GuardError(
            f"cannot run {' '.join(argv)} ({exc}); pass --partition-time-limit <SPEC> "
            f"when Slurm is absent"
        ) from exc
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        raise GuardError(
            f"scontrol show partition {part} failed (rc={result.returncode}): "
            f"{detail or 'no output'}; pass --partition-time-limit <SPEC> for offline use"
        )
    return parse_scontrol_partition_timelimit(result.stdout, part)


def check_partition_time_limit(
    partition: str,
    requested_time: str,
    *,
    partition_time_limit: str | None = None,
    scontrol_cmd: Sequence[str] | None = None,
    scontrol_output_file: str | pathlib.Path | None = None,
) -> tuple[int, int | None]:
    """Refuse a requested `--time` above the partition's TimeLimit."""
    part = str(partition or "").strip()
    if not part:
        raise GuardError("partition name is empty; pass --partition <name>")

    req_sec = parse_slurm_time_sec(requested_time, allow_unlimited=False)
    assert req_sec is not None

    if partition_time_limit is not None and str(partition_time_limit).strip():
        limit_raw = str(partition_time_limit).strip()
        limit_sec = parse_slurm_time_sec(limit_raw, allow_unlimited=True)
    else:
        limit_raw, limit_sec = query_partition_timelimit(
            part, scontrol_cmd=scontrol_cmd, scontrol_output_file=scontrol_output_file
        )

    if limit_sec is not None and req_sec > limit_sec:
        raise GuardError(
            f"requested --time={requested_time} ({format_duration(req_sec)}, {req_sec}s) "
            f"exceeds partition {part!r} TimeLimit {limit_raw} "
            f"({format_duration(limit_sec)}, {limit_sec}s)"
        )
    return req_sec, limit_sec


def _parse_structured_cell_id(cell_id: str) -> tuple[str, str, str] | None:
    match = _STRUCTURED_CELL_RE.fullmatch(cell_id.strip())
    if not match:
        return None
    return match.group(1), match.group(2), match.group(3)


def _row_text(value: Any) -> str:
    return "" if value is None else str(value)


def _row_is_ok(
    path: pathlib.Path,
    idx: int,
    row: dict[str, Any],
    *,
    fieldnames: Sequence[str],
    timing_cols: Sequence[str],
) -> bool:
    """Validate one row's status, verdict, guard flag and timing.

    Returns True when the row is an 'ok' measurement row and False when it is a
    'skipped' row; any other status raises GuardError.
    """
    if row.get("ok") is False:
        raise GuardError(f"--after-row {path} line {idx} indicates failure (ok=false)")

    if "status" in fieldnames:
        status = _row_text(row.get("status")).strip().lower()
        if status == "skipped":
            return False
        if status != "ok":
            raise GuardError(
                f"--after-row {path} line {idx} has invalid status {row.get('status')!r} "
                f"(expected 'ok')"
            )

    if "freq_verdict" in fieldnames:
        verdict = _row_text(row.get("freq_verdict")).strip().upper()
        if verdict != "PASS":
            raise GuardError(
                f"--after-row {path} line {idx} has freq_verdict={row.get('freq_verdict')!r} "
                f"(expected 'PASS')"
            )

    if "guard_ok" in fieldnames:
        guard_val = _row_text(row.get("guard_ok")).strip().lower()
        if guard_val in {"", "false", "0", "no", "fail"}:
            raise GuardError(
                f"--after-row {path} line {idx} has guard_ok={row.get('guard_ok')!r}"
            )

    if timing_cols:
        found_positive = False
        for col in timing_cols:
            raw_val = _row_text(row.get(col)).strip()
            if not raw_val:
                continue
            try:
                val = float(raw_val)
            except ValueError as exc:
                raise GuardError(
                    f"--after-row {path} line {idx} has non-numeric {col}={raw_val!r}"
                ) from exc
            if not math.isfinite(val) or val <= 0:
                raise GuardError(
                    f"--after-row {path} line {idx} has non-positive/invalid {col}={raw_val!r}"
                )
            found_positive = True
        if not found_positive:
            raise GuardError(
                f"--after-row {path} line {idx} is missing a positive timing value "
                f"in {list(timing_cols)}"
            )
    return True


def _validate_delimited_rows(
    path: pathlib.Path,
    delimiter: str,
    *,
    expected_cell: str | None = None,
    expected_job_id: str | None = None,
    job_attributed_externally: bool = False,
) -> None:
    try:
        with path.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle, delimiter=delimiter)
            fieldnames = [f.strip() for f in (reader.fieldnames or []) if f and f.strip()]
            if not fieldnames:
                raise GuardError(f"--after-row {path} has no header row")
            rows = [
                row for row in reader
                if any(
                    any((item or "").strip() for item in v)
                    if isinstance(v, list)
                    else (v or "").strip()
                    for v in row.values()
                )
            ]
    except (OSError, UnicodeError, csv.Error) as exc:
        raise GuardError(f"--after-row {path} is unreadable: {exc}") from exc

    if not rows:
        raise GuardError(f"--after-row {path} contains no data rows")

    timing_cols = [c for c in _TIMING_COLUMNS if c in fieldnames]
    ok_rows: list[dict[str, Any]] = []
    for idx, row in enumerate(rows, start=2):
        if None in row and row[None]:
            raise GuardError(f"--after-row {path} line {idx} has extra malformed columns")
        if any(v is None for k, v in row.items() if k is not None):
            raise GuardError(f"--after-row {path} line {idx} is truncated (missing columns)")
        if _row_is_ok(path, idx, row, fieldnames=fieldnames, timing_cols=timing_cols):
            ok_rows.append(row)

    # Attribute ALL rows (including status=skipped) before filtering skipped rows out.
    if expected_cell is not None:
        _match_delimited_rows_to_cell(
            path,
            fieldnames,
            rows,
            ok_rows=ok_rows,
            expected_cell=expected_cell,
            expected_job_id=expected_job_id,
            job_attributed_externally=job_attributed_externally,
        )
    elif expected_job_id is not None:
        _validate_delimited_job_attribution(
            path,
            fieldnames,
            rows,
            expected_cell="<manifest>",
            expected_job_id=expected_job_id,
            job_attributed_externally=job_attributed_externally,
        )

    if not ok_rows:
        raise GuardError(f"--after-row {path} contains no 'ok' measurement rows")


def _extract_mapping_job_ids(mapping: dict[str, Any]) -> tuple[bool, set[str]]:
    """Return `(has_job_key, non_empty_job_id_strings)` from a dict-like record."""
    has_key = False
    values: set[str] = set()
    for key in ("slurm_job_id", "job_id"):
        if key in mapping:
            has_key = True
            raw = mapping[key]
            if raw is None or isinstance(raw, bool):
                continue
            text = str(raw).strip()
            if text:
                values.add(text)
    return has_key, values


def _validate_delimited_job_attribution(
    path: pathlib.Path,
    fieldnames: list[str],
    matching_rows: list[dict[str, Any]],
    *,
    expected_cell: str,
    expected_job_id: str | None,
    all_rows: list[dict[str, Any]] | None = None,
    job_attributed_externally: bool = False,
) -> None:
    if not expected_job_id or expected_job_id == "unknown":
        return

    m_job = _RUN_DIR_JOB_RE.fullmatch(path.parent.name)
    if m_job and m_job.group(1) != expected_job_id:
        raise GuardError(
            f"--after-row {path} is from job {m_job.group(1)!r}, "
            f"expected preceding job_id {expected_job_id!r}"
        )

    job_cols = [c for c in ("slurm_job_id", "job_id") if c in fieldnames]
    if job_cols:
        col_label = "/".join(job_cols)
        conflicting_jobs: set[str] = set()
        missing_count = 0
        for row in matching_rows:
            row_jobs = {
                (row.get(col) or "").strip()
                for col in job_cols
                if (row.get(col) or "").strip()
            }
            if not row_jobs:
                missing_count += 1
                continue
            bad = row_jobs - {expected_job_id}
            if bad:
                conflicting_jobs.update(bad)
        if all_rows is not None:
            for row in all_rows:
                row_jobs = {
                    (row.get(col) or "").strip()
                    for col in job_cols
                    if (row.get(col) or "").strip()
                }
                bad = row_jobs - {expected_job_id}
                if bad:
                    conflicting_jobs.update(bad)
        if conflicting_jobs:
            raise GuardError(
                f"--after-row {path} records conflicting {col_label}={sorted(conflicting_jobs)} "
                f"for cell {expected_cell!r}, expected preceding job_id {expected_job_id!r}"
            )
        if missing_count:
            raise GuardError(
                f"--after-row {path} has {missing_count} matching row(s) missing {col_label} "
                f"for cell {expected_cell!r}, expected preceding job_id {expected_job_id!r}"
            )
        return

    if not job_attributed_externally:
        raise GuardError(
            f"--after-row {path} does not identify preceding job_id {expected_job_id!r} "
            f"(every matching row must provide a 'slurm_job_id' or 'job_id' column value)"
        )


def _match_delimited_rows_to_cell(
    path: pathlib.Path,
    fieldnames: list[str],
    all_rows: list[dict[str, Any]],
    *,
    ok_rows: list[dict[str, Any]],
    expected_cell: str,
    expected_job_id: str | None = None,
    job_attributed_externally: bool = False,
) -> None:
    if "cell_id" in fieldnames:
        found_cells = {
            (r.get("cell_id") or "").strip()
            for r in all_rows
            if (r.get("cell_id") or "").strip()
        }
        if expected_cell not in found_cells:
            raise GuardError(
                f"--after-row {path} records cell_id(s) {sorted(found_cells)}, "
                f"expected preceding cell {expected_cell!r}"
            )
        matching_rows = [
            r for r in all_rows if (r.get("cell_id") or "").strip() == expected_cell
        ]
        _validate_delimited_job_attribution(
            path,
            fieldnames,
            matching_rows,
            expected_cell=expected_cell,
            expected_job_id=expected_job_id,
            job_attributed_externally=job_attributed_externally,
        )
        if not ok_rows:
            raise GuardError(f"--after-row {path} contains no 'ok' measurement rows")
        found_ok_cells = {
            (r.get("cell_id") or "").strip()
            for r in ok_rows
            if (r.get("cell_id") or "").strip()
        }
        if expected_cell not in found_ok_cells:
            raise GuardError(
                f"--after-row {path} contains no 'ok' measurement rows for preceding cell "
                f"{expected_cell!r}"
            )
        return

    parsed = _parse_structured_cell_id(expected_cell)
    if parsed is None:
        raise GuardError(
            f"--after-row {path} has no 'cell_id' column and cannot be matched to "
            f"preceding cell {expected_cell!r}"
        )
    cell_name, vendor_name, threads_str = parsed
    if "threads" not in fieldnames:
        raise GuardError(
            f"--after-row {path} has no 'threads' column and cannot be matched to "
            f"preceding cell {expected_cell!r}"
        )
    found_threads = {
        (r.get("threads") or "").strip()
        for r in all_rows
        if (r.get("threads") or "").strip()
    }
    if threads_str not in found_threads:
        raise GuardError(
            f"--after-row {path} records threads {sorted(found_threads)}, "
            f"expected {threads_str!r} for preceding cell {expected_cell!r}"
        )
    resolved_str = str(path.resolve())
    regimes = {
        (r.get("regime") or "").strip()
        for r in all_rows
        if (r.get("regime") or "").strip()
    }
    regime_names_cell = any(cell_name in reg for reg in regimes)
    cell_matches = (
        regime_names_cell
        or f"{cell_name}-{vendor_name}" in resolved_str
        or cell_name in path.name
    )
    if not cell_matches:
        raise GuardError(
            f"--after-row {path} does not identify cell {cell_name!r} "
            f"(preceding cell {expected_cell!r})"
        )
    row_engines = {
        (r.get("row") or "").strip().lower()
        for r in all_rows
        if (r.get("row") or "").strip()
    }
    lapack_engines = {e for e in row_engines if e.startswith("lapack-")}
    expected_lapack = f"lapack-{vendor_name.lower()}"
    if lapack_engines:
        if expected_lapack not in lapack_engines:
            raise GuardError(
                f"--after-row {path} records vendor engine(s) {sorted(lapack_engines)}, "
                f"expected {expected_lapack!r} for preceding cell {expected_cell!r}"
            )
    elif f"{cell_name}-{vendor_name}" not in resolved_str:
        raise GuardError(
            f"--after-row {path} does not identify vendor {vendor_name!r} "
            f"(preceding cell {expected_cell!r})"
        )
    matching_rows = [
        r for r in all_rows
        if (r.get("threads") or "").strip() == threads_str
    ]
    if regime_names_cell:
        matching_rows = [
            r for r in matching_rows
            if cell_name in (r.get("regime") or "").strip()
        ]
    _validate_delimited_job_attribution(
        path,
        fieldnames,
        matching_rows,
        expected_cell=expected_cell,
        expected_job_id=expected_job_id,
        all_rows=all_rows,
        job_attributed_externally=job_attributed_externally,
    )
    if not ok_rows:
        raise GuardError(f"--after-row {path} contains no 'ok' measurement rows")
    ok_row_ids = {id(r) for r in ok_rows}
    # Job attribution above covers every matching row; only the cell's own vendor engine earns credit.
    if lapack_engines:
        matching_rows = [
            r for r in matching_rows
            if (r.get("row") or "").strip().lower() == expected_lapack
        ]
    if not any(id(r) in ok_row_ids for r in matching_rows):
        raise GuardError(
            f"--after-row {path} contains no 'ok' measurement rows for threads "
            f"{threads_str!r} (preceding cell {expected_cell!r})"
        )


def _validate_run_yaml(
    path: pathlib.Path,
    *,
    expected_cell: str | None = None,
    expected_job_id: str | None = None,
) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise GuardError(f"--after-row {path} is unreadable: {exc}") from exc

    data: Any
    if yaml is not None:
        try:
            data = yaml.safe_load(text)
        except Exception as exc:
            raise GuardError(f"--after-row {path} is not valid YAML: {exc}") from exc
    else:
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise GuardError(
                f"--after-row {path} requires PyYAML to validate non-JSON YAML manifests: {exc}"
            ) from exc

    if not isinstance(data, dict):
        raise GuardError(f"--after-row {path} is not a YAML mapping")
    if data.get("failed_cells"):
        raise GuardError(f"--after-row {path} records failed_cells")
    alloc = (data.get("threads") or {}).get("allocation")
    if isinstance(alloc, dict) and alloc.get("ok") is False:
        raise GuardError(f"--after-row {path} records threads.allocation.ok=false")

    result_files = [
        str(name) for name in (data.get("result_files") or [])
        if _RUN_CSV_RE.fullmatch(str(name)) and not str(name).endswith(".freq.csv")
    ]
    if not result_files:
        raise GuardError(f"--after-row {path} names no run CSV result_files")
    for name in result_files:
        csv_path = path.parent / name
        if not csv_path.is_file():
            raise GuardError(f"--after-row {path} references missing result file {csv_path}")
        _validate_delimited_rows(csv_path, ",")

    if expected_cell is not None:
        declared_job = ""
        m_job = _RUN_DIR_JOB_RE.fullmatch(path.parent.name)
        if expected_job_id and expected_job_id != "unknown":
            has_yaml_job, yaml_jobs = _extract_mapping_job_ids(data)
            if m_job and m_job.group(1) != expected_job_id:
                raise GuardError(
                    f"--after-row {path} is from job {m_job.group(1)!r}, "
                    f"expected preceding job_id {expected_job_id!r}"
                )
            if has_yaml_job:
                conflicting = yaml_jobs - {expected_job_id}
                if conflicting:
                    raise GuardError(
                        f"--after-row {path} records conflicting job_id {sorted(conflicting)}, "
                        f"expected preceding job_id {expected_job_id!r}"
                    )
                if not yaml_jobs:
                    raise GuardError(
                        f"--after-row {path} has empty slurm_job_id/job_id field, "
                        f"expected preceding job_id {expected_job_id!r}"
                    )
                declared_job = expected_job_id
            elif not m_job:
                raise GuardError(
                    f"--after-row {path} does not identify preceding job_id {expected_job_id!r} "
                    f"(expected parent directory ending with '-j{expected_job_id}' or slurm_job_id field)"
                )
        declared_cell = str(data.get("cell_id") or "").strip()
        if declared_cell:
            if declared_cell != expected_cell:
                raise GuardError(
                    f"--after-row {path} declares cell_id={declared_cell!r}, "
                    f"expected preceding cell {expected_cell!r}"
                )
            if expected_job_id and expected_job_id != "unknown":
                for name in result_files:
                    _validate_delimited_rows(
                        path.parent / name,
                        ",",
                        expected_job_id=expected_job_id,
                        job_attributed_externally=True,
                    )
            return

        parsed = _parse_structured_cell_id(expected_cell)
        if parsed is None:
            raise GuardError(
                f"--after-row {path} does not declare cell_id matching "
                f"preceding cell {expected_cell!r}"
            )
        cell_name, vendor_name, threads_str = parsed
        vendor_meta = data.get("vendor")
        manifest_vendor = (
            str(vendor_meta.get("name") or "").strip()
            if isinstance(vendor_meta, dict)
            else ""
        )
        if manifest_vendor != vendor_name:
            raise GuardError(
                f"--after-row {path} records vendor {manifest_vendor!r}, "
                f"expected {vendor_name!r} for preceding cell {expected_cell!r}"
            )
        thread_counts = [
            str(t).strip()
            for t in ((data.get("threads") or {}).get("counts") or [])
        ]
        if threads_str not in thread_counts:
            raise GuardError(
                f"--after-row {path} records threads.counts={thread_counts}, "
                f"expected {threads_str!r} for preceding cell {expected_cell!r}"
            )
        suite_id = str(data.get("suite_id") or "").strip()
        resolved_str = str(path.resolve())
        if cell_name not in suite_id and f"{cell_name}-{vendor_name}" not in resolved_str:
            raise GuardError(
                f"--after-row {path} (suite_id={suite_id!r}) does not match cell "
                f"{cell_name!r} (preceding cell {expected_cell!r})"
            )
        csv_external_job_attr = bool(declared_job or m_job)
        matched_csv = False
        last_err: GuardError | None = None
        for name in result_files:
            csv_path = path.parent / name
            try:
                _validate_delimited_rows(
                    csv_path,
                    ",",
                    expected_cell=expected_cell,
                    expected_job_id=expected_job_id,
                    job_attributed_externally=csv_external_job_attr,
                )
                matched_csv = True
                break
            except GuardError as exc:
                last_err = exc
        if not matched_csv:
            detail = f": {last_err.message}" if last_err else ""
            raise GuardError(
                f"--after-row {path} has no result CSV matching preceding cell "
                f"{expected_cell!r}{detail}"
            )


def _validate_jsonl(
    path: pathlib.Path,
    *,
    expected_cell: str | None = None,
    expected_job_id: str | None = None,
) -> None:
    try:
        lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    except (OSError, UnicodeError) as exc:
        raise GuardError(f"--after-row {path} is unreadable: {exc}") from exc
    if not lines:
        raise GuardError(f"--after-row {path} contains no JSONL records")
    records: list[dict[str, Any]] = []
    for idx, line in enumerate(lines, start=1):
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise GuardError(f"--after-row {path} line {idx} is invalid JSON: {exc}") from exc
        if not isinstance(obj, dict):
            raise GuardError(f"--after-row {path} line {idx} is not a JSON object")
        records.append(obj)

    # JSONL has no header row, so every record must carry an explicit status.
    fieldnames = sorted({str(key) for obj in records for key in obj} | {"status"})
    timing_cols = [c for c in _TIMING_COLUMNS if c in fieldnames]
    ok_records: list[dict[str, Any]] = []
    for idx, obj in enumerate(records, start=1):
        if _row_is_ok(
            path, idx, obj, fieldnames=fieldnames, timing_cols=timing_cols
        ):
            ok_records.append(obj)

    if expected_cell is not None:
        matching = [
            obj for obj in records
            if str(obj.get("cell_id") or obj.get("cell") or "").strip() == expected_cell
        ]
        if not matching:
            found_cells = sorted({
                str(obj.get("cell_id") or obj.get("cell") or "").strip()
                for obj in records
                if obj.get("cell_id") or obj.get("cell")
            })
            raise GuardError(
                f"--after-row {path} records cell_id(s) {found_cells}, "
                f"expected preceding cell {expected_cell!r}"
            )
        if expected_job_id and expected_job_id != "unknown":
            m_job = _RUN_DIR_JOB_RE.fullmatch(path.parent.name)
            if m_job and m_job.group(1) != expected_job_id:
                raise GuardError(
                    f"--after-row {path} is from job {m_job.group(1)!r}, "
                    f"expected preceding job_id {expected_job_id!r}"
                )
            has_any_job_field = False
            conflicting_jobs: set[str] = set()
            missing_count = 0
            for obj in matching:
                has_key, row_jobs = _extract_mapping_job_ids(obj)
                if has_key:
                    has_any_job_field = True
                if not row_jobs:
                    missing_count += 1
                    continue
                bad = row_jobs - {expected_job_id}
                if bad:
                    conflicting_jobs.update(bad)

            if conflicting_jobs:
                raise GuardError(
                    f"--after-row {path} records conflicting job_id(s) {sorted(conflicting_jobs)} "
                    f"for cell {expected_cell!r}, expected preceding job_id {expected_job_id!r}"
                )
            if not has_any_job_field:
                raise GuardError(
                    f"--after-row {path} does not identify preceding job_id {expected_job_id!r} "
                    f"(every matching record must provide a 'slurm_job_id' or 'job_id' field)"
                )
            if missing_count:
                raise GuardError(
                    f"--after-row {path} has {missing_count} matching record(s) missing "
                    f"job_id for cell {expected_cell!r}, expected preceding job_id {expected_job_id!r}"
                )

        ok_ids = {id(obj) for obj in ok_records}
        if not any(id(obj) in ok_ids for obj in matching):
            raise GuardError(
                f"--after-row {path} contains no 'ok' measurement records for preceding cell "
                f"{expected_cell!r}"
            )

    if not ok_records:
        raise GuardError(f"--after-row {path} contains no 'ok' measurement records")


def validate_row_file(
    path: str | pathlib.Path,
    *,
    expected_cell: str | None = None,
    expected_job_id: str | None = None,
) -> None:
    """Verify that a previous cell's row artifact exists, is valid, and matches the preceding cell."""
    p = pathlib.Path(path)
    if not p.exists():
        raise GuardError(f"--after-row file does not exist: {p}")
    if not p.is_file():
        raise GuardError(f"--after-row path is not a regular file: {p}")
    try:
        size = p.stat().st_size
    except OSError as exc:
        raise GuardError(f"cannot stat --after-row {p}: {exc}") from exc
    if size == 0:
        raise GuardError(f"--after-row file is empty: {p}")

    suffix = p.suffix.lower()
    if suffix == ".tsv":
        _validate_delimited_rows(
            p, "\t", expected_cell=expected_cell, expected_job_id=expected_job_id
        )
    elif suffix == ".csv":
        _validate_delimited_rows(
            p, ",", expected_cell=expected_cell, expected_job_id=expected_job_id
        )
    elif suffix in {".yaml", ".yml"}:
        _validate_run_yaml(
            p, expected_cell=expected_cell, expected_job_id=expected_job_id
        )
    elif suffix == ".jsonl":
        _validate_jsonl(
            p, expected_cell=expected_cell, expected_job_id=expected_job_id
        )
    else:
        raise GuardError(
            f"--after-row {p} has unsupported extension {suffix!r}; "
            f"expected .tsv, .csv, .yaml/.yml, or .jsonl"
        )


def read_prior_cell_jobs(jobs_tsv: str | pathlib.Path) -> list[dict[str, str]] | None:
    """Read previously submitted cell jobs from a `jobs.tsv` ledger.

    Returns `None` when the ledger file does not exist or records no cell entries
    (including empty, header-only, comment-only, and build-verify-only ledgers,
    all of which represent an uninitialized campaign requiring `--init-campaign`),
    or a non-empty list of `{"cell_id": ..., "job_id": ...}` dicts otherwise.
    """
    p = pathlib.Path(jobs_tsv)
    if not p.exists():
        return None
    if not p.is_file():
        raise GuardError(f"jobs ledger path is not a regular file: {p}")
    try:
        raw_text = p.read_text(encoding="utf-8")
    except OSError as exc:
        raise GuardError(f"cannot read jobs ledger {p}: {exc}") from exc
    if not raw_text.strip():
        return None
    lines = raw_text.splitlines()
    entries: list[dict[str, str]] = []
    for idx, raw in enumerate(lines, start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        fields = [f.strip() for f in raw.split("\t")]
        first = fields[0].lower()
        if first in {"step", "cell_id", "job_id"}:
            continue
        if first == "build-verify":
            continue
        if len(fields) >= 2 and first == "cell":
            cell_id = fields[1]
            job_id = fields[2] if len(fields) >= 3 else ""
        elif len(fields) >= 2:
            cell_id = fields[0]
            job_id = fields[1]
        else:
            raise GuardError(f"malformed row in jobs ledger {p} line {idx}: {raw!r}")
        if not cell_id:
            raise GuardError(f"missing cell_id in jobs ledger {p} line {idx}: {raw!r}")
        entries.append({"cell_id": cell_id, "job_id": job_id})
    return entries or None


def count_prior_cell_jobs(jobs_tsv: str | pathlib.Path) -> int:
    """Count previously submitted cell jobs recorded in an existing `jobs.tsv` ledger."""
    entries = read_prior_cell_jobs(jobs_tsv)
    return 0 if entries is None else len(entries)


def check_single_cell_gate(
    job_count: int,
    *,
    after_row: str | pathlib.Path | None = None,
    allow_batch: bool = False,
    prior_jobs: int = 0,
    jobs_tsv: str | pathlib.Path | None = None,
    init_campaign: bool = False,
    expected_cell: str | None = None,
    stream: Any = None,
) -> None:
    """Enforce the one-cell-first rule, campaign history presence, and preceding-cell matching."""
    if job_count < 1:
        raise GuardError(f"job_count must be >= 1 (got {job_count})")
    if prior_jobs < 0:
        raise GuardError(f"prior_jobs must be >= 0 (got {prior_jobs})")

    row_provided = after_row is not None and str(after_row).strip() != ""
    prior_entries: list[dict[str, str]] | None = None
    preceding_cell = expected_cell.strip() if expected_cell and expected_cell.strip() else None
    preceding_job_id: str | None = None
    history_missing = False

    if jobs_tsv is not None:
        prior_entries = read_prior_cell_jobs(jobs_tsv)
        if not prior_entries:
            history_missing = True
            ledger_prior = 0
        else:
            ledger_prior = len(prior_entries)
            if preceding_cell is None:
                preceding_cell = prior_entries[-1]["cell_id"]
            preceding_job_id = prior_entries[-1].get("job_id") or None
    else:
        ledger_prior = 0
        if prior_jobs == 0:
            history_missing = True

    effective_prior = max(prior_jobs, ledger_prior)

    if init_campaign and effective_prior > 0:
        detail = (
            f"ledger {jobs_tsv} already records {effective_prior} prior cell job(s)"
            if jobs_tsv is not None
            else f"prior_jobs={effective_prior}"
        )
        if preceding_cell:
            detail += f" (last cell: {preceding_cell!r})"
        raise GuardError(
            f"refusing --init-campaign: {detail}; pass --after-row <path> for the preceding cell"
        )

    if row_provided:
        if effective_prior > 0 and preceding_cell is None:
            raise GuardError(
                "cannot match --after-row to the preceding cell without --jobs-tsv or --expected-cell"
            )
        validate_row_file(
            after_row,
            expected_cell=preceding_cell,
            expected_job_id=preceding_job_id,
        )

    if allow_batch:
        out = sys.stderr if stream is None else stream
        print(
            f"WARNING: --allow-batch bypasses the one-cell-first rule ({ONE_CELL_RULE})",
            file=out,
        )
        return

    if history_missing:
        if not init_campaign:
            if jobs_tsv is None:
                where = "no --jobs-tsv campaign ledger provided"
            elif not pathlib.Path(jobs_tsv).exists():
                where = f"campaign ledger {jobs_tsv} does not exist"
            else:
                where = f"campaign ledger {jobs_tsv} has no prior cell entries"
            raise GuardError(
                f"refusing submission with missing campaign history ({where}); "
                f"pass --init-campaign to start a new campaign (first cell only), "
                f"restore the ledger and pass --after-row <path>, or pass --allow-batch to bypass"
            )
        if job_count <= 1:
            return
        raise GuardError(
            f"refusing to submit {job_count} cell jobs during --init-campaign (default is 1 job; "
            f"{ONE_CELL_RULE}; submit 1 cell first, or pass --allow-batch to bypass)"
        )

    if effective_prior == 0:
        if job_count <= 1:
            return
        raise GuardError(
            f"refusing to submit {job_count} cell jobs at once before the first cell is recorded "
            f"(default is 1 job; {ONE_CELL_RULE}; submit 1 cell first, or pass --allow-batch to bypass)"
        )

    if row_provided:
        return

    cell_hint = f" for preceding cell {preceding_cell!r}" if preceding_cell else ""
    raise GuardError(
        f"refusing submission after {effective_prior} prior cell job(s) without a valid "
        f"--after-row <path>{cell_hint} ({ONE_CELL_RULE}; pass --after-row <path> or --allow-batch)"
    )


def extract_sbatch_partition_and_time(
    sbatch_args: Sequence[str],
) -> tuple[str | None, str | None, pathlib.Path | None]:
    """Extract (partition, time, script_path) from sbatch CLI args and #SBATCH directives."""
    partition: str | None = None
    walltime: str | None = None
    script_path: pathlib.Path | None = None

    i = 0
    args = list(sbatch_args)
    while i < len(args):
        tok = args[i]
        if tok == "--":
            if i + 1 < len(args):
                script_path = pathlib.Path(args[i + 1])
            break
        if tok in {"-p", "--partition"}:
            if i + 1 >= len(args):
                raise GuardError(f"sbatch option {tok} requires a value")
            partition = args[i + 1]
            i += 2
            continue
        if tok.startswith("--partition="):
            partition = tok.split("=", 1)[1]
            i += 1
            continue
        if tok.startswith("-p") and len(tok) > 2:
            partition = tok[2:]
            i += 1
            continue
        if tok in {"-t", "--time"}:
            if i + 1 >= len(args):
                raise GuardError(f"sbatch option {tok} requires a value")
            walltime = args[i + 1]
            i += 2
            continue
        if tok.startswith("--time="):
            walltime = tok.split("=", 1)[1]
            i += 1
            continue
        if tok.startswith("-t") and len(tok) > 2:
            walltime = tok[2:]
            i += 1
            continue
        if tok in _SBATCH_OPTS_WITH_ARG:
            i += 2
            continue
        if tok.startswith("-"):
            i += 1
            continue
        script_path = pathlib.Path(tok)
        break

    if script_path is not None and script_path.is_file() and (partition is None or walltime is None):
        try:
            script_lines = script_path.read_text(encoding="utf-8").splitlines()
        except OSError:
            script_lines = []
        for line in script_lines:
            stripped = line.strip()
            if not stripped.startswith("#SBATCH"):
                continue
            rest = stripped[len("#SBATCH"):].strip()
            if not rest:
                continue
            try:
                tokens = shlex.split(rest)
            except ValueError:
                continue
            j = 0
            while j < len(tokens):
                t = tokens[j]
                if partition is None:
                    if t in {"-p", "--partition"} and j + 1 < len(tokens):
                        partition = tokens[j + 1]
                        j += 2
                        continue
                    if t.startswith("--partition="):
                        partition = t.split("=", 1)[1]
                        j += 1
                        continue
                    if t.startswith("-p") and len(t) > 2:
                        partition = t[2:]
                        j += 1
                        continue
                if walltime is None:
                    if t in {"-t", "--time"} and j + 1 < len(tokens):
                        walltime = tokens[j + 1]
                        j += 2
                        continue
                    if t.startswith("--time="):
                        walltime = t.split("=", 1)[1]
                        j += 1
                        continue
                    if t.startswith("-t") and len(t) > 2:
                        walltime = t[2:]
                        j += 1
                        continue
                j += 1

    return partition, walltime, script_path


def append_jobs_ledger(jobs_tsv: pathlib.Path, cell_id: str, job_id: str) -> None:
    jobs_tsv = pathlib.Path(jobs_tsv)
    jobs_tsv.parent.mkdir(parents=True, exist_ok=True)
    need_header = not jobs_tsv.exists() or jobs_tsv.stat().st_size == 0
    with jobs_tsv.open("a", encoding="utf-8") as handle:
        if need_header:
            handle.write("step\tcell_id\tjob_id\n")
        handle.write(f"cell\t{cell_id}\t{job_id}\n")


_append_jobs_ledger = append_jobs_ledger


def _cmd_check(args: argparse.Namespace) -> int:
    check_partition_time_limit(
        args.partition,
        args.time,
        partition_time_limit=args.partition_time_limit,
        scontrol_cmd=[args.scontrol_bin] if args.scontrol_bin else None,
        scontrol_output_file=args.scontrol_output,
    )
    check_single_cell_gate(
        args.job_count,
        after_row=args.after_row,
        allow_batch=args.allow_batch,
        prior_jobs=args.prior_jobs,
        jobs_tsv=args.jobs_tsv,
        init_campaign=args.init_campaign,
        expected_cell=args.expected_cell,
    )
    return EXIT_OK


def _cmd_sbatch(args: argparse.Namespace) -> int:
    sbatch_args = list(args.sbatch_args)
    if sbatch_args and sbatch_args[0] == "--":
        sbatch_args = sbatch_args[1:]
    if not sbatch_args:
        raise GuardError("missing sbatch arguments after '--'")

    inferred_part, inferred_time, script_path = extract_sbatch_partition_and_time(sbatch_args)
    if args.partition is not None and inferred_part is not None and args.partition != inferred_part:
        raise GuardError(f"guard --partition {args.partition!r} conflicts with sbatch partition {inferred_part!r}")
    if args.time is not None and inferred_time is not None:
        if parse_slurm_time_sec(args.time) != parse_slurm_time_sec(inferred_time):
            raise GuardError(f"guard --time {args.time!r} conflicts with sbatch time {inferred_time!r}")
    partition = args.partition or inferred_part
    walltime = args.time or inferred_time
    if not partition:
        raise GuardError(
            "cannot determine target partition from sbatch arguments or #SBATCH directives; "
            "pass --partition <name> or -p <name>"
        )
    if not walltime:
        raise GuardError(
            "cannot determine requested walltime from sbatch arguments or #SBATCH directives; "
            "pass --time <SPEC> or -t <SPEC>"
        )

    check_partition_time_limit(
        partition,
        walltime,
        partition_time_limit=args.partition_time_limit,
        scontrol_cmd=[args.scontrol_bin] if args.scontrol_bin else None,
        scontrol_output_file=args.scontrol_output,
    )
    check_single_cell_gate(
        1,
        after_row=args.after_row,
        allow_batch=args.allow_batch,
        prior_jobs=args.prior_jobs,
        jobs_tsv=args.jobs_tsv,
        init_campaign=args.init_campaign,
        expected_cell=args.expected_cell,
    )

    sbatch_bin = args.sbatch_bin or os.environ.get("SBATCH_BIN") or "sbatch"
    argv = [sbatch_bin, *sbatch_args]
    if args.dry_run:
        print(" ".join(shlex.quote(a) for a in argv))
        return EXIT_OK

    try:
        result = subprocess.run(argv, text=True, capture_output=True)
    except OSError as exc:
        raise GuardError(f"cannot run sbatch ({' '.join(argv)}): {exc}") from exc
    if result.stdout:
        sys.stdout.write(result.stdout)
    if result.stderr:
        sys.stderr.write(result.stderr)
    if result.returncode != 0:
        return result.returncode

    if args.jobs_tsv is not None and "--test-only" not in sbatch_args:
        first_line = next((ln.strip() for ln in result.stdout.splitlines() if ln.strip()), "")
        m_sub = re.fullmatch(r"Submitted batch job\s+(\S+)", first_line)
        if m_sub:
            job_id = m_sub.group(1).split(";", 1)[0].strip()
        else:
            job_id = first_line.split(";", 1)[0].strip() if first_line else "unknown"
        cell_id = args.cell_id or (script_path.name if script_path else "cell")
        append_jobs_ledger(args.jobs_tsv, cell_id, job_id)
    return EXIT_OK


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="evo2_submit_guard.py",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description=(
            "Preflight guard for evo2 Slurm submissions (partition TimeLimit + one-cell-first). "
            "Ledgers with no cell entries (missing, empty, header-only, comment-only, or "
            "build-verify-only) are treated as uninitialized history and require --init-campaign."
        ),
        epilog=(
            "Verification commands:\n"
            "  1. 6-suite pinned-toolkit run (Linux):\n"
            "     python3 -m venv /tmp/colmat-bench-venv\n"
            "     /tmp/colmat-bench-venv/bin/python -m pip install -r requirements.txt\n"
            "     /tmp/colmat-bench-venv/bin/python -m unittest \\\n"
            "       tests.test_evo2_submit_guard \\\n"
            "       tests.test_gemm_nano_gate_438_suite \\\n"
            "       tests.test_qr_rebaseline_82 \\\n"
            "       tests.test_submit_evo2_new_suite \\\n"
            "       tests.test_submit_evo2_preflight \\\n"
            "       tests.test_svd_thin_271_suite\n"
            "\n"
            "  2. 4-suite system-Python run (no pinned campaign-toolkit required; Linux):\n"
            "     python3 -m unittest \\\n"
            "       tests.test_evo2_submit_guard \\\n"
            "       tests.test_gemm_nano_gate_438_suite \\\n"
            "       tests.test_qr_rebaseline_82 \\\n"
            "       tests.test_svd_thin_271_suite\n"
            "\n"
            "Platform note (Linux-only vs. macOS):\n"
            "  - tests.test_gemm_nano_gate_438_suite, tests.test_qr_rebaseline_82, and\n"
            "    tests.test_svd_thin_271_suite are Linux-only because they import\n"
            "    scripts/p100/measure.py, which calls os.sched_getaffinity(0) at module\n"
            "    import time (AttributeError on macOS where os.sched_getaffinity does not\n"
            "    exist).\n"
            "  - tests.test_submit_evo2_new_suite and tests.test_submit_evo2_preflight also\n"
            "    depend on GNU `realpath -m` (via scripts/evo2/common.sh) and fail on stock\n"
            "    macOS BSD realpath with `realpath: illegal option -- m` unless GNU\n"
            "    coreutils realpath is on PATH.\n"
            "  - Full 6-suite verification requires Linux (or GitHub Actions CI on\n"
            "    ubuntu-latest)."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="Run preflight checks without calling sbatch")
    p_check.add_argument("--partition", required=True, help="Target Slurm partition (e.g. perf)")
    p_check.add_argument("--time", required=True, help="Requested --time Slurm duration")
    p_check.add_argument(
        "--partition-time-limit", default=None,
        help="Offline override for partition TimeLimit (e.g. 00:30:00) when Slurm is absent",
    )
    p_check.add_argument(
        "--scontrol-bin", default=None,
        help="Path to scontrol binary (default: $SCONTROL_BIN or 'scontrol')",
    )
    p_check.add_argument(
        "--scontrol-output", type=pathlib.Path, default=None,
        help="Read `scontrol show partition` output from a file instead of invoking scontrol",
    )
    p_check.add_argument(
        "--job-count", type=int, default=1,
        help="Number of cell jobs to submit in this invocation (default: 1)",
    )
    p_check.add_argument(
        "--prior-jobs", type=int, default=0,
        help="Number of cell jobs already submitted in this campaign",
    )
    p_check.add_argument(
        "--jobs-tsv", type=pathlib.Path, default=None,
        help="Optional jobs.tsv ledger used to detect prior cell submissions",
    )
    p_check.add_argument(
        "--after-row", type=pathlib.Path, default=None,
        help="Path to the previous cell's completed, valid row (.tsv, .csv, run.yaml, or .jsonl)",
    )
    p_check.add_argument(
        "--expected-cell", default=None,
        help="Preceding cell_id that --after-row must match (default: last cell in --jobs-tsv)",
    )
    p_check.add_argument(
        "--init-campaign", action="store_true",
        help=(
            "Explicitly initialize a new campaign (first cell only; required when "
            "--jobs-tsv is missing or records no prior cell entries, including empty, "
            "header-only, comment-only, and build-verify-only ledgers)"
        ),
    )
    p_check.add_argument(
        "--allow-batch", action="store_true",
        help="Explicitly bypass the one-cell-first rule (prints the bypassed rule to stderr)",
    )

    p_sb = sub.add_parser("sbatch", help="Run preflight checks, then invoke sbatch if allowed")
    p_sb.add_argument("--partition", default=None, help="Partition to check (must match sbatch args/#SBATCH if present)")
    p_sb.add_argument("--time", default=None, help="Walltime to check (must match sbatch args/#SBATCH if present)")
    p_sb.add_argument(
        "--partition-time-limit", default=None,
        help="Offline override for partition TimeLimit (e.g. 00:30:00) when Slurm is absent",
    )
    p_sb.add_argument("--scontrol-bin", default=None, help="Path to scontrol binary")
    p_sb.add_argument(
        "--scontrol-output", type=pathlib.Path, default=None,
        help="Read `scontrol show partition` output from a file instead of invoking scontrol",
    )
    p_sb.add_argument("--sbatch-bin", default=None, help="Path to sbatch binary")
    p_sb.add_argument("--jobs-tsv", type=pathlib.Path, default=None, help="Ledger tracking submitted cells")
    p_sb.add_argument("--cell-id", default=None, help="Cell label recorded in --jobs-tsv")
    p_sb.add_argument("--prior-jobs", type=int, default=0, help="Prior cell job count")
    p_sb.add_argument(
        "--after-row", type=pathlib.Path, default=None,
        help="Path to the previous cell's completed, valid row (.tsv, .csv, run.yaml, or .jsonl)",
    )
    p_sb.add_argument(
        "--expected-cell", default=None,
        help="Preceding cell_id that --after-row must match (default: last cell in --jobs-tsv)",
    )
    p_sb.add_argument(
        "--init-campaign", action="store_true",
        help=(
            "Explicitly initialize a new campaign (first cell only; required when "
            "--jobs-tsv is missing or records no prior cell entries, including empty, "
            "header-only, comment-only, and build-verify-only ledgers)"
        ),
    )
    p_sb.add_argument(
        "--allow-batch", action="store_true",
        help="Explicitly bypass the one-cell-first rule (prints the bypassed rule to stderr)",
    )
    p_sb.add_argument("--dry-run", action="store_true", help="Print the sbatch command without submitting")
    p_sb.add_argument("sbatch_args", nargs=argparse.REMAINDER, help="Arguments passed to sbatch (after --)")

    args = parser.parse_args(argv)
    try:
        if args.command == "check":
            return _cmd_check(args)
        if args.command == "sbatch":
            return _cmd_sbatch(args)
        raise GuardError(f"unknown command {args.command!r}")
    except GuardError as exc:
        print(f"ERROR: {exc.message}", file=sys.stderr)
        return exc.code


if __name__ == "__main__":
    sys.exit(main())

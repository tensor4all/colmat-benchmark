#!/usr/bin/env python3
"""Shared execution and `colmat-probe/1` record-assembly library for wired probe producers (#281).

Reuses the repository's existing infrastructure:
  - `scripts/probe_grid.py` (`load_probe_grid`, `expand_probe_cells`, `plan_probe_run`,
    `check_record_against_grid`)
  - `scripts/probe_record.py` (`validate_probe_record`, `summarize_timing`, `derive_host_class`)
  - `scripts/tune_sweep.py` (`resolve_profile_cpu_sets`, `candidate_order_for_rep`, `sha256_file`,
    `read_pin_rev`, `_git_rev_and_dirty`, `_rustc_version`, `_collect_host_record`)
  - `benchmarks/scripts/pinned.sh` and `campaign_toolkit` (`frequency`, `hostinfo`, `descriptor`)

Fail-closed guarantees:
  - Refuses `-C target-cpu=native` in CLI flags or `RUSTFLAGS` / `CARGO_ENCODED_RUSTFLAGS`.
  - Refuses native timing runs without a valid positive `SLURM_JOB_ID` (never fabricates one).
  - Samples active-core frequency during timing runs and refuses below-floor or unreadable reads.
  - Holds `target/campaign.lock` across build and timing runs.
  - Writes timing attempts under `attempts/` and promotes into `records.jsonl` only after the run
    succeeds and every record passes `validate_probe_record` and `check_record_against_grid`.
  - Counting probes (`C-contract`) carry `timing: null`, skip the idle gate / Slurm / frequency
    floor, and run cleanly in CI.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from contextlib import contextmanager
import datetime as dt
import fcntl
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from typing import Any, Iterator

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import cpu_sets  # noqa: E402
import probe_grid  # noqa: E402
import probe_record  # noqa: E402
import tune_sweep  # noqa: E402

SCHEMA_PROBE_MANIFEST = "colmat-probe-run/1"


class ProbeRunnerError(RuntimeError):
    """Raised on fail-closed preflight, build, execution, or validation errors."""


def _check_no_native_env(target_cpu: str | None) -> None:
    if isinstance(target_cpu, str) and target_cpu.strip().lower() == "native":
        raise ProbeRunnerError("target_cpu='native' is forbidden; use a baseline/explicit target")
    for env_key in ("RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS"):
        val = os.environ.get(env_key, "")
        if val and probe_record._has_native_target_flag(val):
            raise ProbeRunnerError(
                f"{env_key} contains -C target-cpu=native, which is forbidden for probe builds"
            )


def _preflight_slurm_job_id(explicit: str | None) -> str:
    raw = (explicit if explicit is not None else os.environ.get("SLURM_JOB_ID", "")).strip()
    if not raw or not probe_record._is_valid_slurm_job_id(raw):
        raise ProbeRunnerError(
            "timing probes require a valid positive SLURM_JOB_ID (pass --slurm-job-id inside a Slurm "
            "allocation or export SLURM_JOB_ID); refusing to fabricate one"
        )
    return raw


@contextmanager
def campaign_lock(root: pathlib.Path = ROOT) -> Iterator[pathlib.Path]:
    """Acquire `target/campaign.lock` non-blockingly for the duration of build + timing."""
    lock_path = root / "target" / "campaign.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fh = open(lock_path, "a+", encoding="utf-8")
    try:
        try:
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise ProbeRunnerError(
                f"another measurement/build holds {lock_path}; refusing concurrent execution"
            ) from exc
        fh.seek(0)
        fh.truncate()
        fh.write(f"pid={os.getpid()}\n")
        fh.flush()
        yield lock_path
    finally:
        try:
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
        finally:
            fh.close()


class ActiveFreqSampler:
    """Background active-core frequency sampler using `campaign_toolkit.frequency`."""

    def __init__(self, cpus: list[int], interval_s: float = 0.5) -> None:
        self.cpus = sorted(set(cpus))
        self.interval_s = max(0.05, float(interval_s))
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self.samples: list[dict[str, Any]] = []

    def _poll_once(self) -> None:
        from campaign_toolkit import frequency

        self.samples.append(frequency.sample_once(cpus=self.cpus))

    def _run(self) -> None:
        while not self._stop.is_set():
            self._poll_once()
            self._stop.wait(self.interval_s)

    def start(self) -> None:
        self._poll_once()
        self._thread = threading.Thread(target=self._run, name="probe-freq-sampler", daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=5.0)
        self._poll_once()

    def summarize(self, min_freq_khz: int) -> dict[str, Any]:
        """Compute active-core peak-min frequency across measured CPUs."""
        per_cpu_max: dict[str, int] = {}
        for sample in self.samples:
            for cpu_s, val in (sample.get("freq_khz") or {}).items():
                if isinstance(val, int) and val > 0:
                    prev = per_cpu_max.get(cpu_s, 0)
                    if val > prev:
                        per_cpu_max[cpu_s] = val
        if not per_cpu_max or len(per_cpu_max) < len(self.cpus):
            return {
                "freq_active_peak_min_khz": None,
                "freq_active_core_ok": False,
                "min_freq_khz": min_freq_khz,
                "sample_count": len(self.samples),
                "per_cpu_peak_khz": per_cpu_max,
            }
        peak_min = min(per_cpu_max.values())
        return {
            "freq_active_peak_min_khz": int(peak_min),
            "freq_active_core_ok": bool(peak_min >= min_freq_khz),
            "min_freq_khz": int(min_freq_khz),
            "sample_count": len(self.samples),
            "per_cpu_peak_khz": per_cpu_max,
        }


def build_probe_binary(
    bin_name: str,
    *,
    binary_override: str | None = None,
    colmat_checkout: str | None = None,
    upstream_checkout: str | None = None,
    colmat_rev_override: str | None = None,
    profile_name: str | None = None,
    target_cpu: str | None = None,
    build_profile: str = "release",
    root: pathlib.Path = ROOT,
) -> dict[str, Any]:
    """Resolve or build `fbench` binary `bin_name` and return its provenance metadata."""
    _check_no_native_env(target_cpu)
    pin_rev = tune_sweep.read_pin_rev(root / "pins" / "colmat.rev")

    if binary_override:
        bin_path = pathlib.Path(binary_override).resolve()
        if not bin_path.is_file():
            raise ProbeRunnerError(f"--binary {bin_path} does not exist or is not a file")
        if colmat_checkout and (pathlib.Path(colmat_checkout) / ".git").exists():
            colmat_commit, colmat_dirty = tune_sweep._git_rev_and_dirty(pathlib.Path(colmat_checkout))
        else:
            colmat_commit = (colmat_rev_override or pin_rev).strip().lower()
            colmat_dirty = False
        return {
            "path": str(bin_path),
            "sha256": tune_sweep.sha256_file(bin_path),
            "colmat_commit": colmat_commit,
            "colmat_dirty": colmat_dirty,
            "target_cpu": target_cpu or "default",
            "source": "cli:--binary",
        }

    if colmat_checkout:
        build_script = root / "scripts" / "build_for_faer_rev.sh"
        upstream = pathlib.Path(upstream_checkout or (root / "extern" / "upstream-faer"))
        with tempfile.NamedTemporaryFile(prefix=f"{bin_name}-build-", suffix=".env", delete=False) as tf:
            vars_path = pathlib.Path(tf.name)
        try:
            cmd = [
                "bash",
                str(build_script),
                "--checkout",
                str(pathlib.Path(colmat_checkout).resolve()),
                "--upstream",
                str(upstream.resolve()),
                "--vendor",
                "none",
                "--bin",
                bin_name,
                "--profile",
                build_profile,
                "--out",
                str(vars_path),
            ]
            if profile_name:
                cmd += ["--target-profile", profile_name]
            if target_cpu:
                cmd += ["--target-cpu", target_cpu]
            env = dict(os.environ)
            env["FBENCH_PYTHON"] = sys.executable
            subprocess.run(cmd, check=True, env=env)
            v = tune_sweep._parse_shell_vars(vars_path)
        finally:
            vars_path.unlink(missing_ok=True)
        bin_path = pathlib.Path(v["BIN_DIR"]) / bin_name
        if not bin_path.is_file():
            raise ProbeRunnerError(f"build_for_faer_rev.sh succeeded but {bin_path} is missing")
        return {
            "path": str(bin_path),
            "sha256": tune_sweep.sha256_file(bin_path),
            "colmat_commit": v.get("FAER_FORK_REV", pin_rev).strip().lower(),
            "colmat_dirty": v.get("FAER_FORK_DIRTY", "false") == "true",
            "target_cpu": v.get("BUILD_TARGET_CPU", target_cpu or "default"),
            "source": "build_for_faer_rev",
        }

    cargo = shutil.which("cargo")
    if cargo is None:
        cargo_home = pathlib.Path.home() / ".cargo" / "bin" / "cargo"
        if cargo_home.is_file():
            cargo = str(cargo_home)
    if cargo is None:
        raise ProbeRunnerError("cargo not found in PATH or ~/.cargo/bin")

    cmd = [
        cargo,
        "build",
        "--manifest-path",
        str(root / "Cargo.toml"),
        "-p",
        "fbench",
        "--locked",
        "--bin",
        bin_name,
    ]
    if build_profile == "release":
        cmd.append("--release")
    env = dict(os.environ)
    if target_cpu:
        existing = env.get("RUSTFLAGS", "").strip()
        env["RUSTFLAGS"] = f"{existing} -C target-cpu={target_cpu}".strip()
    subprocess.run(cmd, check=True, env=env)
    sub_dir = "release" if build_profile == "release" else "debug"
    target_root = pathlib.Path(env.get("CARGO_TARGET_DIR") or (root / "target"))
    bin_path = (target_root / sub_dir / bin_name).resolve()
    if not bin_path.is_file():
        raise ProbeRunnerError(f"cargo build succeeded but {bin_path} does not exist")
    return {
        "path": str(bin_path),
        "sha256": tune_sweep.sha256_file(bin_path),
        "colmat_commit": (colmat_rev_override or pin_rev).strip().lower(),
        "colmat_dirty": False,
        "target_cpu": target_cpu or "default",
        "source": "cargo-locked",
    }


def _rustc_version() -> str:
    rustc = shutil.which("rustc")
    if rustc is None:
        cand = pathlib.Path.home() / ".cargo" / "bin" / "rustc"
        if cand.is_file():
            rustc = str(cand)
    if rustc is None:
        return tune_sweep._rustc_version()
    try:
        out = subprocess.run([rustc, "-V"], check=True, capture_output=True, text=True).stdout.strip()
        return out or "unknown"
    except (OSError, subprocess.SubprocessError):
        return "unknown"


def _collect_host_class(isa: str, profile_name: str | None) -> tuple[dict[str, Any], str]:
    try:
        meta = probe_grid.collect_probe_host_metadata(isa=isa, profile_name=profile_name)
        host_rec = meta["host"]
        hc = meta["host_class"]
    except ImportError:
        host_rec = {"model": os.uname().machine}
        hc = probe_record.derive_host_class(isa=isa, host=host_rec, profile=profile_name)
    if not hc:
        hc = probe_record.derive_host_class(isa=isa, profile=profile_name) or "x86_64-generic"
    return host_rec, hc


def build_c_records(
    grid: dict[str, Any],
    raw_rows: list[dict[str, Any]],
    *,
    harness_rev: str,
    colmat_rev: str,
    harness_dirty: bool = False,
    colmat_dirty: bool = False,
    toolchain: dict[str, Any],
    binary_sha256: str,
    host_class: str,
) -> list[dict[str, Any]]:
    """Convert raw `probe_c` JSONL rows into validated `colmat-probe/1` counting records."""
    records: list[dict[str, Any]] = []
    cand = grid["candidates"][0]
    for row in raw_rows:
        is_prim = row["kind"] == "primitive"
        m = int(row["m"])
        n = int(row["n"])
        k = int(row["k"]) if row.get("k") is not None else None
        strides = row["strides"]
        ref_stride = strides.get("c") or strides.get("a") or next(iter(strides.values()))
        revs: dict[str, Any] = {"harness": harness_rev, "colmat": colmat_rev}
        if harness_dirty:
            revs["harness_dirty"] = True
        if colmat_dirty:
            revs["colmat_dirty"] = True
        sb = int(row["scratch_bytes"])
        hw = int(row["scratch_high_water_bytes"])
        rec: dict[str, Any] = {
            "schema": probe_record.SCHEMA_PROBE,
            "class": grid["class"],
            "probe": grid["probe"],
            "knob": grid["knob"],
            "knob_value": cand["knob_value"],
            "candidate": cand["name"],
            "held_fixed": dict(grid["held_fixed"]),
            "primitive": row["target"] if is_prim else None,
            "driver": row["target"] if not is_prim else None,
            "dtype": row["dtype"],
            "m": m,
            "n": n,
            "k": k,
            "strides": strides,
            "row_stride": int(ref_stride[0]),
            "col_stride": int(ref_stride[1]),
            "layout_class": "col-major",
            "flags": {
                "order": "f",
                "ld_pad": 0,
                "bitwise_repeatable": bool(row["bitwise_repeatable"]),
                "cross_width_ok": bool(row["cross_width_ok"]),
                "high_water_within_bound": bool(row["high_water_within_bound"]),
                "upper_vector_clean": bool(row["upper_vector_clean"]),
                "xinuse": row.get("xinuse"),
            },
            "width_requested": int(row["width_requested"]),
            "width_effective": int(row["width_effective"]),
            "placement": {
                "mode": "unpinned",
                "cpus": None,
                "l3_domain": None,
                "node": None,
            },
            "host_class": host_class,
            "isa": row["isa"],
            "kernel": None,
            "revisions": revs,
            "toolchain": dict(toolchain),
            "binary_sha256": binary_sha256,
            "timing": None,
            "scratch_bytes": sb,
            "counters": {
                "allocations": int(row["allocations"]),
                "scratch_bytes": sb,
                "scratch_high_water_bytes": hw,
            },
            "residual": float(row["residual"]) if row.get("residual") is not None else None,
            "status": "ok" if row.get("passed") else "failed",
        }
        records.append(rec)
    return records


def build_timing_records(
    grid: dict[str, Any],
    raw_rows: list[dict[str, Any]],
    *,
    harness_rev: str,
    colmat_rev: str,
    harness_dirty: bool = False,
    colmat_dirty: bool = False,
    toolchain: dict[str, Any],
    binary_sha256: str,
    host_class: str,
    placement_mode: str,
    observed_affinity: dict[str, dict[str, str]],
    resolved_cpu_sets: dict[str, dict[str, Any]],
    freq_by_width: dict[str, dict[str, Any]],
    slurm_job_id: str,
) -> list[dict[str, Any]]:
    """Aggregate per-rep raw binary rows into `colmat-probe/1` timing records."""
    cls = grid["class"]
    interleave = grid["repetitions"]["interleave"]

    grouped: dict[tuple[Any, ...], list[dict[str, Any]]] = defaultdict(list)
    for row in raw_rows:
        if not row.get("passed", False):
            continue
        if not row.get("samples_ns"):
            continue
        key = (
            row.get("primitive"),
            row.get("driver"),
            row.get("dtype"),
            row.get("m"),
            row.get("n"),
            row.get("k"),
            row.get("width_requested"),
            row.get("width_effective"),
            row.get("candidate"),
            row.get("knob_value"),
            row.get("layout_class"),
        )
        grouped[key].append(row)

    records: list[dict[str, Any]] = []
    for key in sorted(grouped.keys(), key=lambda x: tuple("" if v is None else str(v) for v in x)):
        rows = grouped[key]
        first = rows[0]
        by_rep: dict[int, list[float]] = defaultdict(list)
        for r in rows:
            rep_idx = int(r["rep"])
            by_rep[rep_idx].extend(float(v) for v in r["samples_ns"])

        timing = probe_record.summarize_timing(by_rep, order=interleave)
        w = int(first["width_requested"])
        w_key = str(w)
        cset = resolved_cpu_sets.get(w_key) or {}
        obs = observed_affinity.get(w_key) or {}
        cpus = obs.get("Cpus_allowed_list") or obs.get("cpus_allowed") or cset.get("measured")
        eff_mode = obs.get("placement") or placement_mode
        if eff_mode not in ("declared", "allocated"):
            eff_mode = placement_mode

        placement_obj: dict[str, Any] = {
            "mode": eff_mode,
            "cpus": str(cpus) if cpus else None,
            "l3_domain": cset.get("l3_domain"),
            "node": cset.get("node"),
        }
        if cls == "T4p":
            placement_obj["policy"] = first["placement_policy"]

        revs: dict[str, Any] = {"harness": harness_rev, "colmat": colmat_rev}
        if harness_dirty:
            revs["harness_dirty"] = True
        if colmat_dirty:
            revs["colmat_dirty"] = True

        freq_info = freq_by_width.get(w_key) or {}
        rule = probe_record.CLASS_RULES[cls]

        if rule.requires_matrix:
            strides = first["strides"]
            lc = first.get("layout_class") or "col-major"
            rs = first.get("row_stride")
            cs = first.get("col_stride")
            flags: dict[str, Any] = {"order": first.get("order", "f")}
            if cls == "B2":
                flags["ld_pad"] = int(first["knob_value"])
            else:
                flags["ld_pad"] = 0
            if cls == "T4p" and first.get("actual_pin_strategy"):
                flags["actual_pin_strategy"] = first["actual_pin_strategy"]
        else:
            strides = None
            lc = "none"
            rs = None
            cs = None
            flags = {}
            if cls == "M":
                if "xinuse" in first:
                    flags["xinuse"] = first["xinuse"]
                if "upper_vector_dirty" in first:
                    flags["upper_vector_dirty"] = first["upper_vector_dirty"]
            elif cls == "T1c" and "spinners" in first:
                flags["spinners"] = int(first["spinners"])

        residuals = [float(r["residual"]) for r in rows if r.get("residual") is not None]
        rec: dict[str, Any] = {
            "schema": probe_record.SCHEMA_PROBE,
            "class": cls,
            "probe": grid["probe"],
            "knob": grid["knob"],
            "knob_value": first["knob_value"],
            "candidate": first["candidate"],
            "held_fixed": dict(grid["held_fixed"]),
            "primitive": first.get("primitive"),
            "driver": first.get("driver"),
            "dtype": first.get("dtype"),
            "m": first.get("m"),
            "n": first.get("n"),
            "k": first.get("k"),
            "strides": strides,
            "row_stride": rs,
            "col_stride": cs,
            "layout_class": lc,
            "flags": flags,
            "width_requested": w,
            "width_effective": int(first["width_effective"]),
            "placement": placement_obj,
            "host_class": host_class,
            "isa": first["isa"],
            "kernel": None,
            "revisions": revs,
            "toolchain": dict(toolchain),
            "binary_sha256": binary_sha256,
            "slurm_job_id": slurm_job_id,
            "freq_active_peak_min_khz": freq_info.get("freq_active_peak_min_khz"),
            "freq_active_core_ok": freq_info.get("freq_active_core_ok"),
            "timing": timing,
            "counters": None,
            "residual": max(residuals) if residuals else None,
            "status": "ok",
        }
        if first.get("scratch_bytes") is not None:
            rec["scratch_bytes"] = int(first["scratch_bytes"])
        if first.get("group") is not None:
            rec["shape_group"] = first["group"]
        records.append(rec)
    return records


def validate_records_strict(records: list[dict[str, Any]], grid: dict[str, Any]) -> list[str]:
    """Validate every record against `probe_record` and `probe_grid` (fail closed)."""
    errors: list[str] = []
    if not records:
        return [f"grid {grid['id']!r}: producer produced 0 records"]
    for idx, rec in enumerate(records, 1):
        rec_errs = probe_record.validate_probe_record(rec, strict_binary_sha256=True, legacy=False)
        for e in rec_errs:
            errors.append(f"record[{idx}]: {e}")
        grid_errs = probe_grid.check_record_against_grid(rec, grid, legacy=False)
        for e in grid_errs:
            if e not in rec_errs:
                errors.append(f"record[{idx}]: {e}")
    return errors


def _make_base_parser(grid_default: pathlib.Path, description: str, *, counting: bool) -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=description)
    ap.add_argument("--grid", default=str(grid_default), help="path to declared probe grid YAML")
    ap.add_argument("--dry-run", action="store_true", help="validate grid and print execution plan only")
    ap.add_argument("--out", default=None, help="output directory (default: target/probes/<grid-id>/<UTC-ts>)")
    ap.add_argument("--binary", default=None, help="prebuilt fbench probe binary path")
    ap.add_argument("--colmat-checkout", default=None, help="path to colmat fork checkout (uses build_for_faer_rev.sh)")
    ap.add_argument("--upstream-checkout", default=None, help="path to upstream faer checkout (with --colmat-checkout)")
    ap.add_argument("--colmat-rev", default=None, help="explicit 40-hex colmat commit SHA")
    ap.add_argument("--build-profile", default="release", choices=("release", "dev"), help="Cargo build profile")
    ap.add_argument("--target-cpu", default=None, help="explicit -C target-cpu (never 'native')")
    ap.add_argument("--widths", default=None, help="comma-separated subset of declared team_widths")
    ap.add_argument("--targets", default=None, help="comma-separated subset of declared targets")
    ap.add_argument("--dtypes", default=None, help="comma-separated subset of declared dtypes")
    ap.add_argument("--groups", default=None, help="comma-separated subset of declared shape groups")
    ap.add_argument("--candidates", default=None, help="comma-separated subset of declared candidate names")
    ap.add_argument("--allow-dirty", action="store_true", help="allow running on a dirty git worktree (dev only)")
    if not counting:
        ap.add_argument("--profile", default=None, help="override hardware profile")
        ap.add_argument("--slurm-job-id", default=None, help="Slurm job id (default: $SLURM_JOB_ID)")
        ap.add_argument("--sets", type=int, default=None, help="override repetition sets (within declared bounds)")
        ap.add_argument("--prime-ms", type=int, default=None, help="override prime_ms")
        ap.add_argument("--samples", type=int, default=None, help="override min samples per set")
        ap.add_argument("--min-sample-ms", type=int, default=None, help="override min_sample_ms")
        ap.add_argument("--max-samples", type=int, default=None, help="override max_samples")
        ap.add_argument("--pinned-idle-seconds", type=int, default=None, help="override PINNED_IDLE_SECONDS")
        ap.add_argument("--allow-host-mismatch", action="store_true", help="skip host-model guard (dev only)")
        ap.add_argument("--allow-boost", action="store_true", help="allow CPU boost on (dev only)")
    return ap


def _parse_filters(args: argparse.Namespace) -> dict[str, Any]:
    return {
        "widths": [int(x) for x in args.widths.split(",") if x.strip()] if args.widths else None,
        "targets": [x.strip() for x in args.targets.split(",") if x.strip()] if args.targets else None,
        "dtypes": [x.strip() for x in args.dtypes.split(",") if x.strip()] if args.dtypes else None,
        "groups": [x.strip() for x in args.groups.split(",") if x.strip()] if args.groups else None,
        "candidates": [x.strip() for x in args.candidates.split(",") if x.strip()] if args.candidates else None,
    }


def _print_dry_run(plan: dict[str, Any], grid_path: pathlib.Path) -> None:
    print(f"grid: {plan['grid_id']} ({grid_path})")
    print(
        f"class={plan['class']} probe={plan['probe']} mode={plan['mode']} "
        f"ci_eligible={plan['ci_eligible']} idle_gate={'required' if plan['requires_idle_gate'] else 'skip'} "
        f"placement={plan['placement']} cells={plan['cells_count']}"
    )
    if plan.get("cpu_sets"):
        for w in plan["active_widths"]:
            cs = plan["cpu_sets"][str(w)]
            print(f"  {w}T: cpus={cs['measured']} observer={cs['observer'] or '(none)'} ({cs['source']})")


def run_counting_probe_c(argv: list[str] | None = None, *, root: pathlib.Path = ROOT) -> int:
    """Entrypoint for `C-contract` (`scripts/probe_c.py`)."""
    default_grid = root / "benchmarks" / "probes" / "C-contract.yaml"
    ap = _make_base_parser(default_grid, "Run C-contract conformance counting probe (#281)", counting=True)
    args = ap.parse_args(argv)

    grid_path = pathlib.Path(args.grid).resolve()
    grid = probe_grid.load_probe_grid(grid_path)
    if grid["class"] != "C":
        raise ProbeRunnerError(f"probe_c expects class 'C', got {grid['class']!r}")
    filters = _parse_filters(args)
    plan = probe_grid.plan_probe_run(grid, target_cpu=args.target_cpu, root=root, **filters)
    if args.dry_run:
        _print_dry_run(plan, grid_path)
        return 0

    _check_no_native_env(args.target_cpu)
    harness_rev, harness_dirty = tune_sweep._git_rev_and_dirty(root)
    if harness_dirty and not args.allow_dirty:
        raise ProbeRunnerError(
            "harness worktree is dirty; commit changes first or pass --allow-dirty for local smoke"
        )

    build_info = build_probe_binary(
        "probe_c",
        binary_override=args.binary,
        colmat_checkout=args.colmat_checkout,
        upstream_checkout=args.upstream_checkout,
        colmat_rev_override=args.colmat_rev,
        target_cpu=args.target_cpu,
        build_profile=args.build_profile,
        root=root,
    )
    if build_info["colmat_dirty"] and not args.allow_dirty:
        raise ProbeRunnerError("colmat checkout is dirty; refusing native record")

    cells = probe_grid.expand_probe_cells(grid, **filters)
    tol = grid["correctness"]["tol"] or 1.0e-10

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = pathlib.Path(args.out).resolve() if args.out else (root / "target" / "probes" / grid["id"] / stamp)
    out_dir.mkdir(parents=True, exist_ok=True)
    cells_tsv = out_dir / "cells.tsv"
    raw_jsonl = out_dir / "raw.jsonl"

    lines: list[str] = []
    for c in cells:
        kind = "primitive" if c["primitive"] is not None else "driver"
        target = c["primitive"] if c["primitive"] is not None else c["driver"]
        k_s = str(c["k"]) if c["k"] is not None else "null"
        lines.append(f"{kind}\t{target}\t{c['dtype']}\t{c['m']}\t{c['n']}\t{k_s}\t{c['width_requested']}\t{tol!r}")
    cells_tsv.write_text("\n".join(lines) + "\n", encoding="utf-8")

    proc = subprocess.run(
        [build_info["path"], "--cells-file", str(cells_tsv), "--out", str(raw_jsonl)],
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise ProbeRunnerError(f"probe_c exited {proc.returncode}:\n{proc.stderr}")

    raw_rows = [json.loads(line) for line in raw_jsonl.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not raw_rows:
        raise ProbeRunnerError("probe_c emitted 0 rows")

    isa = raw_rows[0]["isa"]
    host_rec, host_class = _collect_host_class(isa, None)
    toolchain = {"rustc": _rustc_version(), "target_cpu": build_info["target_cpu"]}

    records = build_c_records(
        grid,
        raw_rows,
        harness_rev=harness_rev,
        colmat_rev=build_info["colmat_commit"],
        harness_dirty=harness_dirty,
        colmat_dirty=build_info["colmat_dirty"],
        toolchain=toolchain,
        binary_sha256=build_info["sha256"],
        host_class=host_class,
    )
    if not args.allow_dirty:
        val_errs = validate_records_strict(records, grid)
        if val_errs:
            raise ProbeRunnerError("validation failed:\n  " + "\n  ".join(val_errs))

    records_path = out_dir / "records.jsonl"
    records_path.write_text("\n".join(json.dumps(r, sort_keys=True) for r in records) + "\n", encoding="utf-8")
    manifest = {
        "schema": SCHEMA_PROBE_MANIFEST,
        "grid_id": grid["id"],
        "class": grid["class"],
        "probe": grid["probe"],
        "mode": "counting",
        "created_utc": stamp,
        "host": host_rec,
        "host_class": host_class,
        "toolchain": toolchain,
        "binary": build_info,
        "records_count": len(records),
        "failed_cells": [],
        "status": "ok",
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"OK: {len(records)} C-contract record(s) written to {records_path}")
    return 0


def _write_timing_cells_and_args(
    cls: str,
    bin_path: str,
    width: int,
    width_cells: list[dict[str, Any]],
    ordered_cands: list[dict[str, Any]],
    rep: int,
    rep_cfg: dict[str, Any],
    tol: float | None,
    cells_file: pathlib.Path,
    attempt_jsonl: pathlib.Path,
    affinity_file: pathlib.Path,
) -> list[str]:
    """Prepare the per-(width, rep) CLI invocation for a timing probe binary."""
    if cls == "M":
        lines = [f"{c['primitive']}\t{width}" for c in width_cells]
        cells_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cand_arg = ",".join(f"{c['name']}:{c['knob_value']}" for c in ordered_cands)
        return [
            bin_path,
            "--cells-file",
            str(cells_file),
            "--candidates",
            cand_arg,
            "--rep",
            str(rep),
            "--prime-ms",
            str(rep_cfg["prime_ms"]),
            "--samples",
            str(rep_cfg["samples"]),
            "--min-sample-ms",
            str(rep_cfg["min_sample_ms"]),
            "--max-samples",
            str(rep_cfg["max_samples"]),
            "--out",
            str(attempt_jsonl),
            "--affinity-out",
            str(affinity_file),
        ]

    if cls == "B2":
        lines = [
            f"{c['primitive']}\t{c['m']}\t{c['n']}\t{c['k']}\t{c['order']}\t{c['group']}"
            for c in width_cells
        ]
        cells_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cand_arg = ",".join(
            f"{c['name']}:{c['knob_value']}:{c.get('layout_class', 'col-major')}" for c in ordered_cands
        )
        return [
            bin_path,
            "--cells-file",
            str(cells_file),
            "--candidates",
            cand_arg,
            "--rep",
            str(rep),
            "--prime-ms",
            str(rep_cfg["prime_ms"]),
            "--samples",
            str(rep_cfg["samples"]),
            "--min-sample-ms",
            str(rep_cfg["min_sample_ms"]),
            "--max-samples",
            str(rep_cfg["max_samples"]),
            "--tol",
            repr(tol if tol is not None else 1.0e-10),
            "--out",
            str(attempt_jsonl),
            "--affinity-out",
            str(affinity_file),
        ]

    if cls == "D":
        lines = [f"{c['driver']}\t{c['m']}\t{c['n']}\t{c['group']}" for c in width_cells]
        cells_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cand_arg = ",".join(f"{c['name']}:{c['knob_value']}" for c in ordered_cands)
        return [
            bin_path,
            "--cells-file",
            str(cells_file),
            "--candidates",
            cand_arg,
            "--rep",
            str(rep),
            "--prime-ms",
            str(rep_cfg["prime_ms"]),
            "--samples",
            str(rep_cfg["samples"]),
            "--min-sample-ms",
            str(rep_cfg["min_sample_ms"]),
            "--max-samples",
            str(rep_cfg["max_samples"]),
            "--tol",
            repr(tol if tol is not None else 100.0),
            "--out",
            str(attempt_jsonl),
            "--affinity-out",
            str(affinity_file),
        ]

    if cls in ("T1", "T1c"):
        cand_arg = ",".join(f"{c['name']}:{c['knob_value']}" for c in ordered_cands)
        return [
            bin_path,
            "--width-requested",
            str(width),
            "--candidates",
            cand_arg,
            "--rep",
            str(rep),
            "--prime-ms",
            str(rep_cfg["prime_ms"]),
            "--samples",
            str(rep_cfg["samples"]),
            "--min-sample-ms",
            str(rep_cfg["min_sample_ms"]),
            "--max-samples",
            str(rep_cfg["max_samples"]),
            "--out",
            str(attempt_jsonl),
            "--affinity-out",
            str(affinity_file),
        ]

    if cls == "T4p":
        lines = [f"{c['m']}\t{c['n']}\t{c['k']}\t{c['order']}\t{c['group']}" for c in width_cells]
        cells_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cand_arg = ",".join(f"{c['name']}:{c['placement_policy']}" for c in ordered_cands)
        return [
            bin_path,
            "--width-requested",
            str(width),
            "--cells-file",
            str(cells_file),
            "--candidates",
            cand_arg,
            "--rep",
            str(rep),
            "--prime-ms",
            str(rep_cfg["prime_ms"]),
            "--samples",
            str(rep_cfg["samples"]),
            "--min-sample-ms",
            str(rep_cfg["min_sample_ms"]),
            "--max-samples",
            str(rep_cfg["max_samples"]),
            "--tol",
            repr(tol if tol is not None else 1.0e-10),
            "--out",
            str(attempt_jsonl),
            "--affinity-out",
            str(affinity_file),
        ]

    raise ProbeRunnerError(f"unsupported timing probe class {cls!r}")


def run_timing_probe(
    expected_class: str,
    bin_name: str,
    default_grid_name: str,
    argv: list[str] | None = None,
    *,
    root: pathlib.Path = ROOT,
) -> int:
    """Shared timing producer execution path for `M`, `B2`, `T1`, `T1c`, `T4p`, and `D`."""
    default_grid = root / "benchmarks" / "probes" / default_grid_name
    ap = _make_base_parser(default_grid, f"Run {expected_class} timing probe ({bin_name})", counting=False)
    args = ap.parse_args(argv)

    grid_path = pathlib.Path(args.grid).resolve()
    grid = probe_grid.load_probe_grid(grid_path)
    if grid["class"] != expected_class:
        raise ProbeRunnerError(f"{bin_name} expects class {expected_class!r}, got {grid['class']!r}")

    filters = _parse_filters(args)
    plan = probe_grid.plan_probe_run(
        grid,
        profile_name=args.profile,
        target_cpu=args.target_cpu,
        root=root,
        **filters,
    )
    if args.dry_run:
        _print_dry_run(plan, grid_path)
        return 0

    _check_no_native_env(args.target_cpu)
    slurm_job_id = _preflight_slurm_job_id(args.slurm_job_id)

    harness_rev, harness_dirty = tune_sweep._git_rev_and_dirty(root)
    if harness_dirty and not args.allow_dirty:
        raise ProbeRunnerError(
            "harness worktree is dirty; commit changes first or pass --allow-dirty for local smoke"
        )

    eff_profile = plan["profile"]
    cells = probe_grid.expand_probe_cells(grid, **filters)
    active_widths = plan["active_widths"]
    resolved_cpu_sets, placement_mode, profile_obj = tune_sweep.resolve_profile_cpu_sets(
        eff_profile, active_widths, grid=grid, root=root
    )

    host_record = tune_sweep._collect_host_record()
    if not args.allow_host_mismatch:
        import record_run

        record_run.require_host(profile_obj)

    from campaign_toolkit import hostinfo

    boost = hostinfo.boost_decision(host_record.get("power"))
    if boost["disabled"] is False and not args.allow_boost:
        raise ProbeRunnerError(
            f"CPU boost/turbo is ON ({', '.join(boost['on'])}); disable boost before measuring"
        )

    rep_cfg = dict(grid["repetitions"])
    if args.sets is not None:
        rep_cfg["sets"] = args.sets
    if args.prime_ms is not None:
        rep_cfg["prime_ms"] = args.prime_ms
    if args.samples is not None:
        rep_cfg["samples"] = args.samples
    if args.min_sample_ms is not None:
        rep_cfg["min_sample_ms"] = args.min_sample_ms
    if args.max_samples is not None:
        rep_cfg["max_samples"] = args.max_samples

    min_freq_khz = max(
        int(profile_obj.get("min_freq_khz") or 0),
        probe_record.MIN_FREQ_ACTIVE_PEAK_KHZ,
    )

    with campaign_lock(root):
        build_info = build_probe_binary(
            bin_name,
            binary_override=args.binary,
            colmat_checkout=args.colmat_checkout,
            upstream_checkout=args.upstream_checkout,
            colmat_rev_override=args.colmat_rev,
            profile_name=eff_profile,
            target_cpu=args.target_cpu,
            build_profile=args.build_profile,
            root=root,
        )
        if build_info["colmat_dirty"] and not args.allow_dirty:
            raise ProbeRunnerError("colmat checkout is dirty; refusing native measurement")

        stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        out_dir = (
            pathlib.Path(args.out).resolve()
            if args.out
            else (root / "target" / "probes" / grid["id"] / stamp)
        )
        attempts_dir = out_dir / "attempts"
        attempts_dir.mkdir(parents=True, exist_ok=True)

        env = tune_sweep._clean_measured_env(root, placement_mode, args.pinned_idle_seconds)
        pinned_sh = root / "benchmarks" / "scripts" / "pinned.sh"
        use_idle_gate = probe_grid.requires_idle_gate(grid)

        cells_by_width: dict[int, list[dict[str, Any]]] = defaultdict(list)
        for cell in cells:
            cells_by_width[cell["width_requested"]].append(cell)

        raw_rows: list[dict[str, Any]] = []
        observed_affinity: dict[str, dict[str, str]] = {}
        freq_by_width: dict[str, dict[str, Any]] = {}

        for rep in range(rep_cfg["sets"]):
            for width in active_widths:
                w_key = str(width)
                width_cells = cells_by_width[width]
                base_cands = width_cells[0]["candidates"]
                ordered_cands = tune_sweep.candidate_order_for_rep(
                    base_cands, rep, interleave=rep_cfg["interleave"]
                )

                cells_file = attempts_dir / f"cells-{width}T-rep{rep}.tsv"
                attempt_jsonl = attempts_dir / f"attempt-{width}T-rep{rep}.jsonl"
                affinity_file = attempts_dir / f"affinity-{width}T-rep{rep}.txt"
                guard_log = attempts_dir / f"guard-{width}T-rep{rep}.log"

                inner_cmd = _write_timing_cells_and_args(
                    expected_class,
                    build_info["path"],
                    width,
                    width_cells,
                    ordered_cands,
                    rep,
                    rep_cfg,
                    grid["correctness"].get("tol"),
                    cells_file,
                    attempt_jsonl,
                    affinity_file,
                )

                measured_cpus_str = resolved_cpu_sets[w_key]["measured"]
                measured_cpus = cpu_sets.parse_cpu_list(measured_cpus_str)

                if use_idle_gate:
                    cmd = ["bash", str(pinned_sh), measured_cpus_str, "--", *inner_cmd]
                elif placement_mode == "allocated":
                    if not shutil.which("srun"):
                        raise ProbeRunnerError("placement='allocated' requires srun")
                    cmd = [
                        "srun",
                        "--ntasks=1",
                        f"--cpus-per-task={len(measured_cpus)}",
                        "--exact",
                        *inner_cmd,
                    ]
                else:
                    cmd = ["taskset", "-c", measured_cpus_str, *inner_cmd]

                sampler = ActiveFreqSampler(measured_cpus)
                sampler.start()
                try:
                    proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
                finally:
                    sampler.stop()
                guard_log.write_text(proc.stderr, encoding="utf-8")

                if proc.returncode != 0:
                    raise ProbeRunnerError(
                        f"{bin_name} failed for width={width}T rep={rep} (exit {proc.returncode}); "
                        f"attempt archived at {attempts_dir}; see {guard_log}\n{proc.stderr}"
                    )

                freq_summary = sampler.summarize(min_freq_khz)
                prev_f = freq_by_width.get(w_key)
                if prev_f is None:
                    freq_by_width[w_key] = freq_summary
                else:
                    p1 = prev_f["freq_active_peak_min_khz"]
                    p2 = freq_summary["freq_active_peak_min_khz"]
                    comb_min = min(p1, p2) if (p1 is not None and p2 is not None) else None
                    freq_by_width[w_key] = {
                        "freq_active_peak_min_khz": comb_min,
                        "freq_active_core_ok": bool(
                            prev_f["freq_active_core_ok"] and freq_summary["freq_active_core_ok"]
                        ),
                        "min_freq_khz": min_freq_khz,
                    }
                if not freq_by_width[w_key]["freq_active_core_ok"]:
                    raise ProbeRunnerError(
                        f"active-core frequency check failed for width={width}T rep={rep}: "
                        f"{freq_by_width[w_key]} (attempt retained in {attempts_dir})"
                    )

                if w_key not in observed_affinity:
                    observed_affinity[w_key] = tune_sweep._parse_affinity_file(affinity_file)

                attempt_rows = [
                    json.loads(line)
                    for line in attempt_jsonl.read_text(encoding="utf-8").splitlines()
                    if line.strip()
                ]
                raw_rows.extend(attempt_rows)

        if not raw_rows:
            raise ProbeRunnerError(f"{bin_name} produced 0 rows across all attempts")

        isa = raw_rows[0]["isa"]
        host_class = probe_record.derive_host_class(isa=isa, host=host_record, profile=eff_profile)
        if not host_class:
            raise ProbeRunnerError("could not derive canonical host_class")
        toolchain = {"rustc": _rustc_version(), "target_cpu": build_info["target_cpu"]}

        records = build_timing_records(
            grid,
            raw_rows,
            harness_rev=harness_rev,
            colmat_rev=build_info["colmat_commit"],
            harness_dirty=harness_dirty,
            colmat_dirty=build_info["colmat_dirty"],
            toolchain=toolchain,
            binary_sha256=build_info["sha256"],
            host_class=host_class,
            placement_mode=placement_mode,
            observed_affinity=observed_affinity,
            resolved_cpu_sets=resolved_cpu_sets,
            freq_by_width=freq_by_width,
            slurm_job_id=slurm_job_id,
        )
        if not args.allow_dirty:
            val_errs = validate_records_strict(records, grid)
            if val_errs:
                raise ProbeRunnerError("promotion refused (validation failed):\n  " + "\n  ".join(val_errs))

        records_path = out_dir / "records.jsonl"
        records_path.write_text(
            "\n".join(json.dumps(r, sort_keys=True) for r in records) + "\n", encoding="utf-8"
        )
        manifest = {
            "schema": SCHEMA_PROBE_MANIFEST,
            "grid_id": grid["id"],
            "class": grid["class"],
            "probe": grid["probe"],
            "mode": "timing",
            "profile": eff_profile,
            "placement": placement_mode,
            "slurm_job_id": slurm_job_id,
            "created_utc": stamp,
            "host": host_record,
            "host_class": host_class,
            "toolchain": toolchain,
            "binary": build_info,
            "frequency": freq_by_width,
            "records_count": len(records),
            "failed_cells": [],
            "status": "ok",
        }
        (out_dir / "manifest.json").write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        print(f"OK: {len(records)} {grid['id']} record(s) promoted to {records_path}")
        return 0

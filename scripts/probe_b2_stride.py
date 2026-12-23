#!/usr/bin/env python3
"""Producer for #270 extended B2 stride-sensitivity probe grids (`B2-stride-270`, `B2-trsm-upanel-234`).

Complements (without duplicating) `B2-stride-sensitivity` wired in PR #284:
  - Covers `gemm`, `trsm`, `trsm_unit_lower` (colmat-rs#234 U-panel reproduction), `gemmt`, and `syrk`
  - Covers both F (column-major) and C (row-major) orders
  - Covers power-of-two strides (512 vs 520, 1024 vs 1032) and cliff neighbors (1023/1024/1025)

Fail-closed guarantees:
  - Refuses `-C target-cpu=native` in CLI flags or `RUSTFLAGS` / `CARGO_ENCODED_RUSTFLAGS`.
  - Requires a valid positive `SLURM_JOB_ID` (never fabricates one).
  - Holds `target/campaign.lock` across build and measurement.
  - Runs every repetition set through `benchmarks/scripts/pinned.sh` and reads back `Cpus_allowed_list`.
  - Samples active-core frequency via `campaign_toolkit.frequency` during measurement and verifies
    `freq_active_peak_min_khz >= min_freq_khz` (default 2850000 kHz).
  - Refuses an output directory inside the checkout's `target/probes` or inside a worker slot
    (`~/projects/workers/...`) before creating any directory.
  - Runs a fail-closed power/telemetry preflight (governor, boost, scaling_max_freq and
    active-core scaling_cur_freq) for both `--dry-run` and real runs.
  - Validates every emitted `colmat-probe/1` record against `probe_record.validate_probe_record`
    and `probe_grid.check_record_against_grid` before promoting `records.jsonl`.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from contextlib import contextmanager
import datetime as dt
import fcntl
import json
import math
import os
import pathlib
import shutil
import statistics
import subprocess
import sys
import threading
import time
from typing import Any, Iterator

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from evo2_placement import resolve_placement  # noqa: E402
import probe_grid  # noqa: E402
import probe_record  # noqa: E402
import tune_sweep  # noqa: E402

SCHEMA_PROBE_MANIFEST = "colmat-probe-run/1"
DEFAULT_GRID = ROOT / "benchmarks" / "probes" / "b2-stride" / "B2-stride-270.yaml"
CPU_SYSFS = "sys/devices/system/cpu"


class ProbeB2Error(RuntimeError):
    """Raised on fail-closed preflight, execution, frequency, or validation errors."""


def _parse_cpu_list(spec: str | None) -> list[int]:
    if not spec:
        return []
    out: list[int] = []
    for part in str(spec).split(","):
        tok = part.strip()
        if not tok:
            continue
        if "-" in tok:
            lo_s, hi_s = tok.split("-", 1)
            lo, hi = int(lo_s), int(hi_s)
            out.extend(range(lo, hi + 1))
        else:
            out.append(int(tok))
    return sorted(set(out))


def _read_text_file(path: pathlib.Path) -> str | None:
    try:
        text = path.read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError):
        return None
    return text or None


def _read_int_file(path: pathlib.Path) -> int | None:
    text = _read_text_file(path)
    if text is None:
        return None
    try:
        return int(text)
    except ValueError:
        return None


def _online_cpus(host_root: pathlib.Path) -> list[int]:
    online_text = _read_text_file(host_root / CPU_SYSFS / "online")
    if online_text:
        try:
            return _parse_cpu_list(online_text)
        except ValueError:
            return []
    base = host_root / CPU_SYSFS
    try:
        return sorted(
            int(p.name[3:])
            for p in base.glob("cpu[0-9]*")
            if p.name[3:].isdigit()
        )
    except OSError:
        return []


def preflight_power_telemetry(
    *,
    host_root: pathlib.Path | str = "/",
    measured_cpus: list[int] | None = None,
    profile: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Fail closed unless governor, boost and active-core MHz can be read for measurement."""
    root = pathlib.Path(host_root)
    online = _online_cpus(root)
    if not online:
        raise ProbeB2Error(
            f"power preflight: cannot determine online CPUs from {root / CPU_SYSFS / 'online'} "
            "or cpuN directories"
        )
    gov_decl = ((profile or {}).get("power") or {}).get("governor") or "performance"
    expected_governor = str(gov_decl).strip()
    min_freq_khz = (profile or {}).get("min_freq_khz")

    governors: dict[int, str] = {}
    max_freqs: dict[int, int] = {}
    for cpu in online:
        cpf = root / CPU_SYSFS / f"cpu{cpu}" / "cpufreq"
        gov = _read_text_file(cpf / "scaling_governor")
        if gov is None:
            raise ProbeB2Error(
                f"power preflight: cannot read scaling_governor for CPU {cpu} at {cpf / 'scaling_governor'}"
            )
        if gov != expected_governor:
            raise ProbeB2Error(
                f"power preflight: CPU {cpu} scaling_governor={gov!r}, expected {expected_governor!r}"
            )
        governors[cpu] = gov
        max_freq = _read_int_file(cpf / "scaling_max_freq")
        if max_freq is None or max_freq <= 0:
            raise ProbeB2Error(
                f"power preflight: cannot read positive scaling_max_freq for CPU {cpu} at "
                f"{cpf / 'scaling_max_freq'}"
            )
        if min_freq_khz is not None and max_freq < int(min_freq_khz):
            raise ProbeB2Error(
                f"power preflight: CPU {cpu} scaling_max_freq {max_freq} kHz is below the "
                f"profile min_freq_khz {min_freq_khz} kHz"
            )
        max_freqs[cpu] = max_freq

    per_cpu_boost = {
        cpu: _read_text_file(root / CPU_SYSFS / f"cpu{cpu}" / "cpufreq" / "boost")
        for cpu in online
    }
    if all(v is not None for v in per_cpu_boost.values()):
        bad = [f"cpu{cpu}={v!r}" for cpu, v in per_cpu_boost.items() if v != "0"]
        if bad:
            raise ProbeB2Error(
                "power preflight: CPU boost must be 0 on every online CPU; non-zero/invalid: "
                + ", ".join(bad)
            )
        boost_decided_by = "per_cpu"
    else:
        whole_boost = _read_text_file(root / CPU_SYSFS / "cpufreq" / "boost")
        if whole_boost is not None:
            if whole_boost != "0":
                raise ProbeB2Error(
                    f"power preflight: whole-host cpufreq/boost={whole_boost!r}; boost must be 0"
                )
            boost_decided_by = "whole_host"
        else:
            no_turbo = _read_text_file(root / CPU_SYSFS / "intel_pstate" / "no_turbo")
            if no_turbo is None:
                raise ProbeB2Error(
                    "power preflight: cannot read boost state (no per-CPU boost on every online "
                    "CPU, no whole-host cpufreq/boost, no intel_pstate/no_turbo)"
                )
            if no_turbo != "1":
                raise ProbeB2Error(
                    f"power preflight: intel_pstate/no_turbo={no_turbo!r}; turbo must be disabled (1)"
                )
            boost_decided_by = "intel_pstate"

    # Slurm step binding can differ from the launcher's affinity; when no
    # declared mask is supplied, cover every online placement candidate.
    cpus = online if measured_cpus is None else sorted(set(measured_cpus))
    if not cpus:
        raise ProbeB2Error("power preflight: no measured CPUs declared for active-core MHz telemetry")
    not_online = [cpu for cpu in cpus if cpu not in online]
    if not_online:
        raise ProbeB2Error(
            f"power preflight: measured CPU(s) {not_online} are not online (online={online})"
        )
    cur_freqs: dict[int, int] = {}
    for cpu in cpus:
        cpf = root / CPU_SYSFS / f"cpu{cpu}" / "cpufreq"
        cur_freq = _read_int_file(cpf / "scaling_cur_freq")
        if cur_freq is None or cur_freq <= 0:
            raise ProbeB2Error(
                f"power preflight: cannot read active-core MHz (scaling_cur_freq) for CPU {cpu} "
                f"at {cpf / 'scaling_cur_freq'}"
            )
        cur_freqs[cpu] = cur_freq

    return {
        "governor": expected_governor,
        "boost": {"disabled": True, "decided_by": boost_decided_by},
        "max_freq_khz": {
            "min": min(max_freqs.values()),
            "max": max(max_freqs.values()),
        },
        "active_core_cur_freq_khz": cur_freqs,
    }


def validate_out_dir(
    out_dir: pathlib.Path | str,
    *,
    root: pathlib.Path = ROOT,
    home: pathlib.Path | str | None = None,
) -> pathlib.Path:
    """Refuse output paths inside checkout target/probes or a worker slot."""
    resolved = pathlib.Path(out_dir).expanduser().resolve()
    home_path = pathlib.Path(home).expanduser().resolve() if home is not None else pathlib.Path.home().resolve()
    worker_root = home_path / "projects" / "workers"
    if resolved == worker_root or worker_root in resolved.parents:
        raise ProbeB2Error(
            f"refusing --out {resolved}: it is inside a worker slot ({worker_root}); "
            "write results to a campaign directory outside worker slots"
        )
    probes_root = (pathlib.Path(root).resolve() / "target" / "probes")
    parts = resolved.parts
    uses_target_probes = any(
        parts[i] == "target" and parts[i + 1] == "probes" for i in range(len(parts) - 1)
    )
    if resolved == probes_root or probes_root in resolved.parents or uses_target_probes:
        raise ProbeB2Error(
            f"refusing --out {resolved}: it is inside target/probes ({probes_root}); "
            "pass an explicit --out outside the checkout"
        )
    return resolved


def _check_no_native_env(target_cpu: str | None) -> None:
    if isinstance(target_cpu, str) and target_cpu.strip().lower() == "native":
        raise ProbeB2Error("target_cpu='native' is forbidden; use a baseline or explicit target")
    for env_key in ("RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS"):
        val = os.environ.get(env_key, "")
        if val and probe_record._has_native_target_flag(val):
            raise ProbeB2Error(
                f"{env_key} contains -C target-cpu=native, which is forbidden for probe builds"
            )


def _preflight_slurm_job_id(explicit: str | None) -> str:
    raw = (explicit if explicit is not None else os.environ.get("SLURM_JOB_ID", "")).strip()
    if not raw or not probe_record._is_valid_slurm_job_id(raw):
        raise ProbeB2Error(
            "timing probes require a valid positive SLURM_JOB_ID (run inside a Slurm allocation "
            "or pass --slurm-job-id from an active allocation); refusing to fabricate one"
        )
    return raw


@contextmanager
def campaign_lock(root: pathlib.Path = ROOT) -> Iterator[pathlib.Path]:
    lock_path = root / "target" / "campaign.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fh = open(lock_path, "a+", encoding="utf-8")
    try:
        try:
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise ProbeB2Error(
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

    def __init__(self, cpus: list[int], interval_s: float = 0.2) -> None:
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
        self._stop.clear()
        self.samples = []
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> list[dict[str, Any]]:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=5.0)
        return list(self.samples)


def summarize_freq_reps(
    rep_samples: list[list[dict[str, Any]]],
    *,
    min_freq_khz: int = probe_record.MIN_FREQ_ACTIVE_PEAK_KHZ,
    rep_cpus: list[list[int]] | None = None,
    idle_min_freq_khz: int | None = None,
) -> dict[str, Any]:
    """Compute per-rep peak active-core frequency and verify >= min_freq_khz.

    Also tracks raw vs active-only sample counts so that idle scaling_min_freq
    readings (e.g. 2,000,000 kHz between timing calls) are recorded transparently.
    """
    rep_peaks: list[int] = []
    all_temps: list[float] = []
    all_raw_khz: list[int] = []
    idle_at_min_count = 0
    for rep, samples in enumerate(rep_samples):
        cpu_filter = {str(c) for c in rep_cpus[rep]} if rep_cpus is not None else None
        vals: list[int] = []
        for s in samples:
            fmap = s.get("freq_khz") or {}
            for cpu_key, v in fmap.items():
                if cpu_filter is not None and str(cpu_key) not in cpu_filter:
                    continue
                if type(v) in (int, float) and math.isfinite(v) and v >= 1:
                    khz = round(v)
                    vals.append(khz)
                    all_raw_khz.append(khz)
                    if idle_min_freq_khz is not None and khz == int(idle_min_freq_khz):
                        idle_at_min_count += 1
            t = s.get("temp_max_c")
            if isinstance(t, (int, float)) and not isinstance(t, bool):
                all_temps.append(float(t))
        if vals:
            rep_peaks.append(max(vals))
    if not rep_peaks:
        return {
            "freq_active_peak_min_khz": None,
            "freq_active_peak_max_khz": None,
            "freq_active_peak_mean_mhz": None,
            "freq_active_core_ok": False,
            "rep_peaks_khz": [],
            "temp_max_c": max(all_temps) if all_temps else None,
            "sample_count": sum(len(s) for s in rep_samples),
            "raw_cpu_readings": 0,
            "raw_min_khz": None,
            "raw_max_khz": None,
            "idle_min_freq_khz": idle_min_freq_khz,
            "idle_min_freq_readings": 0,
            "active_readings_ge_floor": 0,
        }
    peak_min = min(rep_peaks)
    peak_max = max(rep_peaks)
    peak_mean_mhz = round(statistics.fmean(rep_peaks) / 1000.0, 2)
    return {
        "freq_active_peak_min_khz": peak_min,
        "freq_active_peak_max_khz": peak_max,
        "freq_active_peak_mean_mhz": peak_mean_mhz,
        "freq_active_core_ok": len(rep_peaks) == len(rep_samples) and peak_min >= int(min_freq_khz),
        "rep_peaks_khz": rep_peaks,
        "temp_max_c": round(max(all_temps), 2) if all_temps else None,
        "sample_count": sum(len(s) for s in rep_samples),
        "raw_cpu_readings": len(all_raw_khz),
        "raw_min_khz": min(all_raw_khz),
        "raw_max_khz": max(all_raw_khz),
        "idle_min_freq_khz": idle_min_freq_khz,
        "idle_min_freq_readings": idle_at_min_count,
        "active_readings_ge_floor": sum(1 for v in all_raw_khz if v >= int(min_freq_khz)),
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


def _resolve_cargo_bin() -> str:
    cargo = shutil.which("cargo")
    if cargo:
        return cargo
    cand = pathlib.Path.home() / ".cargo" / "bin" / "cargo"
    if cand.is_file():
        return str(cand)
    raise ProbeB2Error("cargo not found on PATH or ~/.cargo/bin/cargo")


def build_probe_binary(
    *,
    binary_override: str | None = None,
    colmat_rev_override: str | None = None,
    target_cpu: str | None = None,
    build_profile: str = "release",
    root: pathlib.Path = ROOT,
) -> dict[str, Any]:
    pin_rev = tune_sweep.read_pin_rev(root / "pins" / "colmat.rev")
    if binary_override:
        bp = pathlib.Path(binary_override).resolve()
        if not bp.is_file():
            raise ProbeB2Error(f"--binary does not exist: {bp}")
        return {
            "path": str(bp),
            "sha256": tune_sweep.sha256_file(bp),
            "colmat_commit": (colmat_rev_override or pin_rev).strip().lower(),
            "colmat_dirty": False,
            "target_cpu": target_cpu or "default",
            "source": "prebuilt",
        }

    cargo = _resolve_cargo_bin()
    cmd = [
        cargo,
        "build",
        "--manifest-path",
        str(root / "Cargo.toml"),
        "-p",
        "fbench",
        "--locked",
        "--bin",
        "probe_b2_stride",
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
    bin_path = (target_root / sub_dir / "probe_b2_stride").resolve()
    if not bin_path.is_file():
        raise ProbeB2Error(f"cargo build succeeded but {bin_path} does not exist")
    return {
        "path": str(bin_path),
        "sha256": tune_sweep.sha256_file(bin_path),
        "colmat_commit": (colmat_rev_override or pin_rev).strip().lower(),
        "colmat_dirty": False,
        "target_cpu": target_cpu or "default",
        "source": "cargo-locked",
    }


def flops_for_cell(primitive: str, m: int, n: int, k: int) -> float:
    if primitive == "gemm":
        return 2.0 * m * n * k
    if primitive in ("trsm", "trsm_unit_lower"):
        return float(m) * float(m) * float(n)
    if primitive in ("gemmt", "syrk"):
        return float(m) * float(m + 1) * float(k)
    return 0.0


def check_rep_rows(cells, candidates, rep, rows):
    fields = ("primitive", "dtype", "m", "n", "k", "order", "shape_group", "candidate", "knob_value", "rep")
    expected = {
        (c["primitive"], c["dtype"], c["m"], c["n"], c["k"], c["order"], c["group"],
         cand["name"], cand["knob_value"], rep): "missing row"
        for c in cells for cand in candidates
    }
    seen = set()
    for row in rows:
        key = tuple(row.get(field) for field in fields)
        if key not in expected:
            expected[key] = "unexpected row"
        elif key in seen:
            expected[key] = "duplicate row"
        elif row.get("passed") is not True:
            expected[key] = "numerical validation failed"
        elif not row.get("samples_ns"):
            expected[key] = "no timing samples"
        else:
            expected[key] = None
        seen.add(key)
    return [dict(zip(fields, key), reason=reason) for key, reason in expected.items() if reason]


def build_records(
    grid: dict[str, Any],
    raw_rows: list[dict[str, Any]],
    *,
    harness_rev: str,
    colmat_rev: str,
    harness_dirty: bool,
    colmat_dirty: bool,
    toolchain: dict[str, Any],
    binary_sha256: str,
    host_class: str,
    placement_mode: str,
    observed_affinity: dict[str, str],
    cpu_set_info: dict[str, Any],
    freq_summary: dict[str, Any],
    slurm_job_id: str,
) -> list[dict[str, Any]]:
    interleave = grid["repetitions"]["interleave"]
    grouped: dict[tuple[Any, ...], list[dict[str, Any]]] = defaultdict(list)
    for row in raw_rows:
        if not row.get("passed", False) or not row.get("samples_ns"):
            continue
        key = (
            row["primitive"],
            row["dtype"],
            int(row["m"]),
            int(row["n"]),
            int(row["k"]),
            row["order"],
            row["candidate"],
            int(row["knob_value"]),
            row["layout_class"],
        )
        grouped[key].append(row)

    cpus = (
        observed_affinity.get("Cpus_allowed_list")
        or cpu_set_info.get("measured")
    )
    eff_mode = placement_mode
    reported_mode = observed_affinity.get("placement")
    if placement_mode != "unpinned" and reported_mode in ("declared", "allocated"):
        eff_mode = reported_mode

    records: list[dict[str, Any]] = []
    for key in sorted(grouped.keys(), key=lambda t: tuple(str(v) for v in t)):
        rows = grouped[key]
        first = rows[0]
        by_rep: dict[int, list[float]] = defaultdict(list)
        for r in rows:
            by_rep[int(r["rep"])].extend(float(v) for v in r["samples_ns"])
        timing = probe_record.summarize_timing(by_rep, order=interleave)
        revs: dict[str, Any] = {"harness": harness_rev, "colmat": colmat_rev}
        if harness_dirty:
            revs["harness_dirty"] = True
        if colmat_dirty:
            revs["colmat_dirty"] = True
        rec: dict[str, Any] = {
            "schema": probe_record.SCHEMA_PROBE,
            "class": grid["class"],
            "probe": grid["probe"],
            "knob": grid["knob"],
            "knob_value": int(first["knob_value"]),
            "candidate": first["candidate"],
            "held_fixed": dict(grid["held_fixed"]),
            "primitive": first["primitive"],
            "driver": None,
            "dtype": first["dtype"],
            "m": int(first["m"]),
            "n": int(first["n"]),
            "k": int(first["k"]),
            "shape_group": first["shape_group"],
            "strides": first["strides"],
            "row_stride": int(first["row_stride"]),
            "col_stride": int(first["col_stride"]),
            "layout_class": first["layout_class"],
            "flags": {
                "order": first["order"],
                "ld_pad": int(first["knob_value"]),
                "ld": int(first["ld"]),
            },
            "width_requested": 1,
            "width_effective": 1,
            "placement": {
                "mode": eff_mode,
                "cpus": str(cpus) if cpus else None,
                "l3_domain": cpu_set_info.get("l3_domain"),
                "node": cpu_set_info.get("node"),
            },
            "host_class": host_class,
            "isa": first["isa"],
            "kernel": None,
            "revisions": revs,
            "toolchain": dict(toolchain),
            "binary_sha256": binary_sha256,
            "slurm_job_id": slurm_job_id,
            "freq_active_peak_min_khz": freq_summary["freq_active_peak_min_khz"],
            "freq_active_core_ok": bool(freq_summary["freq_active_core_ok"]),
            "frequency": dict(freq_summary),
            "timing": timing,
            "counters": None,
            "residual": float(first["residual"]) if first.get("residual") is not None else None,
            "status": "ok",
        }
        records.append(rec)
    return records


def format_summary_markdown(
    records: list[dict[str, Any]],
    *,
    grid_id: str,
    slurm_job_id: str,
    freq_summary: dict[str, Any],
) -> str:
    lines = [
        f"# {grid_id} summary (Slurm job `{slurm_job_id}`)",
        "",
        f"- Active-core peak freq min: `{freq_summary.get('freq_active_peak_min_khz')} kHz` "
        f"(mean peak `{freq_summary.get('freq_active_peak_mean_mhz')} MHz`, "
        f"`freq_active_core_ok={freq_summary.get('freq_active_core_ok')}`, "
        f"temp max `{freq_summary.get('temp_max_c')} C`)",
        "",
        "| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |",
        "|---|---|---|---|---:|---|---:|---:|---:|---:|---:|",
    ]
    peak_mhz = freq_summary.get("freq_active_peak_mean_mhz")
    peak_mhz_s = f"{peak_mhz:.1f}" if isinstance(peak_mhz, (int, float)) else "n/a"
    for r in records:
        med = float(r["timing"]["median_ns"])
        iqr = float(r["timing"]["iqr_ns"])
        fl = flops_for_cell(r["primitive"], r["m"], r["n"], r["k"])
        gflops = (fl / med) if med > 0 else 0.0
        order = r["flags"]["order"]
        ld = r["flags"]["ld"]
        shape = f"{r['m']}x{r['n']}x{r['k']}"
        lines.append(
            f"| {r['primitive']} | {order} | {shape} | {r['candidate']} | {ld} | "
            f"{r['layout_class']} | {med:.1f} | {gflops:.2f} | {iqr:.1f} | "
            f"{r['timing']['sample_count']} | {peak_mhz_s} |"
        )
    return "\n".join(lines) + "\n"


def validate_records_strict(records: list[dict[str, Any]], grid: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for idx, rec in enumerate(records, 1):
        for e in probe_record.validate_probe_record(rec, legacy=False):
            errors.append(f"record[{idx}] schema: {e}")
        for e in probe_grid.check_record_against_grid(rec, grid, legacy=False):
            errors.append(f"record[{idx}] grid: {e}")
    return errors


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--grid", default=str(DEFAULT_GRID), help="path to declared B2 YAML grid")
    ap.add_argument("--profile", default=None, help="hardware profile override (default: grid.default_profile)")
    ap.add_argument("--out", default=None, help="output run directory (must live under ~/work/<campaign>/ on measuring host)")
    ap.add_argument("--binary", default=None, help="prebuilt probe_b2_stride binary path")
    ap.add_argument("--colmat-rev", default=None, help="explicit 40-char colmat commit SHA")
    ap.add_argument("--target-cpu", default=None, help="explicit target CPU (native forbidden)")
    ap.add_argument("--build-profile", default="release", choices=("release", "debug"))
    ap.add_argument("--slurm-job-id", default=None, help="Slurm job id (defaults to SLURM_JOB_ID)")
    ap.add_argument("--primitives", default=None, help="comma-separated subset of declared primitives")
    ap.add_argument("--orders", default=None, help="comma-separated subset of declared orders (f,c)")
    ap.add_argument("--shapes", default=None, help="comma-separated subset of declared shapes (e.g. 512x512x512)")
    ap.add_argument("--dry-run", action="store_true", help="validate grid and print plan without measuring")
    ap.add_argument("--allow-dirty", action="store_true", help="allow dirty harness worktree for local smoke only")
    ap.add_argument("--skip-pinning", action="store_true", help="run binary directly without pinned.sh (local smoke only; requires --allow-dirty)")
    return ap


def main(
    argv: list[str] | None = None,
    *,
    root: pathlib.Path = ROOT,
    host_root: pathlib.Path | str = "/",
) -> int:
    args = build_parser().parse_args(argv)
    grid_path = pathlib.Path(args.grid).resolve()
    grid = probe_grid.load_probe_grid(grid_path)
    if grid["class"] != "B2":
        raise ProbeB2Error(f"probe_b2_stride expects class 'B2', got {grid['class']!r}")

    filters: dict[str, Any] = {}
    if args.orders:
        filters["orders"] = [x.strip() for x in args.orders.split(",") if x.strip()]
    if args.primitives:
        filters["targets"] = [x.strip() for x in args.primitives.split(",") if x.strip()]
    if args.shapes:
        filters["shapes"] = [x.strip() for x in args.shapes.split(",") if x.strip()]
    try:
        plan = probe_grid.plan_probe_run(
            grid,
            profile_name=args.profile,
            target_cpu=args.target_cpu,
            root=root,
            **filters,
        )
        cells = probe_grid.expand_probe_cells(grid, **filters)
    except probe_grid.ProbeGridError as exc:
        raise ProbeB2Error(str(exc)) from exc

    if not cells:
        raise ProbeB2Error("no cells requested")
    profile_name = plan["profile"]
    # Resolved on every path, --dry-run and --skip-pinning included: the profile decides, and a
    # contradicting ambient PINNED_PLACEMENT is refused.
    placement_mode = resolve_placement(root, profile_name, dict(os.environ))
    if args.skip_pinning and not args.allow_dirty:
        raise ProbeB2Error("--skip-pinning is for local smoke runs only; pass --allow-dirty")
    launch_placement = "unpinned" if args.skip_pinning else placement_mode
    profile_obj = tune_sweep.resolve_profile(profile_name, root=root)
    active_measured_cpus = sorted(
        {
            cpu
            for w in plan["active_widths"]
            for cpu in _parse_cpu_list(str(plan["cpu_sets"][str(w)]["measured"]))
        }
    )
    explicit_out = pathlib.Path(args.out).expanduser() if args.out else None
    _check_no_native_env(args.target_cpu)

    if args.dry_run:
        if explicit_out is not None:
            validate_out_dir(explicit_out, root=root)
        preflight = preflight_power_telemetry(
            host_root=host_root,
            measured_cpus=None if placement_mode == "allocated" else active_measured_cpus,
            profile=profile_obj,
        )
        print(f"grid: {plan['grid_id']} ({grid_path})")
        print(
            f"class={plan['class']} probe={plan['probe']} profile={plan['profile']} "
            f"placement={launch_placement} cells={len(cells)} candidates={len(grid['candidates'])}"
        )
        print(
            f"power: governor={preflight['governor']} boost=0 "
            f"(decided_by={preflight['boost']['decided_by']}) "
            f"max_freq_khz={preflight['max_freq_khz']['min']}..{preflight['max_freq_khz']['max']} "
            f"cur_freq_khz={preflight['active_core_cur_freq_khz']}"
        )
        for w in plan["active_widths"]:
            cs = plan["cpu_sets"][str(w)]
            print(f"  {w}T: cpus={cs['measured']} observer={cs['observer'] or '(none)'} ({cs['source']})")
        return 0

    slurm_job_id = _preflight_slurm_job_id(args.slurm_job_id)

    cpu_set_info = plan["cpu_sets"]["1"]
    measured_cpus_spec = str(cpu_set_info["measured"])
    observer_cpus_spec = str(cpu_set_info.get("observer") or "")
    observer_cpus = _parse_cpu_list(observer_cpus_spec)

    pinned_sh = root / "benchmarks" / "scripts" / "pinned.sh"

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = validate_out_dir(
        explicit_out
        if explicit_out is not None
        else (root / "target" / "probes" / grid["id"] / f"{stamp}-j{slurm_job_id}"),
        root=root,
    )

    harness_rev, harness_dirty = tune_sweep._git_rev_and_dirty(root)
    if harness_dirty and not args.allow_dirty:
        raise ProbeB2Error("harness worktree is dirty; commit changes first or pass --allow-dirty")

    preflight = preflight_power_telemetry(
        host_root=host_root,
        measured_cpus=None if placement_mode == "allocated" else active_measured_cpus,
        profile=profile_obj,
    )
    sampler_cpus = sorted(preflight["active_core_cur_freq_khz"])

    if not args.skip_pinning and placement_mode == "declared" and observer_cpus and hasattr(os, "sched_setaffinity"):
        try:
            os.sched_setaffinity(0, set(observer_cpus))
        except OSError:
            pass

    attempts_dir = out_dir / "attempts"
    attempts_dir.mkdir(parents=True, exist_ok=True)

    rep_cfg = grid["repetitions"]
    tol = grid["correctness"]["tol"] if grid["correctness"]["tol"] is not None else 1.0e-10

    manifest_path = out_dir / "manifest.json"
    with campaign_lock(root):
        manifest_path.unlink(missing_ok=True)
        (out_dir / "records.jsonl").unlink(missing_ok=True)
        build_info = build_probe_binary(
            binary_override=args.binary,
            colmat_rev_override=args.colmat_rev,
            target_cpu=args.target_cpu,
            build_profile=args.build_profile,
            root=root,
        )

        cells_file = attempts_dir / "cells.tsv"
        cells_lines = [
            f"{c['primitive']}\t{c['m']}\t{c['n']}\t{c['k']}\t{c['order']}\t{c['group']}"
            for c in cells
        ]
        cells_file.write_text("\n".join(cells_lines) + "\n", encoding="utf-8")

        raw_rows: list[dict[str, Any]] = []
        observed_affinity: dict[str, str] = {}
        rep_freq_samples: list[list[dict[str, Any]]] = []
        rep_cpus: list[list[int]] = []
        failed_cells: list[dict[str, Any]] = []
        execution_error = None
        cand_names = [c["name"] for c in grid["candidates"]]
        cand_by_name = {c["name"]: c for c in grid["candidates"]}

        for rep in range(rep_cfg["sets"]):
            ordered_names = tune_sweep.candidate_order_for_rep(cand_names, rep, rep_cfg["interleave"])
            ordered_cands = [cand_by_name[name] for name in ordered_names]
            cand_arg = ",".join(f"{c['name']}:{c['knob_value']}" for c in ordered_cands)

            attempt_jsonl = attempts_dir / f"rep-{rep}.jsonl"
            affinity_file = attempts_dir / f"rep-{rep}.affinity.json"
            attempt_jsonl.unlink(missing_ok=True)
            affinity_file.unlink(missing_ok=True)

            bin_cmd = [
                build_info["path"],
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
                repr(tol),
                "--out",
                str(attempt_jsonl),
                "--affinity-out",
                str(affinity_file),
            ]
            run_env = dict(os.environ)
            run_env["PINNED_PLACEMENT"] = placement_mode
            run_env["PINNED_CSV"] = str(attempt_jsonl)
            if args.skip_pinning:
                run_env["FBENCH_PLACEMENT"] = launch_placement
                cmd = bin_cmd
            else:
                cmd = ["bash", str(pinned_sh), measured_cpus_spec, "--", *bin_cmd]

            sampler = ActiveFreqSampler(sampler_cpus, interval_s=0.2)
            sampler.start()
            proc = None
            launch_error = None
            try:
                try:
                    proc = subprocess.run(cmd, env=run_env, capture_output=True, text=True)
                except OSError as exc:
                    launch_error = exc
            finally:
                samples = sampler.stop()
            rep_freq_samples.append(samples)

            observed_cpus = []
            if launch_error is not None:
                execution_error = (
                    f"rep {rep}: probe launch failed: "
                    f"{type(launch_error).__name__}: {launch_error}"
                )
            else:
                try:
                    if proc.returncode != 0:
                        raise ProbeB2Error(
                            f"rep {rep} exited {proc.returncode}:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
                        )
                    affinity = json.loads(affinity_file.read_text(encoding="utf-8"))
                    cpus = _parse_cpu_list(affinity.get("Cpus_allowed_list"))
                    if not cpus or not set(cpus).issubset(sampler_cpus):
                        raise ProbeB2Error(f"measured affinity {cpus} is empty or outside telemetry-checked CPUs {sampler_cpus}")
                    # pinned.sh enforces the planned set itself; a --skip-pinning smoke run must match it too.
                    planned = _parse_cpu_list(measured_cpus_spec)
                    if args.skip_pinning and cpus != planned:
                        raise ProbeB2Error(
                            f"--skip-pinning: measured affinity {cpus} contradicts the planned CPU set {planned}"
                        )
                    if rep_cpus and cpus != rep_cpus[0]:
                        raise ProbeB2Error(f"measured affinity changed: {rep_cpus[0]} -> {cpus}")
                    observed_affinity = affinity
                    observed_cpus = cpus
                except (ProbeB2Error, OSError, ValueError, AttributeError) as exc:
                    execution_error = f"rep {rep}: {exc}"
            rep_cpus.append(observed_cpus)
            rows = []
            if not execution_error and attempt_jsonl.is_file():
                json_errors = []
                try:
                    lines = attempt_jsonl.read_text(encoding="utf-8").splitlines()
                except (OSError, UnicodeDecodeError) as exc:
                    json_errors.append(f"rep {rep}: cannot read attempt JSONL: {exc}")
                    lines = []
                for lineno, line in enumerate(lines, 1):
                    if not line.strip():
                        continue
                    try:
                        rows.append(json.loads(line))
                    except json.JSONDecodeError as exc:
                        json_errors.append(f"rep {rep} line {lineno}: invalid JSON: {exc}")
                if json_errors:
                    execution_error = "; ".join(json_errors)
            failed_cells.extend(check_rep_rows(cells, ordered_cands, rep, rows))
            raw_rows.extend(rows)
            if execution_error:
                for remaining_rep in range(rep + 1, rep_cfg["sets"]):
                    failed_cells.extend(check_rep_rows(cells, ordered_cands, remaining_rep, []))
                break

    scaling_min_khz = _read_int_file(
        pathlib.Path(host_root) / CPU_SYSFS / f"cpu{sampler_cpus[0]}" / "cpufreq" / "scaling_min_freq"
    ) if sampler_cpus else None
    freq_summary = summarize_freq_reps(
        rep_freq_samples,
        rep_cpus=rep_cpus,
        idle_min_freq_khz=scaling_min_khz,
    )
    manifest = {
        "schema": SCHEMA_PROBE_MANIFEST,
        "grid_id": grid["id"],
        "class": grid["class"],
        "probe": grid["probe"],
        "mode": "timing",
        "created_utc": stamp,
        "profile": profile_name,
        "slurm_job_id": slurm_job_id,
        "binary": build_info,
        "frequency": freq_summary,
        "observed_affinity": observed_affinity,
        "placement": {
            "mode": launch_placement,
            "cpus": observed_affinity.get("Cpus_allowed_list"),
            "pinning": "skipped" if args.skip_pinning else "pinned.sh",
        },
        "records_count": 0,
        "failed_cells": failed_cells,
        "status": "failed",
    }
    if execution_error:
        manifest["execution_error"] = execution_error
    if failed_cells or not freq_summary["freq_active_core_ok"]:
        manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        raise ProbeB2Error(
            (f"{execution_error}\n" if execution_error else "")
            + f"{len(failed_cells)} failed cell/candidate/repetition entries; "
            f"frequency check ok={freq_summary['freq_active_core_ok']}; see {manifest_path}"
        )
    isa = raw_rows[0]["isa"]
    try:
        meta = probe_grid.collect_probe_host_metadata(isa=isa, profile_name=profile_name)
    except Exception as exc:
        msg = f"host metadata collection failed: {exc}"
        manifest["execution_error"] = msg
        manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        raise ProbeB2Error(msg) from exc
    host_rec = meta["host"]
    host_class = meta["host_class"]
    power = host_rec.get("power") or {}
    if (
        not power.get("governor")
        or not power.get("scaling_max_freq_khz")
        or not ("cpufreq_boost" in power or "intel_no_turbo" in power)
    ):
        msg = (
            "host metadata is missing required governor/boost/scaling_max_freq telemetry: "
            f"{power!r}"
        )
        manifest["execution_error"] = msg
        manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        raise ProbeB2Error(msg)

    toolchain = {"rustc": _rustc_version(), "target_cpu": build_info["target_cpu"]}
    records = build_records(
        grid,
        raw_rows,
        harness_rev=harness_rev,
        colmat_rev=build_info["colmat_commit"],
        harness_dirty=harness_dirty,
        colmat_dirty=build_info["colmat_dirty"],
        toolchain=toolchain,
        binary_sha256=build_info["sha256"],
        host_class=host_class,
        placement_mode=launch_placement,
        observed_affinity=observed_affinity,
        cpu_set_info=cpu_set_info,
        freq_summary=freq_summary,
        slurm_job_id=slurm_job_id,
    )
    if args.skip_pinning:
        for rec in records:
            rec["placement"]["pinning"] = "skipped"  # smoke rows: nothing placed the process

    if not args.allow_dirty:
        errs = validate_records_strict(records, grid)
        if errs:
            manifest["status"] = "failed"
            manifest["records_count"] = 0
            manifest["validation_errors"] = errs
            manifest_path.write_text(
                json.dumps(manifest, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )
            raise ProbeB2Error("record validation failed:\n  " + "\n  ".join(errs))

    records_path = out_dir / "records.jsonl"
    records_path.write_text(
        "\n".join(json.dumps(r, sort_keys=True) for r in records) + "\n",
        encoding="utf-8",
    )
    manifest.update(host=host_rec, host_class=host_class, toolchain=toolchain,
                    records_count=len(records), status="ok")
    manifest_path.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    summary_md = format_summary_markdown(
        records,
        grid_id=grid["id"],
        slurm_job_id=slurm_job_id,
        freq_summary=freq_summary,
    )
    (out_dir / "summary.md").write_text(summary_md, encoding="utf-8")
    print(summary_md)
    validation = "unvalidated (--allow-dirty)" if args.allow_dirty else "validated"
    print(f"OK: {len(records)} {validation} B2 record(s) written to {records_path}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ProbeB2Error as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)

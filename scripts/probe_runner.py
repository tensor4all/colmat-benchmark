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
  - Samples active-core frequency through `campaign_toolkit.frequency.Sampler` (+ `run_pinned` under
    the idle gate) from the observer CPUs; only the accepted window counts, below-floor is refused.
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
import re
import statistics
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

# Binaries built from the standalone workspaces against the new upstreams:
# `next-probes/` (colmat-next-rs main with #100/#101), `k3-probe/` (the same colmat-next-rs, with the
# `pack_b` hook of t4a-private-gemm-x86#61) and `b1-probe/` (t4a-private-gemm-x86 main with #41/#58).
NEXT_PROBE_BINS = ("probe_f1", "probe_f2", "probe_s1", "probe_s2", "probe_k2", "probe_f3")
K3_PROBE_BINS = ("probe_k3",)
NEXT_PROBE_FEATURES = {
    "probe_f1": ["probe-counters"],
    "probe_f2": [],
    "probe_s1": ["trace-plans", "probe-counters"],
    "probe_s2": ["tuning"],
    "probe_k2": ["tuning"],
    "probe_f3": [],
}
B1_PROBE_BINS = ("probe_b1",)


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


FREQ_SAMPLE_INTERVAL_S = 0.2


def _cpus_from_spec(spec: str | None) -> list[int]:
    return cpu_sets.parse_cpu_list(spec) if spec else []


def summarize_frequency(
    samples: list[dict[str, Any]],
    cpus: list[int],
    min_freq_khz: int,
    *,
    idle_min_freq_khz: int | None = None,
) -> dict[str, Any]:
    """Active-core peak-min frequency over the *accepted* measurement window only.

    `samples` are what `campaign_toolkit.frequency.Sampler` retained for the accepted attempt
    (`run_pinned` clears the window of every discarded attempt); pre-check, retry sleeps and
    post-check samples are never passed here. Only CPUs in `cpus` are evaluated (so when
    `placement=allocated` samples all online CPUs, idle non-allocated CPUs are excluded).

    Besides the peak-min verdict it records the raw readings of those CPUs (min/max/count), the
    number of readings at `idle_min_freq_khz` (the host's `scaling_min_freq`, `None` when unknown)
    and the window's peak as one entry of `rep_peaks_khz`, so every record can carry the same
    `frequency` block as the dedicated B2 producer.
    """
    cpu_filter = {str(c) for c in cpus}
    per_cpu_max: dict[str, int] = {}
    raw: list[int] = []
    for sample in samples:
        for cpu_s, val in (sample.get("freq_khz") or {}).items():
            if cpu_s not in cpu_filter:
                continue
            if isinstance(val, int) and not isinstance(val, bool) and val > 0:
                raw.append(val)
                if val > per_cpu_max.get(cpu_s, 0):
                    per_cpu_max[cpu_s] = val
    out: dict[str, Any] = {
        "min_freq_khz": int(min_freq_khz),
        "sample_count": len(samples),
        "per_cpu_peak_khz": per_cpu_max,
        "raw_cpu_readings": len(raw),
        "raw_min_khz": min(raw) if raw else None,
        "raw_max_khz": max(raw) if raw else None,
        "idle_min_freq_khz": idle_min_freq_khz,
        "idle_min_freq_readings": (
            sum(1 for v in raw if v == int(idle_min_freq_khz)) if idle_min_freq_khz is not None else None
        ),
        "active_readings_ge_floor": sum(1 for v in raw if v >= int(min_freq_khz)),
    }
    if not per_cpu_max or len(per_cpu_max) < len(cpu_filter):
        out.update(
            {
                "freq_active_peak_min_khz": None,
                "freq_active_core_ok": False,
                "rep_peaks_khz": [],
                "freq_active_peak_max_khz": None,
                "freq_active_peak_mean_mhz": None,
            }
        )
        return out
    peak_min = min(per_cpu_max.values())
    out.update(
        {
            "freq_active_peak_min_khz": int(peak_min),
            "freq_active_core_ok": bool(peak_min >= min_freq_khz),
            "rep_peaks_khz": [int(peak_min)],
            "freq_active_peak_max_khz": int(peak_min),
            "freq_active_peak_mean_mhz": round(peak_min / 1000.0, 2),
        }
    )
    return out


def parse_pinned_guard(stderr: str) -> dict[str, Any]:
    """Split `pinned.sh`'s stderr into pre-check / retry / rejected / accepted / failed phases."""
    busy_before = 0
    rejected: list[str] = []
    accepted_attempt: int | None = None
    failed_archive: str | None = None
    for line in (stderr or "").splitlines():
        if "busy before run (attempt" in line:
            busy_before += 1
        m = re.search(r"rejected attempt (\d+) archived at (\S+)", line)
        if m:
            rejected.append(m.group(2))
        m = re.search(r"idle before and after \(attempt (\d+)\)", line)
        if m:
            accepted_attempt = int(m.group(1))
        m = re.search(r"pinned\.sh: cell failed: .*archive=(\S+)", line)
        if m:
            failed_archive = m.group(1)
    return {
        "precheck_busy_retries": busy_before,
        "retry_sleeps": busy_before,
        "rejected_attempts": len(rejected),
        "rejected_archives": rejected,
        "accepted_attempt": accepted_attempt,
        "failed_archive": failed_archive,
    }


def _run_with_unpinned_gate(cmd: list[str], *, sampler: Any, env: dict[str, str]) -> subprocess.CompletedProcess:
    """Run a command with no idle gate (`idle_gate: skip`) while `sampler` samples from its observer CPUs.

    There are no retries on this path, so the whole command is the one measurement window. Only the
    Sampler's public surface is used (`observer`, `interval`, `reset_window`, `take`, `stop`); the
    sampling thread pins itself to the observer CPUs and takes every sample, the last one after the
    command has exited.
    """
    done = threading.Event()
    pin_error: list[str] = []

    def observe() -> None:
        if sampler.observer:
            try:
                os.sched_setaffinity(0, set(sampler.observer))
            except (AttributeError, OSError) as exc:
                pin_error.append(str(exc))
        while not done.wait(sampler.interval):
            sampler.take()
        sampler.take()

    sampler.reset_window()
    worker = threading.Thread(target=observe, name="probe-frequency", daemon=True)
    worker.start()
    try:
        proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
    finally:
        done.set()
        worker.join(timeout=max(5.0, 2 * sampler.interval))
        sampler.stop()
    if worker.is_alive():
        raise ProbeRunnerError("frequency sampler did not stop; no measurement accepted")
    if pin_error:
        sampler.pin_error = pin_error[0]
    return proc


def run_measured_attempt(
    cmd: list[str],
    *,
    env: dict[str, str],
    measured_cpus: list[int],
    observer_cpus: list[int],
    use_idle_gate: bool,
    interval_s: float = FREQ_SAMPLE_INTERVAL_S,
    frequency_module: Any = None,
) -> tuple[subprocess.CompletedProcess, dict[str, Any], list[dict[str, Any]]]:
    """Run one measured command through `campaign_toolkit.frequency.Sampler` (+ `run_pinned`).

    Returns `(proc, report, accepted_samples)`. `report` keeps the phases apart: a `pre_check`
    and `post_check` sysfs sample (informational, outside the window), the retry/rejection counts
    parsed from `pinned.sh`, and the size of the accepted window. Only `accepted_samples` may be
    used for the frequency floor; `run_pinned` discards the window of every rejected attempt.
    """
    if frequency_module is None:
        from campaign_toolkit import frequency as frequency_module
    freq = frequency_module
    sampler = freq.Sampler(measured_cpus, observer=observer_cpus, interval=interval_s)
    pre = freq.sample_once(cpus=measured_cpus)
    if use_idle_gate:
        try:
            proc = freq.run_pinned(cmd, sampler=sampler, env=env, capture_output=True, text=True)
        except RuntimeError as exc:
            raise ProbeRunnerError(f"frequency boundary protocol failed; no measurement accepted: {exc}") from exc
    else:
        proc = _run_with_unpinned_gate(cmd, sampler=sampler, env=env)
    post = freq.sample_once(cpus=measured_cpus)
    accepted = list(sampler.samples) if proc.returncode == 0 else []
    report: dict[str, Any] = {
        "sampler": "campaign_toolkit.frequency.Sampler",
        "boundary": "run_pinned/b1" if use_idle_gate else "unpinned-gate (idle_gate: skip)",
        "interval_s": interval_s,
        "observer_cpus": cpu_sets.fmt_cpu_list(observer_cpus) if observer_cpus else None,
        "observer_pin_error": getattr(sampler, "pin_error", None),
        "pre_check": pre,
        "post_check": post,
        "accepted_window_samples": len(accepted),
        **parse_pinned_guard(proc.stderr if use_idle_gate else ""),
    }
    return proc, report, accepted


def t4p_candidate_cpu_sets(grid: dict[str, Any], width: int, policy_sets: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """`{"<width>:<candidate name>": {measured, observer, source}}` for every T4p candidate.

    Keyed by candidate name, which is what the run loop and `build_timing_records` index by, and
    mapped through the candidate's declared `placement_policy`.
    """
    out: dict[str, dict[str, Any]] = {}
    for cand in grid["candidates"]:
        pol = cand.get("placement_policy")
        ps = policy_sets["policies"].get(pol)
        if ps is None:
            raise ProbeRunnerError(f"T4p candidate {cand['name']!r}: unknown placement_policy {pol!r}")
        out[f"{width}:{cand['name']}"] = {
            "measured": ps["measured"],
            "observer": ps["observer"],
            "source": f"t4p_policy_{pol}",
        }
    return out


def resolve_out_dir(out_arg: str | None, grid_id: str, stamp: str, *, root: pathlib.Path = ROOT) -> pathlib.Path:
    """Resolve the run directory; never default into the checkout (or its worker slot).

    `--out` is required unless `PROBE_RESULTS_BASE` names an external results base, in which case
    the run goes to `$PROBE_RESULTS_BASE/<grid-id>/<UTC stamp>`. A directory inside the harness
    checkout is refused either way.
    """
    if out_arg:
        out_dir = pathlib.Path(out_arg).expanduser().resolve()
    else:
        base = os.environ.get("PROBE_RESULTS_BASE", "").strip()
        if not base:
            raise ProbeRunnerError(
                "--out is required (or export PROBE_RESULTS_BASE=<results base outside the checkout>); "
                "probe runs are never written inside the harness checkout"
            )
        out_dir = (pathlib.Path(base).expanduser() / grid_id / stamp).resolve()
    root_r = pathlib.Path(root).resolve()
    if out_dir == root_r or root_r in out_dir.parents:
        raise ProbeRunnerError(f"output directory {out_dir} is inside the harness checkout {root_r}; use a results base outside it")
    return out_dir


def _scaling_min_freq_khz(sysfs_root: pathlib.Path) -> int | None:
    """The host's `scaling_min_freq` (kHz) from the first online CPU's cpufreq policy, else None."""
    try:
        first = _online_cpus(sysfs_root)[0]
        p = pathlib.Path(sysfs_root) / "sys" / "devices" / "system" / "cpu" / f"cpu{first}" / "cpufreq" / "scaling_min_freq"
        return int(p.read_text().strip())
    except (ProbeRunnerError, IndexError, OSError, ValueError):
        return None


def _online_cpus(sysfs_root: pathlib.Path) -> list[int]:
    p = pathlib.Path(sysfs_root) / "sys" / "devices" / "system" / "cpu" / "online"
    if not p.is_file():
        raise ProbeRunnerError(f"cannot read online CPUs from {p}")
    return cpu_sets.parse_cpu_list(p.read_text().strip())


def t4p_policy_cpu_sets(width: int, default_measured: list[int], domains: list[list[int]]) -> dict[str, Any]:
    """Per-policy CPU masks for one T4p width: `close` packs into the fewest L3 domains, `spread`
    takes CPUs round-robin across L3 domains, `auto` is the profile's default row.

    Refuses a host with fewer than two L3 domains (spread could not differ from close there).
    """
    domains = [sorted(d) for d in domains if d]
    online = sorted(c for d in domains for c in d)
    if len(domains) < 2:
        raise ProbeRunnerError("T4p spread needs at least two L3 domains; this host has " f"{len(domains)}")
    if width > len(online):
        raise ProbeRunnerError(f"T4p width {width}T exceeds the {len(online)} CPUs in the L3 domains")
    first = default_measured[0] if default_measured else online[0]
    start = next(i for i, d in enumerate(domains) if first in d) if any(first in d for d in domains) else 0
    order = domains[start:] + domains[:start]
    close = [c for d in order for c in d][:width]
    spread: list[int] = []
    depth = 0
    while len(spread) < width:
        for d in order:
            if depth < len(d) and len(spread) < width:
                spread.append(d[depth])
        depth += 1
    auto = sorted(default_measured) if len(default_measured) == width else sorted(close)

    def spanned(cpus: list[int]) -> list[int]:
        return [i for i, d in enumerate(domains) if set(d) & set(cpus)]

    def observer(cpus: list[int]) -> tuple[list[int], bool]:
        touched = {c for i in spanned(cpus) for c in domains[i]}
        outside = [c for c in online if c not in touched]
        if outside:
            return outside, True
        return [c for c in online if c not in set(cpus)], False

    sets = {"close": sorted(close), "spread": sorted(spread), "auto": auto}
    out: dict[str, Any] = {"policies": {}}
    for name, cpus in sets.items():
        obs, l3_disjoint = observer(cpus)
        out["policies"][name] = {
            "measured": cpu_sets.fmt_cpu_list(cpus),
            "l3_domains_spanned": len(spanned(cpus)),
            "observer": cpu_sets.fmt_cpu_list(obs) if obs else "",
            "observer_l3_disjoint": l3_disjoint,
        }
    out["close_spread_distinct"] = sets["close"] != sets["spread"]
    if not out["close_spread_distinct"]:
        out["note"] = f"{width}T uses every CPU of the L3 domains, so close and spread name the same mask"
    return out


def _lock_git_rev(lock_path: pathlib.Path, package: str) -> str:
    """Return the 40-hex git revision a package is locked to in `Cargo.lock`."""
    if not lock_path.is_file():
        raise ProbeRunnerError(f"Cargo.lock not found at {lock_path}")
    for block in lock_path.read_text(encoding="utf-8").split("\n\n"):
        if f'name = "{package}"' not in block:
            continue
        for line in block.splitlines():
            if line.startswith("source = "):
                m = re.search(r"rev=([0-9a-f]{40})", line)
                if m:
                    return m.group(1)
    raise ProbeRunnerError(f"{lock_path}: no git revision for {package!r}")


EXTERNAL_PROBE_WORKSPACES = {
    **{name: ("next-probes", "colmat-core") for name in NEXT_PROBE_BINS},
    **{name: ("k3-probe", "colmat-core") for name in K3_PROBE_BINS},
    **{name: ("b1-probe", "t4a-private-gemm-x86") for name in B1_PROBE_BINS},
}


def _check_external_probe_inputs(bin_name: str, root: pathlib.Path) -> str:
    """Fail loudly and early when an external probe workspace or its pin is missing."""
    spec = EXTERNAL_PROBE_WORKSPACES.get(bin_name)
    if spec is None:
        return ""
    workspace_dir, package = spec
    pin_path = root / "pins" / "colmat.rev"
    if not pin_path.is_file():
        raise ProbeRunnerError(
            f"{bin_name}: missing pin file {pin_path}; external probe workspace "
            f"{workspace_dir!r} needs pins/colmat.rev"
        )
    try:
        pin_rev = tune_sweep.read_pin_rev(pin_path)
    except (OSError, tune_sweep.GridError) as exc:
        raise ProbeRunnerError(f"{bin_name}: cannot read pin file {pin_path}: {exc}") from exc
    ws = root / workspace_dir
    if not ws.is_dir():
        raise ProbeRunnerError(
            f"{bin_name}: missing probe checkout {ws}; external probe workspace {workspace_dir!r} is required"
        )
    lock = ws / "Cargo.lock"
    if not lock.is_file():
        raise ProbeRunnerError(f"{bin_name}: probe checkout {ws} has no Cargo.lock")
    _lock_git_rev(lock, package)
    return pin_rev


def _cargo_build_binary(cmd: list[str], env: dict[str, str], bin_name: str) -> pathlib.Path:
    """Run `cargo build` and return the executable path Cargo reports for `bin_name`.

    The compiler-artifact message carries the executable of this build, so the path honors
    CARGO_TARGET_DIR and CARGO_BUILD_TARGET instead of guessing `target/<profile>/`.
    """
    cmd = [*cmd, "--message-format=json-render-diagnostics"]
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if proc.returncode != 0:
        raise ProbeRunnerError(
            f"cargo build for {bin_name} failed (exit {proc.returncode}):\n{proc.stderr.strip()}"
        )
    if proc.stderr.strip():
        sys.stderr.write(proc.stderr)
    executable: pathlib.Path | None = None
    for line in proc.stdout.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        if msg.get("reason") != "compiler-artifact":
            continue
        target = msg.get("target") or {}
        if target.get("name") != bin_name or "bin" not in (target.get("kind") or []):
            continue
        exe = msg.get("executable")
        if exe:
            executable = pathlib.Path(exe).resolve()
    if executable is None:
        raise ProbeRunnerError(
            f"cargo build for {bin_name} succeeded but reported no executable artifact"
        )
    if not executable.is_file():
        raise ProbeRunnerError(f"cargo build reported {executable}, which does not exist")
    return executable


def _build_external_probe(
    bin_name: str,
    workspace_dir: str,
    features: list[str],
    *,
    binary_override: str | None,
    target_cpu: str | None,
    build_profile: str,
    root: pathlib.Path,
    revisions_for,
) -> dict[str, Any]:
    """Resolve or build a binary of an external standalone probe workspace."""
    _check_no_native_env(target_cpu)
    pin_rev = _check_external_probe_inputs(bin_name, root)
    ws = root / workspace_dir
    lock = ws / "Cargo.lock"
    revisions = revisions_for(lock, pin_rev)
    if binary_override is not None:
        bin_path = pathlib.Path(binary_override).resolve()
        if not bin_path.is_file():
            raise ProbeRunnerError(f"--binary {bin_path} does not exist or is not a file")
        return {
            "path": str(bin_path),
            "sha256": tune_sweep.sha256_file(bin_path),
            "colmat_commit": pin_rev,
            "colmat_dirty": False,
            "target_cpu": target_cpu or "default",
            "source": "cli:--binary",
            "revisions": revisions,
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
        str(ws / "Cargo.toml"),
        "--locked",
        "--bin",
        bin_name,
    ]
    if features:
        cmd += ["--features", ",".join(features)]
    if build_profile == "release":
        cmd.append("--release")
    env = dict(os.environ)
    if target_cpu:
        existing = env.get("RUSTFLAGS", "").strip()
        env["RUSTFLAGS"] = f"{existing} -C target-cpu={target_cpu}".strip()
    bin_path = _cargo_build_binary(cmd, env, bin_name)
    return {
        "path": str(bin_path),
        "sha256": tune_sweep.sha256_file(bin_path),
        "colmat_commit": pin_rev,
        "colmat_dirty": False,
        "target_cpu": target_cpu or "default",
        "source": f"cargo-locked:{workspace_dir}",
        "revisions": revisions,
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
    """Resolve or build `fbench` binary `bin_name` (or an external probe workspace) and return
    its provenance metadata."""
    _check_no_native_env(target_cpu)
    _reject_external_probe_binary(
        bin_name,
        binary_override,
        colmat_checkout=colmat_checkout,
        colmat_rev=colmat_rev_override,
    )
    if bin_name in NEXT_PROBE_BINS:
        return _build_external_probe(
            bin_name,
            "next-probes",
            NEXT_PROBE_FEATURES[bin_name],
            binary_override=binary_override,
            target_cpu=target_cpu,
            build_profile=build_profile,
            root=root,
            revisions_for=lambda lock, pin: {
                "base": pin,
                "candidate": _lock_git_rev(lock, "colmat-core"),
            },
        )
    if bin_name in K3_PROBE_BINS:
        return _build_external_probe(
            bin_name,
            "k3-probe",
            [],
            binary_override=binary_override,
            target_cpu=target_cpu,
            build_profile=build_profile,
            root=root,
            revisions_for=lambda lock, pin: {
                "base": pin,
                "candidate": _lock_git_rev(lock, "colmat-core"),
            },
        )
    if bin_name in B1_PROBE_BINS:
        return _build_external_probe(
            bin_name,
            "b1-probe",
            [],
            binary_override=binary_override,
            target_cpu=target_cpu,
            build_profile=build_profile,
            root=root,
            revisions_for=lambda lock, pin: {
                "colmat": pin,
                "t4a_private_gemm_x86": _lock_git_rev(lock, "t4a-private-gemm-x86"),
            },
        )
    pin_rev = tune_sweep.read_pin_rev(root / "pins" / "colmat.rev")

    if binary_override is not None:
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
    bin_path = _cargo_build_binary(cmd, env, bin_name)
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


def _target_of(d: dict[str, Any]) -> Any:
    return d.get("primitive") or d.get("driver") or d.get("target")


def cell_key(d: dict[str, Any]) -> tuple[Any, ...]:
    """The cell a raw row or an expanded grid cell belongs to (candidate excluded)."""
    return (
        _target_of(d), d.get("dtype"), d.get("m"), d.get("n"), d.get("k"), d.get("order"), int(d["width_requested"])
    )


def cell_id(key: tuple[Any, ...]) -> str:
    target, dtype, m, n, k, order, w = key
    parts = [str(target)]
    if dtype:
        parts.append(str(dtype))
    if m is not None:
        parts.append(f"m{m}n{n}" + (f"k{k}" if k is not None else ""))
    if order:
        parts.append(f"order={order}")
    parts.append(f"{w}T")
    return "/".join(parts)


def fill_row_order(rows: list[dict[str, Any]], cells: list[dict[str, Any]]) -> None:
    """Give rows of binaries that do not emit `order` the cells' order, when that is unambiguous."""
    orders = {c.get("order") for c in cells}
    missing = [r for r in rows if "order" not in r]
    if not missing:
        return
    if len(orders) != 1:
        raise ProbeRunnerError(f"rows carry no 'order' but the requested cells span orders {sorted(map(str, orders))}")
    only = next(iter(orders))
    for r in missing:
        r["order"] = only


def _failure(key: tuple[Any, ...], candidate: str, rep: int | None, reason: str, **extra: Any) -> dict[str, Any]:
    out = {"cell_id": cell_id(key), "candidate": candidate, "rep": rep, "width_requested": key[-1], "reason": reason}
    out.update({k: v for k, v in extra.items() if v is not None})
    out["_key"] = key
    return out


def reconcile_attempt_rows(
    expected_cells: list[dict[str, Any]],
    candidate_names: list[str],
    rep: int,
    rows: list[dict[str, Any]],
    *,
    attempt: str,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Check one accepted attempt's rows against the cells x candidates it was asked to run.

    Returns `(good_rows, failures)`. A missing row, a row whose correctness check failed and a row
    with no timing samples are failures (cell id + candidate + reason), never silently skipped. A
    duplicated `(cell, candidate)`, a row from another rep or a row for a cell that was not asked
    for means the attempt file mixes outputs (a rejected retry appended into it): refused.
    """
    # The grid is authoritative: a cell expects exactly the candidates it declares (`targets`,
    # `min_width` and `forced_width` already applied by `expand_probe_cells`) among those launched.
    rows = [dict(r) for r in rows]
    fill_row_order(rows, expected_cells)
    expected = {
        cell_key(c): [n for n in candidate_names if n in {x["name"] for x in c.get("candidates") or []}]
        if c.get("candidates") is not None else list(candidate_names)
        for c in expected_cells
    }
    seen: dict[tuple[Any, ...], dict[str, Any]] = {}
    for row in rows:
        key = cell_key(row)
        cand = row.get("candidate")
        if key not in expected or cand not in expected[key]:
            raise ProbeRunnerError(f"{attempt}: row for {cell_id(key)} / {cand!r} was not requested by this attempt")
        if int(row.get("rep", -1)) != rep:
            raise ProbeRunnerError(f"{attempt}: row for {cell_id(key)} / {cand!r} carries rep={row.get('rep')!r}, expected {rep}")
        if (key, cand) in seen:
            raise ProbeRunnerError(
                f"{attempt}: duplicate row for {cell_id(key)} / {cand!r}; the attempt file mixes several "
                "executions (rejected pinned.sh attempt?); refusing to promote"
            )
        seen[(key, cand)] = row
    good: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    for c in expected_cells:
        key = cell_key(c)
        for cand in expected[key]:
            row = seen.get((key, cand))
            if row is None:
                failures.append(_failure(key, cand, rep, "no row emitted", attempt=attempt))
            elif not row.get("passed", False):
                failures.append(
                    _failure(key, cand, rep, f"correctness check failed (residual={row.get('residual')!r})", attempt=attempt)
                )
            elif not row.get("samples_ns"):
                failures.append(_failure(key, cand, rep, "no timing samples", attempt=attempt))
            else:
                row = dict(row)
                row["attempt"] = attempt
                row["attempt_status"] = "accepted"
                good.append(row)
    return good, failures


def apply_on_failure(
    grid: dict[str, Any], rows: list[dict[str, Any]], failures: list[dict[str, Any]]
) -> tuple[list[dict[str, Any]], str, list[dict[str, Any]]]:
    """Apply `correctness.on_failure` to the failed cells of a run.

    Returns `(kept_rows, status, failed_cells)`. `fail_run` keeps nothing (status `failed`);
    `drop_candidate_from_cell` and `report` drop every rep of each failed `(cell, candidate)`, so a
    candidate that failed in one rep never contributes its other reps (status `partial`).
    """
    policy = grid["correctness"].get("on_failure", "fail_run")
    if not failures:
        return rows, "ok", []
    action = {"fail_run": "run_failed", "drop_candidate_from_cell": "dropped_candidate_from_cell", "report": "reported_and_dropped"}[policy]
    public = []
    for f in failures:
        g = {k: v for k, v in f.items() if k != "_key"}
        g["action"] = action
        public.append(g)
    if policy == "fail_run":
        return [], "failed", public
    drop = {(f["_key"], f["candidate"]) for f in failures}
    kept = [r for r in rows if (cell_key(r), r.get("candidate")) not in drop]
    return kept, "partial", public


def build_timing_records(
    grid: dict[str, Any],
    raw_rows: list[dict[str, Any]],
    *,
    harness_rev: str,
    colmat_rev: str | None = None,
    revisions: dict[str, str] | None = None,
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
    seen_rep: set[tuple[Any, ...]] = set()
    for row in raw_rows:
        status = row.get("attempt_status", "accepted")
        if status != "accepted":
            raise ProbeRunnerError(f"row from a {status!r} attempt ({row.get('attempt')!r}) cannot become a record")
        if not row.get("passed", False) or not row.get("samples_ns"):
            raise ProbeRunnerError(
                f"row {cell_id(cell_key(row))} / {row.get('candidate')!r} rep={row.get('rep')!r} failed or has no "
                "samples; reconcile it into failed_cells (apply_on_failure) before building records"
            )
        rep_key = (cell_key(row), row.get("candidate"), row.get("knob_value"), row.get("layout_class"), row.get("rep"))
        if rep_key in seen_rep:
            raise ProbeRunnerError(
                f"duplicate row for {cell_id(cell_key(row))} / {row.get('candidate')!r} rep={row.get('rep')!r}; "
                "rows of a rejected attempt must not be merged into the accepted one"
            )
        seen_rep.add(rep_key)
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
        # T4p runs each policy under its own mask, keyed "<width>:<candidate>".
        pk = f"{w}:{first['candidate']}"
        cset = resolved_cpu_sets.get(pk) or resolved_cpu_sets.get(w_key) or {}
        obs = observed_affinity.get(pk) or observed_affinity.get(w_key) or {}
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

        revs: dict[str, Any] = {
            "harness": harness_rev,
            **dict(revisions if revisions is not None else {"colmat": colmat_rev}),
        }
        if harness_dirty:
            revs["harness_dirty"] = True
        if colmat_dirty:
            revs["colmat_dirty"] = True

        freq_info = freq_by_width.get(pk) or freq_by_width.get(w_key) or {}
        rule = probe_record.CLASS_RULES[cls]

        if rule.requires_matrix:
            strides = first["strides"]
            lc = first.get("layout_class") or "col-major"
            # The output operand's strides are what the binary actually used; the flat
            # row_stride/col_stride fields of some binaries assume column-major.
            c_strides = (strides or {}).get("c") if isinstance(strides, dict) else None
            if isinstance(c_strides, (list, tuple)) and len(c_strides) == 2:
                rs, cs = int(c_strides[0]), int(c_strides[1])
            else:
                rs = first.get("row_stride")
                cs = first.get("col_stride")
            flags: dict[str, Any] = {"order": first.get("order", "f")}
            if cls == "B2":
                flags["ld_pad"] = int(first["knob_value"])
            else:
                flags["ld_pad"] = int(first.get("ld_pad", 0))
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
            "kernel": first.get("kernel"),
            "revisions": revs,
            "toolchain": dict(toolchain),
            "binary_sha256": binary_sha256,
            "slurm_job_id": slurm_job_id,
            "freq_active_peak_min_khz": freq_info.get("freq_active_peak_min_khz"),
            "freq_active_core_ok": freq_info.get("freq_active_core_ok"),
            # The full summary of this record's CPU set (raw min/max, active peak min/mean,
            # idle-min readings), so the aggregator never has to fall back to the min alone.
            "frequency": {k: v for k, v in freq_info.items() if k != "per_cpu_peak_khz"} if freq_info else None,
            "timing": timing,
            "counters": None,
            "residual": max(residuals) if residuals else None,
            "status": "ok",
        }
        if first.get("scratch_bytes") is not None:
            rec["scratch_bytes"] = int(first["scratch_bytes"])
        if first.get("counters") is not None:
            rec["counters"] = dict(first["counters"])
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
    ap.add_argument(
        "--out",
        default=None,
        help="run directory outside the checkout (required unless $PROBE_RESULTS_BASE is set; then "
        "$PROBE_RESULTS_BASE/<grid-id>/<UTC-ts>)",
    )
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
    ap.add_argument("--shapes", default=None, help="comma-separated subset of declared shapes (e.g. 512x16x512)")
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
        ap.add_argument("--sysfs-root", default="/", help="sysfs root for L3 topology (T4p policy masks)")
    return ap


def _parse_filters(args: argparse.Namespace) -> dict[str, Any]:
    return {
        "widths": [int(x) for x in args.widths.split(",") if x.strip()] if args.widths else None,
        "targets": [x.strip() for x in args.targets.split(",") if x.strip()] if args.targets else None,
        "dtypes": [x.strip() for x in args.dtypes.split(",") if x.strip()] if args.dtypes else None,
        "groups": [x.strip() for x in args.groups.split(",") if x.strip()] if args.groups else None,
        "shapes": [x.strip() for x in args.shapes.split(",") if x.strip()] if args.shapes else None,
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


def _validate_for_promotion(records: list[dict[str, Any]], grid: dict[str, Any], *, allow_dirty: bool) -> list[str]:
    """Full validation; `--allow-dirty` waives only the dirty-revision refusal, nothing else."""
    errs = validate_records_strict(records, grid)
    if allow_dirty:
        errs = [e for e in errs if "_dirty=true is refused" not in e]
    return errs


def _write_manifest(out_dir: pathlib.Path, manifest: dict[str, Any]) -> None:
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _reject_external_probe_binary(
    bin_name: str | None,
    binary: str | None,
    *,
    colmat_checkout: str | None = None,
    colmat_rev: str | None = None,
) -> None:
    if bin_name not in EXTERNAL_PROBE_WORKSPACES:
        return
    workspace_dir, _package = EXTERNAL_PROBE_WORKSPACES[bin_name]
    if binary is not None:
        raise ProbeRunnerError(
            f"{bin_name}: --binary is refused for the standalone probe workspace {workspace_dir!r}: its "
            "colmat revision is read from pins/colmat.rev and the workspace Cargo.lock, not from the "
            "supplied executable, so records would be attributed to a commit the binary was not built "
            "from. Build from the workspace instead (omit --binary)."
        )
    if colmat_checkout is not None or colmat_rev is not None:
        raise ProbeRunnerError(
            f"{bin_name}: --colmat-rev and --colmat-checkout are refused for the standalone probe "
            f"workspace {workspace_dir!r}: its colmat revision is read from pins/colmat.rev and the "
            "workspace Cargo.lock, not from a flag. Build from the workspace instead (omit both)."
        )


def _require_binary_identity(args: argparse.Namespace, bin_name: str | None = None) -> None:
    _reject_external_probe_binary(
        bin_name,
        args.binary,
        colmat_checkout=args.colmat_checkout,
        colmat_rev=args.colmat_rev,
    )
    if args.binary is not None and not args.colmat_rev and not args.colmat_checkout:
        raise ProbeRunnerError(
            "--binary needs --colmat-rev <40-hex> (or --colmat-checkout): the colmat revision a prebuilt "
            "binary was linked against is not assumed from pins/colmat.rev"
        )


def run_counting_probe_c(argv: list[str] | None = None, *, root: pathlib.Path = ROOT) -> int:
    """Entrypoint for `C-contract` (`scripts/probe_c.py`)."""
    default_grid = root / "benchmarks" / "probes" / "C-contract.yaml"
    ap = _make_base_parser(default_grid, "Run C-contract conformance counting probe (#281)", counting=True)
    args = ap.parse_args(argv)

    _check_no_native_env(args.target_cpu)
    grid_path = pathlib.Path(args.grid).resolve()
    grid = probe_grid.load_probe_grid(grid_path)
    if grid["class"] != "C":
        raise ProbeRunnerError(f"probe_c expects class 'C', got {grid['class']!r}")
    filters = _parse_filters(args)
    plan = probe_grid.plan_probe_run(grid, target_cpu=args.target_cpu, root=root, **filters)
    if args.dry_run:
        _print_dry_run(plan, grid_path)
        return 0

    _require_binary_identity(args, "probe_c")
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = resolve_out_dir(args.out, grid["id"], stamp, root=root)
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

    out_dir.mkdir(parents=True, exist_ok=True)
    cells_tsv = out_dir / "cells.tsv"
    raw_jsonl = out_dir / "raw.jsonl"
    raw_jsonl.unlink(missing_ok=True)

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
    (out_dir / "probe_c.stderr").write_text(proc.stderr, encoding="utf-8")
    raw_rows = (
        [json.loads(line) for line in raw_jsonl.read_text(encoding="utf-8").splitlines() if line.strip()]
        if raw_jsonl.exists() else []
    )
    toolchain = {"rustc": _rustc_version(), "target_cpu": build_info["target_cpu"]}
    manifest: dict[str, Any] = {
        "schema": SCHEMA_PROBE_MANIFEST,
        "grid_id": grid["id"],
        "class": grid["class"],
        "probe": grid["probe"],
        "mode": "counting",
        "created_utc": stamp,
        "toolchain": toolchain,
        "binary": build_info,
        "binary_exit": proc.returncode,
        "allow_dirty": bool(args.allow_dirty),
        "on_failure": grid["correctness"].get("on_failure"),
    }
    if not raw_rows:
        # Nothing to reconcile: the run failed as a whole, and says so in its manifest.
        manifest.update({"status": "failed", "records_count": 0,
                         "failed_cells": [{"cell_id": "*", "reason": f"probe_c exited {proc.returncode} with 0 rows",
                                           "action": "run_failed"}]})
        _write_manifest(out_dir, manifest)
        raise ProbeRunnerError(f"probe_c exited {proc.returncode} and emitted 0 rows:\n{proc.stderr}")

    # probe_c exits 1 when a conformance row failed; those rows are still in raw.jsonl and become
    # failed cells below. Every requested cell must come back exactly once.
    cand_name = grid["candidates"][0]["name"]
    for row in raw_rows:
        row.setdefault("candidate", cand_name)
    fill_row_order(raw_rows, cells)
    failures: list[dict[str, Any]] = []
    by_key: dict[tuple[Any, ...], list[dict[str, Any]]] = defaultdict(list)
    for row in raw_rows:
        by_key[cell_key(row)].append(row)
    expected_keys = {cell_key(c) for c in cells}
    for key in by_key:
        if key not in expected_keys:
            failures.append(_failure(key, cand_name, None, "row for a cell that was not requested"))
    for c in cells:
        key = cell_key(c)
        got = by_key.get(key, [])
        if not got:
            failures.append(_failure(key, cand_name, None, "no row emitted"))
        elif len(got) > 1:
            failures.append(_failure(key, cand_name, None, f"{len(got)} rows emitted for one cell"))
        for row in got:
            if not row.get("passed"):
                failures.append(
                    _failure(key, cand_name, None, f"conformance check failed (residual={row.get('residual')!r})")
                )
    if proc.returncode != 0 and not failures:
        failures.append(_failure(cell_key(cells[0]), cand_name, None,
                                 f"probe_c exited {proc.returncode} without a failed row"))

    isa = raw_rows[0]["isa"]
    host_rec, host_class = _collect_host_class(isa, None)
    manifest.update({"host": host_rec, "host_class": host_class})
    kept_rows, status, failed_cells = apply_on_failure(grid, raw_rows, failures)
    manifest["failed_cells"] = failed_cells
    manifest["status"] = status
    if status == "failed":
        manifest["records_count"] = 0
        _write_manifest(out_dir, manifest)
        raise ProbeRunnerError(
            f"{len(failed_cells)} failed cell(s) (on_failure=fail_run); nothing promoted, see {out_dir / 'manifest.json'}"
        )

    records = build_c_records(
        grid,
        kept_rows,
        harness_rev=harness_rev,
        colmat_rev=build_info["colmat_commit"],
        harness_dirty=harness_dirty,
        colmat_dirty=build_info["colmat_dirty"],
        toolchain=toolchain,
        binary_sha256=build_info["sha256"],
        host_class=host_class,
    )
    val_errs = _validate_for_promotion(records, grid, allow_dirty=args.allow_dirty)
    if val_errs:
        raise ProbeRunnerError("validation failed:\n  " + "\n  ".join(val_errs))

    records_path = out_dir / "records.jsonl"
    records_path.write_text("\n".join(json.dumps(r, sort_keys=True) for r in records) + "\n", encoding="utf-8")
    manifest["records_count"] = len(records)
    _write_manifest(out_dir, manifest)
    if status != "ok":
        print(f"PARTIAL: {len(records)} C-contract record(s) written to {records_path}; "
              f"{len(failed_cells)} failed cell(s) listed in the manifest", file=sys.stderr)
        return 1
    print(f"OK: {len(records)} C-contract record(s) written to {records_path}")
    return 0


def build_f1_records(
    grid: dict[str, Any],
    raw_rows: list[dict[str, Any]],
    *,
    harness_rev: str,
    revisions: dict[str, str],
    harness_dirty: bool = False,
    toolchain: dict[str, Any],
    binary_sha256: str,
    host_class: str,
) -> list[dict[str, Any]]:
    """Convert raw `probe_f1` JSONL rows into `colmat-probe/1` counting records."""
    cand = grid["candidates"][0]
    records: list[dict[str, Any]] = []
    for row in raw_rows:
        m = int(row["m"])
        n = int(row["n"])
        strides = row["strides"]
        ref = strides.get("a") or next(iter(strides.values()))
        revs: dict[str, Any] = {"harness": harness_rev, **dict(revisions)}
        if harness_dirty:
            revs["harness_dirty"] = True
        counters = {k: int(v) for k, v in row["counters"].items()}
        rec: dict[str, Any] = {
            "schema": probe_record.SCHEMA_PROBE,
            "class": grid["class"],
            "probe": grid["probe"],
            "knob": grid["knob"],
            "knob_value": cand["knob_value"],
            "candidate": cand["name"],
            "held_fixed": dict(grid["held_fixed"]),
            "primitive": None,
            "driver": row["driver"],
            "dtype": row["dtype"],
            "m": m,
            "n": n,
            "k": None,
            "strides": strides,
            "row_stride": int(ref[0]),
            "col_stride": int(ref[1]),
            "layout_class": row.get("layout_class", "col-major"),
            "flags": {"order": row.get("order", "f"), "ld_pad": 0},
            "width_requested": int(row["width_requested"]),
            "width_effective": int(row["width_effective"]),
            "placement": {"mode": "unpinned", "cpus": None, "l3_domain": None, "node": None},
            "host_class": host_class,
            "isa": row["isa"],
            "kernel": None,
            "revisions": revs,
            "toolchain": dict(toolchain),
            "binary_sha256": binary_sha256,
            "timing": None,
            "counters": counters,
            "residual": float(row["residual"]) if row.get("residual") is not None else None,
            "status": "ok" if row.get("passed") else "failed",
        }
        records.append(rec)
    return records


def run_counting_probe_f1(argv: list[str] | None = None, *, root: pathlib.Path = ROOT) -> int:
    """Entrypoint for `F1-call-counts` (`scripts/probe_f1.py`)."""
    default_grid = root / "benchmarks" / "probes" / "F1-call-counts.yaml"
    ap = _make_base_parser(default_grid, "Run F1-call-counts counting probe (#281)", counting=True)
    args = ap.parse_args(argv)

    _check_no_native_env(args.target_cpu)
    grid_path = pathlib.Path(args.grid).resolve()
    grid = probe_grid.load_probe_grid(grid_path)
    if grid["class"] != "F1":
        raise ProbeRunnerError(f"probe_f1 expects class 'F1', got {grid['class']!r}")
    filters = _parse_filters(args)
    _reject_external_probe_binary(
        "probe_f1",
        args.binary,
        colmat_checkout=args.colmat_checkout,
        colmat_rev=args.colmat_rev,
    )
    if not args.dry_run:
        _check_external_probe_inputs("probe_f1", root)
        _require_binary_identity(args, "probe_f1")
    plan = probe_grid.plan_probe_run(grid, target_cpu=args.target_cpu, root=root, **filters)
    if args.dry_run:
        _print_dry_run(plan, grid_path)
        return 0

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = resolve_out_dir(args.out, grid["id"], stamp, root=root)
    harness_rev, harness_dirty = tune_sweep._git_rev_and_dirty(root)
    if harness_dirty and not args.allow_dirty:
        raise ProbeRunnerError(
            "harness worktree is dirty; commit changes first or pass --allow-dirty for local smoke"
        )

    build_info = build_probe_binary(
        "probe_f1",
        binary_override=args.binary,
        colmat_checkout=args.colmat_checkout,
        upstream_checkout=args.upstream_checkout,
        colmat_rev_override=args.colmat_rev,
        target_cpu=args.target_cpu,
        build_profile=args.build_profile,
        root=root,
    )

    cells = probe_grid.expand_probe_cells(grid, **filters)
    out_dir.mkdir(parents=True, exist_ok=True)
    cells_tsv = out_dir / "cells.tsv"
    raw_jsonl = out_dir / "raw.jsonl"
    raw_jsonl.unlink(missing_ok=True)
    lines = [
        f"{c['driver']}\t{c['dtype']}\t{c['m']}\t{c['n']}\t{c['width_requested']}"
        for c in cells
    ]
    cells_tsv.write_text("\n".join(lines) + "\n", encoding="utf-8")

    proc = subprocess.run(
        [build_info["path"], "--cells-file", str(cells_tsv), "--out", str(raw_jsonl)],
        capture_output=True,
        text=True,
    )
    (out_dir / "probe_f1.stderr").write_text(proc.stderr, encoding="utf-8")
    raw_rows = (
        [json.loads(line) for line in raw_jsonl.read_text(encoding="utf-8").splitlines() if line.strip()]
        if raw_jsonl.exists()
        else []
    )
    toolchain = {"rustc": _rustc_version(), "target_cpu": build_info["target_cpu"]}
    manifest: dict[str, Any] = {
        "schema": SCHEMA_PROBE_MANIFEST,
        "grid_id": grid["id"],
        "class": grid["class"],
        "probe": grid["probe"],
        "mode": "counting",
        "created_utc": stamp,
        "toolchain": toolchain,
        "binary": build_info,
        "binary_exit": proc.returncode,
        "allow_dirty": bool(args.allow_dirty),
        "on_failure": grid["correctness"].get("on_failure"),
    }
    expected = {cell_key(c) for c in cells}
    got = {cell_key(r) for r in raw_rows}
    failures = []
    for key in expected - got:
        failures.append(f"no row emitted for cell {cell_id(key)}")
    for key in got - expected:
        failures.append(f"row for unrequested cell {cell_id(key)}")
    for row in raw_rows:
        if not row.get("passed"):
            failures.append(f"correctness failed for {cell_id(cell_key(row))} (residual={row.get('residual')!r})")
    if proc.returncode != 0 and not failures:
        failures.append(f"probe_f1 exited {proc.returncode}")
    if failures or not raw_rows:
        manifest.update({"status": "failed", "records_count": 0,
                         "failed_cells": [{"cell_id": "*", "reason": "; ".join(failures) or "0 rows",
                                           "action": "run_failed"}]})
        _write_manifest(out_dir, manifest)
        raise ProbeRunnerError("; ".join(failures) or "probe_f1 emitted 0 rows")

    isa = raw_rows[0]["isa"]
    host_rec, host_class = _collect_host_class(isa, None)
    manifest.update({"host": host_rec, "host_class": host_class, "status": "ok"})
    records = build_f1_records(
        grid,
        raw_rows,
        harness_rev=harness_rev,
        revisions=build_info.get("revisions") or {"colmat": build_info["colmat_commit"]},
        harness_dirty=harness_dirty,
        toolchain=toolchain,
        binary_sha256=build_info["sha256"],
        host_class=host_class,
    )
    val_errs = _validate_for_promotion(records, grid, allow_dirty=args.allow_dirty)
    if val_errs:
        manifest["status"] = "failed"
        manifest["validation_errors"] = val_errs
        _write_manifest(out_dir, manifest)
        raise ProbeRunnerError("promotion refused (validation failed):\n  " + "\n  ".join(val_errs))

    records_path = out_dir / "records.jsonl"
    records_path.write_text(
        "\n".join(json.dumps(r, sort_keys=True) for r in records) + "\n", encoding="utf-8"
    )
    manifest["records_count"] = len(records)
    _write_manifest(out_dir, manifest)
    print(f"OK: {len(records)} F1-call-counts record(s) promoted to {records_path}")
    return 0


def build_s1_records(
    grid: dict[str, Any],
    raw_rows: list[dict[str, Any]],
    *,
    harness_rev: str,
    revisions: dict[str, str],
    harness_dirty: bool = False,
    toolchain: dict[str, Any],
    binary_sha256: str,
    host_class: str,
) -> list[dict[str, Any]]:
    """Convert raw `probe_s1` JSONL rows into `colmat-probe/1` counting records."""
    cand = grid["candidates"][0]
    records: list[dict[str, Any]] = []
    for row in raw_rows:
        m = int(row["m"])
        n = int(row["n"])
        k = int(row["k"])
        strides = row["strides"]
        ref = strides.get("c") or next(iter(strides.values()))
        revs: dict[str, Any] = {"harness": harness_rev, **dict(revisions)}
        if harness_dirty:
            revs["harness_dirty"] = True
        counters = dict(row["counters"])
        counters["calls"] = int(counters["calls"])
        counters["dispatches"] = int(counters["dispatches"])
        counters["routes"] = {str(kk): int(vv) for kk, vv in counters["routes"].items()}
        rec: dict[str, Any] = {
            "schema": probe_record.SCHEMA_PROBE,
            "class": grid["class"],
            "probe": grid["probe"],
            "knob": grid["knob"],
            "knob_value": cand["knob_value"],
            "candidate": cand["name"],
            "held_fixed": dict(grid["held_fixed"]),
            "primitive": row["primitive"],
            "driver": None,
            "dtype": row["dtype"],
            "m": m,
            "n": n,
            "k": k,
            "strides": strides,
            "row_stride": int(ref[0]),
            "col_stride": int(ref[1]),
            "layout_class": row["layout_class"],
            "flags": {"order": row["order"], "ld_pad": 0},
            "width_requested": int(row["width_requested"]),
            "width_effective": int(row["width_effective"]),
            "placement": {"mode": "unpinned", "cpus": None, "l3_domain": None, "node": None},
            "host_class": host_class,
            "isa": row["isa"],
            "kernel": row["kernel"],
            "revisions": revs,
            "toolchain": dict(toolchain),
            "binary_sha256": binary_sha256,
            "timing": None,
            "counters": counters,
            "residual": None,
            "status": "ok" if row.get("passed") else "failed",
        }
        records.append(rec)
    return records


def run_counting_probe_s1(argv: list[str] | None = None, *, root: pathlib.Path = ROOT) -> int:
    """Entrypoint for `S1-kernel-route` (`scripts/probe_s1.py`)."""
    default_grid = root / "benchmarks" / "probes" / "S1-kernel-route.yaml"
    ap = _make_base_parser(default_grid, "Run S1-kernel-route counting probe (#281)", counting=True)
    args = ap.parse_args(argv)

    _check_no_native_env(args.target_cpu)
    grid_path = pathlib.Path(args.grid).resolve()
    grid = probe_grid.load_probe_grid(grid_path)
    if grid["class"] != "S1":
        raise ProbeRunnerError(f"probe_s1 expects class 'S1', got {grid['class']!r}")
    filters = _parse_filters(args)
    _reject_external_probe_binary(
        "probe_s1",
        args.binary,
        colmat_checkout=args.colmat_checkout,
        colmat_rev=args.colmat_rev,
    )
    if not args.dry_run:
        _check_external_probe_inputs("probe_s1", root)
        _require_binary_identity(args, "probe_s1")
    plan = probe_grid.plan_probe_run(grid, target_cpu=args.target_cpu, root=root, **filters)
    if args.dry_run:
        _print_dry_run(plan, grid_path)
        return 0

    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = resolve_out_dir(args.out, grid["id"], stamp, root=root)
    harness_rev, harness_dirty = tune_sweep._git_rev_and_dirty(root)
    if harness_dirty and not args.allow_dirty:
        raise ProbeRunnerError(
            "harness worktree is dirty; commit changes first or pass --allow-dirty for local smoke"
        )

    build_info = build_probe_binary(
        "probe_s1",
        binary_override=args.binary,
        colmat_checkout=args.colmat_checkout,
        upstream_checkout=args.upstream_checkout,
        colmat_rev_override=args.colmat_rev,
        target_cpu=args.target_cpu,
        build_profile=args.build_profile,
        root=root,
    )

    cells = probe_grid.expand_probe_cells(grid, **filters)
    out_dir.mkdir(parents=True, exist_ok=True)
    cells_tsv = out_dir / "cells.tsv"
    raw_jsonl = out_dir / "raw.jsonl"
    raw_jsonl.unlink(missing_ok=True)
    lines = [
        f"{c['primitive']}\t{c['dtype']}\t{c['m']}\t{c['n']}\t{c['k']}\t{c['order']}\t{c['group']}\t{c['width_requested']}"
        for c in cells
    ]
    cells_tsv.write_text("\n".join(lines) + "\n", encoding="utf-8")

    proc = subprocess.run(
        [build_info["path"], "--cells-file", str(cells_tsv), "--out", str(raw_jsonl)],
        capture_output=True,
        text=True,
    )
    (out_dir / "probe_s1.stderr").write_text(proc.stderr, encoding="utf-8")
    raw_rows = (
        [json.loads(line) for line in raw_jsonl.read_text(encoding="utf-8").splitlines() if line.strip()]
        if raw_jsonl.exists()
        else []
    )
    toolchain = {"rustc": _rustc_version(), "target_cpu": build_info["target_cpu"]}
    manifest: dict[str, Any] = {
        "schema": SCHEMA_PROBE_MANIFEST,
        "grid_id": grid["id"],
        "class": grid["class"],
        "probe": grid["probe"],
        "mode": "counting",
        "created_utc": stamp,
        "toolchain": toolchain,
        "binary": build_info,
        "binary_exit": proc.returncode,
        "allow_dirty": bool(args.allow_dirty),
        "on_failure": grid["correctness"].get("on_failure"),
    }
    expected = {cell_key(c) for c in cells}
    got = {cell_key(r) for r in raw_rows}
    failures = []
    for key in expected - got:
        failures.append(f"no row emitted for cell {cell_id(key)}")
    for key in got - expected:
        failures.append(f"row for unrequested cell {cell_id(key)}")
    for row in raw_rows:
        if not row.get("passed"):
            failures.append(f"trace_plan_reachability failed for {cell_id(cell_key(row))}")
    if proc.returncode != 0 and not failures:
        failures.append(f"probe_s1 exited {proc.returncode}")
    if failures or not raw_rows:
        manifest.update({"status": "failed", "records_count": 0,
                         "failed_cells": [{"cell_id": "*", "reason": "; ".join(failures) or "0 rows",
                                           "action": "run_failed"}]})
        _write_manifest(out_dir, manifest)
        raise ProbeRunnerError("; ".join(failures) or "probe_s1 emitted 0 rows")

    isa = raw_rows[0]["isa"]
    host_rec, host_class = _collect_host_class(isa, None)
    manifest.update({"host": host_rec, "host_class": host_class, "status": "ok"})
    records = build_s1_records(
        grid,
        raw_rows,
        harness_rev=harness_rev,
        revisions=build_info.get("revisions") or {"colmat": build_info["colmat_commit"]},
        harness_dirty=harness_dirty,
        toolchain=toolchain,
        binary_sha256=build_info["sha256"],
        host_class=host_class,
    )
    val_errs = _validate_for_promotion(records, grid, allow_dirty=args.allow_dirty)
    if val_errs:
        manifest["status"] = "failed"
        manifest["validation_errors"] = val_errs
        _write_manifest(out_dir, manifest)
        raise ProbeRunnerError("promotion refused (validation failed):\n  " + "\n  ".join(val_errs))

    records_path = out_dir / "records.jsonl"
    records_path.write_text(
        "\n".join(json.dumps(r, sort_keys=True) for r in records) + "\n", encoding="utf-8"
    )
    manifest["records_count"] = len(records)
    _write_manifest(out_dir, manifest)
    print(f"OK: {len(records)} S1-kernel-route record(s) promoted to {records_path}")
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
    if cls in ("F2", "S2", "B1"):
        lines = [
            f"{c['primitive']}\t{c['m']}\t{c['n']}\t{c['k']}\t{c['order']}\t{c['group']}"
            for c in width_cells
        ]
        cells_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cand_arg = ",".join(f"{c['name']}:{c['knob_value']}" for c in ordered_cands)
        return [
            bin_path,
            "--cells-file",
            str(cells_file),
            "--candidates",
            cand_arg,
            "--width-requested",
            str(width),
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

    if cls in ("K2", "K3"):
        def third(c: dict[str, Any]) -> int | None:
            # K3 has no `k`; the column carries the source stride of a shape with its own.
            if cls == "K3":
                return c["m"] + c["ld_pad"] if c["primitive"] == "stage_rhs" else None
            return c["k"]

        lines = [
            f"{c['primitive']}\t{c['dtype']}\t{c['m']}\t{c['n']}\t{'null' if third(c) is None else third(c)}\t{c['order']}\t{c['group']}"
            for c in width_cells
        ]
        cells_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cand_arg = ",".join(f"{c['name']}:{c['knob_value']}" for c in ordered_cands)
        return [
            bin_path,
            "--cells-file",
            str(cells_file),
            "--candidates",
            cand_arg,
            "--width-requested",
            str(width),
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

    if cls == "F3":
        lines = [
            "\t".join(
                [
                    "driver" if c.get("driver") else "primitive",
                    str(c.get("driver") or c.get("primitive")),
                    str(c["dtype"]),
                    str(c["m"]),
                    str(c["n"]),
                    str(c["k"]),
                    str(c["order"]),
                    str(c["group"]),
                ]
            )
            for c in width_cells
        ]
        cells_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cand_arg = ",".join(f"{c['name']}:{c['knob_value']}" for c in ordered_cands)
        return [
            bin_path,
            "--cells-file",
            str(cells_file),
            "--candidates",
            cand_arg,
            "--width-requested",
            str(width),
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


def _check_affinity(observed: dict[str, str], expected_spec: str, placement_mode: str, where: str) -> None:
    """The CPU set the measured process reported must be the one this attempt was launched on."""
    got_s = observed.get("Cpus_allowed_list") or observed.get("cpus_allowed")
    if not got_s:
        raise ProbeRunnerError(f"{where}: the binary wrote no Cpus_allowed_list; the placement cannot be verified")
    got = set(cpu_sets.parse_cpu_list(got_s))
    want = set(cpu_sets.parse_cpu_list(expected_spec))
    if placement_mode == "declared" and got != want:
        raise ProbeRunnerError(f"{where}: measured process ran on {got_s!r}, declared {expected_spec!r}")
    if placement_mode != "declared" and len(got) != len(want):
        raise ProbeRunnerError(
            f"{where}: allocated process got {len(got)} CPUs ({got_s!r}), expected {len(want)}"
        )


def _merge_freq(prev: dict[str, Any] | None, cur: dict[str, Any], min_freq_khz: int) -> dict[str, Any]:
    """Merge one accepted window's frequency summary into the running summary of its CPU set."""
    if prev is None:
        return {k: v for k, v in cur.items() if k != "per_cpu_peak_khz"}
    p1, p2 = prev["freq_active_peak_min_khz"], cur["freq_active_peak_min_khz"]

    def _opt(fn: Any, a: Any, b: Any) -> Any:
        vals = [v for v in (a, b) if v is not None]
        return fn(vals) if vals else None

    rep_peaks = list(prev.get("rep_peaks_khz") or []) + list(cur.get("rep_peaks_khz") or [])
    idle_prev, idle_cur = prev.get("idle_min_freq_readings"), cur.get("idle_min_freq_readings")
    return {
        "freq_active_peak_min_khz": min(p1, p2) if (p1 is not None and p2 is not None) else None,
        "freq_active_core_ok": bool(prev["freq_active_core_ok"] and cur["freq_active_core_ok"]),
        "min_freq_khz": min_freq_khz,
        "sample_count": int(prev.get("sample_count", 0)) + int(cur.get("sample_count", 0)),
        "rep_peaks_khz": rep_peaks,
        "freq_active_peak_max_khz": max(rep_peaks) if rep_peaks else None,
        "freq_active_peak_mean_mhz": round(statistics.fmean(rep_peaks) / 1000.0, 2) if rep_peaks else None,
        "raw_cpu_readings": int(prev.get("raw_cpu_readings") or 0) + int(cur.get("raw_cpu_readings") or 0),
        "raw_min_khz": _opt(min, prev.get("raw_min_khz"), cur.get("raw_min_khz")),
        "raw_max_khz": _opt(max, prev.get("raw_max_khz"), cur.get("raw_max_khz")),
        "idle_min_freq_khz": prev.get("idle_min_freq_khz", cur.get("idle_min_freq_khz")),
        "idle_min_freq_readings": (
            None if idle_prev is None or idle_cur is None else int(idle_prev) + int(idle_cur)
        ),
        "active_readings_ge_floor": int(prev.get("active_readings_ge_floor") or 0)
        + int(cur.get("active_readings_ge_floor") or 0),
    }


def run_timing_probe(
    expected_class: str,
    bin_name: str,
    default_grid_name: str,
    argv: list[str] | None = None,
    *,
    root: pathlib.Path = ROOT,
) -> int:
    """Shared timing producer execution path for `M`, `B2`, `F2`, `F3`, `K2`, `K3`, `S2`, `B1`, `T1`, `T1c`, `T4p`, and `D`."""
    default_grid = root / "benchmarks" / "probes" / default_grid_name
    ap = _make_base_parser(default_grid, f"Run {expected_class} timing probe ({bin_name})", counting=False)
    args = ap.parse_args(argv)

    _check_no_native_env(args.target_cpu)
    grid_path = pathlib.Path(args.grid).resolve()
    grid = probe_grid.load_probe_grid(grid_path)
    if grid["class"] != expected_class:
        raise ProbeRunnerError(f"{bin_name} expects class {expected_class!r}, got {grid['class']!r}")

    filters = _parse_filters(args)
    _reject_external_probe_binary(
        bin_name,
        args.binary,
        colmat_checkout=args.colmat_checkout,
        colmat_rev=args.colmat_rev,
    )
    if not args.dry_run:
        _check_external_probe_inputs(bin_name, root)
        _require_binary_identity(args, bin_name)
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

    slurm_job_id = _preflight_slurm_job_id(args.slurm_job_id)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out_dir = resolve_out_dir(args.out, grid["id"], stamp, root=root)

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

    # T4p: one mask per placement policy, so close/spread/auto never collapse onto one taskset.
    policy_sets: dict[str, dict[str, Any]] = {}
    if expected_class == "T4p":
        if placement_mode != "declared":
            raise ProbeRunnerError("T4p needs placement 'declared': each policy runs on its own declared mask")
        domains = cpu_sets.l3_domains(pathlib.Path(args.sysfs_root))
        for w in active_widths:
            policy_sets[str(w)] = t4p_policy_cpu_sets(
                w, cpu_sets.parse_cpu_list(resolved_cpu_sets[str(w)]["measured"]), domains
            )
            resolved_cpu_sets.update(t4p_candidate_cpu_sets(grid, w, policy_sets[str(w)]))

    host_record = tune_sweep._collect_host_record()
    if not args.allow_host_mismatch:
        import record_run

        record_run.require_host(profile_obj)

    from campaign_toolkit import frequency, hostinfo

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
    idle_min_freq_khz = _scaling_min_freq_khz(pathlib.Path(args.sysfs_root))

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

        attempts_dir = out_dir / "attempts"
        attempts_dir.mkdir(parents=True, exist_ok=True)

        env = tune_sweep._clean_measured_env(root, placement_mode, args.pinned_idle_seconds)
        pinned_sh = root / "benchmarks" / "scripts" / "pinned.sh"
        use_idle_gate = probe_grid.requires_idle_gate(grid)
        pinned_identity = frequency.script_identity(pinned_sh) if use_idle_gate else None

        cells_by_width: dict[int, list[dict[str, Any]]] = defaultdict(list)
        for cell in cells:
            cells_by_width[cell["width_requested"]].append(cell)

        raw_rows: list[dict[str, Any]] = []
        failures: list[dict[str, Any]] = []
        observed_affinity: dict[str, dict[str, str]] = {}
        freq_by_width: dict[str, dict[str, Any]] = {}
        attempt_reports: list[dict[str, Any]] = []

        for rep in range(rep_cfg["sets"]):
            for width in active_widths:
                width_cells = cells_by_width[width]
                # Union of the candidates the width's cells declare, in grid order; each cell's own
                # subset is what `reconcile_attempt_rows` expects back.
                width_names = {c["name"] for cell in width_cells for c in cell["candidates"]}
                base_cands = [
                    next(c for cell in width_cells for c in cell["candidates"] if c["name"] == g["name"])
                    for g in grid["candidates"]
                    if g["name"] in width_names
                ]
                ordered_cands = tune_sweep.candidate_order_for_rep(
                    base_cands, rep, interleave=rep_cfg["interleave"]
                )
                if expected_class == "T4p":
                    invocations = [([c], f"{width}:{c['name']}", f"{width}T-rep{rep}-{c['name']}") for c in ordered_cands]
                else:
                    invocations = [(ordered_cands, str(width), f"{width}T-rep{rep}")]

                for inv_cands, set_key, stem in invocations:
                    cells_file = attempts_dir / f"cells-{stem}.tsv"
                    attempt_jsonl = attempts_dir / f"attempt-{stem}.jsonl"
                    affinity_file = attempts_dir / f"affinity-{stem}.txt"
                    guard_log = attempts_dir / f"guard-{stem}.log"
                    # A fresh file per attempt: the binary truncates it on every execution and
                    # pinned.sh archives a rejected execution's copy (PINNED_CSV) before retrying.
                    attempt_jsonl.unlink(missing_ok=True)
                    affinity_file.unlink(missing_ok=True)

                    inner_cmd = _write_timing_cells_and_args(
                        expected_class,
                        build_info["path"],
                        width,
                        width_cells,
                        inv_cands,
                        rep,
                        rep_cfg,
                        grid["correctness"].get("tol"),
                        cells_file,
                        attempt_jsonl,
                        affinity_file,
                    )

                    measured_cpus_str = resolved_cpu_sets[set_key]["measured"]
                    measured_cpus = cpu_sets.parse_cpu_list(measured_cpus_str)
                    observer_cpus = _cpus_from_spec(resolved_cpu_sets[set_key].get("observer"))
                    if placement_mode == "allocated":
                        try:
                            sampler_cpus = _online_cpus(pathlib.Path(args.sysfs_root))
                        except ProbeRunnerError:
                            sampler_cpus = measured_cpus
                    else:
                        sampler_cpus = measured_cpus
                    run_env = dict(env)

                    if use_idle_gate:
                        cmd = ["bash", str(pinned_sh), measured_cpus_str, "--", *inner_cmd]
                        run_env["PINNED_CSV"] = str(attempt_jsonl)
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

                    proc, freq_report, accepted_samples = run_measured_attempt(
                        cmd,
                        env=run_env,
                        measured_cpus=sampler_cpus,
                        observer_cpus=observer_cpus,
                        use_idle_gate=use_idle_gate,
                        frequency_module=frequency,
                    )
                    guard_log.write_text(proc.stderr, encoding="utf-8")
                    freq_report.update({"attempt": stem, "cpus": measured_cpus_str, "exit": proc.returncode})
                    attempt_reports.append(freq_report)

                    if proc.returncode in (74, 75):
                        raise ProbeRunnerError(
                            f"{bin_name}: no valid measurement for {stem} (pinned.sh exit {proc.returncode}: "
                            f"guard/protocol verdict); see {guard_log}"
                        )
                    if proc.returncode != 0:
                        # Failed cell (#163): every (cell, candidate) of this execution is failed and
                        # reported; the run goes on to the next execution.
                        reason = f"{bin_name} exited {proc.returncode}"
                        for c in width_cells:
                            cell_names = {x["name"] for x in c["candidates"]}
                            for cand in (x for x in inv_cands if x["name"] in cell_names):
                                failures.append(
                                    _failure(cell_key(c), cand["name"], rep, reason, attempt=stem,
                                             archive=freq_report.get("failed_archive"), guard_log=str(guard_log))
                                )
                        continue

                    observed = tune_sweep._parse_affinity_file(affinity_file)
                    _check_affinity(observed, measured_cpus_str, placement_mode, stem)
                    prev_obs = observed_affinity.get(set_key)
                    if prev_obs is not None and prev_obs.get("Cpus_allowed_list") != observed.get("Cpus_allowed_list"):
                        raise ProbeRunnerError(
                            f"{stem}: Cpus_allowed_list {observed.get('Cpus_allowed_list')!r} differs from an earlier "
                            f"rep's {prev_obs.get('Cpus_allowed_list')!r}"
                        )
                    observed_affinity[set_key] = observed
                    freq_cpus = (
                        cpu_sets.parse_cpu_list(observed["Cpus_allowed_list"])
                        if placement_mode == "allocated" and observed.get("Cpus_allowed_list")
                        else measured_cpus
                    )

                    freq_summary = summarize_frequency(
                        accepted_samples, freq_cpus, min_freq_khz, idle_min_freq_khz=idle_min_freq_khz
                    )
                    freq_report["accepted_window"] = freq_summary
                    freq_report["observed_cpus"] = observed.get("Cpus_allowed_list")
                    freq_by_width[set_key] = _merge_freq(freq_by_width.get(set_key), freq_summary, min_freq_khz)
                    if not freq_summary["freq_active_core_ok"]:
                        raise ProbeRunnerError(
                            f"active-core frequency check failed for {stem}: {freq_summary} "
                            f"(attempt retained in {attempts_dir})"
                        )

                    attempt_rows = [
                        json.loads(line)
                        for line in attempt_jsonl.read_text(encoding="utf-8").splitlines()
                        if line.strip()
                    ] if attempt_jsonl.exists() else []
                    good, bad = reconcile_attempt_rows(
                        width_cells, [c["name"] for c in inv_cands], rep, attempt_rows, attempt=stem
                    )
                    raw_rows.extend(good)
                    failures.extend(bad)

        manifest: dict[str, Any] = {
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
            "binary": build_info,
            "pinned_script": pinned_identity,
            "cpu_sets": resolved_cpu_sets,
            "frequency": freq_by_width,
            "attempts": attempt_reports,
            "allow_dirty": bool(args.allow_dirty),
            "on_failure": grid["correctness"].get("on_failure"),
        }
        if policy_sets:
            manifest["placement_policy_cpu_sets"] = policy_sets

        kept_rows, status, failed_cells = apply_on_failure(grid, raw_rows, failures)
        manifest["failed_cells"] = failed_cells
        manifest["status"] = status
        if status == "failed" or not kept_rows:
            manifest["status"] = "failed"
            manifest["records_count"] = 0
            _write_manifest(out_dir, manifest)
            raise ProbeRunnerError(
                f"{bin_name}: {len(failed_cells)} failed cell(s) (on_failure="
                f"{grid['correctness'].get('on_failure')}) and nothing promotable; see {out_dir / 'manifest.json'}"
            )

        isa = kept_rows[0]["isa"]
        host_class = probe_record.derive_host_class(isa=isa, host=host_record, profile=eff_profile)
        if not host_class:
            raise ProbeRunnerError("could not derive canonical host_class")
        toolchain = {"rustc": _rustc_version(), "target_cpu": build_info["target_cpu"]}
        manifest.update({"host_class": host_class, "toolchain": toolchain})

        records = build_timing_records(
            grid,
            kept_rows,
            harness_rev=harness_rev,
            colmat_rev=build_info.get("colmat_commit"),
            revisions=build_info.get("revisions"),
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
        val_errs = _validate_for_promotion(records, grid, allow_dirty=args.allow_dirty)
        if val_errs:
            manifest["status"] = "failed"
            manifest["validation_errors"] = val_errs
            _write_manifest(out_dir, manifest)
            raise ProbeRunnerError("promotion refused (validation failed):\n  " + "\n  ".join(val_errs))

        records_path = out_dir / "records.jsonl"
        records_path.write_text(
            "\n".join(json.dumps(r, sort_keys=True) for r in records) + "\n", encoding="utf-8"
        )
        manifest["records_count"] = len(records)
        _write_manifest(out_dir, manifest)
        if status != "ok":
            print(
                f"PARTIAL: {len(records)} {grid['id']} record(s) promoted to {records_path}; "
                f"{len(failed_cells)} failed cell(s) dropped and listed in the manifest",
                file=sys.stderr,
            )
            return 1
        print(f"OK: {len(records)} {grid['id']} record(s) promoted to {records_path}")
        return 0

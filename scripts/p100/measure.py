#!/usr/bin/env python3
"""p100 evo2 Slurm measurements: colmat-rs #372/#281/#315 and tcontract-rs #159.

Every measurement runs in one Slurm job (perf partition, <=60 min). Frequency is
sampled repeatedly from the measured CPUs, only inside the accepted pinned.sh cell
window: APERF/MPERF effective frequency (excluding halted/idle time) when readable,
otherwise multi-sample scaling_cur_freq. Prep, idle-guard gaps, retries and teardown
are never attributed to a cell. A cell with zero active in-computation samples is
recorded as UNMEASURED, never PASS. A below-floor sample is recorded with its values,
min/median and verdict; it does not fail or truncate the measurement job.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import pathlib
import re
import shlex
import socket
import statistics
import subprocess
import sys
import threading
import time

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from evo2_placement import resolve_placement  # noqa: E402

DEFAULT_PROFILE = "evo2-zen5-16c-smt-off"
CPU_ROOT = pathlib.Path(os.environ.get("P100_CPU_ROOT", "/sys/devices/system/cpu"))
MSR_ROOT = pathlib.Path(os.environ.get("P100_MSR_ROOT", "/dev/cpu"))
TSC_KHZ_OVERRIDE = os.environ.get("P100_TSC_KHZ")
FREQ_THRESHOLD_KHZ = 2_850_000
IDLE_FREQ_KHZ = 2_000_000  # scaling_min_freq: a scaling_cur_freq sample read off an idle CPU
MSR_APERF = 0xE7
MSR_MPERF = 0xE8
MSR_MASK = (1 << 64) - 1
ORIG_AFFINITY = sorted(os.sched_getaffinity(0))
ALLOC_NPROC = len(ORIG_AFFINITY)
QUIET_HOST_LOADAVG_TARGET = 0.35
QUIET_HOST_LOADAVG_HARD_LIMIT = 0.50
QUIET_HOST_MAX_WAIT_S = 600
QUIET_HOST_POLL_S = 10
LLT281_BUILD_ENV_SCRUB = (
    "BENCH_BUILD_PROFILE", "FBENCH_FORK_EXTRA_FEATURES", "FBENCH_OPENBLAS_SYSTEM",
    "FBENCH_TARGET_CPU", "FBENCH_TARGET_FEATURES", "RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS",
    "CARGO_TARGET_DIR", "CARGO_BUILD_TARGET", "RUSTUP_TOOLCHAIN",
)


def load_profile_thread_rows(profile_name: str = DEFAULT_PROFILE,
                             root: pathlib.Path = ROOT) -> tuple[dict[int, str], dict[int, str | None]]:
    """Read the measured/observer CPU sets from the profile (never hardcode cpu0)."""
    data = yaml.safe_load((root / "benchmarks/profiles.yaml").read_text())
    prof = next((p for p in data.get("profiles", [])
                 if isinstance(p, dict) and p.get("name") == profile_name), None)
    if prof is None or not prof.get("thread_rows"):
        raise SystemExit(f"profile {profile_name!r} has no thread_rows in benchmarks/profiles.yaml")
    cpus: dict[int, str] = {}
    observers: dict[int, str | None] = {}
    for row in prof["thread_rows"]:
        threads = int(row["threads"])
        cpus[threads] = str(row["measured"])
        observers[threads] = row.get("observer") or None
    return cpus, observers


THREAD_CPUS, OBSERVER = load_profile_thread_rows()


def parse_cpus(spec: str) -> list[int]:
    out: list[int] = []
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-", 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return out


def set_affinity(cpus: list[int] | None) -> None:
    os.sched_setaffinity(0, set(ORIG_AFFINITY if cpus is None else cpus))


def nproc_now() -> int:
    return ALLOC_NPROC


def _read_loadavg_1m() -> float:
    try:
        return float(pathlib.Path("/proc/loadavg").read_text().split()[0])
    except (OSError, ValueError, IndexError) as exc:
        raise SystemExit(f"quiet-host wait failed: cannot read 1-minute loadavg from /proc/loadavg: {exc}")


def _wait_quiet_host(*, deadline: float | None = None, started: float | None = None,
                     target: float = QUIET_HOST_LOADAVG_TARGET,
                     max_wait_s: float = QUIET_HOST_MAX_WAIT_S,
                     poll_s: float = QUIET_HOST_POLL_S) -> tuple[float, float]:
    """Wait for a quiet host; return (loadavg_1m, seconds waited in this call)."""
    call_start = time.monotonic()
    start = call_start if started is None else started
    limit_time = call_start + max_wait_s if deadline is None else deadline
    while True:
        load = _read_loadavg_1m()
        if load <= target:
            return load, time.monotonic() - call_start
        now = time.monotonic()
        if now >= limit_time:
            raise SystemExit(
                f"quiet-host wait failed: loadavg_1m={load:.2f} exceeds limit {target:.2f} "
                f"(hard ceiling {QUIET_HOST_LOADAVG_HARD_LIMIT:.2f}) after {now - start:.0f}s"
            )
        time.sleep(min(poll_s, max(0.0, limit_time - now)))


def _git_rev(path: pathlib.Path) -> str:
    try:
        rev = subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"],
                                      text=True).strip()
        dirty = subprocess.check_output(
            ["git", "-C", str(path), "status", "--porcelain", "--untracked-files=no"],
            text=True).strip()
        return f"{rev}-dirty" if dirty else rev
    except Exception as exc:
        raise SystemExit(f"cannot resolve harness revision in {path}: {exc}")


def read_freq_khz(cpus: list[int], cpu_root: pathlib.Path | None = None) -> dict[str, int]:
    root = CPU_ROOT if cpu_root is None else pathlib.Path(cpu_root)
    out = {}
    for c in cpus:
        try:
            out[str(c)] = int((root / f"cpu{c}/cpufreq/scaling_cur_freq").read_text().strip())
        except OSError:
            pass
    return out


def detect_tsc_khz(cpus: list[int], cpu_root: pathlib.Path | None = None) -> int | None:
    if TSC_KHZ_OVERRIDE:
        try:
            val = int(TSC_KHZ_OVERRIDE)
            if val > 0:
                return val
        except ValueError:
            pass
    root = CPU_ROOT if cpu_root is None else pathlib.Path(cpu_root)
    for rel in ("cpufreq/base_frequency", "cpufreq/cpuinfo_max_freq", "cpufreq/scaling_max_freq"):
        for c in cpus:
            try:
                val = int((root / f"cpu{c}" / rel).read_text().strip())
            except OSError:
                continue
            if val > 0:
                return val
    return None


def _read_msr(cpu: int, reg: int, msr_root: pathlib.Path | None = None) -> int:
    root = MSR_ROOT if msr_root is None else pathlib.Path(msr_root)
    fd = os.open(str(root / f"cpu{cpu}" / "msr"), os.O_RDONLY)
    try:
        raw = os.pread(fd, 8, reg)
    finally:
        os.close(fd)
    if len(raw) != 8:
        raise OSError(f"short MSR read for cpu{cpu} reg {reg:#x}")
    return int.from_bytes(raw, "little")


def aperf_mperf_freq_khz(prev: dict[str, tuple[int, int]],
                         cur: dict[str, tuple[int, int]],
                         tsc_khz: int,
                         cpus: list[int]) -> dict[str, int]:
    """Effective frequency per CPU from APERF/MPERF deltas (halted intervals have dm=0)."""
    out: dict[str, int] = {}
    for c in cpus:
        key = str(c)
        if key not in prev or key not in cur:
            continue
        a0, m0 = prev[key]
        a1, m1 = cur[key]
        da = (a1 - a0) & MSR_MASK
        dm = (m1 - m0) & MSR_MASK
        if dm == 0:
            continue
        out[key] = int(round(da * tsc_khz / dm))
    return out


class FreqSampler:
    """Multi-sample frequency attribution to pinned.sh cell boundaries.

    Preferred source is APERF/MPERF effective frequency (delta_APERF / delta_MPERF *
    TSC), which excludes halted time; if MSRs are unreadable it falls back to repeated
    scaling_cur_freq reads. Each pinned.sh attempt sends start, then stop, then
    accept/discard through PINNED_BOUNDARY_FD. Samples outside [start, stop] (prep,
    idle-guard waits, retry sleeps, post-checks, teardown) are never attributed to a
    cell, and rejected attempts are discarded. Zero active samples yields UNMEASURED.
    """

    def __init__(self, cpus: list[int], interval: float = 0.05, *,
                 source: str | None = None,
                 cpu_root: pathlib.Path | None = None,
                 msr_root: pathlib.Path | None = None,
                 tsc_khz: int | None = None,
                 reader=None):
        self.cpus = list(cpus)
        self.interval = interval
        self.cpu_root = CPU_ROOT if cpu_root is None else pathlib.Path(cpu_root)
        self.msr_root = MSR_ROOT if msr_root is None else pathlib.Path(msr_root)
        self._reader = reader
        self.all_samples: list[dict[str, int]] = []
        self.lock = threading.Lock()
        self.current: dict | None = None
        self.pending: dict | None = None
        self.accepted: dict | None = None
        self.boundary_seen = False
        self._prev_msr: dict[str, tuple[int, int]] | None = None
        self.interval_samples = 0
        self.stop_evt = threading.Event()
        self.thread = threading.Thread(target=self._run, daemon=True)
        if source is None:
            source = self._detect_source(tsc_khz)
        if source not in ("aperf_mperf", "scaling_cur_freq"):
            raise ValueError(f"unknown frequency source {source!r}")
        self.source = source
        if self.source == "aperf_mperf":
            self.tsc_khz = int(tsc_khz) if tsc_khz is not None else detect_tsc_khz(self.cpus, self.cpu_root)
            if not self.tsc_khz:
                raise ValueError("APERF/MPERF source requires a readable TSC frequency")
        else:
            self.tsc_khz = None

    def _msr_sample(self) -> dict[str, tuple[int, int]]:
        if self._reader is not None:
            raw = self._reader(self.cpus) or {}
        else:
            raw = {
                str(c): (_read_msr(c, MSR_APERF, self.msr_root), _read_msr(c, MSR_MPERF, self.msr_root))
                for c in self.cpus
            }
        return {str(k): (int(v[0]), int(v[1])) for k, v in raw.items()}

    def _detect_source(self, tsc_khz: int | None) -> str:
        tsc = tsc_khz if tsc_khz is not None else detect_tsc_khz(self.cpus, self.cpu_root)
        if tsc:
            try:
                snap = self._msr_sample()
                if all(str(c) in snap for c in self.cpus):
                    return "aperf_mperf"
            except OSError:
                pass
        return "scaling_cur_freq"

    def _prime_aperf(self) -> None:
        try:
            self._prev_msr = self._msr_sample()
        except OSError:
            self._prev_msr = None

    def sample_once(self) -> dict[str, int]:
        """Take one sample; called by the background thread and by fixed-input tests."""
        with self.lock:
            if self.source == "aperf_mperf":
                if self._prev_msr is None:
                    self._prime_aperf()
                    return {}
                try:
                    cur = self._msr_sample()
                except OSError:
                    return {}
                prev = self._prev_msr
                self._prev_msr = cur
                freqs = aperf_mperf_freq_khz(prev, cur, int(self.tsc_khz), self.cpus)
            else:
                if self._reader is not None:
                    freqs = {str(k): int(v) for k, v in (self._reader(self.cpus) or {}).items()}
                else:
                    freqs = read_freq_khz(self.cpus, self.cpu_root)
            if not freqs:
                return {}
            self.all_samples.append(freqs)
            if self.current is not None:
                self.current["ticks"].append(freqs)
            return freqs

    def _run(self) -> None:
        while not self.stop_evt.is_set():
            self.sample_once()
            self.stop_evt.wait(self.interval)

    def begin_attempt(self, injected_khz: list[int] | None = None) -> None:
        with self.lock:
            self.boundary_seen = True
            self.current = {"ticks": [], "injected_khz": list(injected_khz or [])}
            # Start APERF/MPERF deltas at the boundary, never across the preceding gap.
            if self.source == "aperf_mperf":
                self._prime_aperf()

    def end_attempt(self) -> None:
        with self.lock:
            self.pending = self.current
            self.current = None

    def accept_attempt(self) -> None:
        with self.lock:
            self.accepted = self.pending
            self.pending = None

    def discard_attempt(self) -> None:
        with self.lock:
            self.pending = None

    def __enter__(self):
        self.t0 = time.monotonic()
        if self.source == "aperf_mperf":
            self._prime_aperf()
        self.thread.start()
        return self

    def __exit__(self, *exc):
        self.stop_evt.set()
        self.thread.join(timeout=2)
        self.wall_s = time.monotonic() - self.t0

    def stats(self) -> dict:
        wall = getattr(self, "wall_s", round(time.monotonic() - getattr(self, "t0", time.monotonic()), 3))
        if self.boundary_seen:
            attempt = self.accepted or {"ticks": [], "injected_khz": []}
            ticks = attempt["ticks"]
            injected = attempt.get("injected_khz", [])
        else:
            ticks = self.all_samples
            injected = []
        active_vals: list[int] = []
        idle_vals: list[int] = []
        for tick in ticks:
            for val in tick.values():
                # scaling_cur_freq at the idle P-state is an idle artifact; APERF/MPERF
                # effective readings are already active-time measurements.
                if self.source == "scaling_cur_freq" and val == IDLE_FREQ_KHZ:
                    idle_vals.append(val)
                else:
                    active_vals.append(int(val))
        for val in injected:
            if val == IDLE_FREQ_KHZ:
                idle_vals.append(int(val))
            else:
                active_vals.append(int(val))
        if not active_vals:
            verdict = "UNMEASURED"
        elif min(active_vals) < FREQ_THRESHOLD_KHZ:
            verdict = "FAIL"
        else:
            verdict = "PASS"
        base = {
            "freq_source": self.source,
            "freq_tsc_khz": self.tsc_khz,
            "freq_samples": len(ticks),
            "active_samples": len(active_vals),
            "idle_samples": len(idle_vals),
            "freq_threshold_khz": FREQ_THRESHOLD_KHZ,
            "freq_verdict": verdict,
            "freq_floor_ok": verdict == "PASS",
            "freq_active_samples_khz": active_vals,
            "wall_s": round(wall, 3),
        }
        if not active_vals:
            return {**base, "mhz_min": None, "mhz_median": None, "mhz_max": None}
        return {
            **base,
            "mhz_min": round(min(active_vals) / 1000.0, 3),
            "mhz_median": round(statistics.median(active_vals) / 1000.0, 3),
            "mhz_max": round(max(active_vals) / 1000.0, 3),
        }


def _serve_boundary(sock: socket.socket, fs: FreqSampler, injected_khz: list[int] | None) -> None:
    buf = b""
    try:
        while True:
            data = sock.recv(4096)
            if not data:
                break
            buf += data
            while b"\n" in buf:
                raw, buf = buf.split(b"\n", 1)
                marker = raw.decode("utf-8", "replace").strip()
                if marker == "start":
                    fs.begin_attempt(injected_khz)
                elif marker == "stop":
                    fs.end_attempt()
                elif marker == "accept":
                    fs.accept_attempt()
                elif marker == "discard":
                    fs.discard_attempt()
                sock.sendall(b"ok\n")
    except OSError:
        pass
    finally:
        try:
            sock.close()
        except OSError:
            pass


def placement_fields(placement: str, cpus_l: list[int], rc: int) -> dict:
    """The row columns that keep `allocated` rows apart from the earlier `declared` ones.

    pinned.sh's in-step guard runs the command only if the step's Cpus_allowed_list equals the requested
    set (b1 has no unpinned fallback), so that set is the effective one for a successful cell.
    """
    return {"placement": placement,
            "cpus_effective": ",".join(str(c) for c in sorted(set(cpus_l))) if rc == 0 else ""}


def run_guarded(cmd: list[str], cpus: str, log: pathlib.Path, *, profile: str, env_extra: dict[str, str] | None = None,
                harness: pathlib.Path | None = None, pinned_csv: pathlib.Path | None = None,
                injected_khz: list[int] | None = None,
                observer_spec: str | None = None) -> tuple[int, dict]:
    """Run cmd through pinned.sh, attributing MHz samples only to its accepted cell."""
    cpus_l = parse_cpus(cpus)
    threads = len(cpus_l)
    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
    # Resolve before the observer affinity is set, so a refusal leaves this process untouched.
    env["PINNED_PLACEMENT"] = resolve_placement(harness or ROOT, profile, env)
    # Keep the orchestrator off the measured L3 domain when the profile has an observer row.
    if observer_spec is None:
        observer_spec = OBSERVER.get(threads)
    obs = parse_cpus(observer_spec) if observer_spec else None
    set_affinity(obs)
    env.setdefault("PINNED_RETRIES", "3")
    env.setdefault("PINNED_WAIT", "30")
    env.setdefault("PINNED_EVIDENCE_DIR", str(log.parent / "failed-evidence"))
    if pinned_csv is not None:
        env["PINNED_CSV"] = str(pinned_csv)
    pinned = (harness or pathlib.Path(__file__).resolve().parents[2]) / "benchmarks/scripts/pinned.sh"
    args = ["bash", str(pinned), cpus, "--", *cmd]
    child_sock, parent_sock = socket.socketpair()
    env["PINNED_BOUNDARY_FD"] = str(child_sock.fileno())
    with FreqSampler(cpus_l) as fs:
        proc = subprocess.Popen(args, env=env, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, pass_fds=(child_sock.fileno(),))
        child_sock.close()
        boundary_thread = threading.Thread(target=_serve_boundary,
                                           args=(parent_sock, fs, injected_khz), daemon=True)
        boundary_thread.start()
        stdout, stderr = proc.communicate()
        boundary_thread.join(timeout=2)
        meta = fs.stats()
    meta.update({"nproc": nproc_now(), "cpus": cpus, "cmd": " ".join(shlex.quote(x) for x in cmd),
                 "rc": proc.returncode, "wall_s": round(meta["wall_s"], 3),
                 **placement_fields(env["PINNED_PLACEMENT"], cpus_l, proc.returncode)})
    log.write_text("=== cmd ===\n" + meta["cmd"] + "\n=== rc ===\n" + str(proc.returncode) +
                   "\n=== stdout ===\n" + stdout + "\n=== stderr ===\n" + stderr)
    set_affinity(None)
    return proc.returncode, meta


def _cell_row_fields(meta: dict) -> dict:
    return {
        "placement": meta.get("placement", ""),
        "cpus_effective": meta.get("cpus_effective", ""),
        "mhz_min": meta.get("mhz_min"),
        "mhz_median": meta.get("mhz_median"),
        "mhz_max": meta.get("mhz_max"),
        "freq_source": meta.get("freq_source"),
        "freq_samples": meta.get("freq_samples", 0),
        "active_samples": meta.get("active_samples", 0),
        "idle_samples": meta.get("idle_samples", 0),
        "freq_threshold_khz": meta.get("freq_threshold_khz", FREQ_THRESHOLD_KHZ),
        "freq_verdict": meta.get("freq_verdict", "UNMEASURED"),
    }


def row_placement(row: dict) -> str:
    """Placement of a saved row or cell; records from before p62.5 carry none and were `declared`."""
    return row.get("placement") or "declared"


def require_single_placement(cells_by_placement: dict[str, set[str]]) -> None:
    """Refuse a summary input that mixes placements: no median or verdict may span launch modes."""
    if len(cells_by_placement) > 1:
        detail = "; ".join(f"{p}: {', '.join(sorted(c))}" for p, c in sorted(cells_by_placement.items()))
        raise SystemExit(f"ERROR: mixed placement in summary input, not comparable ({detail})")


class CellStore:
    def __init__(self, out: pathlib.Path):
        self.dir = out / "cells"
        self.dir.mkdir(parents=True, exist_ok=True)

    def _path(self, cell_id: str) -> pathlib.Path:
        safe = re.sub(r"[^A-Za-z0-9_.-]", "_", cell_id)
        return self.dir / f"{safe}.json"

    def load(self, cell_id: str) -> dict | None:
        path = self._path(cell_id)
        if not path.exists():
            return None
        try:
            data = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError):
            return None
        # Normalize in memory only; the saved file stays as recorded.
        for record in [data.get("meta"), *data.get("rows", [])]:
            if record is not None:
                record["placement"] = row_placement(record)
        return data

    def save(self, cell_id: str, meta: dict, rows: list[dict]) -> None:
        write_json(self._path(cell_id), {"cell_id": cell_id, "meta": meta, "rows": rows})

    def write_manifest(self, extra: dict | None = None) -> pathlib.Path:
        """Persist every cell's frequency samples/min/median/verdict as out/manifest.json."""
        cells: dict[str, dict] = {}
        for path in sorted(self.dir.glob("*.json")):
            try:
                data = json.loads(path.read_text())
            except (OSError, json.JSONDecodeError):
                continue
            cell_id = data.get("cell_id", path.stem)
            meta = data.get("meta", {})
            cells[cell_id] = {
                "placement": row_placement(meta),
                "cpus_effective": meta.get("cpus_effective", ""),
                "mhz_min": meta.get("mhz_min"),
                "mhz_median": meta.get("mhz_median"),
                "mhz_max": meta.get("mhz_max"),
                "freq_source": meta.get("freq_source"),
                "freq_tsc_khz": meta.get("freq_tsc_khz"),
                "freq_samples": meta.get("freq_samples", 0),
                "active_samples": meta.get("active_samples", 0),
                "idle_samples": meta.get("idle_samples", 0),
                "freq_threshold_khz": meta.get("freq_threshold_khz", FREQ_THRESHOLD_KHZ),
                "freq_verdict": meta.get("freq_verdict", "UNMEASURED"),
                "freq_active_samples_khz": meta.get("freq_active_samples_khz", []),
                "repo_rev": meta.get("repo_rev"),
                "harness_rev": meta.get("harness_rev"),
                "rows": len(data.get("rows", [])),
            }
        payload = {"schema": "p100-measure-manifest/1", **(extra or {}), "cells": cells}
        path = self.dir.parent / "manifest.json"
        write_json(path, payload)
        return path

    def summary(self, cell_id: str, meta: dict, state: str) -> None:
        print(
            "cell={} state={} mhz_min={} mhz_median={} mhz_max={} freq_samples={} "
            "active_samples={} idle_samples={} threshold_khz={} verdict={}".format(
                cell_id, state, meta.get("mhz_min"), meta.get("mhz_median"),
                meta.get("mhz_max"), meta.get("freq_samples", 0),
                meta.get("active_samples", 0), meta.get("idle_samples", 0),
                meta.get("freq_threshold_khz", FREQ_THRESHOLD_KHZ),
                meta.get("freq_verdict", "UNMEASURED")),
            flush=True)


def _cell_gate(store: CellStore, cell_id: str, only_fail: bool) -> tuple[bool, dict | None, list[dict]]:
    """Return (should_run, saved_meta, saved_rows) under resume/--only-fail."""
    if not only_fail:
        return True, None, []
    saved = store.load(cell_id)
    if saved is None:
        return True, None, []
    meta = saved.get("meta", {})
    rows = saved.get("rows", [])
    if meta.get("freq_verdict") == "PASS":
        return False, meta, rows
    return True, meta, rows


LLT281_PARAM_FLAGS = (("n", "--n"), ("bs", "--bs"), ("reps", "--reps"),
                      ("warmup", "--warmup"))


def _saved_llt281_params(meta: dict) -> dict[str, str]:
    """Timing parameters recorded in a saved cell (metadata or its command line)."""
    saved = {key: str(meta[key]) for key, _ in LLT281_PARAM_FLAGS
             if meta.get(key) is not None}
    cmd = meta.get("cmd")
    if cmd:
        try:
            parts = shlex.split(cmd)
        except ValueError:
            parts = []
        for key, flag in LLT281_PARAM_FLAGS:
            if key not in saved and flag in parts:
                idx = parts.index(flag)
                if idx + 1 < len(parts):
                    saved[key] = parts[idx + 1]
    return saved


def _require_saved_cell_params(cell_id: str, meta: dict, expected: dict[str, str]) -> None:
    saved = _saved_llt281_params(meta)
    for key, value in expected.items():
        if key in saved and saved[key] != str(value):
            raise SystemExit(
                f"refusing to reuse saved cell {cell_id}: recorded {key}={saved[key]!r} "
                f"!= current {key}={str(value)!r}"
            )


def _require_saved_cell_provenance(cell_id: str, meta: dict, rows: list[dict],
                                   repo_rev: str, harness_rev: str) -> None:
    """Fail closed unless every recorded revision matches both current revisions.

    The match is exact: a README-only harness commit changes HEAD and rejects reuse.
    A dirty revision is refused because its suffix does not identify the edit.
    """
    if repo_rev.endswith("-dirty") or harness_rev.endswith("-dirty"):
        raise SystemExit(
            f"refusing to reuse saved cell {cell_id}: dirty revision "
            f"repo_rev={repo_rev!r} harness_rev={harness_rev!r}"
        )
    for field, expected in (("repo_rev", repo_rev), ("harness_rev", harness_rev)):
        recorded = []
        if meta.get(field) is not None:
            recorded.append(meta[field])
        recorded.extend(row.get(field) for row in rows)
        if not recorded:
            raise SystemExit(
                f"refusing to reuse saved cell {cell_id}: no recorded {field} "
                f"(current {expected!r})"
            )
        for value in recorded:
            if value != expected:
                raise SystemExit(
                    f"refusing to reuse saved cell {cell_id}: recorded {field}={value!r} "
                    f"!= current {expected!r}"
                )


def write_rows_csv(path: pathlib.Path, rows: list[dict]) -> None:
    if not rows:
        return
    keys: list[str] = []
    for row in rows:
        for k in row.keys():
            if k not in keys:
                keys.append(k)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def shell_source(var_file: pathlib.Path, names: list[str]) -> dict[str, str]:
    script = f"set -a; source {shlex.quote(str(var_file))}; " + "; ".join(
        f"printf '%s\\t%s\\n' {n} \"${{{n}:-}}\"" for n in names)
    out = subprocess.check_output(["bash", "-c", script], text=True)
    res = {}
    for line in out.splitlines():
        k, _, v = line.partition("\t")
        res[k] = v
    return res


def write_json(path: pathlib.Path, obj) -> None:
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n")


def build_fbench(harness: pathlib.Path, repo: pathlib.Path, upstream: pathlib.Path,
                 out_dir: pathlib.Path, profile: str, vendor: str = "openblas") -> pathlib.Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    env_file = out_dir / "build.env"
    env = os.environ.copy()
    env["BENCH_VENDOR"] = vendor
    env["CARGO_BUILD_JOBS"] = str(nproc_now())
    # Default to the from-source OpenBLAS arm (DYNAMIC_ARCH=1, LAPACKE linked).
    # An operator can still name a threaded system library explicitly.
    if vendor == "openblas" and env.get("P100_OPENBLAS_SYSTEM"):
        env["FBENCH_OPENBLAS_SYSTEM"] = env["P100_OPENBLAS_SYSTEM"]
    cmd = [str(harness / "scripts/build_for_faer_rev.sh"), "--checkout", str(repo),
           "--upstream", str(upstream), "--vendor", vendor, "--out", str(env_file),
           "--bin", "fbench", "--target-profile", profile]
    profile_cpus, _ = load_profile_thread_rows(profile)
    build_cpus = parse_cpus(profile_cpus[min(profile_cpus)])
    with FreqSampler(build_cpus) as fs:
        proc = subprocess.run(cmd, env=env, text=True, capture_output=True)
    meta = fs.stats()
    (out_dir / "build.log").write_text(proc.stdout + "\n=== stderr ===\n" + proc.stderr)
    if proc.returncode != 0:
        raise SystemExit(f"fbench build failed rc={proc.returncode}; see {out_dir/'build.log'}")
    vals = shell_source(env_file, ["BIN_DIR", "FAER_FORK_REV", "FAER_UPSTREAM_REV",
                                   "BUILD_TARGET_CPU", "BUILD_ENV"])
    write_json(out_dir / "build.json", {**vals, "build_mhz": meta,
                                        "nproc": nproc_now()})
    return pathlib.Path(vals["BIN_DIR"]) / "fbench"


def cmd_colmat_fbench(a) -> int:
    harness = pathlib.Path(a.harness).resolve()
    repo = pathlib.Path(a.repo).resolve()
    upstream = pathlib.Path(a.upstream).resolve()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    only_fail = bool(a.only_fail or a.resume)
    order = getattr(a, "order", None)
    env_extra = {"FBENCH_ORDER": order} if order else None
    store = CellStore(out)
    threads_list = [int(x) for x in a.threads.split(",")]
    profile_cpus, profile_obs = load_profile_thread_rows(a.profile)
    print(f"colmat-fbench repo={repo} out={out} threads={threads_list} only_fail={only_fail}", flush=True)
    binp = build_fbench(harness, repo, upstream, out / "build", a.profile, a.vendor)
    rev = shell_source(out / "build/build.env", ["FAER_FORK_REV"])["FAER_FORK_REV"]
    rows: list[dict] = []
    for t in threads_list:
        cpus = a.cpus_override or profile_cpus[t]
        obs_spec = profile_obs.get(t)
        # verify the same grid before timing
        vid = f"verify-t{t}"
        run, saved_meta, _ = _cell_gate(store, vid, only_fail)
        if not run:
            store.summary(vid, saved_meta, "skip")
            if saved_meta.get("rc", 0) != 0:
                raise SystemExit(f"verify marked failed t={t}; see {out}/{vid}.log")
        else:
            vcmd = [str(binp), "verify", "--threads", str(t), "--n", a.shapes,
                    "--dtype", a.dtypes, "--family", a.families, "--regime", a.regime,
                    "--rows", a.rows]
            rc, meta = run_guarded(vcmd, cpus, out / f"verify-t{t}.log", profile=a.profile, env_extra=env_extra,
                                   harness=harness, observer_spec=obs_spec)
            store.save(vid, meta, [])
            store.summary(vid, meta, "run")
            if rc != 0:
                raise SystemExit(f"verify failed t={t} rc={rc}; see {out}/verify-t{t}.log")
        for rep in range(1, a.repeats + 1):
            cid = f"fbench-t{t}-r{rep}"
            run, saved_meta, saved_rows = _cell_gate(store, cid, only_fail)
            if not run:
                store.summary(cid, saved_meta, "skip")
                rows.extend(saved_rows)
                continue
            csv_path = out / f"raw-t{t}-r{rep}.csv"
            if csv_path.exists():
                csv_path.unlink()
            cmd = [str(binp), "run", "--threads", str(t), "--n", a.shapes,
                   "--dtype", a.dtypes, "--family", a.families, "--regime", a.regime,
                   "--rows", a.rows, "--reps", str(a.reps), "--prime-ms", str(a.prime_ms),
                   "--statistic", "median", "--csv", str(csv_path)]
            rc, meta = run_guarded(cmd, cpus, out / f"run-t{t}-r{rep}.log", profile=a.profile, env_extra=env_extra,
                                   harness=harness, pinned_csv=csv_path, observer_spec=obs_spec)
            write_json(out / f"run-t{t}-r{rep}.json", meta)
            if rc != 0 or not csv_path.exists():
                raise SystemExit(f"run failed t={t} rep={rep} rc={rc}")
            cell_rows: list[dict] = []
            with csv_path.open(newline="") as f:
                for row in csv.DictReader(f):
                    row.update({
                        "repo_rev": rev, "cell_id": cid,
                        "threads_req": t, "cpus": cpus, "repeat": rep,
                        "nproc": meta["nproc"], "run_wall_s": meta["wall_s"],
                        "pin": meta["cpus"], "governor": "performance", "boost": "0",
                        **_cell_row_fields(meta),
                    })
                    cell_rows.append(row)
            store.save(cid, meta, cell_rows)
            store.summary(cid, meta, "run")
            rows.extend(cell_rows)
    write_rows_csv(out / "rows.csv", rows)
    store.write_manifest({"job": "colmat-fbench", "repo_rev": rev})
    fails = [r for r in rows if r.get("freq_verdict") == "FAIL"]
    unmeasured = [r for r in rows if r.get("freq_verdict") == "UNMEASURED"]
    print(f"done rows={len(rows)} fail_rows={len(fails)} unmeasured_rows={len(unmeasured)}", flush=True)
    return 0


def cmd_colmat_llt_281(a) -> int:
    repo = pathlib.Path(a.repo).resolve()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    only_fail = bool(a.only_fail or a.resume)
    order = getattr(a, "order", None)
    env_extra = {"FBENCH_ORDER": order} if order else None
    store = CellStore(out)
    profile_cpus, profile_obs = load_profile_thread_rows(a.profile)
    env = os.environ.copy()
    env["CARGO_BUILD_JOBS"] = str(nproc_now())
    for var in LLT281_BUILD_ENV_SCRUB:
        env.pop(var, None)
    build_log = out / "build.log"
    quiet_waited = 0.0
    quiet_load = None

    def wait_quiet() -> None:
        nonlocal quiet_waited, quiet_load
        remaining = max(0.0, QUIET_HOST_MAX_WAIT_S - quiet_waited)
        now = time.monotonic()
        # Count only waiting time; build and measurement time do not consume the budget.
        load, waited = _wait_quiet_host(max_wait_s=remaining, started=now - quiet_waited)
        quiet_load = load
        quiet_waited += waited

    try:
        wait_quiet()  # top of the cell, before any build
        with FreqSampler(parse_cpus(profile_cpus[min(int(x) for x in a.threads.split(","))])) as fs:
            proc = subprocess.run(["cargo", "build", "--release", "-p", "colmat",
                                   "--features", "bench-internals", "--example", "llt_route_bench"],
                                  cwd=repo, env=env, text=True, capture_output=True)
        bmeta = fs.stats()
        build_log.write_text(proc.stdout + "\n=== stderr ===\n" + proc.stderr)
        if proc.returncode != 0:
            raise SystemExit(f"llt_route_bench build failed rc={proc.returncode}")
        wait_quiet()  # after the build, even when cargo is a no-op
        rev = _git_rev(repo)
        harness_rev = _git_rev(ROOT)
        print(f"llt_route_bench rev-first: harness={harness_rev} colmat={rev}", flush=True)
        binp = repo / "target/release/examples/llt_route_bench"
        rows = []
        for t in [int(x) for x in a.threads.split(",")]:
            cpus = profile_cpus[t]
            obs_spec = profile_obs.get(t)
            for kind, extra in [("check", []), ("route", ["--reps", str(a.reps), "--warmup", str(a.warmup),
                                                          "--n", a.n, "--bs", a.bs])]:
                cid = f"llt-{kind}-t{t}"
                run, saved_meta, saved_rows = _cell_gate(store, cid, only_fail)
                if not run:
                    _require_saved_cell_provenance(cid, saved_meta or {}, saved_rows,
                                                   rev, harness_rev)
                    if kind == "route":
                        _require_saved_cell_params(cid, saved_meta or {}, {
                            "n": a.n, "bs": a.bs,
                            "reps": str(a.reps), "warmup": str(a.warmup),
                        })
                    store.summary(cid, saved_meta, "skip")
                    if kind == "route":
                        rows.extend(saved_rows)
                    continue
                wait_quiet()  # top of the executable cell
                cmd = [str(binp), kind, str(t), *extra]
                log = out / f"{kind}-t{t}.log"
                rc, meta = run_guarded(cmd, cpus, log, profile=a.profile, observer_spec=obs_spec)
                meta = {**meta, "repo_rev": rev, "harness_rev": harness_rev}
                if kind == "route":
                    meta.update({"n": a.n, "bs": a.bs,
                                 "reps": str(a.reps), "warmup": str(a.warmup)})
                write_json(out / f"{kind}-t{t}.json", meta)
                if rc != 0:
                    raise SystemExit(f"llt_route_bench {kind} t={t} failed rc={rc}")
                cell_rows: list[dict] = []
                if kind == "route":
                    text = log.read_text()
                    for line in text.splitlines():
                        if not line.startswith("route "):
                            continue
                        d = {"repo_rev": rev, "harness_rev": harness_rev, "cell_id": cid, "line": line,
                             "threads_req": t, "cpus": cpus, "nproc": meta["nproc"],
                             "run_wall_s": meta["wall_s"], "governor": "performance", "boost": "0",
                             **_cell_row_fields(meta)}
                        for k, v in re.findall(r"(\w+)=([^\s]+)", line):
                            d[f"f_{k}"] = v
                        cell_rows.append(d)
                store.save(cid, meta, cell_rows)
                store.summary(cid, meta, "run")
                rows.extend(cell_rows)
    finally:
        if quiet_load is not None:
            print(f"quiet-host wait: loadavg_1m={quiet_load:.2f} after {quiet_waited:.0f}s", flush=True)
    write_json(out / "rows.json", {"rev": rev, "harness_rev": harness_rev, "build": bmeta, "rows": rows})
    write_rows_csv(out / "rows.csv", rows)
    store.write_manifest({"job": "colmat-llt-281", "repo_rev": rev, "harness_rev": harness_rev})
    fails = [r for r in rows if r.get("freq_verdict") == "FAIL"]
    unmeasured = [r for r in rows if r.get("freq_verdict") == "UNMEASURED"]
    print(f"done rows={len(rows)} fail_rows={len(fails)} unmeasured_rows={len(unmeasured)}", flush=True)
    return 0


TCONTRACT_CASES = '''fn cases() -> Vec<Case> {
    let mut v = Vec::new();
    for &chi in &[16usize, 32, 64] {
        v.push(Case {
            class: "mps_env",
            params: format!("chi={chi}"),
            a: vec![chi, chi],
            la: ids("ab"),
            b: vec![chi, 2, chi],
            lb: ids("asc"),
            d: vec![chi, 2, chi],
            ld: ids("bsc"),
        });
    }
    for &chi in &[16usize, 32, 64] {
        v.push(Case {
            class: "mps_site",
            params: format!("chi={chi}"),
            a: vec![chi, 2, chi],
            la: ids("bsc"),
            b: vec![chi, 2, chi],
            lb: ids("bsd"),
            d: vec![chi, chi],
            ld: ids("cd"),
        });
    }
    v
}
'''


def cmd_tcontract_159(a) -> int:
    repo = pathlib.Path(a.repo).resolve()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    # Keep the disposable measurement checkout at the pinned HEAD before patching.
    subprocess.run(["git", "-C", str(repo), "checkout", "--",
                    "experiments/faer-limit-sweep"], check=True)
    exp = repo / "experiments/faer-limit-sweep"
    main_rs = exp / "src/main.rs"
    orig = main_rs.read_text()
    start = orig.index("fn cases() -> Vec<Case> {")
    end = orig.index("// ---------------------------------------------------------------------------\n// Shapes, data, oracle")
    patched = orig[:start] + TCONTRACT_CASES + "\n" + orig[end:]
    patched = patched.replace("""            dispatch::<f32>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );
            dispatch::<f64>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );
            dispatch::<C32>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );
            dispatch::<C64>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );""", """            dispatch::<f64>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );
            dispatch::<C64>(
                case, mode, threads, exec, arms, reps, prime_ms, timing, rows, checks,
            );""")
    # The experiment predates the threadteam Pool / &mut Exec API (tcontract 0.22).
    patched = patched.replace("exec: &Exec<'_>,", "exec: &mut Exec<'_>,")
    patched = patched.replace("""    if threads == 1 {
        let exec = Exec::serial();
        run_all(
            &cases,
            threads,
            &exec,
            &arms,
            reps,
            prime_ms,
            timing,
            &mut rows,
            &mut checks,
        );
    } else {
        let tp = rayon::ThreadPoolBuilder::new()
            .num_threads(threads)
            .build()
            .expect("the host pool builds");
        assert_eq!(tp.current_num_threads(), threads, "pool width");
        let pool = Pool::borrow(&tp);
        let exec = Exec::rayon(&pool);
        assert_eq!(exec.budget(), threads, "exec budget");
        run_all(
            &cases,
            threads,
            &exec,
            &arms,
            reps,
            prime_ms,
            timing,
            &mut rows,
            &mut checks,
        );
    }""", """    if threads == 1 {
        let mut exec = Exec::serial();
        run_all(
            &cases,
            threads,
            &mut exec,
            &arms,
            reps,
            prime_ms,
            timing,
            &mut rows,
            &mut checks,
        );
    } else {
        let tp = threadteam::Pool::builder()
            .threads(threads)
            .build()
            .expect("the host pool builds");
        assert_eq!(tp.width().get(), threads, "pool width");
        let pool = Pool::borrow(&tp);
        let mut exec = Exec::new(&pool, threads).expect("the exec builds");
        assert_eq!(exec.budget(), threads, "exec budget");
        run_all(
            &cases,
            threads,
            &mut exec,
            &arms,
            reps,
            prime_ms,
            timing,
            &mut rows,
            &mut checks,
        );
    }""")
    if patched == orig:
        raise SystemExit("tcontract patch did not change main.rs")
    main_rs.write_text(patched)
    cargo_toml = exp / "Cargo.toml"
    ct = cargo_toml.read_text()
    ct = ct.replace('rayon = "1.10"', 'threadteam = "0.6"')
    ct = ct.replace('strided-view = { git = "https://github.com/tensor4all/strided-rs.git", rev = "12ff2de906f4d894a4329f7dbf195b0f874f846e", version = "=0.4.6" }',
                    'strided-view = "0.18.0"')
    cargo_toml.write_text(ct)
    lock = exp / "Cargo.lock"
    if lock.exists():
        lock.unlink()
    diff = subprocess.run(["git", "-C", str(repo), "diff"], text=True, capture_output=True).stdout
    (out / "tcontract-filter.patch").write_text(diff)
    env = os.environ.copy()
    env["CARGO_BUILD_JOBS"] = str(nproc_now())
    env["RUSTFLAGS"] = "-C target-cpu=native"
    env["CARGO_TARGET_DIR"] = str(repo / "target-p100")
    proc = subprocess.run(["cargo", "build", "--release", "--manifest-path",
                           str(repo / "experiments/faer-limit-sweep/Cargo.toml")],
                          env=env, text=True, capture_output=True)
    (out / "build.log").write_text(proc.stdout + "\n=== stderr ===\n" + proc.stderr)
    if proc.returncode != 0:
        raise SystemExit(f"tcontract experiment build failed rc={proc.returncode}")
    rev = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    binp = repo / "target-p100/release/faer-limit-sweep"
    rows = []
    only_fail = bool(a.only_fail or a.resume)
    order = getattr(a, "order", None)
    env_extra = {"FBENCH_ORDER": order} if order else None
    store = CellStore(out)
    profile_cpus, profile_obs = load_profile_thread_rows(a.profile)
    unsets = ["RAYON_NUM_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS",
              "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"]
    for s in range(1, a.sessions + 1):
        for t in [int(x) for x in a.threads.split(",")]:
            cid = f"tcontract-s{s}-t{t}"
            run, saved_meta, saved_rows = _cell_gate(store, cid, only_fail)
            if not run:
                store.summary(cid, saved_meta, "skip")
                rows.extend(saved_rows)
                continue
            cpus = profile_cpus[t]
            obs_spec = profile_obs.get(t)
            csvp = out / f"raw-s{s}-t{t}.csv"
            if csvp.exists():
                csvp.unlink()
            cmd = [str(binp), "--threads", str(t), "--arms", "default,packed,faer_forced",
                   "--reps", str(a.reps), "--prime-ms", str(a.prime_ms), "--csv", str(csvp)]
            # Unset ambient thread variables: the binary asserts any value that parses != threads.
            old = {k: os.environ.pop(k, None) for k in unsets}
            try:
                rc, meta = run_guarded(cmd, cpus, out / f"run-s{s}-t{t}.log", profile=a.profile, pinned_csv=csvp,
                                       observer_spec=obs_spec)
            finally:
                for k, v in old.items():
                    if v is not None:
                        os.environ[k] = v
            write_json(out / f"run-s{s}-t{t}.json", meta)
            if rc != 0 or not csvp.exists():
                raise SystemExit(f"tcontract run session={s} t={t} rc={rc}")
            cell_rows: list[dict] = []
            with csvp.open(newline="") as f:
                for row in csv.DictReader(f):
                    row.update({"repo_rev": rev, "cell_id": cid, "threads_req": t, "cpus": cpus,
                                "session": s, "nproc": meta["nproc"],
                                "run_wall_s": meta["wall_s"],
                                "governor": "performance", "boost": "0",
                                **_cell_row_fields(meta)})
                    cell_rows.append(row)
            store.save(cid, meta, cell_rows)
            store.summary(cid, meta, "run")
            rows.extend(cell_rows)
    write_rows_csv(out / "rows.csv", rows)
    store.write_manifest({"job": "tcontract-159", "repo_rev": rev})
    fails = [r for r in rows if r.get("freq_verdict") == "FAIL"]
    unmeasured = [r for r in rows if r.get("freq_verdict") == "UNMEASURED"]
    print(f"done rows={len(rows)} fail_rows={len(fails)} unmeasured_rows={len(unmeasured)}", flush=True)
    return 0


def cmd_dryrun(a) -> int:
    """Slurm dry run: prove per-cell MHz attribution, idle exclusion, FAIL + rerun."""
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    store = CellStore(out)
    threads = [int(x) for x in a.threads.split(",")]
    profile_cpus, profile_obs = load_profile_thread_rows(a.profile)
    t = threads[0]
    cpus = profile_cpus[t]
    obs_spec = profile_obs.get(t)
    busy = [sys.executable, "-c",
            "import time\nend=time.monotonic()+{dur}\n"
            "while time.monotonic()<end:\n    pass\n".format(dur=a.duration)]
    specs = [
        ("dry-cell-good", []),
        ("dry-cell-idle-artifact", [IDLE_FREQ_KHZ, IDLE_FREQ_KHZ]),
        ("dry-cell-degraded", [IDLE_FREQ_KHZ, 2_400_000]),
    ]

    def run_cell(cid: str, injected: list[int]) -> dict:
        rc, meta = run_guarded(busy, cpus, out / f"{cid}.log", profile=a.profile, injected_khz=injected,
                               observer_spec=obs_spec)
        if rc != 0:
            raise SystemExit(f"dryrun cell {cid} command failed rc={rc}")
        row = {"cell_id": cid, "cpus": cpus, "nproc": meta["nproc"],
               "wall_s": meta["wall_s"], "rc": rc, **_cell_row_fields(meta)}
        store.save(cid, meta, [row])
        store.summary(cid, meta, "run")
        return meta

    print(f"dryrun phase=first cells={[c[0] for c in specs]} threads={t} cpus={cpus}", flush=True)
    first: dict[str, dict] = {}
    for cid, injected in specs:
        first[cid] = run_cell(cid, injected)
    failed = [cid for cid in first if first[cid]["freq_verdict"] == "FAIL"]
    print(f"dryrun first pass failed={failed}", flush=True)
    if "dry-cell-degraded" not in failed:
        raise SystemExit("dryrun invariant failed: injected degraded cell did not FAIL")
    if first["dry-cell-idle-artifact"].get("idle_samples", 0) < 1:
        raise SystemExit("dryrun invariant failed: idle artifact samples not counted")
    if first["dry-cell-idle-artifact"]["freq_verdict"] != "PASS":
        raise SystemExit("dryrun invariant failed: idle artifact cell was not PASS")

    selected = []
    for cid, _ in specs:
        saved = store.load(cid) or {}
        if saved.get("meta", {}).get("freq_verdict") != "PASS":
            selected.append(cid)
    print(f"dryrun phase=only-fail selected={selected}", flush=True)
    for cid in selected:
        # Rerun the failed cell without the synthetic degradation injection.
        run_cell(cid, [])

    final_rows = []
    for cid, _ in specs:
        saved = store.load(cid) or {}
        final_rows.extend(saved.get("rows", []))
    write_rows_csv(out / "rows.csv", final_rows)
    store.write_manifest({"job": "dryrun"})
    verdicts = {r["cell_id"]: (r.get("idle_samples"), r.get("freq_verdict")) for r in final_rows}
    print(f"dryrun done rows={len(final_rows)} cells={verdicts}", flush=True)
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("colmat-fbench")
    f.add_argument("--harness", required=True)
    f.add_argument("--repo", required=True)
    f.add_argument("--upstream", required=True)
    f.add_argument("--out", required=True)
    f.add_argument("--profile", default=DEFAULT_PROFILE)
    f.add_argument("--vendor", default="openblas")
    f.add_argument("--threads", default="1,4,8,16")
    f.add_argument("--cpus-override", default=None,
                   help="CPU list to use instead of the profile's. Under `declared` placement the command is "
                        "pinned to it; under `allocated` it only changes the mask the step is expected to have "
                        "(Slurm still chooses the binding, and a mismatch is rejected)")
    f.add_argument("--families", required=True)
    f.add_argument("--shapes", required=True)
    f.add_argument("--dtypes", default="f64,c64")
    f.add_argument("--order", choices=["f", "c", "both"], default=None)
    f.add_argument("--rows", default="colmat,faer,lapack-openblas")
    f.add_argument("--regime", default="p100")
    f.add_argument("--repeats", type=int, default=3)
    f.add_argument("--reps", type=int, default=5)
    f.add_argument("--prime-ms", type=int, default=250)
    f.add_argument("--resume", action="store_true", help="skip PASS cells in --out/cells, rerun FAIL/missing")
    f.add_argument("--only-fail", action="store_true", help="rerun only FAIL cells recorded under --out/cells")
    f.set_defaults(func=cmd_colmat_fbench)

    l = sub.add_parser("colmat-llt-281")
    l.add_argument("--repo", required=True)
    l.add_argument("--out", required=True)
    l.add_argument("--profile", default=DEFAULT_PROFILE)
    l.add_argument("--threads", default="1,4,8,16")
    l.add_argument("--n", default="512,1024,2048")
    l.add_argument("--bs", default="32,64")
    l.add_argument("--reps", type=int, default=15)
    l.add_argument("--warmup", type=int, default=3)
    l.add_argument("--resume", action="store_true", help="skip PASS cells in --out/cells, rerun FAIL/missing")
    l.add_argument("--only-fail", action="store_true", help="rerun only FAIL cells recorded under --out/cells")
    l.set_defaults(func=cmd_colmat_llt_281)

    t = sub.add_parser("tcontract-159")
    t.add_argument("--repo", required=True)
    t.add_argument("--out", required=True)
    t.add_argument("--profile", default=DEFAULT_PROFILE)
    t.add_argument("--threads", default="1,4,8,16")
    t.add_argument("--sessions", type=int, default=3)
    t.add_argument("--reps", type=int, default=5)
    t.add_argument("--prime-ms", type=int, default=500)
    t.add_argument("--resume", action="store_true", help="skip PASS cells in --out/cells, rerun FAIL/missing")
    t.add_argument("--only-fail", action="store_true", help="rerun only FAIL cells recorded under --out/cells")
    t.set_defaults(func=cmd_tcontract_159)

    d = sub.add_parser("dryrun")
    d.add_argument("--out", required=True)
    d.add_argument("--profile", default=DEFAULT_PROFILE)
    d.add_argument("--threads", default="1")
    d.add_argument("--duration", type=float, default=4.0)
    d.set_defaults(func=cmd_dryrun)

    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())

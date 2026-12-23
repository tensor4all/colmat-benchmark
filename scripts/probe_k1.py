#!/usr/bin/env python3
"""K1 register-tile microkernel producer (colmat-benchmark#268).

Expands `benchmarks/probes/K1-register-tile.yaml`, runs the `fbench` binary
`probe_k1` one outer set at a time in the grid's interleaving order, and writes
`colmat-probe/1` JSONL records.  Each record is one kernel tile at one cache
residency (`l1`, `l2`, `cstream`, `ccold`), timed as a single microkernel call
on pre-packed A and B; the FLOP per core cycle comes from the cycle counter (or
the documented add-chain fallback when perf refuses it).

The binary selects AVX-512F or AVX2+FMA kernels of `t4a-private-gemm-x86` at
run time.  The build is the ordinary locked default-target build: no
`-C target-cpu` and no per-ISA rebuild.

Usage:
    python3 scripts/probe_k1.py --dry-run
    python3 scripts/probe_k1.py --out target/probes/K1-register-tile/<stamp>
    python3 scripts/probe_k1.py --validate target/probes/K1-register-tile/<stamp>
"""
from __future__ import annotations

import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
import pathlib
import platform
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from evo2_placement import resolve_placement  # noqa: E402
import probe_grid  # noqa: E402
import probe_record  # noqa: E402
import tune_sweep  # noqa: E402

DEFAULT_GRID = ROOT / "benchmarks" / "probes" / "K1-register-tile.yaml"
NATIVE_TARGET_RE = re.compile(r"target-cpu\s*=\s*native\b|target-cpu\s+native\b", re.I)


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _git(root: pathlib.Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def _rustc_version() -> str:
    exe = shutil.which("rustc")
    if exe is None:
        try:
            exe = str(pathlib.Path.home() / ".cargo" / "bin" / "rustc")
        except (OSError, KeyError):
            exe = None
    if not exe or not pathlib.Path(exe).exists():
        return "unknown"
    return subprocess.run([exe, "-V"], check=True, capture_output=True, text=True).stdout.strip()


def _cargo_exe() -> str:
    exe = shutil.which("cargo")
    if exe:
        return exe
    cand = pathlib.Path.home() / ".cargo" / "bin" / "cargo"
    if cand.exists():
        return str(cand)
    raise SystemExit("ERROR: cargo not found on PATH or in ~/.cargo/bin")


def _kernel_crate_info(root: pathlib.Path) -> dict[str, Any]:
    lock = (root / "Cargo.lock").read_text(encoding="utf-8")
    for block in lock.split("\n\n"):
        if 'name = "t4a-private-gemm-x86"' in block:
            def field(key: str) -> str | None:
                for line in block.splitlines():
                    if line.startswith(f"{key} = "):
                        return line.split("=", 1)[1].strip().strip('"')
                return None

            return {
                "name": "t4a-private-gemm-x86",
                "crate": "private_gemm_x86",
                "version": field("version"),
                "source": field("source"),
                "checksum": field("checksum"),
            }
    raise SystemExit("ERROR: t4a-private-gemm-x86 is not in Cargo.lock")


def _cpu_model() -> str:
    try:
        for line in pathlib.Path("/proc/cpuinfo").read_text(encoding="utf-8").splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or platform.machine()


def _detect_isa() -> str:
    machine = platform.machine().lower()
    if machine in ("x86_64", "amd64"):
        flags: set[str] = set()
        try:
            for line in pathlib.Path("/proc/cpuinfo").read_text(encoding="utf-8").splitlines():
                if line.startswith("flags"):
                    flags = set(line.split(":", 1)[1].split())
                    break
        except OSError:
            pass
        parts = ["x86_64"]
        for feat in ("avx512f", "avx2", "fma"):
            if feat in flags:
                parts.append(feat)
        return "+".join(parts)
    if machine in ("aarch64", "arm64"):
        return "aarch64+neon"
    return machine


def _sysfs(path: str) -> str | None:
    try:
        return pathlib.Path(path).read_text(encoding="utf-8").strip()
    except OSError:
        return None


def _first_cpu(cpu_list: str | None) -> int | None:
    if not cpu_list:
        return None
    try:
        return int(cpu_list.split(",", 1)[0].split("-", 1)[0])
    except ValueError:
        return None


def _parse_cpu_list(cpu_list: str | None) -> list[int]:
    out: list[int] = []
    for part in (cpu_list or "").split(","):
        part = part.strip()
        if not part:
            continue
        lo, _, hi = part.partition("-")
        try:
            start = int(lo)
            end = int(hi) if hi else start
        except ValueError:
            continue
        out.extend(range(start, end + 1))
    return out


def _parse_observer_cpus(value: Any) -> list[int]:
    # The normalized plan can already contain CPU IDs rather than a CPU-list string.
    if isinstance(value, list) and all(type(cpu) is int and cpu >= 0 for cpu in value):
        return value
    if isinstance(value, str) and re.fullmatch(r"[0-9]+(?:-[0-9]+)?(?:,[0-9]+(?:-[0-9]+)?)*", value):
        for part in value.split(","):
            lo, dash, hi = part.partition("-")
            if dash and int(lo) > int(hi):
                break
        else:
            return _parse_cpu_list(value)
    raise ValueError(f"invalid frequency observer CPU list: {value!r}")


def _fmt_cpus(cpus: list[int]) -> str:
    out: list[str] = []
    vals = sorted(set(cpus))
    i = 0
    while i < len(vals):
        j = i
        while j + 1 < len(vals) and vals[j + 1] == vals[j] + 1:
            j += 1
        out.append(str(vals[i]) if i == j else f"{vals[i]}-{vals[j]}")
        i = j + 1
    return ",".join(out)


def _read_allowed_cpus() -> list[int]:
    try:
        for line in pathlib.Path("/proc/self/status").read_text(encoding="utf-8").splitlines():
            if line.startswith("Cpus_allowed_list:"):
                return sorted(_parse_cpu_list(line.split(":", 1)[1].strip()))
    except OSError:
        pass
    return []


def _numa_node(cpu: int) -> str:
    for path in sorted(pathlib.Path("/sys/devices/system/node").glob("node[0-9]*/cpulist")):
        try:
            cpus = _parse_cpu_list(path.read_text(encoding="utf-8").strip())
        except OSError:
            continue
        if cpu in cpus:
            return path.parent.name.removeprefix("node")
    return "0"


def _cache_bytes(cpu: int, level: int) -> int | None:
    for index in range(8):
        base = f"/sys/devices/system/cpu/cpu{cpu}/cache/index{index}"
        lv = _sysfs(f"{base}/level")
        if lv is None:
            break
        ty = _sysfs(f"{base}/type") or ""
        if lv == str(level) and ty != "Instruction":
            size = _sysfs(f"{base}/size") or ""
            if size.endswith("K"):
                return int(size[:-1]) * 1024
            if size.endswith("M"):
                return int(size[:-1]) * 1024 * 1024
            if size.isdigit():
                return int(size)
    return None


def _residency_skip_reason(cell: dict[str, Any], candidate: dict[str, Any], l1d: int) -> str | None:
    """Refuse a (shape k, residency) pair whose declared depth does not match the residency."""
    res = str(candidate.get("residency") or candidate["knob_value"])
    m, n, k = int(cell["m"]), int(cell["n"]), int(cell["k"])
    elem = {"f64": 8, "f32": 4, "c64": 16}.get(str(cell["dtype"]), 8)
    if res == "l1":
        want = max(4, (((l1d // 2) // max(1, (m + n) * elem)) // 4) * 4)
        if k != want:
            return (
                f"shape k={k} is not the l1 depth {want} for dtype={cell['dtype']} "
                f"tile={m}x{n} on L1d={l1d}"
            )
        return None
    if res in ("l2", "cstream", "ccold"):
        if k != 512:
            return f"residency {res} requires kc=512, got k={k}"
        return None
    return f"unsupported residency {res!r}"


def collect_context(
    *,
    root: pathlib.Path = ROOT,
    grid: dict[str, Any],
    plan: dict[str, Any],
    binary: pathlib.Path,
    profile_name: str,
) -> dict[str, Any]:
    """Collect the provenance and gate evidence carried by every record."""
    harness_rev = _git(root, "rev-parse", "HEAD")
    dirty = bool(_git(root, "status", "--porcelain", "--untracked-files=no"))
    if dirty:
        raise SystemExit(
            "ERROR: harness worktree is dirty; commit the producer before recording native probe records"
        )
    pin_path = root / "pins" / "colmat.rev"
    colmat_rev = tune_sweep.read_pin_rev(pin_path)
    isa = _detect_isa()
    model = _cpu_model()
    host_class = probe_record.derive_host_class(isa=isa, host={"model": model}, profile=profile_name)
    if not host_class:
        raise SystemExit("ERROR: cannot derive a canonical host_class for this host")

    cpu_sets = plan.get("cpu_sets") or {}
    width_key = str(sorted(int(k) for k in cpu_sets)[0]) if cpu_sets else "1"
    cs = cpu_sets.get(width_key, {}) if cpu_sets else {}
    measured = cs.get("measured") if isinstance(cs, dict) else None
    cpu = _first_cpu(measured) or 0
    l3_domain = _sysfs(
        f"/sys/devices/system/cpu/cpu{cpu}/cache/index3/shared_cpu_list"
    ) or (profile_name and "unknown") or None
    placement = {
        "mode": plan.get("placement") or "declared",
        "cpus": measured,
        "l3_domain": l3_domain,
        "node": _numa_node(cpu),
    }
    if placement["mode"] not in ("declared", "allocated"):
        placement["mode"] = "declared"

    freq_info = plan.get("frequency") or {}
    observer_cpus = ((freq_info.get("observers") or {}).get(width_key) or {}).get("cpus")
    slurm_job_id = os.environ.get("SLURM_JOB_ID")
    return {
        "host_class": host_class,
        "isa": isa,
        "cpu_model": model,
        "placement": placement,
        "slurm_job_id": slurm_job_id,
        # Filled by run_inner from active-core samples taken during the measurement;
        # never fabricated from a capability value or a pre-run snapshot.
        "freq_active_peak_min_khz": None,
        "freq_active_core_ok": False,
        "min_freq_khz": freq_info.get("min_freq_khz"),
        "frequency_observer_cpus": observer_cpus,
        "revisions": {
            "colmat": colmat_rev,
            "harness": harness_rev,
            "colmat_dirty": False,
            "harness_dirty": False,
        },
        "toolchain": {
            "rustc": _rustc_version(),
            "target_cpu": "default",
            "target_features": "default",
        },
        "binary_sha256": sha256_file(binary),
        "kernel_crate": _kernel_crate_info(root),
        "revisions_note": (
            "revisions.colmat is pins/colmat.rev (the colmat 0.35.0 tag linked by the "
            "harness) as campaign context; the measured kernels are kernel_crate from "
            "Cargo.lock"
        ),
    }


def build_binary(root: pathlib.Path = ROOT) -> pathlib.Path:
    """Build `probe_k1` with the default target; refuse a native target-cpu flag."""
    env = dict(os.environ)
    for var in ("RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS"):
        val = env.get(var, "")
        if NATIVE_TARGET_RE.search(val.replace("\x1f", " ")):
            raise SystemExit(
                f"ERROR: {var} names target-cpu=native; K1 must use runtime ISA dispatch, not a native build"
            )
        env.pop(var, None)
    # Cargo takes the first rustflags source that is set, even if empty.
    # The encoded env var outranks target-specific env/config and build.rustflags.
    env["CARGO_ENCODED_RUSTFLAGS"] = ""
    cargo = _cargo_exe()
    env["PATH"] = str(pathlib.Path(cargo).parent) + os.pathsep + env.get("PATH", "")
    subprocess.run(
        [cargo, "build", "--release", "-p", "fbench", "--bin", "probe_k1", "--locked"],
        cwd=root,
        env=env,
        check=True,
    )
    binary = root / "target" / "release" / "probe_k1"
    if not binary.exists():
        raise SystemExit(f"ERROR: cargo build succeeded but {binary} does not exist")
    return binary


def _quantiles(xs: list[float]) -> tuple[float, float, float]:
    q1 = probe_record._quantile(xs, 0.25)
    med = probe_record._quantile(xs, 0.5)
    q3 = probe_record._quantile(xs, 0.75)
    return q1, med, q3


def build_probe_record(
    *,
    grid: dict[str, Any],
    cell: dict[str, Any],
    candidate: dict[str, Any],
    raw_sets: dict[int, dict[str, Any]],
    context: dict[str, Any],
) -> dict[str, Any]:
    """Turn the per-set raw measurements of one (cell, candidate) into a `colmat-probe/1` record."""
    if not raw_sets:
        raise ValueError("no raw measurement sets")
    reps = sorted(raw_sets)
    raws = [raw_sets[r] for r in reps]
    first = raws[0]
    for raw in raws[1:]:
        for key in ("kernel", "isa", "kc", "ldc", "table", "cycles_source"):
            if raw.get(key) != first.get(key):
                raise ValueError(f"raw sets disagree on {key}: {first.get(key)!r} vs {raw.get(key)!r}")

    ns_by_rep = {r: [float(x) for x in raw_sets[r]["ns_samples"]] for r in reps}
    timing = probe_record.summarize_timing(
        ns_by_rep, order=grid["repetitions"]["interleave"]
    )

    fpc_samples: list[float] | None = []
    for raw in raws:
        fs = raw.get("fpc_samples")
        if fs is None or raw.get("perf_reject"):
            fpc_samples = None
            break
        fpc_samples.extend(float(x) for x in fs)
    if fpc_samples is not None:
        fq1, fmed, fq3 = _quantiles(fpc_samples)
        flop_per_cycle: dict[str, float] | None = {
            "q1": fq1,
            "median": fmed,
            "q3": fq3,
        }
    else:
        flop_per_cycle = None

    dtype = cell["dtype"]
    m, n, k = cell["m"], cell["n"], cell["k"]
    mr = int(first["mr"])
    ldc = int(first["ldc"])
    placement = dict(context["placement"])
    rec: dict[str, Any] = {
        "schema": probe_record.SCHEMA_PROBE,
        "class": grid["class"],
        "probe": grid["probe"],
        "knob": grid["knob"],
        "knob_value": candidate["knob_value"],
        "candidate": candidate["name"],
        "held_fixed": {
            **grid["held_fixed"],
            "dtype": dtype,
            "order": "packed",
            "ld_pad": 0,
            "kc": first["kc"],
        },
        "primitive": cell["primitive"],
        "driver": None,
        "dtype": dtype,
        "m": m,
        "n": n,
        "k": k,
        "row_stride": 1,
        "col_stride": ldc,
        "strides": {
            "a": [1, mr],
            "b": [n, 1],
            "c": [1, ldc],
        },
        "layout_class": "packed",
        "flags": {
            "order": "packed",
            "ld_pad": 0,
            "isa": first["isa"],
            "kernel_table": first["table"],
        },
        "width_requested": cell["width_requested"],
        "width_effective": candidate.get(
            "width_effective", cell.get("width_effective", cell["width_requested"])
        ),
        "placement": placement,
        "host_class": context["host_class"],
        "isa": context["isa"],
        "kernel": first["kernel"],
        "kernel_isa": first["isa"],
        "kernel_table": first["table"],
        "slurm_job_id": context.get("slurm_job_id"),
        "freq_active_peak_min_khz": context.get("freq_active_peak_min_khz"),
        "freq_active_core_ok": context.get("freq_active_core_ok"),
        "status": "ok",
        "failed_cells": [],
        "revisions": context["revisions"],
        "toolchain": context["toolchain"],
        "binary_sha256": context["binary_sha256"],
        "timing": timing,
        "counters": None,
        "residual": None,
        "kc": first["kc"],
        "mr": mr,
        "rows": int(first.get("rows", mr)),
        "a_panels": int(first["a_panels"]),
        "c_tiles": int(first["c_tiles"]),
        "ldc": ldc,
        "flops_per_call": float(first["flops_per_call"]),
        "flop_per_cycle": flop_per_cycle,
        "fpc_samples": fpc_samples,
        "cycles_source": first["cycles_source"],
        "cycle_measurements_by_set": [
            {
                "set": rep,
                "cycles_source": raw["cycles_source"],
                "clock_ghz_pre": raw.get("ghz_pre"),
                "clock_ghz_post": raw.get("ghz_post"),
            }
            for rep, raw in zip(reps, raws, strict=True)
        ],
        "kernel_crate": context.get("kernel_crate"),
        "revisions_note": context.get("revisions_note"),
    }
    return rec


def validate_records(records: list[dict[str, Any]], grid: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for idx, rec in enumerate(records, 1):
        for e in probe_record.validate_probe_record(rec, strict_binary_sha256=True):
            errors.append(f"record {idx}: {e}")
        for e in probe_grid.check_record_against_grid(rec, grid):
            errors.append(f"record {idx}: {e}")
    return errors


def _run_binary(
    binary: pathlib.Path,
    *,
    dtype: str,
    m: int,
    n: int,
    kc: int,
    residency: str,
    samples: int,
    sample_ms: int,
    prime_ms: int,
) -> tuple[int, dict[str, Any] | None, str, str]:
    cmd = [
        str(binary),
        "--dtype", dtype,
        "--m", str(m),
        "--n", str(n),
        "--kc", str(kc),
        "--residency", residency,
        "--samples", str(samples),
        "--sample-ms", str(sample_ms),
        "--prime-ms", str(prime_ms),
        "--isa", "auto",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    stdout = proc.stdout.strip()
    stderr = proc.stderr.strip()
    if proc.returncode != 0:
        return proc.returncode, None, stderr, stdout
    lines = [ln for ln in stdout.splitlines() if ln.strip()]
    if not lines:
        return 1, None, "probe_k1 produced no JSON output", stdout
    try:
        raw = json.loads(lines[-1])
    except json.JSONDecodeError as exc:
        return 1, None, f"probe_k1 output is not JSON: {exc}: {lines[-1][:200]}", stdout
    return 0, raw, stderr, stdout


def _write_failure(
    attempt_dir: pathlib.Path,
    *,
    context: dict[str, Any],
    skipped: list[dict[str, Any]],
    failure: dict[str, Any],
    freq_samples: list[dict[str, Any]] | None = None,
    freq_stats: dict[str, Any] | None = None,
) -> None:
    (attempt_dir / "failure.json").write_text(
        json.dumps(
            {
                "status": "failed",
                "failure": failure,
                "skipped": skipped,
                "frequency_stats": freq_stats,
                "context": context,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    if freq_samples is not None:
        (attempt_dir / "frequency.json").write_text(
            json.dumps(freq_samples, indent=2) + "\n", encoding="utf-8"
        )


def run_inner(
    *,
    grid_path: pathlib.Path,
    grid: dict[str, Any],
    cells: list[dict[str, Any]],
    binary: pathlib.Path,
    out_dir: pathlib.Path,
    context: dict[str, Any],
) -> int:
    sets = int(grid["repetitions"]["sets"])
    samples = int(grid["repetitions"]["samples"])
    prime_ms = int(grid["repetitions"]["prime_ms"])
    sample_ms = int(grid["repetitions"]["min_sample_ms"])
    interleave = grid["repetitions"]["interleave"]

    out_dir.mkdir(parents=True, exist_ok=True)
    attempts_root = out_dir / "attempts"
    attempts_root.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    attempt_dir = pathlib.Path(tempfile.mkdtemp(prefix=f"{stamp}-{os.getpid()}-", dir=attempts_root))

    skipped: list[dict[str, Any]] = []
    placement = context.get("placement") or {}
    allowed = _read_allowed_cpus()
    planned = sorted(_parse_cpu_list(placement.get("cpus")))
    if placement.get("mode") in ("declared", "allocated"):
        if not allowed:
            _write_failure(
                attempt_dir, context=context, skipped=skipped,
                failure={"kind": "affinity", "reason": "cannot read Cpus_allowed_list"},
            )
            print("ERROR: cannot read Cpus_allowed_list from /proc/self/status", file=sys.stderr)
            return 1
        if planned and allowed != planned:
            _write_failure(
                attempt_dir, context=context, skipped=skipped,
                failure={
                    "kind": "affinity",
                    "planned": planned,
                    "observed": allowed,
                },
            )
            print(
                f"ERROR: measured process affinity {_fmt_cpus(allowed)} != planned {_fmt_cpus(planned)}",
                file=sys.stderr,
            )
            return 1
        context["placement"]["cpus"] = _fmt_cpus(allowed)
        cpu = allowed[0]
        context["placement"]["node"] = _numa_node(cpu)
    else:
        cpu = _first_cpu(placement.get("cpus")) or 0
    l1d = _cache_bytes(cpu, 1) or (48 << 10)

    sampler = None
    frequency_mod = None
    if context.get("freq_active_peak_min_khz") is None:
        from campaign_toolkit import frequency as frequency_mod  # noqa: F811

        measured_cpus = allowed or _parse_cpu_list(context["placement"].get("cpus"))
        try:
            observer = _parse_observer_cpus(context.get("frequency_observer_cpus"))
        except ValueError as exc:
            _write_failure(
                attempt_dir, context=context, skipped=skipped,
                failure={"kind": "frequency_preflight", "reason": str(exc)},
            )
            print(f"ERROR: {exc}", file=sys.stderr)
            return 1
        if not measured_cpus or not observer:
            _write_failure(
                attempt_dir, context=context, skipped=skipped,
                failure={
                    "kind": "frequency_preflight",
                    "reason": "no measured CPUs or no observer CPUs for frequency sampling",
                },
            )
            print(
                "ERROR: no observer CPUs are available to sample active-core frequency",
                file=sys.stderr,
            )
            return 1
        sampler = frequency_mod.Sampler(
            cpus=measured_cpus, observer=observer, interval=0.5
        ).start()
        if sampler.pin_error:
            sampler.stop()
            _write_failure(
                attempt_dir, context=context, skipped=skipped,
                failure={
                    "kind": "frequency_sampler_pin",
                    "reason": sampler.pin_error,
                    "observer": observer,
                },
            )
            print(
                f"ERROR: frequency sampler could not pin to observer CPUs {observer}: {sampler.pin_error}",
                file=sys.stderr,
            )
            return 1

    pending: list[tuple[dict[str, Any], dict[str, Any], dict[int, dict[str, Any]]]] = []
    raw_path = attempt_dir / "raw.jsonl"
    try:
        for cell in cells:
            candidates = cell["candidates"]
            active: list[dict[str, Any]] = []
            for cand in candidates:
                reason = _residency_skip_reason(cell, cand, l1d)
                if reason:
                    skipped.append({
                        "dtype": cell["dtype"], "m": cell["m"], "n": cell["n"],
                        "k": cell["k"], "candidate": cand["name"], "reason": reason,
                    })
                    continue
                active.append(cand)
            if not active:
                continue
            raw_by_cand: dict[str, dict[int, dict[str, Any]]] = {c["name"]: {} for c in active}
            unsupported: set[str] = set()
            for rep in range(sets):
                ordered = tune_sweep.candidate_order_for_rep(active, rep, interleave=interleave)
                for cand in ordered:
                    if cand["name"] in unsupported:
                        continue
                    residency = str(cand.get("residency") or cand["knob_value"])
                    rc, raw, stderr, stdout = _run_binary(
                        binary,
                        dtype=cell["dtype"],
                        m=int(cell["m"]),
                        n=int(cell["n"]),
                        kc=int(cell["k"]),
                        residency=residency,
                        samples=samples,
                        sample_ms=sample_ms,
                        prime_ms=prime_ms,
                    )
                    if rc == 3:
                        unsupported.add(cand["name"])
                        if rep == 0:
                            skipped.append({
                                "dtype": cell["dtype"], "m": cell["m"], "n": cell["n"],
                                "k": cell["k"], "candidate": cand["name"], "reason": stderr,
                            })
                        continue
                    if rc != 0 or raw is None:
                        reason = stderr or "probe_k1 produced no JSON output"
                        _write_failure(
                            attempt_dir, context=context, skipped=skipped,
                            failure={
                                "kind": "binary_failed",
                                "dtype": cell["dtype"], "m": cell["m"], "n": cell["n"],
                                "k": cell["k"], "candidate": cand["name"], "set": rep,
                                "exit": rc, "stdout": stdout, "stderr": stderr,
                            },
                        )
                        print(
                            f"ERROR: probe_k1 failed for dtype={cell['dtype']} m={cell['m']} n={cell['n']} "
                            f"k={cell['k']} residency={residency} set={rep} (exit {rc}): {reason}",
                            file=sys.stderr,
                        )
                        return 1
                    with open(raw_path, "a", encoding="utf-8") as fh:
                        fh.write(json.dumps({
                            "dtype": cell["dtype"], "m": cell["m"], "n": cell["n"],
                            "k": cell["k"], "candidate": cand["name"], "set": rep,
                            "raw": raw,
                        }, sort_keys=True) + "\n")
                    raw_by_cand[cand["name"]][rep] = raw

            for cand in active:
                raws = raw_by_cand[cand["name"]]
                if not raws:
                    continue  # no kernel for this ISA/host; declared but not executable here
                if len(raws) != sets:
                    reason = f"candidate {cand['name']} completed {len(raws)}/{sets} sets"
                    _write_failure(
                        attempt_dir, context=context, skipped=skipped,
                        failure={"kind": "incomplete_sets", "reason": reason},
                    )
                    print(f"ERROR: {reason}", file=sys.stderr)
                    return 1
                pending.append((cell, cand, raws))
    finally:
        if sampler is not None:
            sampler.stop()

    freq_samples = None
    freq_stats = None
    if sampler is not None and frequency_mod is not None:
        freq_samples = sampler.samples
        freq_stats = frequency_mod.summarise(freq_samples)
        fk = freq_stats.get("freq_khz")
        min_freq = context.get("min_freq_khz")
        if fk and fk.get("min") is not None:
            context["freq_active_peak_min_khz"] = fk["min"]
            context["freq_active_core_ok"] = bool(
                min_freq is None or float(fk["min"]) >= float(min_freq)
            )
        else:
            context["freq_active_peak_min_khz"] = None
            context["freq_active_core_ok"] = False

    records = [
        build_probe_record(
            grid=grid,
            cell=cell,
            candidate=cand,
            raw_sets=raws,
            context=context,
        )
        for cell, cand, raws in pending
    ]
    rec_path = attempt_dir / "records.jsonl"
    with open(rec_path, "w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, sort_keys=True) + "\n")
    if freq_samples is not None:
        (attempt_dir / "frequency.json").write_text(
            json.dumps(freq_samples, indent=2) + "\n", encoding="utf-8"
        )
    if not records:
        manifest = {
            "schema": "colmat-k1-run/1",
            "status": "failed",
            "reason": "no records measured (all declared candidates were skipped)",
            "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
            "grid_path": str(grid_path),
            "grid_id": grid["id"],
            "grid_sha256": sha256_file(grid_path),
            "records": 0,
            "skipped": skipped,
            "frequency_stats": freq_stats,
            "context": context,
        }
        (attempt_dir / "manifest.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
        )
        print("ERROR: no K1 records measured; refusing to publish an empty run", file=sys.stderr)
        return 1

    errors = validate_records(records, grid)
    if errors:
        (attempt_dir / "validation_errors.json").write_text(
            json.dumps(errors, indent=2) + "\n", encoding="utf-8"
        )
        manifest = {
            "schema": "colmat-k1-run/1",
            "status": "failed",
            "reason": "record validation failed",
            "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
            "grid_path": str(grid_path),
            "grid_id": grid["id"],
            "grid_sha256": sha256_file(grid_path),
            "records": len(records),
            "skipped": skipped,
            "frequency_stats": freq_stats,
            "context": context,
        }
        (attempt_dir / "manifest.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
        )
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1

    manifest = {
        "schema": "colmat-k1-run/1",
        "status": "ok",
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
        "grid_path": str(grid_path),
        "grid_id": grid["id"],
        "grid_sha256": sha256_file(grid_path),
        "records": len(records),
        "skipped": skipped,
        "frequency_stats": freq_stats,
        "context": context,
    }
    (attempt_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    log_path = os.environ.get("K1_ATTEMPT_LOG")
    if log_path:
        with open(log_path, "a", encoding="utf-8") as fh:
            fh.write(str(attempt_dir) + "\n")
    print(
        f"wrote {len(records)} K1 record(s) to {rec_path} "
        f"(skipped {len(skipped)} candidate(s))"
    )
    return 0


def _attempt_from_log(log_path: pathlib.Path) -> pathlib.Path:
    if not log_path.exists():
        raise SystemExit("ERROR: measurement succeeded but recorded no accepted attempt path")
    lines = [ln.strip() for ln in log_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        raise SystemExit("ERROR: measurement succeeded but recorded no accepted attempt path")
    path = pathlib.Path(lines[-1])
    if not path.is_dir():
        raise SystemExit(f"ERROR: accepted attempt directory {path} does not exist")
    return path


def promote_attempt(out_dir: pathlib.Path, attempt_dir: pathlib.Path) -> pathlib.Path:
    """Publish records only from the exact attempt that the accepted run returned."""
    for name in ("records.jsonl", "manifest.json"):
        src = attempt_dir / name
        if not src.is_file():
            raise SystemExit(f"ERROR: accepted attempt {attempt_dir} has no {name}")
        shutil.copyfile(src, out_dir / name)
    freq = attempt_dir / "frequency.json"
    if freq.is_file():
        shutil.copyfile(freq, out_dir / "frequency.json")
    return attempt_dir


def _expand(grid: dict[str, Any], args: argparse.Namespace) -> list[dict[str, Any]]:
    dtypes = [x.strip() for x in args.dtypes.split(",") if x.strip()] if args.dtypes else None
    groups = [x.strip() for x in args.groups.split(",") if x.strip()] if args.groups else None
    candidates = [x.strip() for x in args.candidates.split(",") if x.strip()] if args.candidates else None
    return probe_grid.expand_probe_cells(
        grid, dtypes=dtypes, groups=groups, candidates=candidates
    )


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--grid", default=str(DEFAULT_GRID), help="declared K1 grid YAML")
    ap.add_argument("--profile", default=None, help="hardware profile override")
    ap.add_argument("--out", default=None, help="output run directory")
    ap.add_argument("--binary", default=None, help=argparse.SUPPRESS)
    ap.add_argument("--dtypes", default=None, help="comma-separated declared dtypes subset")
    ap.add_argument("--groups", default=None, help="comma-separated declared shape groups subset")
    ap.add_argument("--candidates", default=None, help="comma-separated declared candidate subset")
    ap.add_argument("--dry-run", action="store_true", help="validate grid and print the plan")
    ap.add_argument("--validate", default=None, metavar="RUN_DIR", help="validate records in a run directory")
    ap.add_argument("--inner", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--context", default=None, help=argparse.SUPPRESS)
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    grid_path = pathlib.Path(args.grid).resolve()
    grid = probe_grid.load_probe_grid(grid_path)

    if args.validate:
        run_dir = pathlib.Path(args.validate)
        rec_path = run_dir / "records.jsonl" if run_dir.is_dir() else run_dir
        records, load_errors = probe_record.validate_probe_path(rec_path)
        errors = list(load_errors) + validate_records(records, grid)
        if errors:
            for e in errors:
                print(f"FAIL: {e}", file=sys.stderr)
            return 1
        print(f"OK: {len(records)} K1 record(s) match declared grid {grid['id']!r}")
        return 0

    profile_name = args.profile or grid.get("default_profile")
    plan = probe_grid.plan_probe_run(grid, profile_name=profile_name, root=ROOT)
    cells = _expand(grid, args)
    active_widths = sorted({c["width_requested"] for c in cells})

    if args.dry_run:
        print(f"grid: {grid['id']} class={grid['class']} probe={grid['probe']}")
        print(
            f"producer={grid['producer']['status']} entrypoint={grid['producer'].get('entrypoint')} "
            f"profile={plan['profile']} placement={plan['placement']} "
            f"cells={len(cells)} widths={active_widths}"
        )
        dtypes = sorted({c["dtype"] for c in cells})
        cands = sorted({c['name'] for cell in cells for c in cell['candidates']})
        print(f"dtypes={dtypes} candidates={cands}")
        for w in active_widths:
            cs = plan["cpu_sets"][str(w)]
            print(f"  {w}T: cpus={cs['measured']} observer={cs['observer'] or '(none)'} ({cs['source']})")
        return 0

    out_dir = (
        pathlib.Path(args.out).resolve()
        if args.out
        else ROOT / "target" / "probes" / grid["id"] / dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    )
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.inner:
        if args.context:
            context = json.loads(pathlib.Path(args.context).read_text(encoding="utf-8"))
        else:
            raise SystemExit("ERROR: --inner requires --context")
        binary = pathlib.Path(args.binary).resolve() if args.binary else ROOT / "target" / "release" / "probe_k1"
        return run_inner(
            grid_path=grid_path,
            grid=grid,
            cells=cells,
            binary=binary,
            out_dir=out_dir,
            context=context,
        )

    if args.binary:
        raise SystemExit(
            "ERROR: --binary is internal to the pinned worker handoff; "
            "K1 builds the locked probe_k1 binary itself"
        )
    if not os.environ.get("SLURM_JOB_ID"):
        raise SystemExit(
            "ERROR: K1 timing records require a Slurm job id (SLURM_JOB_ID) under the "
            "colmat-probe/1 contract; refusing before building or timing"
        )

    if grid["producer"]["status"] != "wired":
        raise SystemExit(f"ERROR: {grid['id']} is producer-pending: {grid['producer']['needed']}")
    if plan.get("requires_idle_gate", True):
        # The profile decides; a contradicting ambient PINNED_PLACEMENT is refused before the build.
        plan["placement"] = resolve_placement(ROOT, str(plan["profile"]), dict(os.environ))

    lock_path = ROOT / "target" / "campaign.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock_file = open(lock_path, "w")
    try:
        try:
            fcntl.flock(lock_file, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(
                "ERROR: another campaign run holds target/campaign.lock; refusing to build or measure"
            )
        binary = build_binary(ROOT)
        if not binary.exists():
            raise SystemExit(f"ERROR: build succeeded but {binary} does not exist")
        context = collect_context(
            root=ROOT,
            grid=grid,
            plan=plan,
            binary=binary,
            profile_name=str(profile_name),
        )
        context_path = out_dir / ".k1-context.json"
        context_path.write_text(json.dumps(context, sort_keys=True) + "\n", encoding="utf-8")
        log_path = out_dir / f".k1-attempts-{os.getpid()}.log"
        log_path.unlink(missing_ok=True)
        env = dict(os.environ)
        env["K1_ATTEMPT_LOG"] = str(log_path)
        try:
            if not plan.get("requires_idle_gate", True):
                os.environ["K1_ATTEMPT_LOG"] = str(log_path)
                try:
                    rc = run_inner(
                        grid_path=grid_path,
                        grid=grid,
                        cells=cells,
                        binary=binary,
                        out_dir=out_dir,
                        context=context,
                    )
                finally:
                    os.environ.pop("K1_ATTEMPT_LOG", None)
            else:
                cpus = plan["cpu_sets"][str(active_widths[0])]["measured"]
                inner = [
                    sys.executable,
                    str(pathlib.Path(__file__).resolve()),
                    "--inner",
                    "--grid", str(grid_path),
                    "--out", str(out_dir),
                    "--binary", str(binary),
                    "--context", str(context_path),
                ]
                if args.profile:
                    inner += ["--profile", args.profile]
                if args.dtypes:
                    inner += ["--dtypes", args.dtypes]
                if args.groups:
                    inner += ["--groups", args.groups]
                if args.candidates:
                    inner += ["--candidates", args.candidates]
                env["PINNED_PLACEMENT"] = str(plan["placement"])
                proc = subprocess.run(
                    ["bash", str(ROOT / "benchmarks" / "scripts" / "pinned.sh"), cpus, "--", *inner],
                    env=env,
                )
                rc = proc.returncode
            if rc == 0:
                promoted = promote_attempt(out_dir, _attempt_from_log(log_path))
                print(f"promoted {promoted} -> {out_dir}")
            return rc
        finally:
            context_path.unlink(missing_ok=True)
            log_path.unlink(missing_ok=True)
    finally:
        try:
            fcntl.flock(lock_file, fcntl.LOCK_UN)
        finally:
            lock_file.close()


if __name__ == "__main__":
    sys.exit(main())

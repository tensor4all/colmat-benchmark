#!/usr/bin/env python3
"""Quiet-host copy-pattern probe for strided-perm copy-cost constants (strided-rs#599).

Harness only: measures three copy shapes (contiguous, one-element-run, transposing) at
payload sizes below and above 1 MiB on the current host, emitting one JSON object per cell.
The measurement itself (on ohtaka FAT) is a separate step; dry-run values are never
measurements.

Follows the repo's probe-producer conventions (`scripts/probe_b2_stride.py`,
`scripts/probe_runner.py`):
  - one Python producer in `scripts/`, one Rust binary in `fbench/src/bin/`;
  - JSONL one row per cell, with a per-cell attempt file and affinity sidecar;
  - fail-closed quiet-host guard (governor == performance, boost off, scaling_cur_freq readable),
    waived only by `--dry-run`; `--host-root` is test-only and refused unless `--dry-run` or
    `--self-test`;
  - raw data and logs under `~/work/strided-perm-costs-<date>/` (never a worker slot);
  - explicit build target, never `-C target-cpu=native`.

Usage:
  python3 scripts/probe_perm_copy.py --dry-run
  python3 scripts/probe_perm_copy.py --self-test
  python3 scripts/probe_perm_copy.py --sizes-bytes 65536,262144,524288,2097152,8388608,33554432 \
      --reps 11 --target-cpu x86-64-v4
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import threading
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[1]
CPU_SYSFS = pathlib.Path("sys/devices/system/cpu")
RUST_SOURCE = ROOT / "fbench" / "src" / "bin" / "probe_perm_copy.rs"
SCHEMA = "strided-perm-copy-probe/1"
PATTERNS = ("contiguous", "one-element-run", "transpose")
RECORD_MODE_GUARDED = "guarded"
RECORD_MODE_UNRECORDED_CPUFREQ = "unrecorded-cpufreq"
RECORD_MODES = (RECORD_MODE_GUARDED, RECORD_MODE_UNRECORDED_CPUFREQ)
RECORD_MODE_ENV = "PROBE_PERM_COPY_RECORD_MODE"
UNRECORDED_CPUFREQ_TEXT = "unrecorded (boost state unknown)"
DEFAULT_SIZES = (65536, 262144, 524288, 2097152, 8388608, 33554432)
DRY_RUN_SIZES = (4096,)
ELEMENT_BYTES = 8


class ProbeError(RuntimeError):
    """Fail-closed guard, build, correctness or schema error."""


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
            out.extend(range(int(lo_s), int(hi_s) + 1))
        else:
            out.append(int(tok))
    return sorted(set(out))


def _read_text(path: pathlib.Path) -> str | None:
    try:
        text = path.read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError):
        return None
    return text or None


def _read_int(path: pathlib.Path) -> int | None:
    text = _read_text(path)
    if text is None:
        return None
    try:
        return int(text)
    except ValueError:
        return None


def parse_size(raw: str) -> int:
    tok = raw.strip().lower()
    m = re.fullmatch(r"([0-9]+)\s*([kmg]?)i?b?", tok)
    if not m:
        raise ProbeError(f"invalid size {raw!r}; use bytes or a K/M/G suffix")
    n = int(m.group(1))
    mult = {"": 1, "k": 1024, "m": 1024**2, "g": 1024**3}[m.group(2)]
    return n * mult


def parse_sizes(raw: str) -> list[int]:
    sizes = [parse_size(x) for x in raw.split(",") if x.strip()]
    if not sizes:
        raise ProbeError("no payload sizes given")
    for n in sizes:
        if n <= 0 or n % ELEMENT_BYTES != 0:
            raise ProbeError(f"payload size {n} must be a positive multiple of {ELEMENT_BYTES} bytes")
    return sizes


def _online_cpus(host_root: pathlib.Path) -> list[int]:
    base = host_root / CPU_SYSFS
    text = _read_text(base / "online")
    if text:
        try:
            return _parse_cpu_list(text)
        except ValueError:
            return []
    try:
        cpus = sorted(int(p.name[3:]) for p in base.glob("cpu[0-9]*") if p.name[3:].isdigit())
    except OSError:
        cpus = []
    return cpus


def check_guard(
    host_root: pathlib.Path | str = "/",
    *,
    expected_governor: str = "performance",
) -> dict[str, Any]:
    """Fail-closed quiet-host check: governor, boost and scaling_cur_freq readability."""
    root = pathlib.Path(host_root)
    reasons: list[str] = []
    online = _online_cpus(root)
    if not online:
        return {
            "ok": False,
            "reasons": [f"cannot determine online CPUs under {root / CPU_SYSFS}"],
            "governor": None,
            "boost": None,
            "scaling_cur_freq_khz": {},
            "online_cpus": [],
        }

    governors: dict[str, str] = {}
    for cpu in online:
        cpf = root / CPU_SYSFS / f"cpu{cpu}" / "cpufreq"
        gov = _read_text(cpf / "scaling_governor")
        if gov is None:
            reasons.append(f"cpu{cpu}: cannot read scaling_governor")
            continue
        governors[str(cpu)] = gov
        if gov != expected_governor:
            reasons.append(f"cpu{cpu}: scaling_governor={gov!r}, expected {expected_governor!r}")

    # Boost: per-CPU boost if every online CPU exposes it, else whole-host cpufreq/boost,
    # else Intel pstate no_turbo (same resolution order as scripts/probe_b2_stride.py).
    per_cpu_boost = {
        cpu: _read_text(root / CPU_SYSFS / f"cpu{cpu}" / "cpufreq" / "boost")
        for cpu in online
    }
    boost: dict[str, Any]
    if all(v is not None for v in per_cpu_boost.values()):
        bad = [f"cpu{cpu}={v!r}" for cpu, v in per_cpu_boost.items() if v != "0"]
        boost = {"decided_by": "per_cpu", "disabled": not bad, "values": per_cpu_boost}
        if bad:
            reasons.append("boost is ON (per-CPU boost non-zero): " + ", ".join(bad))
    else:
        whole = _read_text(root / CPU_SYSFS / "cpufreq" / "boost")
        if whole is not None:
            boost = {"decided_by": "whole_host", "disabled": whole == "0", "value": whole}
            if whole != "0":
                reasons.append(f"boost is ON (cpufreq/boost={whole!r})")
        else:
            no_turbo = _read_text(root / CPU_SYSFS / "intel_pstate" / "no_turbo")
            if no_turbo is None:
                boost = {"decided_by": None, "disabled": False, "value": None}
                reasons.append(
                    "cannot read boost state (no per-CPU boost, no cpufreq/boost, no intel_pstate/no_turbo)"
                )
            else:
                boost = {"decided_by": "intel_pstate", "disabled": no_turbo == "1", "value": no_turbo}
                if no_turbo != "1":
                    reasons.append(f"boost is ON (intel_pstate/no_turbo={no_turbo!r}, expected '1')")

    cur_freqs: dict[str, int] = {}
    for cpu in online:
        cpf = root / CPU_SYSFS / f"cpu{cpu}" / "cpufreq"
        cur = _read_int(cpf / "scaling_cur_freq")
        if cur is None or cur <= 0:
            reasons.append(f"cpu{cpu}: cannot read positive scaling_cur_freq")
        else:
            cur_freqs[str(cpu)] = cur

    return {
        "ok": not reasons,
        "reasons": reasons,
        "governor": expected_governor if not any("governor" in r for r in reasons) else None,
        "governors": governors,
        "boost": boost,
        "scaling_cur_freq_khz": cur_freqs,
        "online_cpus": online,
    }


def has_cpufreq_sysfs(host_root: pathlib.Path | str = "/") -> bool:
    """True when the host exposes actual cpufreq sysfs controls under ``host_root``.

    An empty whole-host ``cpufreq/`` directory (as on the ohtaka CPU nodes) has no controls
    and is not treated as cpufreq sysfs.
    """
    base = pathlib.Path(host_root) / CPU_SYSFS
    whole = base / "cpufreq"
    if whole.is_dir() and any(whole.iterdir()):
        return True
    if (base / "intel_pstate" / "no_turbo").exists():
        return True
    return any(path.is_dir() and any(path.iterdir()) for path in base.glob("cpu*/cpufreq"))


def resolve_record_mode(explicit: str | None = None) -> str:
    """The recording mode from the flag, else ``RECORD_MODE_ENV``, else the guarded default."""
    raw = explicit if explicit is not None else os.environ.get(RECORD_MODE_ENV)
    mode = (raw or RECORD_MODE_GUARDED).strip()
    if mode not in RECORD_MODES:
        raise ProbeError(
            f"unknown record mode {mode!r}; expected one of {', '.join(RECORD_MODES)}"
        )
    return mode


def cpuinfo_mhz(host_root: pathlib.Path | str = "/") -> dict[str, Any] | None:
    """Sample every ``cpu MHz`` line from ``/proc/cpuinfo`` below ``host_root``."""
    try:
        text = (pathlib.Path(host_root) / "proc" / "cpuinfo").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    values: list[float] = []
    for line in text.splitlines():
        if line.lower().startswith("cpu mhz"):
            try:
                values.append(float(line.split(":", 1)[1].strip()))
            except (IndexError, ValueError):
                continue
    if not values:
        return None
    return {
        "count": len(values),
        "min": min(values),
        "median": round(statistics.median(values), 3),
        "max": max(values),
        "values": values,
    }


def validate_out_dir(out_dir: pathlib.Path | str, *, home: pathlib.Path | None = None) -> pathlib.Path:
    resolved = pathlib.Path(out_dir).expanduser().resolve()
    home_path = (home or pathlib.Path.home()).resolve()
    workers = home_path / "projects" / "workers"
    if resolved == workers or workers in resolved.parents:
        raise ProbeError(
            f"refusing output path {resolved}: inside a worker slot ({workers}); "
            "write raw data to ~/work/strided-perm-costs-<date>/"
        )
    root_resolved = ROOT.resolve()
    if resolved == root_resolved or root_resolved in resolved.parents:
        raise ProbeError(
            f"refusing output path {resolved}: inside the checkout; write to ~/work/strided-perm-costs-<date>/"
        )
    return resolved


def _rustc_path() -> str:
    rustc = shutil.which("rustc")
    if rustc:
        return rustc
    cand = pathlib.Path.home() / ".cargo" / "bin" / "rustc"
    if cand.is_file():
        return str(cand)
    raise ProbeError("rustc not found on PATH or ~/.cargo/bin/rustc")


def _check_no_native(target_cpu: str | None) -> None:
    if isinstance(target_cpu, str) and target_cpu.strip().lower() == "native":
        raise ProbeError("target_cpu='native' is forbidden; pass an explicit target such as x86-64-v3/v4")
    for key in ("RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS"):
        val = os.environ.get(key, "")
        if val and re.search(r"target-cpu[= ]+native\b", val, re.IGNORECASE):
            raise ProbeError(f"{key} contains -C target-cpu=native, forbidden for probe builds")


def _sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_binary(out_dir: pathlib.Path, target_cpu: str | None, binary_override: str | None) -> dict[str, Any]:
    if binary_override:
        bp = pathlib.Path(binary_override).resolve()
        if not bp.is_file():
            raise ProbeError(f"--binary does not exist: {bp}")
        return {
            "path": str(bp),
            "sha256": _sha256(bp),
            "target_cpu": target_cpu or "prebuilt",
            "source": "prebuilt",
        }
    if not RUST_SOURCE.is_file():
        raise ProbeError(f"missing probe source {RUST_SOURCE}")
    build_dir = out_dir / "build"
    build_dir.mkdir(parents=True, exist_ok=True)
    bin_path = build_dir / "probe_perm_copy"
    cmd = [_rustc_path(), "-O", "--edition=2021", str(RUST_SOURCE), "-o", str(bin_path)]
    if target_cpu:
        cmd += ["-C", f"target-cpu={target_cpu}"]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise ProbeError(f"rustc build failed ({' '.join(cmd)}):\n{proc.stderr}")
    return {
        "path": str(bin_path),
        "sha256": _sha256(bin_path),
        "target_cpu": target_cpu or "default",
        "source": "rustc",
        "command": cmd,
    }


def check_transpose_symbol(binary: pathlib.Path) -> dict[str, Any]:
    """Verify the compiled `perm_copy_transpose` symbol does not call memcpy/memmove."""
    symbol = "perm_copy_transpose"
    # GNU/LLVM ELF labels have an address and angle brackets; Apple objdump
    # can emit a bare Mach-O label. Neither branch references nor names with
    # a suffix count as definitions of the target.
    label = re.compile(r"^\s*(?:[0-9a-fA-F]+\s+<([^>]+)>|(\S+)):\s*$")
    found_tool = False
    for tool, options in (
        ("objdump", (f"--disassemble={symbol}",)),
        ("objdump", ()),
        ("llvm-objdump", ()),
    ):
        executable = shutil.which(tool)
        if not executable:
            continue
        found_tool = True
        try:
            proc = subprocess.run(
                [executable, "-d", *options, str(binary)],
                capture_output=True, text=True, errors="replace",
            )
        except OSError:
            continue
        if proc.returncode != 0:
            continue
        in_symbol = False
        body = []
        for line in proc.stdout.splitlines():
            match = label.fullmatch(line)
            if match or line.startswith("Disassembly of section "):
                if in_symbol:
                    break
                in_symbol = bool(match and (match[1] or match[2]) in (symbol, "_" + symbol))
            elif in_symbol and re.match(r"^\s*[0-9a-fA-F]+[:\s]\s*\S", line):
                body.append(line)
        if body:
            calls_memcpy = any(re.search(r"memcpy|memmove", line) for line in body)
            return {
                "checked": True,
                "ok": not calls_memcpy,
                "symbol": symbol,
                "calls_memcpy_or_memmove": calls_memcpy,
                "disassembly_lines": len(body),
            }
    reason = (f"no usable disassembly for {symbol}" if found_tool
              else "neither objdump nor llvm-objdump is available")
    return {"checked": False, "reason": reason, "ok": False}


def rust_self_test(binary: pathlib.Path, *, allow_disassembly_skip: bool = False) -> dict[str, Any]:
    proc = subprocess.run([str(binary), "--self-test"], capture_output=True, text=True)
    if proc.returncode != 0:
        raise ProbeError(f"binary self-test failed (exit {proc.returncode}): {proc.stderr}\n{proc.stdout}")
    try:
        payload = json.loads(proc.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError) as exc:
        raise ProbeError(f"binary self-test emitted invalid JSON: {proc.stdout!r}") from exc
    if not payload.get("ok"):
        raise ProbeError(f"binary self-test did not pass: {payload}")
    payload["binary_sha256"] = _sha256(binary)
    disassembly = payload["disassembly"] = check_transpose_symbol(binary)
    if not disassembly["ok"]:
        if allow_disassembly_skip and not disassembly["checked"]:
            print(f"SKIP transpose anti-memcpy disassembly: {disassembly['reason']}")
        else:
            raise ProbeError(f"transpose anti-memcpy disassembly check failed: {disassembly}")
    return payload


def guard_self_test() -> dict[str, Any]:
    """Exercise the guard against a temporary sysfs fixture (pass and refusal cases)."""
    with tempfile.TemporaryDirectory(prefix="perm-copy-guard-") as td:
        root = pathlib.Path(td)
        base = root / CPU_SYSFS
        (base / "cpufreq").mkdir(parents=True)
        (base / "online").write_text("0-1\n", encoding="utf-8")
        (base / "cpufreq" / "boost").write_text("0\n", encoding="utf-8")
        for cpu in (0, 1):
            cpf = base / f"cpu{cpu}" / "cpufreq"
            cpf.mkdir(parents=True)
            (cpf / "scaling_governor").write_text("performance\n", encoding="utf-8")
            (cpf / "scaling_cur_freq").write_text("3000000\n", encoding="utf-8")
        healthy = check_guard(root)
        assert healthy["ok"], healthy

        (base / "cpufreq" / "boost").write_text("1\n", encoding="utf-8")
        boost_on = check_guard(root)
        assert not boost_on["ok"] and any("boost" in r for r in boost_on["reasons"]), boost_on
        (base / "cpufreq" / "boost").write_text("0\n", encoding="utf-8")

        gov = base / "cpu0" / "cpufreq" / "scaling_governor"
        gov.write_text("powersave\n", encoding="utf-8")
        bad_gov = check_guard(root)
        assert not bad_gov["ok"] and any("governor" in r for r in bad_gov["reasons"]), bad_gov
        gov.write_text("performance\n", encoding="utf-8")

        freq = base / "cpu1" / "cpufreq" / "scaling_cur_freq"
        freq.unlink()
        no_freq = check_guard(root)
        assert not no_freq["ok"] and any("scaling_cur_freq" in r for r in no_freq["reasons"]), no_freq

        non_dry_out = root / "non-dry-out"
        proc = subprocess.run(
            [
                sys.executable,
                str(pathlib.Path(__file__).resolve()),
                "--host-root",
                str(root),
                "--out",
                str(non_dry_out),
            ],
            capture_output=True,
            text=True,
        )
        assert proc.returncode == 2, (proc.returncode, proc.stdout, proc.stderr)
        assert not non_dry_out.exists(), f"non-dry run with --host-root wrote {non_dry_out}"
        assert not list(root.rglob("records.jsonl")), "non-dry run with --host-root wrote records"

    return {
        "ok": True,
        "checked": [
            "guard_pass",
            "boost_on_refused",
            "governor_refused",
            "unreadable_freq_refused",
            "host_root_refused_non_dry",
        ],
    }


def host_kind() -> tuple[str, str, str]:
    model = "unknown"
    flags: set[str] = set()
    try:
        for line in pathlib.Path("/proc/cpuinfo").read_text(encoding="utf-8").splitlines():
            if line.lower().startswith("model name") and model == "unknown":
                model = line.split(":", 1)[1].strip()
            if line.lower().startswith("flags"):
                flags.update(line.split(":", 1)[1].split())
    except OSError:
        pass
    if "avx512f" in flags:
        kind = "avx512"
    elif "avx2" in flags:
        kind = "avx2"
    else:
        kind = "other"
    return kind, model, " ".join(sorted(flags))


def harness_revision() -> tuple[str, bool]:
    try:
        sha = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True, check=True
        ).stdout.strip()
        status = subprocess.run(
            ["git", "-C", str(ROOT), "status", "--porcelain"], capture_output=True, text=True, check=True
        ).stdout
        return sha, bool(status.strip())
    except (OSError, subprocess.CalledProcessError):
        return "unknown", False


def nproc_all() -> int:
    try:
        out = subprocess.run(["nproc", "--all"], capture_output=True, text=True, check=True).stdout.strip()
        return int(out)
    except (OSError, ValueError, subprocess.CalledProcessError):
        return os.cpu_count() or 0


def _freq_read(cpus: list[int], host_root: pathlib.Path) -> dict[str, int]:
    out: dict[str, int] = {}
    for cpu in cpus:
        val = _read_int(host_root / CPU_SYSFS / f"cpu{cpu}" / "cpufreq" / "scaling_cur_freq")
        if val is not None and val > 0:
            out[str(cpu)] = val
    return out


class FreqSampler:
    def __init__(self, cpus: list[int], host_root: pathlib.Path, interval_s: float = 0.005) -> None:
        self.cpus = cpus
        self.host_root = host_root
        self.interval_s = interval_s
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self.samples: list[dict[str, int]] = []

    def _run(self) -> None:
        while not self._stop.is_set():
            s = _freq_read(self.cpus, self.host_root)
            if s:
                self.samples.append(s)
            self._stop.wait(self.interval_s)

    def start(self) -> None:
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=2.0)


def summarize_freq(
    before: dict[str, int], during: list[dict[str, int]], after: dict[str, int]
) -> dict[str, Any]:
    per_cpu_samples: dict[str, list[int]] = {}
    all_vals: list[int] = []
    for d in [before, *during, after]:
        for cpu, val in d.items():
            per_cpu_samples.setdefault(cpu, []).append(val)
            all_vals.append(val)
    return {
        "before_khz": before,
        "after_khz": after,
        "during_sample_count": len(during),
        "median_khz": int(round(statistics.median(all_vals))) if all_vals else None,
        "per_cpu_median_khz": {
            cpu: int(round(statistics.median(vals))) for cpu, vals in sorted(per_cpu_samples.items())
        },
        "min_khz": min(all_vals) if all_vals else None,
        "max_khz": max(all_vals) if all_vals else None,
    }


def default_out_dir(dry_run: bool) -> pathlib.Path:
    date = dt.date.today().strftime("%Y%m%d")
    base = pathlib.Path.home() / "work" / f"strided-perm-costs-{date}"
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return base / (f"dry-run-{stamp}" if dry_run else stamp)


def run_self_test(args: argparse.Namespace) -> int:
    out_dir = validate_out_dir(
        args.out
        or (
            pathlib.Path.home()
            / "work"
            / f"strided-perm-costs-{dt.date.today():%Y%m%d}"
            / "self-test"
        )
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    _check_no_native(args.target_cpu)
    build = build_binary(out_dir, args.target_cpu, args.binary)
    guard_result = guard_self_test()
    summary = {
        "schema": "strided-perm-copy-selftest/1",
        "harness_sha": harness_revision()[0],
        "build": build,
        "binary_self_test": rust_self_test(pathlib.Path(build["path"]), allow_disassembly_skip=True),
        "guard_self_test": guard_result,
    }
    (out_dir / "self-test.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, sort_keys=True))
    print(f"SELF-TEST OK (written to {out_dir / 'self-test.json'})")
    return 0


def run_probe(args: argparse.Namespace) -> int:
    _check_no_native(args.target_cpu)
    record_mode = resolve_record_mode(getattr(args, "record_mode", None))
    host_root = pathlib.Path(args.host_root).resolve()
    unrecorded = record_mode == RECORD_MODE_UNRECORDED_CPUFREQ
    if unrecorded and has_cpufreq_sysfs(host_root):
        raise ProbeError(
            "record mode 'unrecorded-cpufreq' requires a host with no cpufreq sysfs; "
            f"this host exposes cpufreq sysfs under {host_root / CPU_SYSFS}"
        )
    out_arg = args.out or str(default_out_dir(args.dry_run))
    out_dir = validate_out_dir(out_arg)
    out_dir.mkdir(parents=True, exist_ok=True)

    guard = check_guard(host_root)
    if not args.dry_run and not guard["ok"] and not unrecorded:
        raise ProbeError("quiet-host guard refused recording: " + "; ".join(guard["reasons"]))
    if args.dry_run:
        print(
            "DRY RUN: not a measurement; guard failures are waived and dry-run values must not "
            "be recorded as measurements."
        )

    patterns = (
        [p.strip() for p in args.patterns.split(",") if p.strip()] if args.patterns else list(PATTERNS)
    )
    for p in patterns:
        if p not in PATTERNS:
            raise ProbeError(f"unknown pattern {p!r}; expected one of {PATTERNS}")
    sizes = (
        parse_sizes(args.sizes_bytes)
        if args.sizes_bytes
        else list(DRY_RUN_SIZES if args.dry_run else DEFAULT_SIZES)
    )
    reps = args.reps if args.reps is not None else (1 if args.dry_run else 11)
    prime_ms = args.prime_ms if args.prime_ms is not None else (0 if args.dry_run else 100)
    if reps <= 0:
        raise ProbeError("--reps must be positive")

    build = build_binary(out_dir, args.target_cpu, args.binary)
    selftest = rust_self_test(pathlib.Path(build["path"]))
    (out_dir / "self-test.json").write_text(
        json.dumps(selftest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )

    hk, model, _flags = host_kind()
    hsha, hdirty = harness_revision()
    if unrecorded and not re.fullmatch(r"[0-9a-f]{40}", hsha):
        raise ProbeError(
            f"record mode 'unrecorded-cpufreq' needs a full 40-hex git sha, got {hsha!r}"
        )
    partition = os.environ.get("SLURM_JOB_PARTITION")
    npm = nproc_all()
    try:
        affinity_cpus = sorted(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        affinity_cpus = list(guard.get("online_cpus") or [])
    online = list(guard.get("online_cpus") or [])
    freq_cpus = (affinity_cpus or online) if host_root == pathlib.Path("/") else online

    attempts_dir = out_dir / "attempts"
    attempts_dir.mkdir(parents=True, exist_ok=True)
    records_path = out_dir / "records.jsonl"
    records_path.unlink(missing_ok=True)

    records: list[dict[str, Any]] = []
    for pattern in patterns:
        for payload_bytes in sizes:
            stem = f"{pattern}-{payload_bytes}"
            raw_path = attempts_dir / f"{stem}.jsonl"
            affinity_path = attempts_dir / f"{stem}.affinity.txt"
            err_path = attempts_dir / f"{stem}.stderr"
            raw_path.unlink(missing_ok=True)
            affinity_path.unlink(missing_ok=True)

            mhz_start = cpuinfo_mhz(host_root) if unrecorded else None
            before = _freq_read(freq_cpus, host_root)
            sampler = FreqSampler(freq_cpus, host_root)
            sampler.start()
            try:
                cmd = [
                    build["path"],
                    "--pattern",
                    pattern,
                    "--payload-bytes",
                    str(payload_bytes),
                    "--reps",
                    str(reps),
                    "--prime-ms",
                    str(prime_ms),
                    "--out",
                    str(raw_path),
                    "--affinity-out",
                    str(affinity_path),
                ]
                proc = subprocess.run(cmd, capture_output=True, text=True)
            finally:
                sampler.stop()
            after = _freq_read(freq_cpus, host_root)
            mhz_end = cpuinfo_mhz(host_root) if unrecorded else None
            err_path.write_text(proc.stderr, encoding="utf-8")
            if proc.returncode != 0:
                raise ProbeError(f"{stem}: probe binary exited {proc.returncode}: {proc.stderr}")
            lines = [ln for ln in raw_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
            if len(lines) != 1:
                raise ProbeError(f"{stem}: expected 1 raw JSONL row, got {len(lines)}")
            raw = json.loads(lines[0])
            if not raw.get("correctness"):
                raise ProbeError(f"{stem}: correctness check failed")
            samples = [float(x) for x in raw["samples_ns"]]
            if not samples:
                raise ProbeError(f"{stem}: no timing samples")
            min_ns = min(samples)
            median_ns = statistics.median(samples)
            if median_ns <= 0:
                raise ProbeError(f"{stem}: non-positive median_ns {median_ns}")
            gb_s = float(payload_bytes) / median_ns
            rec: dict[str, Any] = {
                "schema": SCHEMA,
                "dry_run": bool(args.dry_run),
                "measurement": not bool(args.dry_run),
                "host": os.uname().nodename,
                "host_root": str(host_root),
                "host_model": model,
                "host_kind": hk,
                "build_target": build["target_cpu"],
                "isa": raw.get("isa"),
                "pattern": pattern,
                "payload_bytes": int(payload_bytes),
                "element_bytes": int(raw["element_bytes"]),
                "elements": int(raw["elements"]),
                "buffer_bytes": int(raw["buffer_bytes"]),
                "run_len_elements": int(raw["run_len_elements"]),
                "src_stride_elements": int(raw["src_stride_elements"]),
                "rows": int(raw.get("rows", 0)),
                "cols": int(raw.get("cols", 0)),
                "reps": len(samples),
                "samples_ns": samples,
                "min_ns": min_ns,
                "median_ns": median_ns,
                "min_gb_per_s": float(payload_bytes) / max(min_ns, 1.0),
                "median_gb_per_s": gb_s,
                "gb_per_s": gb_s,
                "nproc_all": npm,
                "nproc_affinity": len(affinity_cpus),
                "affinity": affinity_cpus,
                "governor": guard.get("governor"),
                "boost": guard.get("boost"),
                "scaling_cur_freq": summarize_freq(before, sampler.samples, after),
                "guard": {"ok": bool(guard["ok"]), "reasons": guard["reasons"]},
                "harness_sha": hsha,
                "harness_dirty": hdirty,
                "binary_sha256": build["sha256"],
                "checksum": raw.get("checksum"),
            }
            if unrecorded:
                rec.update({
                    "record_mode": record_mode,
                    "cpufreq": UNRECORDED_CPUFREQ_TEXT,
                    "partition": partition,
                    "nproc": npm,
                    "mhz_start": mhz_start,
                    "mhz_end": mhz_end,
                })
            records.append(rec)
            with records_path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, sort_keys=True) + "\n")

    post_guard = check_guard(host_root)
    manifest = {
        "schema": SCHEMA,
        "dry_run": bool(args.dry_run),
        "measurement": not bool(args.dry_run),
        "withdrawn": False,
        "created_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
        "harness_sha": hsha,
        "harness_dirty": hdirty,
        "build": build,
        "self_test": selftest,
        "guard_pre": guard,
        "guard_post": post_guard,
        "patterns": patterns,
        "sizes_bytes": sizes,
        "reps": reps,
        "prime_ms": prime_ms,
        "nproc_all": npm,
        "nproc_affinity": len(affinity_cpus),
        "affinity": affinity_cpus,
        "records_count": len(records),
        "host": os.uname().nodename,
        "host_root": str(host_root),
        "host_model": model,
        "host_kind": hk,
        "record_mode": record_mode,
    }
    if unrecorded:
        manifest.update({
            "cpufreq": UNRECORDED_CPUFREQ_TEXT,
            "partition": partition,
            "nproc": npm,
        })
    if not args.dry_run and not post_guard["ok"] and not unrecorded:
        records_path.unlink(missing_ok=True)
        manifest["measurement"] = False
        manifest["withdrawn"] = True
        manifest["records_count"] = 0
        (out_dir / "manifest.json").write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        raise ProbeError(
            "quiet-host guard failed after measurement; records withdrawn: "
            + "; ".join(post_guard["reasons"])
        )
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    if args.dry_run:
        print(
            f"DRY RUN OK: {len(records)} dry-run row(s) written to {records_path} "
            f"(guard_ok={guard['ok']}; dry-run values are not measurements)"
        )
    else:
        print(f"OK: {len(records)} row(s) written to {records_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument(
        "--dry-run",
        action="store_true",
        help="tiny sizes, 1 rep; waives guard refusal and marks rows dry_run",
    )
    ap.add_argument("--self-test", action="store_true", help="run copy-pattern and quiet-host guard self-tests")
    ap.add_argument("--out", default=None, help="output directory (default ~/work/strided-perm-costs-<date>/<stamp>)")
    ap.add_argument("--binary", default=None, help="prebuilt probe_perm_copy binary")
    ap.add_argument("--target-cpu", default=None, help="explicit rustc -C target-cpu (never 'native')")
    ap.add_argument(
        "--patterns",
        default=None,
        help="comma-separated subset of contiguous,one-element-run,transpose",
    )
    ap.add_argument(
        "--sizes-bytes", default=None, help="comma-separated payload sizes (bytes or K/M/G suffix)"
    )
    ap.add_argument("--reps", type=int, default=None, help="timed repetitions per cell")
    ap.add_argument("--prime-ms", type=int, default=None, help="priming spin before timing (ms)")
    ap.add_argument(
        "--host-root",
        default="/",
        help="sysfs root for quiet-host guard (test-only; refused unless --dry-run or --self-test)",
    )
    ap.add_argument(
        "--record-mode",
        choices=RECORD_MODES,
        default=None,
        help=(
            "recording mode; 'unrecorded-cpufreq' is only for a host with no cpufreq sysfs "
            f"(default: {RECORD_MODE_GUARDED}; env {RECORD_MODE_ENV})"
        ),
    )
    return ap


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.dry_run and not args.self_test:
        if pathlib.Path(args.host_root).resolve() != pathlib.Path("/"):
            parser.error("--host-root is only allowed with --dry-run or --self-test")
    try:
        if args.self_test:
            return run_self_test(args)
        return run_probe(args)
    except ProbeError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

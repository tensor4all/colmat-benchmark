#!/usr/bin/env python3
"""Unified `colmat-probe/1` record schema, validator, and legacy reader (colmat-benchmark#267).

Defines the single flat JSONL record schema `colmat-probe/1` (a superset of `colmat-tune/1` from
#152) shared by every probe class in `docs/design/colmat-benchmark-probes.md` §3–§4, a validator
that enforces per-class required fields and refuses absent host classes or `-C target-cpu=native`
builds, and a read-only loader that ingests legacy `colmat-tune/1` (#152) and `driver-bench/1`
(#224) records as `colmat-probe/1` (class `B1`/`T3` and `V`) without modifying old data.

CLI usage:
    python3 scripts/probe_record.py validate <path> [--class B1|T3] [--host-class SLUG]
    python3 scripts/probe_record.py read <path> [--class B1|T3] [--host-class SLUG] [--limit N]
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
import json
import math
import pathlib
import re
import statistics
import sys
from typing import Any

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import tune_sweep  # noqa: E402

SCHEMA_PROBE = "colmat-probe/1"
SCHEMA_TUNE = tune_sweep.SCHEMA_SAMPLE
SCHEMA_DRIVER_BENCH = "driver-bench/1"

PROBE_CLASSES: tuple[str, ...] = (
    "M",
    "K1",
    "K2",
    "K3",
    "S1",
    "S2",
    "B1",
    "B2",
    "F1",
    "F2",
    "F3",
    "T1",
    "T1c",
    "T2",
    "T3",
    "T4",
    "T4p",
    "D",
    "O",
    "C",
    "V",
)

# Counting probes carry deterministic counters and no timing, and skip the idle gate (CI-safe).
COUNTING_CLASSES: frozenset[str] = frozenset(("S1", "F1", "C"))

# Classes that skip the quiet-host idle gate: counting probes plus synthetic contention (`T1c`, §6).
IDLE_GATE_SKIP_CLASSES: frozenset[str] = frozenset(("S1", "F1", "C", "T1c"))

TIMING_CLASSES: frozenset[str] = frozenset(c for c in PROBE_CLASSES if c not in COUNTING_CLASSES)

COUNTER_KEYS: tuple[str, ...] = (
    "calls",
    "plan_builds",
    "scratch_queries",
    "validations",
    "dispatches",
    "allocations",
    "scratch_bytes",
    "scratch_high_water_bytes",
)
EXTRA_COUNTER_KEYS: frozenset[str] = frozenset(("routes",))

LAYOUT_CLASSES: tuple[str, ...] = (
    "col-major",
    "row-major",
    "col-major-padded",
    "row-major-padded",
    "col-major-pow2",
    "row-major-pow2",
    "strided",
    "packed",
    "none",
)

TIMING_ORDERS: tuple[str, ...] = ("abba", "rotate", "fixed", "single", "unknown")
PLACEMENT_MODES: tuple[str, ...] = ("declared", "allocated", "unpinned", "unknown")
INVALID_HOST_CLASSES: frozenset[str] = frozenset(("unknown", "native", "none", "null", "unset"))
HOST_CLASS_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
HEX40_LOWER_RE = re.compile(r"^[0-9a-f]{40}$")
LEGACY_DRIVER_HEX_RE = re.compile(r"^[0-9a-f]{12,40}$")
HEX64_RE = re.compile(r"^[0-9a-fA-F]{64}$")
SLURM_JOB_ID_RE = re.compile(r"^[1-9][0-9]*(?:_[0-9]+)?(?:\+[0-9]+)?$")
NATIVE_CPU_RE = re.compile(r"(?:target-cpu\s*=\s*native\b|target-cpu\s+native\b)", re.IGNORECASE)
MIN_FREQ_ACTIVE_PEAK_KHZ = 2_850_000
VALID_RECORD_STATUSES: tuple[str, ...] = ("ok", "pass", "passed", "complete", "completed")
REFUSED_RECORD_STATUSES: frozenset[str] = frozenset(("failed", "superseded"))
LEGACY_SCHEMAS: frozenset[str] = frozenset((SCHEMA_TUNE, SCHEMA_DRIVER_BENCH))


@dataclass(frozen=True)
class ClassRule:
    """Declarative validation rule for one probe class (no per-class schema forks)."""

    probe_class: str
    counting: bool
    skip_idle_gate: bool
    target_kind: str  # "primitive", "driver", or "either"
    requires_matrix: bool
    requires_kernel: bool
    required_counters: tuple[str, ...] = ()
    requires_stages: bool = False
    requires_placement_detail: bool = False
    requires_placement_policy: bool = False


CLASS_RULES: dict[str, ClassRule] = {
    "M": ClassRule("M", False, False, "either", False, False),
    "K1": ClassRule("K1", False, False, "primitive", True, True),
    "K2": ClassRule("K2", False, False, "primitive", True, True),
    "K3": ClassRule("K3", False, False, "primitive", True, True),
    "S1": ClassRule("S1", True, True, "primitive", True, True, ("calls",)),
    "S2": ClassRule("S2", False, False, "primitive", True, True),
    "B1": ClassRule("B1", False, False, "primitive", True, False),
    "B2": ClassRule("B2", False, False, "primitive", True, False),
    "F1": ClassRule(
        "F1",
        True,
        True,
        "driver",
        True,
        False,
        ("calls", "plan_builds", "scratch_queries", "validations", "dispatches"),
    ),
    "F2": ClassRule("F2", False, False, "primitive", True, False),
    "F3": ClassRule("F3", False, False, "either", True, False, ("scratch_bytes", "scratch_high_water_bytes")),
    "T1": ClassRule("T1", False, False, "primitive", False, False),
    "T1c": ClassRule("T1c", False, True, "primitive", False, False),
    "T2": ClassRule("T2", False, False, "primitive", True, False),
    "T3": ClassRule("T3", False, False, "primitive", True, False),
    "T4": ClassRule("T4", False, False, "primitive", True, False, requires_placement_detail=True),
    "T4p": ClassRule(
        "T4p",
        False,
        False,
        "primitive",
        True,
        False,
        requires_placement_detail=True,
        requires_placement_policy=True,
    ),
    "D": ClassRule("D", False, False, "driver", True, False),
    "O": ClassRule("O", False, False, "driver", True, False, requires_stages=True),
    "C": ClassRule(
        "C",
        True,
        True,
        "either",
        True,
        False,
        ("allocations", "scratch_bytes", "scratch_high_water_bytes"),
    ),
    "V": ClassRule("V", False, False, "driver", True, False),
}


class ProbeRecordError(ValueError):
    """Raised when a legacy or probe record file cannot be loaded or validated."""


def class_rule(probe_class: str) -> ClassRule:
    """Return the `ClassRule` for `probe_class`, raising `KeyError` on unknown classes."""
    if probe_class not in CLASS_RULES:
        raise KeyError(f"unknown probe class {probe_class!r}; expected one of {PROBE_CLASSES}")
    return CLASS_RULES[probe_class]


def is_counting_class(probe_class: str) -> bool:
    return class_rule(probe_class).counting


def skips_idle_gate(probe_class: str) -> bool:
    return class_rule(probe_class).skip_idle_gate


def _is_pos_int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v > 0


def _is_nonneg_int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v >= 0


def _is_nonneg_num(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)) and float(v) >= 0.0


def _is_pos_num(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)) and float(v) > 0.0


def _is_nonempty_str(v: Any) -> bool:
    return isinstance(v, str) and bool(v.strip())


def _is_power_of_two(n: int) -> bool:
    return n > 0 and (n & (n - 1)) == 0


def classify_layout(
    order: str,
    ld_pad: int = 0,
    leading_dim: int | None = None,
    *,
    mark_pow2: bool = False,
) -> str:
    """Map `(order, ld_pad, leading_dim)` to a canonical `layout_class` string."""
    norm = order.strip().lower()
    if norm in ("f", "col", "col-major"):
        base = "col-major"
    elif norm in ("c", "row", "row-major"):
        base = "row-major"
    elif norm in LAYOUT_CLASSES:
        return norm
    else:
        return "strided"
    if ld_pad > 0:
        return f"{base}-padded"
    if mark_pow2 and leading_dim is not None and leading_dim >= 128 and _is_power_of_two(leading_dim):
        return f"{base}-pow2"
    return base


def _slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.strip().lower()).strip("-")
    return slug


def _isa_level(isa: str | None) -> str | None:
    if not _is_nonempty_str(isa):
        return None
    parts = [p.strip().lower() for p in isa.split("+") if p.strip()]
    if not parts:
        return None
    arch = parts[0]
    feats = set(parts[1:])
    if arch in ("x86_64", "amd64"):
        if any(f.startswith("avx512") for f in feats):
            return "x86_64-avx512"
        if "avx2" in feats:
            return "x86_64-avx2"
        return "x86_64-scalar"
    if arch in ("aarch64", "arm64"):
        if "sme" in feats:
            return "aarch64-sme"
        if "sve" in feats:
            return "aarch64-sve"
        if "neon" in feats:
            return "aarch64-neon"
        return "aarch64-scalar"
    return _slugify(arch)


def derive_host_class(
    *,
    isa: str | None = None,
    host: dict[str, Any] | None = None,
    profile: str | None = None,
) -> str | None:
    """Derive a canonical `host_class` slug from explicit host info, profile, and ISA."""
    if isinstance(host, dict):
        explicit = host.get("host_class")
        if _is_nonempty_str(explicit):
            cand = explicit.strip().lower()
            if cand not in INVALID_HOST_CLASSES and HOST_CLASS_RE.match(cand):
                return cand

    isa_slug = _isa_level(isa)
    model_slug = ""
    if isinstance(host, dict):
        raw_model = host.get("model") or host.get("cpu") or host.get("cpu_model") or ""
        if isinstance(raw_model, str) and raw_model.strip():
            model_slug = _slugify(raw_model)
    if not model_slug and _is_nonempty_str(profile):
        model_slug = _slugify(str(profile))

    if isa_slug and model_slug:
        if model_slug.startswith(isa_slug):
            return model_slug
        return f"{isa_slug}-{model_slug}"
    if isa_slug:
        return isa_slug
    if model_slug and model_slug not in INVALID_HOST_CLASSES:
        return model_slug
    return None


def _quantile(xs: list[float], q: float) -> float:
    """Linearly interpolated quantile matching `driver-bench/summarize.py`."""
    ys = sorted(float(x) for x in xs)
    idx = q * (len(ys) - 1)
    lo = int(idx)
    hi = min(lo + 1, len(ys) - 1)
    return ys[lo] + (ys[hi] - ys[lo]) * (idx - lo)


def summarize_timing(
    by_rep: dict[int, list[float]],
    *,
    order: str = "unknown",
    stages_ns: dict[str, float] | None = None,
) -> dict[str, Any]:
    """Compute a `colmat-probe/1` `timing` block from `{rep_index: [sample_ns, ...]}`."""
    rep_medians: list[float] = []
    all_samples: list[float] = []
    for rep in sorted(by_rep):
        vals = [float(v) for v in by_rep[rep]]
        if not vals:
            continue
        rep_medians.append(float(statistics.median(vals)))
        all_samples.extend(vals)
    if not all_samples:
        raise ProbeRecordError("cannot summarize timing from an empty sample set")
    q25 = _quantile(all_samples, 0.25)
    q75 = _quantile(all_samples, 0.75)
    timing: dict[str, Any] = {
        "median_ns": float(statistics.median(all_samples)),
        "iqr_ns": round(q75 - q25, 6),
        "q25_ns": q25,
        "q75_ns": q75,
        "min_ns": float(min(all_samples)),
        "rep_medians_ns": rep_medians,
        "sample_count": len(all_samples),
        "order": order,
    }
    if stages_ns is not None:
        timing["stages_ns"] = dict(stages_ns)
    return timing


def _has_native_target_flag(val: Any) -> bool:
    """Return True if a flag string or list of flag tokens specifies `-C target-cpu=native`."""
    if isinstance(val, str):
        return bool(NATIVE_CPU_RE.search(val.replace("\x1f", " ")))
    if isinstance(val, (list, tuple)):
        parts = [x.replace("\x1f", " ") for x in val if isinstance(x, str)]
        return bool(parts and NATIVE_CPU_RE.search(" ".join(parts)))
    return False


def _check_no_native_target(rec: dict[str, Any], errors: list[str]) -> None:
    """Refuse records produced by `-C target-cpu=native` builds."""
    tc = rec.get("toolchain")
    if isinstance(tc, str):
        if _has_native_target_flag(tc):
            errors.append("toolchain names target-cpu=native; numbers from -C target-cpu=native builds are forbidden")
    elif isinstance(tc, dict):
        tcpu = tc.get("target_cpu")
        if isinstance(tcpu, str) and tcpu.strip().lower() == "native":
            errors.append("toolchain.target_cpu='native'; numbers from -C target-cpu=native builds are forbidden")
        for key, val in tc.items():
            if key == "target_cpu":
                continue
            if _has_native_target_flag(val):
                errors.append(
                    f"toolchain.{key} names target-cpu=native; numbers from -C target-cpu=native builds are forbidden"
                )
    top_tcpu = rec.get("target_cpu")
    if isinstance(top_tcpu, str) and top_tcpu.strip().lower() == "native":
        errors.append("target_cpu='native'; numbers from -C target-cpu=native builds are forbidden")
    if _has_native_target_flag(rec.get("rustflags")):
        errors.append("rustflags names target-cpu=native; numbers from -C target-cpu=native builds are forbidden")
    flags = rec.get("flags")
    if isinstance(flags, dict):
        ftcpu = flags.get("target_cpu")
        if isinstance(ftcpu, str) and ftcpu.strip().lower() == "native":
            errors.append("flags.target_cpu='native'; numbers from -C target-cpu=native builds are forbidden")
        for key, val in flags.items():
            if key == "target_cpu":
                continue
            if _has_native_target_flag(val):
                errors.append(
                    f"flags.{key} names target-cpu=native; numbers from -C target-cpu=native builds are forbidden"
                )


def _validate_placement(placement: Any, rule: ClassRule, errors: list[str]) -> None:
    if not isinstance(placement, dict):
        errors.append("placement must be a mapping with keys 'mode', 'cpus', 'l3_domain', 'node'")
        return
    mode = placement.get("mode")
    if mode not in PLACEMENT_MODES:
        errors.append(f"placement.mode={mode!r} not in {PLACEMENT_MODES}")
    for key in ("cpus", "l3_domain", "node"):
        if key not in placement:
            errors.append(f"placement missing required key {key!r}")
        else:
            val = placement[key]
            if val is not None and not (
                (isinstance(val, str) and val.strip()) or (isinstance(val, int) and not isinstance(val, bool))
            ):
                errors.append(f"placement.{key} must be null, int, or non-empty string, got {val!r}")
    if rule.requires_placement_detail:
        if all(placement.get(k) is None for k in ("cpus", "l3_domain", "node")):
            errors.append(
                f"class {rule.probe_class!r} requires at least one non-null placement field ('cpus', 'l3_domain', or 'node')"
            )
    if rule.requires_placement_policy:
        if not _is_nonempty_str(placement.get("policy")):
            errors.append(f"class {rule.probe_class!r} requires non-empty string placement.policy")


def _validate_timing(timing: Any, rule: ClassRule, *, legacy: bool, errors: list[str]) -> None:
    if rule.counting:
        if timing is not None:
            errors.append(
                f"counting class {rule.probe_class!r} carries counters and no timing; 'timing' must be null"
            )
        return
    if not isinstance(timing, dict):
        errors.append(f"timing class {rule.probe_class!r} requires a 'timing' mapping")
        return
    for key in ("median_ns", "min_ns"):
        if not _is_pos_num(timing.get(key)):
            errors.append(f"timing.{key} must be a finite positive number (> 0), got {timing.get(key)!r}")
    if not _is_nonneg_num(timing.get("iqr_ns")):
        errors.append(f"timing.iqr_ns must be a finite non-negative number, got {timing.get('iqr_ns')!r}")

    has_min = _is_pos_num(timing.get("min_ns"))
    has_med = _is_pos_num(timing.get("median_ns"))
    has_iqr = _is_nonneg_num(timing.get("iqr_ns"))
    if has_min and has_med and float(timing["min_ns"]) > float(timing["median_ns"]) + 1e-9:
        errors.append(
            f"timing.min_ns ({timing['min_ns']}) exceeds timing.median_ns ({timing['median_ns']})"
        )

    q25, q75 = timing.get("q25_ns"), timing.get("q75_ns")
    has_q25 = False
    has_q75 = False
    if q25 is not None:
        if not _is_pos_num(q25):
            errors.append(f"timing.q25_ns must be a finite positive number (> 0), got {q25!r}")
        else:
            has_q25 = True
    if q75 is not None:
        if not _is_pos_num(q75):
            errors.append(f"timing.q75_ns must be a finite positive number (> 0), got {q75!r}")
        else:
            has_q75 = True
    if has_min and has_q25 and float(timing["min_ns"]) > float(q25) + 1e-9:
        errors.append(f"timing.min_ns ({timing['min_ns']}) exceeds timing.q25_ns ({q25})")
    if has_q25 and has_med and float(q25) > float(timing["median_ns"]) + 1e-9:
        errors.append(f"timing.q25_ns ({q25}) exceeds timing.median_ns ({timing['median_ns']})")
    if has_med and has_q75 and float(timing["median_ns"]) > float(q75) + 1e-9:
        errors.append(f"timing.median_ns ({timing['median_ns']}) exceeds timing.q75_ns ({q75})")
    if has_q25 and has_q75:
        if float(q25) > float(q75) + 1e-9:
            errors.append(f"timing.q25_ns ({q25}) exceeds timing.q75_ns ({q75})")
        elif has_iqr:
            expected_iqr = float(q75) - float(q25)
            iqr_val = float(timing["iqr_ns"])
            iqr_tol = max(1e-6, 1e-6 * max(abs(expected_iqr), abs(iqr_val)))
            if abs(iqr_val - expected_iqr) > iqr_tol:
                errors.append(
                    f"timing.iqr_ns ({timing['iqr_ns']}) disagrees with timing.q75_ns - timing.q25_ns ({expected_iqr})"
                )

    rep_meds = timing.get("rep_medians_ns")
    rep_meds_valid = isinstance(rep_meds, list) and bool(rep_meds) and all(_is_pos_num(x) for x in rep_meds)
    if not rep_meds_valid:
        errors.append("timing.rep_medians_ns must be a non-empty list of finite positive numbers (> 0)")
    sc = timing.get("sample_count")
    if sc is None:
        if not legacy:
            errors.append(
                "timing.sample_count must be a positive integer on native records "
                "(null is only permitted for legacy imports)"
            )
    elif not _is_pos_int(sc):
        errors.append(f"timing.sample_count must be null or a positive integer, got {sc!r}")
    elif rep_meds_valid and sc < len(rep_meds):
        errors.append(
            f"timing.sample_count ({sc}) is less than len(timing.rep_medians_ns) ({len(rep_meds)})"
        )
    order = timing.get("order")
    if order not in TIMING_ORDERS:
        errors.append(f"timing.order={order!r} not in {TIMING_ORDERS}")
    if rule.requires_stages:
        stages = timing.get("stages_ns")
        if (
            not isinstance(stages, dict)
            or not stages
            or any(not _is_nonempty_str(k) or not _is_nonneg_num(v) for k, v in stages.items())
        ):
            errors.append(
                f"class {rule.probe_class!r} requires non-empty timing.stages_ns mapping stage -> non-negative ns"
            )


def _validate_counters(rec: dict[str, Any], rule: ClassRule, errors: list[str]) -> None:
    top_sb = rec.get("scratch_bytes")
    top_sb_valid = False
    if top_sb is not None:
        if not _is_nonneg_int(top_sb):
            errors.append(f"scratch_bytes must be null or non-negative integer, got {top_sb!r}")
        else:
            top_sb_valid = True

    counters = rec.get("counters")
    needs_counters = rule.counting or bool(rule.required_counters)
    if counters is None:
        if needs_counters:
            errors.append(
                f"class {rule.probe_class!r} requires a 'counters' mapping with {list(rule.required_counters)}"
            )
        return
    if not isinstance(counters, dict):
        errors.append("counters must be null or a JSON object")
        return
    allowed_keys = set(COUNTER_KEYS) | set(EXTRA_COUNTER_KEYS)
    unknown = sorted(k for k in counters if k not in allowed_keys)
    if unknown:
        errors.append(f"unknown counter key(s) {unknown}; allowed: {sorted(allowed_keys)}")
    for key in COUNTER_KEYS:
        if key in counters and counters[key] is not None and not _is_nonneg_int(counters[key]):
            errors.append(f"counters.{key} must be null or a non-negative integer, got {counters[key]!r}")
    if "routes" in counters and counters["routes"] is not None:
        routes = counters["routes"]
        if (
            not isinstance(routes, dict)
            or not routes
            or any(not _is_nonempty_str(k) or not _is_nonneg_int(v) for k, v in routes.items())
        ):
            errors.append("counters.routes must be null or a non-empty mapping of kernel -> non-negative int")
    for key in rule.required_counters:
        if key not in counters or not _is_nonneg_int(counters.get(key)):
            errors.append(f"class {rule.probe_class!r} requires non-negative integer counters.{key}")
    if top_sb_valid and counters.get("scratch_bytes") is not None and counters["scratch_bytes"] != top_sb:
        errors.append(
            f"scratch_bytes ({top_sb}) disagrees with counters.scratch_bytes ({counters['scratch_bytes']})"
        )


def operand_shapes_for_record(rec: dict[str, Any]) -> dict[str, tuple[int | None, int | None]]:
    """Return `{operand: (rows, cols)}` for operands whose logical dimensions are known."""
    strides = rec.get("strides")
    if not isinstance(strides, dict) or not strides:
        return {}
    m, n, k = rec.get("m"), rec.get("n"), rec.get("k")
    has_mn = _is_pos_int(m) and _is_pos_int(n)
    has_k = _is_pos_int(k)
    shapes: dict[str, tuple[int | None, int | None]] = {}
    if all(op in strides for op in ("a", "b", "c")) and has_mn and has_k:
        for op in strides:
            if op == "a":
                shapes[op] = (m, k)
            elif op == "b":
                shapes[op] = (k, n)
            elif op == "c":
                shapes[op] = (m, n)
            else:
                shapes[op] = (None, None)
    elif len(strides) == 1 and has_mn:
        only_op = next(iter(strides))
        shapes[only_op] = (m, n)
    else:
        for op in strides:
            if op == "c" and has_mn:
                shapes[op] = (m, n)
            else:
                shapes[op] = (None, None)
    return shapes


def _parse_transpose_flag(val: Any, key: str, errors: list[str]) -> bool | None:
    if val is None:
        return None
    if isinstance(val, bool):
        return val
    if isinstance(val, str):
        norm = val.strip().lower()
        if norm in ("t", "trans", "transpose", "transposed", "c", "conjtrans", "yes", "true"):
            return True
        if norm in ("n", "no", "none", "notrans", "normal", "false"):
            return False
    errors.append(f"flags.{key} must be a boolean or transpose flag string, got {val!r}")
    return None


def _validate_layout_consistency(
    rec: dict[str, Any],
    lc: Any,
    strides: Any,
    strides_valid: bool,
    rs: Any,
    cs: Any,
    flags: Any,
    errors: list[str],
) -> bool | None:
    """Cross-check declared `layout_class` against `strides`, `row_stride`/`col_stride`, and `flags`.

    Returns the parsed transpose flag (`True`/`False`/`None`) when `flags` is a mapping.
    """
    if lc not in LAYOUT_CLASSES:
        return None

    col_classes = ("col-major", "col-major-padded", "col-major-pow2")
    row_classes = ("row-major", "row-major-padded", "row-major-pow2")
    unpadded_classes = ("col-major", "row-major", "col-major-pow2", "row-major-pow2")
    padded_classes = ("col-major-padded", "row-major-padded")

    if lc == "none":
        if (isinstance(strides, dict) and bool(strides)) or rs is not None or cs is not None:
            errors.append("layout_class='none' contradicts non-null matrix strides")
        return None

    m, n = rec.get("m"), rec.get("n")
    op_shapes = operand_shapes_for_record(rec) if strides_valid else {}

    # 1. Cross-check layout_class against strides and top-level row_stride/col_stride.
    if lc in col_classes:
        if _is_pos_int(rs) and rs != 1:
            errors.append(
                f"layout_class={lc!r} contradicts row_stride={rs} (column-major requires row_stride == 1)"
            )
        if strides_valid and isinstance(strides, dict):
            known_count = 0
            padded_count = 0
            pow2_count = 0
            for op, pair in strides.items():
                op_rs, op_cs = pair
                exp_rows, _ = op_shapes.get(op, (None, None))
                if op_rs != 1:
                    errors.append(
                        f"layout_class={lc!r} contradicts strides.{op}={pair} "
                        f"(column-major requires row_stride == 1)"
                    )
                    continue
                if _is_power_of_two(op_cs) and op_cs >= 2:
                    pow2_count += 1
                if exp_rows is not None:
                    known_count += 1
                    if op_cs < exp_rows:
                        errors.append(
                            f"layout_class={lc!r} contradicts strides.{op}={pair} "
                            f"(col_stride {op_cs} < rows {exp_rows})"
                        )
                    elif lc == "col-major" and op_cs != exp_rows:
                        errors.append(
                            f"layout_class='col-major' contradicts padded strides.{op}={pair} "
                            f"(expected col_stride == {exp_rows}; use 'col-major-padded')"
                        )
                    elif lc == "col-major-pow2" and op_cs != exp_rows:
                        errors.append(
                            f"layout_class='col-major-pow2' contradicts padded strides.{op}={pair} "
                            f"(expected col_stride == {exp_rows})"
                        )
                    elif op_cs > exp_rows:
                        padded_count += 1
            if lc == "col-major-padded" and known_count > 0 and padded_count == 0:
                errors.append(
                    "layout_class='col-major-padded' contradicts unpadded strides "
                    "(no operand has col_stride > rows)"
                )
            if lc == "col-major-pow2" and pow2_count == 0:
                errors.append(
                    "layout_class='col-major-pow2' contradicts non-power-of-two leading dimensions in strides"
                )
        elif not strides_valid and _is_pos_int(cs) and _is_pos_int(m):
            if cs < m:
                errors.append(f"layout_class={lc!r} contradicts col_stride={cs} (< m={m})")
            elif lc in ("col-major", "col-major-pow2") and cs != m:
                errors.append(f"layout_class={lc!r} contradicts padded col_stride={cs} (expected {m})")
            elif lc == "col-major-padded" and cs == m:
                errors.append(f"layout_class='col-major-padded' contradicts unpadded col_stride={cs} (== m={m})")
            if lc == "col-major-pow2" and not (_is_power_of_two(cs) and cs >= 2):
                errors.append(f"layout_class='col-major-pow2' contradicts non-power-of-two col_stride={cs}")

    elif lc in row_classes:
        if _is_pos_int(cs) and cs != 1:
            errors.append(
                f"layout_class={lc!r} contradicts col_stride={cs} (row-major requires col_stride == 1)"
            )
        if strides_valid and isinstance(strides, dict):
            known_count = 0
            padded_count = 0
            pow2_count = 0
            for op, pair in strides.items():
                op_rs, op_cs = pair
                _, exp_cols = op_shapes.get(op, (None, None))
                if op_cs != 1:
                    errors.append(
                        f"layout_class={lc!r} contradicts strides.{op}={pair} "
                        f"(row-major requires col_stride == 1)"
                    )
                    continue
                if _is_power_of_two(op_rs) and op_rs >= 2:
                    pow2_count += 1
                if exp_cols is not None:
                    known_count += 1
                    if op_rs < exp_cols:
                        errors.append(
                            f"layout_class={lc!r} contradicts strides.{op}={pair} "
                            f"(row_stride {op_rs} < cols {exp_cols})"
                        )
                    elif lc == "row-major" and op_rs != exp_cols:
                        errors.append(
                            f"layout_class='row-major' contradicts padded strides.{op}={pair} "
                            f"(expected row_stride == {exp_cols}; use 'row-major-padded')"
                        )
                    elif lc == "row-major-pow2" and op_rs != exp_cols:
                        errors.append(
                            f"layout_class='row-major-pow2' contradicts padded strides.{op}={pair} "
                            f"(expected row_stride == {exp_cols})"
                        )
                    elif op_rs > exp_cols:
                        padded_count += 1
            if lc == "row-major-padded" and known_count > 0 and padded_count == 0:
                errors.append(
                    "layout_class='row-major-padded' contradicts unpadded strides "
                    "(no operand has row_stride > cols)"
                )
            if lc == "row-major-pow2" and pow2_count == 0:
                errors.append(
                    "layout_class='row-major-pow2' contradicts non-power-of-two leading dimensions in strides"
                )
        elif not strides_valid and _is_pos_int(rs) and _is_pos_int(n):
            if rs < n:
                errors.append(f"layout_class={lc!r} contradicts row_stride={rs} (< n={n})")
            elif lc in ("row-major", "row-major-pow2") and rs != n:
                errors.append(f"layout_class={lc!r} contradicts padded row_stride={rs} (expected {n})")
            elif lc == "row-major-padded" and rs == n:
                errors.append(f"layout_class='row-major-padded' contradicts unpadded row_stride={rs} (== n={n})")
            if lc == "row-major-pow2" and not (_is_power_of_two(rs) and rs >= 2):
                errors.append(f"layout_class='row-major-pow2' contradicts non-power-of-two row_stride={rs}")

    elif lc == "strided":
        if strides_valid and isinstance(strides, dict) and op_shapes:
            all_known = all(
                op_shapes.get(op, (None, None))[0] is not None and op_shapes.get(op, (None, None))[1] is not None
                for op in strides
            )
            if all_known:
                all_col_tight = all(
                    strides[op][0] == 1 and strides[op][1] == op_shapes[op][0] for op in strides
                )
                all_row_tight = all(
                    strides[op][1] == 1 and strides[op][0] == op_shapes[op][1] for op in strides
                )
                if all_col_tight or all_row_tight:
                    errors.append(
                        f"layout_class='strided' contradicts contiguous unpadded strides {strides}"
                    )

    # 2. Cross-check layout_class against flags (order, layout, ld_pad, contiguous, transpose).
    if flags is None:
        return None
    if not isinstance(flags, dict):
        errors.append(f"flags must be null or a mapping, got {type(flags).__name__}")
        return None

    if "ld_pad" in flags and flags["ld_pad"] is not None:
        ld_pad_val = flags["ld_pad"]
        if not _is_nonneg_int(ld_pad_val):
            errors.append(f"flags.ld_pad must be a non-negative integer, got {ld_pad_val!r}")
        elif ld_pad_val > 0 and lc in unpadded_classes:
            errors.append(
                f"layout_class={lc!r} contradicts flags.ld_pad={ld_pad_val} "
                f"(non-zero ld_pad requires a padded or strided layout_class)"
            )
        elif ld_pad_val == 0 and lc in padded_classes:
            errors.append(
                f"layout_class={lc!r} contradicts flags.ld_pad=0 (padded layout_class requires ld_pad > 0)"
            )

    if "contiguous" in flags and flags["contiguous"] is not None:
        contig = flags["contiguous"]
        if not isinstance(contig, bool):
            errors.append(f"flags.contiguous must be a boolean, got {contig!r}")
        elif contig is True and lc in ("col-major-padded", "row-major-padded", "strided"):
            errors.append(f"layout_class={lc!r} contradicts flags.contiguous=True")
        elif contig is False and lc in unpadded_classes:
            errors.append(f"layout_class={lc!r} contradicts flags.contiguous=False")

    t1 = _parse_transpose_flag(flags.get("transpose"), "transpose", errors) if "transpose" in flags else None
    t2 = _parse_transpose_flag(flags.get("transposed"), "transposed", errors) if "transposed" in flags else None
    if t1 is not None and t2 is not None and t1 != t2:
        errors.append(f"flags.transpose ({flags['transpose']!r}) disagrees with flags.transposed ({flags['transposed']!r})")
    is_transposed = t1 if t1 is not None else t2

    raw_order = flags.get("order")
    if raw_order is not None:
        if not _is_nonempty_str(raw_order):
            errors.append(f"flags.order must be a non-empty string, got {raw_order!r}")
        else:
            ord_norm = raw_order.strip().lower()
            if ord_norm in ("f", "col", "col-major"):
                expected = row_classes if is_transposed is True else col_classes
                if lc not in expected:
                    errors.append(
                        f"layout_class={lc!r} contradicts flags.order={raw_order!r}"
                        + (" with transpose=True" if is_transposed is True else "")
                    )
            elif ord_norm in ("c", "row", "row-major"):
                expected = col_classes if is_transposed is True else row_classes
                if lc not in expected:
                    errors.append(
                        f"layout_class={lc!r} contradicts flags.order={raw_order!r}"
                        + (" with transpose=True" if is_transposed is True else "")
                    )
            elif ord_norm in ("packed", "strided"):
                if lc != ord_norm:
                    errors.append(f"layout_class={lc!r} contradicts flags.order={raw_order!r}")
            else:
                errors.append(f"unsupported flags.order={raw_order!r}")
    elif is_transposed is True and lc in col_classes:
        errors.append(f"layout_class={lc!r} contradicts transpose=True in flags")

    raw_layout = flags.get("layout")
    if raw_layout is not None:
        if not _is_nonempty_str(raw_layout):
            errors.append(f"flags.layout must be a non-empty string, got {raw_layout!r}")
        else:
            lay_norm = raw_layout.strip().lower()
            if lay_norm in ("f", "col", "col-major"):
                if lc not in col_classes:
                    errors.append(f"layout_class={lc!r} contradicts flags.layout={raw_layout!r}")
            elif lay_norm in ("c", "row", "row-major"):
                if lc not in row_classes:
                    errors.append(f"layout_class={lc!r} contradicts flags.layout={raw_layout!r}")
            elif lay_norm in LAYOUT_CLASSES:
                if lc != lay_norm:
                    errors.append(f"layout_class={lc!r} contradicts flags.layout={raw_layout!r}")
            else:
                errors.append(f"unsupported flags.layout={raw_layout!r}")

    return is_transposed


def _validate_matrix_fields(rec: dict[str, Any], rule: ClassRule, errors: list[str]) -> None:
    dtype = rec.get("dtype")
    if rule.requires_matrix:
        if not _is_nonempty_str(dtype):
            errors.append(f"class {rule.probe_class!r} requires non-empty string 'dtype'")
    elif dtype is not None and not _is_nonempty_str(dtype):
        errors.append(f"'dtype' must be null or a non-empty string, got {dtype!r}")

    m, n, k = rec.get("m"), rec.get("n"), rec.get("k")
    if rule.requires_matrix:
        if not _is_pos_int(m):
            errors.append(f"class {rule.probe_class!r} requires positive integer 'm', got {m!r}")
        if not _is_pos_int(n):
            errors.append(f"class {rule.probe_class!r} requires positive integer 'n', got {n!r}")
        if k is not None and not _is_pos_int(k):
            errors.append(f"'k' must be null or a positive integer, got {k!r}")
        if rec.get("primitive") == "gemm" and not _is_pos_int(k):
            errors.append(f"primitive 'gemm' requires positive integer 'k', got {k!r}")
    else:
        for dim_name, dim_val in (("m", m), ("n", n), ("k", k)):
            if dim_val is not None and not _is_pos_int(dim_val):
                errors.append(f"{dim_name!r} must be null or a positive integer, got {dim_val!r}")

    lc = rec.get("layout_class")
    if rule.requires_matrix:
        if lc not in LAYOUT_CLASSES or lc == "none":
            errors.append(
                f"class {rule.probe_class!r} requires 'layout_class' in {tuple(x for x in LAYOUT_CLASSES if x != 'none')}, got {lc!r}"
            )
    elif lc is not None and lc not in LAYOUT_CLASSES:
        errors.append(f"layout_class={lc!r} not in {LAYOUT_CLASSES}")

    strides = rec.get("strides")
    strides_valid = False
    if rule.requires_matrix:
        if not isinstance(strides, dict) or not strides:
            errors.append(f"class {rule.probe_class!r} requires non-empty 'strides' mapping")
        else:
            strides_valid = True
            for op, pair in strides.items():
                if not _is_nonempty_str(op) or not isinstance(pair, list) or len(pair) != 2 or any(not _is_pos_int(x) for x in pair):
                    errors.append(f"strides.{op} must be [row_stride, col_stride] of positive ints, got {pair!r}")
                    strides_valid = False
    elif strides is not None:
        if not isinstance(strides, dict):
            errors.append("strides must be null or a mapping of operand -> [row_stride, col_stride]")
        else:
            strides_valid = bool(strides)
            for op, pair in strides.items():
                if not _is_nonempty_str(op) or not isinstance(pair, list) or len(pair) != 2 or any(not _is_pos_int(x) for x in pair):
                    errors.append(f"strides.{op} must be [row_stride, col_stride] of positive ints, got {pair!r}")
                    strides_valid = False

    # Cross-check optional top-level row_stride / col_stride (colmat-tune/1 superset).
    rs, cs = rec.get("row_stride"), rec.get("col_stride")
    if rs is not None and not _is_pos_int(rs):
        errors.append(f"row_stride must be null or a positive integer, got {rs!r}")
    if cs is not None and not _is_pos_int(cs):
        errors.append(f"col_stride must be null or a positive integer, got {cs!r}")
    if strides_valid and isinstance(strides, dict):
        ref_pair = (
            strides.get("c")
            if "c" in strides
            else (next(iter(strides.values())) if len(strides) == 1 else None)
        )
        if ref_pair is not None:
            if _is_pos_int(rs) and _is_pos_int(cs) and [rs, cs] != ref_pair:
                errors.append(f"(row_stride, col_stride)=({rs}, {cs}) disagrees with strides {ref_pair}")
            elif _is_pos_int(rs) and not _is_pos_int(cs) and rs != ref_pair[0]:
                errors.append(f"row_stride ({rs}) disagrees with strides {ref_pair}")
            elif _is_pos_int(cs) and not _is_pos_int(rs) and cs != ref_pair[1]:
                errors.append(f"col_stride ({cs}) disagrees with strides {ref_pair}")

    # Cross-check GEMM strides when colmat-tune/1 flags.{order, ld_pad} are present.
    flags = rec.get("flags")
    is_transposed = _validate_layout_consistency(rec, lc, strides, strides_valid, rs, cs, flags, errors)

    if (
        strides_valid
        and isinstance(strides, dict)
        and all(op in strides for op in ("a", "b", "c"))
        and isinstance(flags, dict)
        and isinstance(flags.get("order"), str)
        and _is_pos_int(m)
        and _is_pos_int(n)
        and _is_pos_int(k)
    ):
        ord_norm = flags["order"].strip().lower()
        base_order = (
            "f"
            if ord_norm in ("f", "col", "col-major")
            else ("c" if ord_norm in ("c", "row", "row-major") else None)
        )
        ld_pad = flags.get("ld_pad", 0)
        if base_order is not None and _is_nonneg_int(ld_pad):
            eff_order = ("c" if base_order == "f" else "f") if is_transposed is True else base_order
            expected = tune_sweep.strides_for(m, n, k, eff_order, ld_pad)
            for op in ("a", "b", "c"):
                if strides[op] != expected[op]:
                    errors.append(
                        f"strides.{op}={strides[op]} disagrees with expected {expected[op]} "
                        f"for m={m}, n={n}, k={k}, order={eff_order!r}, ld_pad={ld_pad}"
                    )


def _is_valid_slurm_job_id(v: Any) -> bool:
    if isinstance(v, bool):
        return False
    if isinstance(v, int):
        return v > 0
    if isinstance(v, str):
        return bool(SLURM_JOB_ID_RE.match(v.strip()))
    return False


def _is_valid_collect_provenance(collect: Any) -> bool:
    return (
        isinstance(collect, dict)
        and _is_nonempty_str(collect.get("collector"))
        and collect.get("collector") == "colmat-probe"
        and isinstance(collect.get("revision"), str)
        and HEX40_LOWER_RE.match(collect["revision"])
        and isinstance(collect.get("idle"), dict)
        and _is_nonempty_str(collect.get("set"))
    )


def _slurm_job_id(rec: dict[str, Any]) -> tuple[Any, bool]:
    """Return (job_id, invalid_slurm_object) without emitting errors."""
    top_val = rec.get("slurm_job_id")
    slurm_obj = rec.get("slurm")
    nested_val: Any = None
    invalid_obj = False
    if slurm_obj is not None:
        if not isinstance(slurm_obj, dict):
            invalid_obj = True
        else:
            nested_val = slurm_obj.get("job_id")
    job_id = top_val if top_val is not None else nested_val
    return job_id, invalid_obj


def _validate_slurm_job_id(
    rec: dict[str, Any],
    rule: ClassRule,
    *,
    legacy: bool,
    collect_mode: bool,
    errors: list[str],
) -> None:
    """Require a valid Slurm job id, or collect provenance only in importer-declared collect mode."""
    top_val = rec.get("slurm_job_id")
    slurm_obj = rec.get("slurm")
    nested_val: Any = None
    if slurm_obj is not None:
        if not isinstance(slurm_obj, dict):
            errors.append(f"slurm must be null or a mapping, got {type(slurm_obj).__name__}")
        else:
            nested_val = slurm_obj.get("job_id")
    if top_val is not None and nested_val is not None and str(top_val).strip() != str(nested_val).strip():
        errors.append(f"slurm_job_id ({top_val!r}) disagrees with slurm.job_id ({nested_val!r})")
    job_id = top_val if top_val is not None else nested_val
    collect = rec.get("collect")
    collect_present = collect is not None
    slurm_present = top_val is not None or slurm_obj is not None or job_id is not None

    if collect_mode:
        if not collect_present:
            errors.append(
                "collect mode requires 'collect' provenance; mixed/native provenance is rejected"
            )
        elif not _is_valid_collect_provenance(collect):
            errors.append(
                "invalid collect provenance; expected collector='colmat-probe', a 40-character "
                "lowercase hex revision, an idle mapping and a set name"
            )
        if slurm_present:
            errors.append(
                "mixed provenance: a collect-mode record must not carry 'slurm_job_id' or 'slurm'"
            )
        elif not legacy and not rule.counting and not collect_present:
            errors.append("missing required 'slurm_job_id' (a measurement record must name its sbatch job id)")
        return

    if collect_present:
        errors.append(
            "collect provenance is only accepted when the importer declares collect mode "
            "(mixed provenance rejected)"
        )

    if job_id is not None:
        if not _is_valid_slurm_job_id(job_id):
            errors.append(
                f"invalid slurm_job_id {job_id!r}; expected positive integer or Slurm job id string"
            )
    elif not legacy and not rule.counting and not collect_present:
        errors.append("missing required 'slurm_job_id' (a measurement record must name its sbatch job id)")


def _validate_frequency_evidence(
    rec: dict[str, Any],
    rule: ClassRule,
    *,
    legacy: bool,
    collect_mode: bool,
    min_freq_khz: int,
    errors: list[str],
) -> None:
    """Require active-core peak frequency >= floor and freq_active_core_ok == True."""
    freq_obj = rec.get("frequency")
    fdict: dict[str, Any] = {}
    if freq_obj is not None:
        if not isinstance(freq_obj, dict):
            errors.append(f"frequency must be null or a mapping, got {type(freq_obj).__name__}")
        else:
            fdict = freq_obj

    for key in ("freq_active_peak_min_khz", "freq_active_core_ok"):
        if rec.get(key) is not None and fdict.get(key) is not None and rec[key] != fdict[key]:
            errors.append(f"{key} ({rec[key]!r}) disagrees with frequency.{key} ({fdict[key]!r})")

    peak_min = rec.get("freq_active_peak_min_khz")
    if peak_min is None:
        peak_min = fdict.get("freq_active_peak_min_khz")
    core_ok = rec.get("freq_active_core_ok")
    if core_ok is None:
        core_ok = fdict.get("freq_active_core_ok")

    collect = rec.get("collect")
    job_id, _ = _slurm_job_id(rec)
    is_collect = (
        collect_mode
        and _is_valid_collect_provenance(collect)
        and job_id is None
        and rec.get("slurm_job_id") is None
        and rec.get("slurm") is None
    )
    if peak_min is None:
        if not legacy and not rule.counting:
            errors.append(
                f"missing required 'freq_active_peak_min_khz' (must be present and >= {min_freq_khz})"
            )
    elif not _is_nonneg_num(peak_min):
        errors.append(
            f"freq_active_peak_min_khz must be a finite number >= {min_freq_khz}, got {peak_min!r}"
        )
    elif float(peak_min) < float(min_freq_khz) and not is_collect:
        errors.append(
            f"freq_active_peak_min_khz ({peak_min}) is below required floor {min_freq_khz} kHz"
        )

    if core_ok is None:
        if not legacy and not rule.counting:
            errors.append("missing required 'freq_active_core_ok' (must be true)")
    elif not isinstance(core_ok, bool):
        errors.append(f"freq_active_core_ok must be a boolean, got {core_ok!r}")
    elif core_ok is not True and not is_collect:
        errors.append(f"freq_active_core_ok must be true, got {core_ok!r}")


def _validate_revisions(
    rec: dict[str, Any],
    *,
    legacy: bool,
    errors: list[str],
) -> None:
    """Enforce 40-char lowercase hex revisions for harness and colmat/base/candidate."""
    revs = rec.get("revisions")
    if not isinstance(revs, dict) or not revs:
        errors.append("'revisions' must be a non-empty mapping")
        return

    hrev = revs.get("harness")
    if not isinstance(hrev, str) or not HEX40_LOWER_RE.match(hrev):
        errors.append(f"revisions.harness must be a 40-character lowercase hex SHA, got {hrev!r}")

    legacy_driver = legacy and rec.get("source_schema") == SCHEMA_DRIVER_BENCH
    for k, v in revs.items():
        if k == "harness":
            continue
        if k.endswith("_dirty"):
            if not isinstance(v, bool):
                errors.append(f"revisions.{k} must be a boolean, got {v!r}")
            elif not legacy and v is True:
                errors.append(
                    f"revisions.{k}=true is refused on native records (dirty worktrees are not valid evidence)"
                )
            continue
        if legacy_driver and k not in ("colmat", "base", "candidate"):
            if not isinstance(v, str) or not LEGACY_DRIVER_HEX_RE.match(v):
                errors.append(
                    f"revisions.{k} must be a 12-40 character lowercase hex SHA in legacy driver-bench imports, got {v!r}"
                )
        else:
            if not isinstance(v, str) or not HEX40_LOWER_RE.match(v):
                errors.append(
                    f"revisions.{k} must be a 40-character lowercase hex SHA, got {v!r}"
                )

    if legacy_driver:
        lib_keys = [k for k in revs if k != "harness" and not k.endswith("_dirty")]
        if not lib_keys:
            errors.append("revisions must name at least one library revision")
        return

    has_colmat = "colmat" in revs
    has_base = "base" in revs
    has_cand = "candidate" in revs
    if has_base != has_cand:
        errors.append("revisions must name both 'base' and 'candidate' when either is present")
    if not has_colmat and not (has_base and has_cand):
        errors.append(
            "revisions must name 40-character lowercase hex 'colmat' or paired 'base' and 'candidate'"
        )


def _validate_row_status(obj: dict[str, Any], errors: list[str], *, context: str = "") -> None:
    """Refuse failed/superseded status or non-empty failed_cells (fail closed)."""
    prefix = f"{context}: " if context else ""
    for key in ("status", "row_status"):
        if key in obj and obj[key] is not None:
            val = obj[key]
            if not isinstance(val, str) or not val.strip():
                errors.append(
                    f"{prefix}{key} must be an accepted status string in {VALID_RECORD_STATUSES}, got {val!r}"
                )
            else:
                norm = val.strip().lower()
                if norm in REFUSED_RECORD_STATUSES:
                    errors.append(
                        f"{prefix}{key}={val!r} is refused (failed or superseded records are not valid evidence)"
                    )
                elif norm not in VALID_RECORD_STATUSES:
                    errors.append(
                        f"{prefix}{key}={val!r} is not an accepted status (expected one of {VALID_RECORD_STATUSES})"
                    )
    for flag in ("failed", "superseded"):
        if obj.get(flag) is True:
            errors.append(f"{prefix}{flag}=true is refused (failed or superseded records are not valid evidence)")
    if "failed_cells" in obj and obj["failed_cells"] is not None:
        fc = obj["failed_cells"]
        if isinstance(fc, list):
            if len(fc) > 0:
                errors.append(
                    f"{prefix}non-empty failed_cells ({len(fc)} cell(s)) is refused (a lost or failed cell is not a record)"
                )
        else:
            errors.append(f"{prefix}failed_cells must be null or an empty list [], got {fc!r}")


def validate_probe_record(
    rec: Any,
    *,
    strict_binary_sha256: bool = False,
    legacy: bool = False,
    collect_mode: bool = False,
    min_freq_khz: int = MIN_FREQ_ACTIVE_PEAK_KHZ,
) -> list[str]:
    """Validate one `colmat-probe/1` record. Returns a list of human-readable error strings."""
    errors: list[str] = []
    if not isinstance(rec, dict):
        return ["record must be a JSON object"]

    if rec.get("schema") != SCHEMA_PROBE:
        errors.append(f"schema={rec.get('schema')!r}, expected {SCHEMA_PROBE!r}")

    cls = rec.get("class")
    if not isinstance(cls, str) or cls not in CLASS_RULES:
        errors.append(f"class={cls!r} must be one of {PROBE_CLASSES}")
        return errors
    rule = CLASS_RULES[cls]

    _validate_row_status(rec, errors)
    _validate_slurm_job_id(rec, rule, legacy=legacy, collect_mode=collect_mode, errors=errors)
    _validate_frequency_evidence(
        rec, rule, legacy=legacy, collect_mode=collect_mode,
        min_freq_khz=min_freq_khz, errors=errors,
    )

    if not _is_nonempty_str(rec.get("probe")):
        errors.append("'probe' must be a non-empty string")
    if not _is_nonempty_str(rec.get("knob")):
        errors.append("'knob' must be a non-empty string")

    if "knob_value" not in rec or rec["knob_value"] is None:
        errors.append("'knob_value' is required and must not be null")
    else:
        kv = rec["knob_value"]
        if isinstance(kv, str):
            if not kv.strip():
                errors.append("'knob_value' string must be non-empty")
        elif isinstance(kv, float):
            if not math.isfinite(kv):
                errors.append(f"'knob_value' float must be finite, got {kv!r}")
        elif not isinstance(kv, (int, bool)):
            errors.append(f"'knob_value' must be str, int, float, or bool, got {type(kv).__name__}")

    if not isinstance(rec.get("held_fixed"), dict):
        errors.append("'held_fixed' must be a mapping")

    # primitive-or-driver: mutually exclusive, exactly one allowed.
    prim = rec.get("primitive")
    drv = rec.get("driver")
    if prim is not None and not _is_nonempty_str(prim):
        errors.append(f"'primitive' must be null or a non-empty string, got {prim!r}")
    if drv is not None and not _is_nonempty_str(drv):
        errors.append(f"'driver' must be null or a non-empty string, got {drv!r}")
    if prim is not None and drv is not None:
        errors.append(
            f"'primitive' ({prim!r}) and 'driver' ({drv!r}) are mutually exclusive; specify exactly one"
        )
    if rule.target_kind == "primitive":
        if not _is_nonempty_str(prim):
            errors.append(f"class {cls!r} requires non-empty string 'primitive'")
        if drv is not None:
            errors.append(f"class {cls!r} targets a primitive; 'driver' must be null, got {drv!r}")
    elif rule.target_kind == "driver":
        if not _is_nonempty_str(drv):
            errors.append(f"class {cls!r} requires non-empty string 'driver'")
        if prim is not None:
            errors.append(f"class {cls!r} targets a driver; 'primitive' must be null, got {prim!r}")
    elif rule.target_kind == "either":
        if not (_is_nonempty_str(prim) or _is_nonempty_str(drv)):
            errors.append(f"class {cls!r} requires exactly one of 'primitive' or 'driver'")

    # Host class is mandatory on every record.
    hc = rec.get("host_class")
    if not _is_nonempty_str(hc):
        errors.append("'host_class' is required and must be a non-empty string")
    else:
        hc_norm = hc.strip().lower()
        if hc_norm in INVALID_HOST_CLASSES or not HOST_CLASS_RE.match(hc):
            errors.append(
                f"invalid host_class {hc!r}; must be a canonical lowercase slug and never 'unknown' or 'native'"
            )

    if not _is_nonempty_str(rec.get("isa")):
        errors.append("'isa' must be a non-empty string")

    kernel = rec.get("kernel")
    if rule.requires_kernel:
        if not _is_nonempty_str(kernel):
            errors.append(f"class {cls!r} requires non-empty string 'kernel' (the kernel that ran)")
    elif kernel is not None and not _is_nonempty_str(kernel):
        errors.append(f"'kernel' must be null or a non-empty string, got {kernel!r}")

    for key in ("width_requested", "width_effective"):
        if not _is_pos_int(rec.get(key)):
            errors.append(f"{key!r} must be a positive integer, got {rec.get(key)!r}")
    if (
        _is_pos_int(rec.get("width_requested"))
        and _is_pos_int(rec.get("width_effective"))
        and rec["width_effective"] > rec["width_requested"]
    ):
        errors.append(
            f"width_effective ({rec['width_effective']}) > width_requested ({rec['width_requested']})"
        )

    _validate_placement(rec.get("placement"), rule, errors)
    _validate_matrix_fields(rec, rule, errors)

    _validate_revisions(rec, legacy=legacy, errors=errors)

    tc = rec.get("toolchain")
    if isinstance(tc, str):
        if not tc.strip():
            errors.append("'toolchain' must be a non-empty string or mapping")
    elif isinstance(tc, dict):
        if not _is_nonempty_str(tc.get("rustc")):
            errors.append("toolchain.rustc must be a non-empty string")
    else:
        errors.append("'toolchain' must be a non-empty string or mapping")
    _check_no_native_target(rec, errors)

    if "binary_sha256" not in rec:
        errors.append("missing required key 'binary_sha256' (64-char hex or null for legacy imports)")
    else:
        bsha = rec["binary_sha256"]
        if bsha is None:
            if strict_binary_sha256 or not legacy:
                errors.append(
                    "binary_sha256 must be a 64-char hex sha256 on native records "
                    "(null is only permitted for legacy imports)"
                )
        elif not isinstance(bsha, str) or not HEX64_RE.match(bsha):
            errors.append(f"binary_sha256 must be null or a 64-char hex sha256, got {bsha!r}")

    _validate_timing(rec.get("timing"), rule, legacy=legacy, errors=errors)
    _validate_counters(rec, rule, errors)

    res = rec.get("residual")
    if res is not None and not _is_nonneg_num(res):
        errors.append(f"residual must be null or a finite non-negative number, got {res!r}")

    return errors


# ---------------------------------------------------------------------------
# Legacy readers (read-only; never rewrite old data)
# ---------------------------------------------------------------------------


def _infer_tune_class(candidate: str, probe_class: str | None) -> str:
    if probe_class is not None:
        if probe_class not in ("B1", "T3"):
            raise ProbeRecordError(
                f"colmat-tune/1 records map to class 'B1' or 'T3', got {probe_class!r}"
            )
        return probe_class
    if candidate.startswith("team-"):
        return "T3"
    return "B1"


def _placement_from_tune_manifest(manifest: dict[str, Any] | None, width: int) -> dict[str, Any]:
    if not isinstance(manifest, dict):
        return {"mode": "unknown", "cpus": None, "l3_domain": None, "node": None}
    mode = str(manifest.get("placement") or "unknown")
    if mode not in PLACEMENT_MODES:
        mode = "unknown"
    obs = (manifest.get("observed_affinity") or {}).get(str(width)) or {}
    cset = (manifest.get("cpu_sets") or {}).get(str(width)) or {}
    cpus = obs.get("cpus_allowed") or obs.get("Cpus_allowed_list") or cset.get("measured") or None
    return {
        "mode": mode,
        "cpus": str(cpus) if cpus else None,
        "l3_domain": cset.get("l3_domain"),
        "node": cset.get("node"),
    }


def _colmat_tune_group_to_probe(
    first: dict[str, Any],
    by_rep: dict[int, list[float]],
    *,
    probe_class: str | None = None,
    host_class: str | None = None,
    manifest: dict[str, Any] | None = None,
    single_sample: bool = False,
) -> dict[str, Any]:
    cls = _infer_tune_class(first["candidate"], probe_class)
    flags = first["flags"]
    order = flags["order"]
    ld_pad = int(flags.get("ld_pad", 0))
    layout_class = classify_layout(order, ld_pad)
    grid = (manifest or {}).get("grid") if isinstance(manifest, dict) else None
    probe_name = (
        str(grid["id"])
        if isinstance(grid, dict) and _is_nonempty_str(grid.get("id"))
        else f"{first['primitive']}-{first['dtype']}"
    )
    interleave = "single" if single_sample else "unknown"
    if not single_sample and isinstance(grid, dict):
        rep_cfg = grid.get("repetitions")
        if isinstance(rep_cfg, dict) and rep_cfg.get("interleave") in TIMING_ORDERS:
            interleave = rep_cfg["interleave"]

    bsha = first.get("binary_sha256")
    if bsha is None and isinstance(manifest, dict):
        pinned = (manifest.get("binaries") or {}).get("pinned")
        if isinstance(pinned, dict) and isinstance(pinned.get("sha256"), str):
            bsha = pinned["sha256"]

    eff_hc = host_class or derive_host_class(
        isa=first.get("isa"),
        host=manifest.get("host") if isinstance(manifest, dict) else None,
        profile=manifest.get("profile") if isinstance(manifest, dict) else None,
    )

    if cls == "T3":
        knob = "width_effective"
        knob_value: Any = first["width_effective"]
    else:
        knob = "candidate"
        knob_value = first["candidate"]

    held_fixed: dict[str, Any] = {
        "primitive": first["primitive"],
        "dtype": first["dtype"],
        "order": order,
        "ld_pad": ld_pad,
        "width_requested": first["width_requested"],
    }
    if first.get("shape_group"):
        held_fixed["shape_group"] = first["shape_group"]

    timing = summarize_timing(by_rep, order=interleave)
    sb = first.get("scratch_bytes")
    counters = {"scratch_bytes": sb} if sb is not None else None

    out: dict[str, Any] = {
        "schema": SCHEMA_PROBE,
        "source_schema": SCHEMA_TUNE,
        "class": cls,
        "probe": probe_name,
        "knob": knob,
        "knob_value": knob_value,
        "held_fixed": held_fixed,
        "primitive": first["primitive"],
        "driver": None,
        "dtype": first["dtype"],
        "m": first["m"],
        "n": first["n"],
        "k": first["k"],
        "shape_group": first.get("shape_group"),
        "row_stride": first["row_stride"],
        "col_stride": first["col_stride"],
        "strides": first["strides"],
        "layout_class": layout_class,
        "flags": flags,
        "candidate": first["candidate"],
        "width_requested": first["width_requested"],
        "width_effective": first["width_effective"],
        "placement": _placement_from_tune_manifest(manifest, first["width_requested"]),
        "host_class": eff_hc,
        "isa": first["isa"],
        "kernel": first.get("kernel"),
        "revisions": dict(first["revisions"]),
        "toolchain": first["toolchain"],
        "binary_sha256": bsha,
        "scratch_bytes": sb,
        "residual": first.get("residual"),
        "timing": timing,
        "counters": counters,
    }
    if single_sample:
        out["rep"] = first["rep"]
        out["sample"] = first["sample"]
        out["ns"] = first["ns"]
    if isinstance(manifest, dict):
        tc_meta = manifest.get("toolchain")
        if isinstance(tc_meta, dict):
            if tc_meta.get("target_cpu") is not None:
                out["target_cpu"] = tc_meta["target_cpu"]
            if tc_meta.get("rustflags") is not None:
                out["rustflags"] = tc_meta["rustflags"]
        _propagate_manifest_gate_fields(manifest, out)
    return out


def _propagate_manifest_gate_fields(manifest: dict[str, Any], out: dict[str, Any]) -> None:
    """Copy Slurm job id, frequency evidence, and row/status fields from a run manifest if present."""
    job_id = manifest.get("slurm_job_id")
    if job_id is None and isinstance(manifest.get("slurm"), dict):
        job_id = manifest["slurm"].get("job_id")
    if job_id is None and isinstance(manifest.get("environment"), dict):
        job_id = manifest["environment"].get("SLURM_JOB_ID")
    if job_id is not None and "slurm_job_id" not in out:
        out["slurm_job_id"] = job_id

    freq = manifest.get("frequency") if isinstance(manifest.get("frequency"), dict) else {}
    for key in ("freq_active_peak_min_khz", "freq_active_core_ok"):
        val = manifest.get(key)
        if val is None:
            val = freq.get(key)
        if val is not None and key not in out:
            out[key] = val

    for key in ("status", "row_status", "failed_cells", "failed", "superseded"):
        if key in manifest and manifest[key] is not None and key not in out:
            out[key] = manifest[key]


def colmat_tune_record_to_probe(
    rec: dict[str, Any],
    *,
    probe_class: str | None = None,
    host_class: str | None = None,
    manifest: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Convert one validated `colmat-tune/1` sample dict into a `colmat-probe/1` record."""
    errs = tune_sweep.validate_sample_record(rec)
    if errs:
        raise ProbeRecordError(f"invalid colmat-tune/1 record: {'; '.join(errs)}")
    return _colmat_tune_group_to_probe(
        rec,
        {int(rec["rep"]): [float(rec["ns"])]},
        probe_class=probe_class,
        host_class=host_class,
        manifest=manifest,
        single_sample=True,
    )


def load_colmat_tune_as_probe(
    path: pathlib.Path,
    *,
    probe_class: str | None = None,
    host_class: str | None = None,
    aggregate: bool = True,
) -> list[dict[str, Any]]:
    """Read a `colmat-tune/1` JSONL file or #152 run dir as `colmat-probe/1` records."""
    path = pathlib.Path(path)
    if path.is_dir():
        samples_path = path / "samples.jsonl"
        manifest_path = path / "manifest.json"
    else:
        samples_path = path
        manifest_path = path.parent / "manifest.json"
    if not samples_path.exists():
        raise FileNotFoundError(f"colmat-tune/1 samples file not found: {samples_path}")

    manifest: dict[str, Any] | None = None
    if manifest_path.exists():
        raw_m = json.loads(manifest_path.read_text(encoding="utf-8"))
        if isinstance(raw_m, dict) and raw_m.get("schema") == tune_sweep.SCHEMA_MANIFEST:
            manifest = raw_m

    raw_records: list[dict[str, Any]] = []
    for lineno, line in enumerate(samples_path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ProbeRecordError(f"{samples_path}:{lineno}: invalid JSON: {exc}") from exc
        errs = tune_sweep.validate_sample_record(rec)
        if errs:
            raise ProbeRecordError(f"{samples_path}:{lineno}: invalid colmat-tune/1: {'; '.join(errs)}")
        raw_records.append(rec)

    if not raw_records:
        raise ProbeRecordError(f"{samples_path}: contains no records")

    if not aggregate:
        return [
            colmat_tune_record_to_probe(r, probe_class=probe_class, host_class=host_class, manifest=manifest)
            for r in raw_records
        ]

    # Group by (cell, candidate, geometry/metadata) preserving first-seen order so samples
    # disagreeing on strides, flags, residual, scratch_bytes, or revisions never merge silently.
    grouped_first: dict[tuple[Any, ...], dict[str, Any]] = {}
    grouped_reps: dict[tuple[Any, ...], dict[int, list[float]]] = defaultdict(lambda: defaultdict(list))
    for rec in raw_records:
        key = (
            rec["primitive"],
            rec["dtype"],
            int(rec["m"]),
            int(rec["n"]),
            int(rec["k"]),
            rec.get("shape_group"),
            int(rec["row_stride"]),
            int(rec["col_stride"]),
            _canonical_key_part(rec["strides"]),
            _canonical_key_part(rec["flags"]),
            int(rec["width_requested"]),
            int(rec["width_effective"]),
            rec["candidate"],
            rec["isa"],
            rec.get("kernel"),
            _canonical_key_part(rec["toolchain"]),
            _canonical_key_part(rec["revisions"]),
            rec.get("binary_sha256"),
            rec.get("scratch_bytes"),
            rec.get("residual"),
        )
        if key not in grouped_first:
            grouped_first[key] = rec
        grouped_reps[key][int(rec["rep"])].append(float(rec["ns"]))

    return [
        _colmat_tune_group_to_probe(
            grouped_first[key],
            grouped_reps[key],
            probe_class=probe_class,
            host_class=host_class,
            manifest=manifest,
            single_sample=False,
        )
        for key in grouped_first
    ]


def _canonical_key_part(val: Any) -> str:
    """Stable canonical serialization for dict/list/scalar grouping-key fields."""
    return json.dumps(val, sort_keys=True, separators=(",", ":"))


def _placement_from_driver_bench(manifest: dict[str, Any] | None) -> dict[str, Any]:
    raw = manifest.get("placement") if isinstance(manifest, dict) else None
    if not raw or raw == "unpinned":
        return {"mode": "unpinned", "cpus": None, "l3_domain": None, "node": None}
    return {"mode": "declared", "cpus": str(raw), "l3_domain": None, "node": None}


_RECORDED_TIMING_ORDERS: tuple[str, ...] = tuple(o for o in TIMING_ORDERS if o != "unknown")
_MD_TABLE_SEP_CELL_RE = re.compile(r"^:?-{2,}:?$")


def _extract_driver_bench_provenance_dict(
    manifest: dict[str, Any] | None,
    *,
    source_path: pathlib.Path,
) -> dict[str, Any]:
    if not isinstance(manifest, dict):
        return {}
    prov = manifest.get("provenance")
    if prov is None:
        return {}
    if not isinstance(prov, dict):
        raise ProbeRecordError(f"{source_path}: manifest 'provenance' must be a mapping")
    return prov


def _extract_driver_bench_field(
    manifest: dict[str, Any],
    prov: dict[str, Any],
    field: str,
    *,
    source_path: pathlib.Path,
) -> Any:
    v_prov = prov.get(field)
    v_top = manifest.get(field)
    if v_prov is not None and v_top is not None and (type(v_prov) is not type(v_top) or v_prov != v_top):
        raise ProbeRecordError(
            f"{source_path}: conflicting manifest values for {field!r}: provenance={v_prov!r} vs top-level={v_top!r}"
        )
    return v_prov if v_prov is not None else v_top


def _extract_driver_bench_timing_order(
    manifest: dict[str, Any] | None,
    *,
    source_path: pathlib.Path,
) -> str | None:
    """Read recorded timing order from a driver-bench manifest without inventing a default."""
    if not isinstance(manifest, dict):
        return None
    prov = _extract_driver_bench_provenance_dict(manifest, source_path=source_path)
    timing_obj = manifest.get("timing")
    if timing_obj is not None and not isinstance(timing_obj, dict):
        raise ProbeRecordError(f"{source_path}: manifest 'timing' must be a mapping")

    candidates: list[tuple[str, Any]] = []
    if isinstance(timing_obj, dict) and timing_obj.get("order") is not None:
        candidates.append(("timing.order", timing_obj["order"]))
    for key in ("timing_order", "interleave", "order"):
        if prov.get(key) is not None:
            candidates.append((f"provenance.{key}", prov[key]))
    for key in ("timing_order", "interleave"):
        if manifest.get(key) is not None:
            candidates.append((key, manifest[key]))

    if not candidates:
        return None

    validated: list[tuple[str, str]] = []
    for loc, raw in candidates:
        if not isinstance(raw, str) or raw not in _RECORDED_TIMING_ORDERS:
            raise ProbeRecordError(
                f"{source_path}: invalid {loc}={raw!r} in manifest; expected one of {_RECORDED_TIMING_ORDERS}"
            )
        validated.append((loc, raw))

    distinct = {val for _, val in validated}
    if len(distinct) > 1:
        detail = ", ".join(f"{loc}={val!r}" for loc, val in validated)
        raise ProbeRecordError(f"{source_path}: conflicting timing order in manifest ({detail})")
    return validated[0][1]


def _extract_driver_bench_summary_provenance(
    manifest: dict[str, Any],
    *,
    summary_path: pathlib.Path,
) -> tuple[int, int, str, int | None, str]:
    """Read required width/layout/order provenance from manifest for summary.md imports.

    Raises `ProbeRecordError` if any required field is absent, invalid, or contradictory,
    refusing to invent values that `check_record_against_grid` later checks.
    """
    prov = _extract_driver_bench_provenance_dict(manifest, source_path=summary_path)

    raw_w_req = _extract_driver_bench_field(manifest, prov, "width_requested", source_path=summary_path)
    if raw_w_req is None:
        raise ProbeRecordError(
            f"{summary_path}: width_requested not recorded in manifest/summary; refusing to invent it"
        )
    if not _is_pos_int(raw_w_req):
        raise ProbeRecordError(
            f"{summary_path}: invalid width_requested={raw_w_req!r} in manifest; expected positive integer"
        )

    raw_w_eff = _extract_driver_bench_field(manifest, prov, "width_effective", source_path=summary_path)
    if raw_w_eff is None:
        raise ProbeRecordError(
            f"{summary_path}: width_effective not recorded in manifest/summary; refusing to invent it"
        )
    if not _is_pos_int(raw_w_eff):
        raise ProbeRecordError(
            f"{summary_path}: invalid width_effective={raw_w_eff!r} in manifest; expected positive integer"
        )

    raw_lc = _extract_driver_bench_field(manifest, prov, "layout_class", source_path=summary_path)
    raw_layout = _extract_driver_bench_field(manifest, prov, "layout", source_path=summary_path)
    raw_ld_pad = _extract_driver_bench_field(manifest, prov, "ld_pad", source_path=summary_path)
    if raw_ld_pad is not None and not _is_nonneg_int(raw_ld_pad):
        raise ProbeRecordError(
            f"{summary_path}: invalid ld_pad={raw_ld_pad!r} in manifest; expected non-negative integer"
        )

    if raw_lc is None and raw_layout is None:
        raise ProbeRecordError(
            f"{summary_path}: layout_class not recorded in manifest/summary; refusing to invent it"
        )
    if raw_lc is not None and not _is_nonempty_str(raw_lc):
        raise ProbeRecordError(f"{summary_path}: invalid layout_class={raw_lc!r} in manifest")
    if raw_layout is not None and not _is_nonempty_str(raw_layout):
        raise ProbeRecordError(f"{summary_path}: invalid layout={raw_layout!r} in manifest")

    if raw_lc is not None:
        eff_lc = raw_lc.strip().lower()
        if eff_lc not in LAYOUT_CLASSES or eff_lc == "none":
            raise ProbeRecordError(f"{summary_path}: unsupported layout_class={raw_lc!r} in manifest")
        if raw_layout is not None:
            lay_norm = raw_layout.strip().lower()
            if eff_lc in ("col-major", "col-major-padded", "col-major-pow2"):
                ok_layouts = ("f", "col", "col-major", eff_lc)
            elif eff_lc in ("row-major", "row-major-padded", "row-major-pow2"):
                ok_layouts = ("c", "row", "row-major", eff_lc)
            else:
                ok_layouts = (eff_lc,)
            if lay_norm not in ok_layouts:
                raise ProbeRecordError(
                    f"{summary_path}: manifest layout_class={raw_lc!r} contradicts layout={raw_layout!r}"
                )
    else:
        lay_norm = raw_layout.strip().lower()
        if lay_norm in ("f", "col", "col-major", "c", "row", "row-major"):
            eff_lc = classify_layout(lay_norm, raw_ld_pad if raw_ld_pad is not None else 0)
        elif lay_norm in LAYOUT_CLASSES and lay_norm != "none":
            eff_lc = lay_norm
        else:
            raise ProbeRecordError(f"{summary_path}: unsupported layout={raw_layout!r} in manifest")

    if eff_lc in ("col-major", "col-major-pow2", "row-major", "row-major-pow2"):
        if raw_ld_pad is not None and raw_ld_pad != 0:
            raise ProbeRecordError(
                f"{summary_path}: manifest layout_class={eff_lc!r} contradicts ld_pad={raw_ld_pad}"
            )
    elif eff_lc in ("col-major-padded", "row-major-padded"):
        if raw_ld_pad is None or raw_ld_pad <= 0:
            raise ProbeRecordError(
                f"{summary_path}: layout_class={eff_lc!r} requires positive ld_pad in manifest; "
                f"refusing to invent strides"
            )
    else:
        raise ProbeRecordError(
            f"{summary_path}: layout_class={eff_lc!r} cannot reconstruct strides from summary.md without samples.jsonl"
        )

    timing_order = _extract_driver_bench_timing_order(manifest, source_path=summary_path)
    if timing_order is None:
        raise ProbeRecordError(
            f"{summary_path}: timing.order not recorded in manifest/summary; refusing to invent it"
        )

    return int(raw_w_req), int(raw_w_eff), eff_lc, raw_ld_pad, timing_order


def _driver_bench_summary_geometry(
    n: int,
    layout_class: str,
    ld_pad: int | None,
) -> tuple[int, int, dict[str, Any]]:
    pad = ld_pad if ld_pad is not None else 0
    flags: dict[str, Any] = {"layout": layout_class}
    if ld_pad is not None:
        flags["ld_pad"] = ld_pad
    if layout_class in ("col-major", "col-major-pow2", "col-major-padded"):
        return 1, n + pad, flags
    return n + pad, 1, flags


def _load_driver_bench_samples(
    samples_path: pathlib.Path,
    manifest: dict[str, Any] | None,
    *,
    host_class: str | None = None,
    harness_rev: str | None = None,
) -> list[dict[str, Any]]:
    manifest_order = _extract_driver_bench_timing_order(manifest, source_path=samples_path)
    raw_records: list[dict[str, Any]] = []
    for lineno, line in enumerate(samples_path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ProbeRecordError(f"{samples_path}:{lineno}: invalid JSON: {exc}") from exc
        if not isinstance(rec, dict) or rec.get("schema") != SCHEMA_DRIVER_BENCH:
            raise ProbeRecordError(
                f"{samples_path}:{lineno}: expected schema {SCHEMA_DRIVER_BENCH!r}, got {rec.get('schema') if isinstance(rec, dict) else type(rec).__name__!r}"
            )
        for req_str in ("primitive", "dtype", "candidate", "isa", "toolchain"):
            if not _is_nonempty_str(rec.get(req_str)):
                raise ProbeRecordError(f"{samples_path}:{lineno}: missing or invalid {req_str!r}")
        for req_pos in ("m", "n", "width_requested", "width_effective"):
            if not _is_pos_int(rec.get(req_pos)):
                raise ProbeRecordError(f"{samples_path}:{lineno}: missing or invalid {req_pos!r}")
        for req_nn in ("rep", "sample", "ns"):
            if not _is_nonneg_int(rec.get(req_nn)):
                raise ProbeRecordError(f"{samples_path}:{lineno}: missing or invalid {req_nn!r}")
        for opt_pos in ("row_stride", "col_stride"):
            if rec.get(opt_pos) is not None and not _is_pos_int(rec.get(opt_pos)):
                raise ProbeRecordError(f"{samples_path}:{lineno}: invalid {opt_pos!r}: {rec.get(opt_pos)!r}")
        if rec.get("flags") is not None and not isinstance(rec.get("flags"), dict):
            raise ProbeRecordError(f"{samples_path}:{lineno}: 'flags' must be null or a mapping")
        if rec.get("timing_order") is not None:
            s_order = rec.get("timing_order")
            if not isinstance(s_order, str) or s_order not in _RECORDED_TIMING_ORDERS:
                raise ProbeRecordError(
                    f"{samples_path}:{lineno}: invalid timing_order={s_order!r}; expected one of {_RECORDED_TIMING_ORDERS}"
                )
            if manifest_order is not None and s_order != manifest_order:
                raise ProbeRecordError(
                    f"{samples_path}:{lineno}: sample timing_order={s_order!r} disagrees with manifest timing.order={manifest_order!r}"
                )
        if not isinstance(rec.get("revisions"), dict) or not rec["revisions"]:
            raise ProbeRecordError(f"{samples_path}:{lineno}: missing or invalid 'revisions'")
        raw_records.append(rec)
    if not raw_records:
        raise ProbeRecordError(f"{samples_path}: contains no driver-bench/1 records")

    harness_info = manifest.get("harness") if isinstance(manifest, dict) else None
    raw_h_commit = harness_rev or (
        harness_info.get("commit") if isinstance(harness_info, dict) else None
    )
    if not _is_nonempty_str(raw_h_commit):
        raise ProbeRecordError("harness commit not recorded in manifest/summary")
    h_commit = raw_h_commit.strip()
    h_dirty = bool(harness_info.get("dirty", False)) if isinstance(harness_info, dict) else False
    host_info = manifest.get("host") if isinstance(manifest, dict) else None
    placement = _placement_from_driver_bench(manifest)

    grouped_first: dict[tuple[Any, ...], dict[str, Any]] = {}
    grouped_reps: dict[tuple[Any, ...], dict[int, list[float]]] = defaultdict(lambda: defaultdict(list))
    for rec in raw_records:
        key = (
            rec["primitive"],
            rec["dtype"],
            int(rec["m"]),
            int(rec["n"]),
            rec.get("k"),
            rec.get("row_stride"),
            rec.get("col_stride"),
            _canonical_key_part(rec.get("flags")),
            rec["candidate"],
            int(rec["width_requested"]),
            int(rec["width_effective"]),
            rec["isa"],
            _canonical_key_part(rec["toolchain"]),
            _canonical_key_part(rec["revisions"]),
            rec.get("binary_sha256"),
            rec.get("scratch_bytes"),
            rec.get("residual"),
            rec.get("timing_order"),
        )
        if key not in grouped_first:
            grouped_first[key] = rec
        grouped_reps[key][int(rec["rep"])].append(float(rec["ns"]))

    out: list[dict[str, Any]] = []
    for key, first in grouped_first.items():
        eff_order = manifest_order or first.get("timing_order")
        if eff_order is None:
            raise ProbeRecordError(
                f"{samples_path}: timing.order not recorded in manifest/samples; refusing to invent it"
            )
        driver = first["primitive"]
        n = int(first["n"])
        m = int(first["m"])
        raw_rs = first.get("row_stride")
        raw_cs = first.get("col_stride")
        raw_flags = first.get("flags")
        flags = dict(raw_flags) if isinstance(raw_flags, dict) else None

        raw_layout = flags.get("layout") if isinstance(flags, dict) else None
        raw_order = flags.get("order") if isinstance(flags, dict) else None
        if raw_layout is not None and not _is_nonempty_str(raw_layout):
            raise ProbeRecordError(f"{samples_path}: invalid flags.layout={raw_layout!r}")
        if raw_order is not None and not _is_nonempty_str(raw_order):
            raise ProbeRecordError(f"{samples_path}: invalid flags.order={raw_order!r}")
        raw_ld_pad = flags.get("ld_pad") if isinstance(flags, dict) else None
        if raw_ld_pad is not None and not _is_nonneg_int(raw_ld_pad):
            raise ProbeRecordError(f"{samples_path}: invalid flags.ld_pad={raw_ld_pad!r}")

        layout_raw: str | None = raw_layout or raw_order
        if layout_raw is not None:
            layout_norm = layout_raw.strip().lower()
            valid_layout_tokens = ("f", "col", "col-major", "c", "row", "row-major") + tuple(
                lc for lc in LAYOUT_CLASSES if lc != "none"
            )
            if layout_norm not in valid_layout_tokens:
                raise ProbeRecordError(f"{samples_path}: unsupported layout/order {layout_raw!r} in sample flags")
            is_row_major_hint = layout_norm in ("c", "row", "row-major", "row-major-padded", "row-major-pow2")
        else:
            layout_norm = None
            is_row_major_hint = False

        if raw_rs is not None and raw_cs is not None:
            row_stride = int(raw_rs)
            col_stride = int(raw_cs)
            if layout_raw is not None:
                if is_row_major_hint and col_stride == 1:
                    ld_pad = max(0, row_stride - n)
                    layout_class = classify_layout(layout_raw, ld_pad)
                elif row_stride == 1:
                    ld_pad = max(0, col_stride - m)
                    layout_class = classify_layout(layout_raw, ld_pad)
                elif col_stride == 1:
                    ld_pad = max(0, row_stride - n)
                    layout_class = classify_layout(layout_raw, ld_pad)
                else:
                    layout_class = layout_norm if layout_norm in ("packed", "strided") else "strided"
            else:
                # No flags.layout/order recorded; infer layout only when recorded strides are unambiguous.
                if row_stride == 1 and col_stride == 1:
                    raise ProbeRecordError(
                        f"{samples_path}: layout not recorded in sample flags and strides [1, 1] are ambiguous; "
                        f"refusing to invent it"
                    )
                if row_stride == 1:
                    ld_pad = max(0, col_stride - m)
                    layout_class = classify_layout("col-major", ld_pad)
                elif col_stride == 1:
                    ld_pad = max(0, row_stride - n)
                    layout_class = classify_layout("row-major", ld_pad)
                else:
                    layout_class = "strided"
        else:
            if layout_raw is None:
                raise ProbeRecordError(
                    f"{samples_path}: layout/strides not recorded in sample; refusing to invent it"
                )
            if layout_norm in ("packed", "strided"):
                raise ProbeRecordError(
                    f"{samples_path}: layout={layout_raw!r} requires explicit row_stride and col_stride; "
                    f"refusing to invent strides"
                )
            if layout_norm in ("col-major-padded", "row-major-padded"):
                if is_row_major_hint and raw_rs is None and (raw_ld_pad is None or raw_ld_pad <= 0):
                    raise ProbeRecordError(
                        f"{samples_path}: layout={layout_raw!r} requires row_stride or positive flags.ld_pad; "
                        f"refusing to invent strides"
                    )
                if not is_row_major_hint and raw_cs is None and (raw_ld_pad is None or raw_ld_pad <= 0):
                    raise ProbeRecordError(
                        f"{samples_path}: layout={layout_raw!r} requires col_stride or positive flags.ld_pad; "
                        f"refusing to invent strides"
                    )
            flag_ld_pad = int(raw_ld_pad) if raw_ld_pad is not None else 0
            if is_row_major_hint:
                col_stride = int(raw_cs) if raw_cs is not None else 1
                if raw_rs is not None:
                    row_stride = int(raw_rs)
                    ld_pad = max(0, row_stride - n)
                else:
                    ld_pad = flag_ld_pad
                    row_stride = n + ld_pad
                layout_class = classify_layout(layout_raw, ld_pad)
            else:
                row_stride = int(raw_rs) if raw_rs is not None else 1
                if raw_cs is not None:
                    col_stride = int(raw_cs)
                    ld_pad = max(0, col_stride - m)
                else:
                    ld_pad = flag_ld_pad
                    col_stride = m + ld_pad
                layout_class = classify_layout(layout_raw, ld_pad)

        eff_hc = host_class or derive_host_class(isa=first.get("isa"), host=host_info)
        revs = dict(first.get("revisions") or {})
        sample_h = revs.get("harness")
        if sample_h is not None:
            if not _is_nonempty_str(sample_h):
                raise ProbeRecordError(f"{samples_path}: invalid sample revisions.harness={sample_h!r}")
            if sample_h.strip() != h_commit:
                raise ProbeRecordError(
                    f"{samples_path}: conflicting harness commit: "
                    f"sample revisions.harness={sample_h.strip()!r} vs manifest={h_commit!r}"
                )
        sample_h_dirty = revs.get("harness_dirty")
        if (
            sample_h_dirty is not None
            and isinstance(harness_info, dict)
            and "dirty" in harness_info
            and (type(sample_h_dirty) is not bool or sample_h_dirty != h_dirty)
        ):
            raise ProbeRecordError(
                f"{samples_path}: conflicting harness_dirty: "
                f"sample revisions.harness_dirty={sample_h_dirty!r} vs manifest={h_dirty!r}"
            )
        revs["harness"] = h_commit
        revs["harness_dirty"] = h_dirty
        sb = first.get("scratch_bytes")
        counters = {"scratch_bytes": int(sb)} if sb is not None else None
        rec_out = {
            "schema": SCHEMA_PROBE,
            "source_schema": SCHEMA_DRIVER_BENCH,
            "class": "V",
            "probe": "driver-bench",
            "knob": "candidate",
            "knob_value": first["candidate"],
            "held_fixed": {
                "driver": driver,
                "dtype": first["dtype"],
                "n": n,
                "width_requested": int(first["width_requested"]),
                "layout_class": layout_class,
            },
            "primitive": None,
            "driver": driver,
            "dtype": first["dtype"],
            "m": m,
            "n": n,
            "k": first.get("k"),
            "row_stride": row_stride,
            "col_stride": col_stride,
            "strides": {"a": [row_stride, col_stride]},
            "layout_class": layout_class,
            "flags": flags,
            "candidate": first["candidate"],
            "width_requested": int(first["width_requested"]),
            "width_effective": int(first["width_effective"]),
            "placement": placement,
            "host_class": eff_hc,
            "isa": first["isa"],
            "kernel": None,
            "revisions": revs,
            "toolchain": first["toolchain"],
            "binary_sha256": first.get("binary_sha256"),
            "scratch_bytes": int(sb) if sb is not None else None,
            "residual": first.get("residual"),
            "timing": summarize_timing(grouped_reps[key], order=eff_order),
            "counters": counters,
        }
        if isinstance(manifest, dict):
            _propagate_manifest_gate_fields(manifest, rec_out)
        out.append(rec_out)
    return out


_SUMMARY_HOST_RE = re.compile(
    r"^Host:\s*(?P<model>.+?)\s*\((?P<machine>[^,]+),\s*(?P<isa>[^)]+)\),\s*placement:\s*(?P<placement>[^.]+)\.\s*(?P<toolchain>.+?)\.\s*$"
)
_SUMMARY_REV_PAIR_RE = re.compile(r"([A-Za-z0-9_.-]+)\s+`([0-9a-fA-F]+)`")


def _load_driver_bench_summary(
    run_dir: pathlib.Path,
    manifest: dict[str, Any],
    *,
    host_class: str | None = None,
) -> list[dict[str, Any]]:
    """Read a published #224 driver-bench run (`manifest.json` + `summary.md`) as class `V`."""
    summary_path = run_dir / "summary.md"
    if not summary_path.exists():
        raise FileNotFoundError(f"driver-bench summary not found: {summary_path}")

    lines = summary_path.read_text(encoding="utf-8").splitlines()
    isa: str | None = None
    toolchain: str | None = None
    revs_map: dict[str, str] = {}

    for line in lines[:5]:
        m_host = _SUMMARY_HOST_RE.match(line.strip())
        if m_host:
            isa = m_host.group("isa").strip()
            toolchain = m_host.group("toolchain").strip()
        if line.startswith("Revisions:"):
            for name, rev in _SUMMARY_REV_PAIR_RE.findall(line):
                revs_map[name] = rev

    if not isa or not toolchain:
        raise ProbeRecordError(f"{summary_path}: could not parse Host/ISA/toolchain header")

    harness_info = manifest.get("harness") if isinstance(manifest.get("harness"), dict) else {}
    raw_h_commit = harness_info.get("commit") or revs_map.get("harness")
    if not _is_nonempty_str(raw_h_commit):
        raise ProbeRecordError("harness commit not recorded in manifest/summary")
    h_commit = raw_h_commit.strip()
    h_dirty = bool(harness_info.get("dirty", False))
    host_info = manifest.get("host") or {}
    eff_hc = host_class or derive_host_class(isa=isa, host=host_info)
    placement = _placement_from_driver_bench(manifest)

    width_requested, width_effective, layout_class, ld_pad, timing_order = (
        _extract_driver_bench_summary_provenance(manifest, summary_path=summary_path)
    )

    out: list[dict[str, Any]] = []
    header_cols: int | None = None
    for lineno, raw_line in enumerate(lines, 1):
        line = raw_line.strip()
        if not line.startswith("|"):
            continue
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) >= 8 and [c.lower() for c in cols[:4]] == ["primitive", "dtype", "n", "candidate"]:
            if len(cols) not in (8, 9) or (len(cols) == 9 and cols[8].lower() != "ratio"):
                raise ProbeRecordError(
                    f"{summary_path}:{lineno}: malformed summary table header "
                    f"(expected 8 columns or 9 with 'ratio', got {cols!r})"
                )
            header_cols = len(cols)
            continue
        if len(cols) >= 8 and all(_MD_TABLE_SEP_CELL_RE.match(c) for c in cols):
            continue
        if len(cols) not in (8, 9) or (header_cols is not None and len(cols) != header_cols):
            expected_desc = f"{header_cols}" if header_cols is not None else "8 or 9"
            raise ProbeRecordError(
                f"{summary_path}:{lineno}: malformed summary table row "
                f"(expected {expected_desc} columns, got {len(cols)})"
            )
        # Optional 9th column is driver-bench/summarize.py's `ratio` (empty on baseline rows,
        # positive finite float on candidate rows); refuse arbitrary non-ratio trailing cells.
        if len(cols) == 9 and cols[8] != "":
            try:
                ratio_val = float(cols[8])
            except ValueError as exc:
                raise ProbeRecordError(
                    f"{summary_path}:{lineno}: invalid 9th column (ratio) {cols[8]!r}"
                ) from exc
            if not math.isfinite(ratio_val) or ratio_val <= 0.0:
                raise ProbeRecordError(
                    f"{summary_path}:{lineno}: invalid 9th column (ratio) {cols[8]!r}"
                )
        driver, dtype, n_str, cand, med_s, iqr_s, min_s, reps_s = cols[:8]
        try:
            n = int(n_str)
            med_ns = round(float(med_s) * 1000.0, 6)
            min_ns = round(float(min_s) * 1000.0, 6)
            if "\u2013" in iqr_s:
                q25_s, q75_s = iqr_s.split("\u2013", 1)
            elif "--" in iqr_s:
                q25_s, q75_s = iqr_s.split("--", 1)
            else:
                raise ValueError(f"unrecognized IQR range {iqr_s!r}")
            q25_ns = round(float(q25_s) * 1000.0, 6)
            q75_ns = round(float(q75_s) * 1000.0, 6)
            iqr_ns = round(max(0.0, q75_ns - q25_ns), 6)
            rep_meds_ns = [round(float(x.strip()) * 1000.0, 6) for x in reps_s.split("/") if x.strip()]
            if not rep_meds_ns:
                raise ValueError("empty rep medians")
        except ValueError as exc:
            raise ProbeRecordError(f"{summary_path}:{lineno}: failed to parse table row: {exc}") from exc

        cand_rev = revs_map.get(cand)
        if not cand_rev:
            raise ProbeRecordError(f"{summary_path}:{lineno}: no revision recorded for candidate {cand!r}")
        revs = {cand: cand_rev, "harness": h_commit, "harness_dirty": h_dirty}
        row_stride, col_stride, flags = _driver_bench_summary_geometry(n, layout_class, ld_pad)
        rec_out = {
            "schema": SCHEMA_PROBE,
            "source_schema": SCHEMA_DRIVER_BENCH,
            "class": "V",
            "probe": "driver-bench",
            "knob": "candidate",
            "knob_value": cand,
            "held_fixed": {
                "driver": driver,
                "dtype": dtype,
                "n": n,
                "width_requested": width_requested,
                "layout_class": layout_class,
            },
            "primitive": None,
            "driver": driver,
            "dtype": dtype,
            "m": n,
            "n": n,
            "k": None,
            "row_stride": row_stride,
            "col_stride": col_stride,
            "strides": {"a": [row_stride, col_stride]},
            "layout_class": layout_class,
            "flags": flags,
            "candidate": cand,
            "width_requested": width_requested,
            "width_effective": width_effective,
            "placement": placement,
            "host_class": eff_hc,
            "isa": isa,
            "kernel": None,
            "revisions": revs,
            "toolchain": toolchain,
            "binary_sha256": None,
            "timing": {
                "median_ns": med_ns,
                "iqr_ns": iqr_ns,
                "q25_ns": q25_ns,
                "q75_ns": q75_ns,
                "min_ns": min_ns,
                "rep_medians_ns": rep_meds_ns,
                "sample_count": None,
                "order": timing_order,
            },
            "counters": None,
        }
        _propagate_manifest_gate_fields(manifest, rec_out)
        out.append(rec_out)
    if not out:
        raise ProbeRecordError(f"{summary_path}: no data rows found in driver-bench summary")
    return out


def load_driver_bench_as_probe(
    path: pathlib.Path,
    *,
    host_class: str | None = None,
    harness_rev: str | None = None,
) -> list[dict[str, Any]]:
    """Read a #224 `driver-bench/1` run dir (`manifest.json` + `samples.jsonl` or `summary.md`) or JSONL."""
    path = pathlib.Path(path)
    if path.is_dir():
        manifest_path = path / "manifest.json"
        if not manifest_path.exists():
            raise FileNotFoundError(f"driver-bench manifest not found: {manifest_path}")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if not isinstance(manifest, dict) or manifest.get("schema") != SCHEMA_DRIVER_BENCH:
            raise ProbeRecordError(
                f"{manifest_path}: expected schema {SCHEMA_DRIVER_BENCH!r}, got {manifest.get('schema') if isinstance(manifest, dict) else type(manifest).__name__!r}"
            )
        samples_path = path / "samples.jsonl"
        if samples_path.exists():
            return _load_driver_bench_samples(
                samples_path, manifest, host_class=host_class, harness_rev=harness_rev
            )
        return _load_driver_bench_summary(path, manifest, host_class=host_class)

    if path.name == "manifest.json" or path.name == "summary.md":
        return load_driver_bench_as_probe(path.parent, host_class=host_class, harness_rev=harness_rev)

    manifest_path = path.parent / "manifest.json"
    manifest = None
    if manifest_path.exists():
        raw_m = json.loads(manifest_path.read_text(encoding="utf-8"))
        if isinstance(raw_m, dict) and raw_m.get("schema") == SCHEMA_DRIVER_BENCH:
            manifest = raw_m
    return _load_driver_bench_samples(path, manifest, host_class=host_class, harness_rev=harness_rev)


def _peek_first_jsonl_schema(path: pathlib.Path) -> str | None:
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        obj = json.loads(line)
        return obj.get("schema") if isinstance(obj, dict) else None
    return None


def read_probe_records(
    path: pathlib.Path,
    *,
    probe_class: str | None = None,
    host_class: str | None = None,
    aggregate: bool = True,
) -> list[dict[str, Any]]:
    """Auto-detect and load `colmat-probe/1`, `colmat-tune/1` (#152), or `driver-bench/1` (#224)."""
    path = pathlib.Path(path)
    if not path.exists():
        raise FileNotFoundError(f"probe record path not found: {path}")

    if path.is_dir():
        mpath = path / "manifest.json"
        if mpath.exists():
            manifest = json.loads(mpath.read_text(encoding="utf-8"))
            mschema = manifest.get("schema") if isinstance(manifest, dict) else None
            if mschema == SCHEMA_DRIVER_BENCH:
                return load_driver_bench_as_probe(path, host_class=host_class)
            if mschema == tune_sweep.SCHEMA_MANIFEST:
                return load_colmat_tune_as_probe(
                    path, probe_class=probe_class, host_class=host_class, aggregate=aggregate
                )
        for candidate_name in ("records.jsonl", "samples.jsonl"):
            cpath = path / candidate_name
            if cpath.exists():
                return read_probe_records(
                    cpath, probe_class=probe_class, host_class=host_class, aggregate=aggregate
                )
        raise ProbeRecordError(f"{path}: unrecognized run directory (no manifest.json, records.jsonl, or samples.jsonl)")

    if path.name in ("manifest.json", "summary.md"):
        return read_probe_records(
            path.parent, probe_class=probe_class, host_class=host_class, aggregate=aggregate
        )

    schema = _peek_first_jsonl_schema(path)
    if schema == SCHEMA_PROBE:
        records: list[dict[str, Any]] = []
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ProbeRecordError(f"{path}:{lineno}: invalid JSON: {exc}") from exc
            records.append(rec)
        return records
    if schema == SCHEMA_TUNE:
        return load_colmat_tune_as_probe(
            path, probe_class=probe_class, host_class=host_class, aggregate=aggregate
        )
    if schema == SCHEMA_DRIVER_BENCH:
        return load_driver_bench_as_probe(path, host_class=host_class)
    raise ProbeRecordError(f"{path}: unsupported or missing record schema {schema!r}")


def detect_probe_source_schema(path: pathlib.Path) -> str | None:
    """Detect the on-disk record schema of `path` without trusting forged `source_schema` fields."""
    path = pathlib.Path(path)
    if not path.exists():
        return None
    if path.is_dir():
        mpath = path / "manifest.json"
        if mpath.exists():
            manifest = json.loads(mpath.read_text(encoding="utf-8"))
            mschema = manifest.get("schema") if isinstance(manifest, dict) else None
            if mschema == SCHEMA_DRIVER_BENCH:
                return SCHEMA_DRIVER_BENCH
            if mschema == tune_sweep.SCHEMA_MANIFEST:
                return SCHEMA_TUNE
        for candidate_name in ("records.jsonl", "samples.jsonl"):
            cpath = path / candidate_name
            if cpath.exists():
                return _peek_first_jsonl_schema(cpath)
        return None
    if path.name in ("manifest.json", "summary.md"):
        return detect_probe_source_schema(path.parent)
    return _peek_first_jsonl_schema(path)


def _check_run_manifest_status(path: pathlib.Path) -> list[str]:
    """Check sibling/directory `manifest.json` or `run.yaml` for failed/superseded status or failed_cells."""
    errors: list[str] = []
    run_dir = path if path.is_dir() else path.parent

    mpath = run_dir / "manifest.json"
    if mpath.is_file():
        try:
            doc = json.loads(mpath.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{mpath}: invalid JSON: {exc}")
        else:
            if isinstance(doc, dict):
                _validate_row_status(doc, errors, context=str(mpath))

    ypath = run_dir / "run.yaml"
    if ypath.is_file():
        try:
            import yaml

            ydoc = yaml.safe_load(ypath.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{ypath}: failed to parse YAML: {exc}")
        else:
            if isinstance(ydoc, dict):
                _validate_row_status(ydoc, errors, context=str(ypath))

    return errors


def validate_probe_path(
    path: pathlib.Path,
    *,
    probe_class: str | None = None,
    host_class: str | None = None,
    strict_binary_sha256: bool = False,
    aggregate: bool = True,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Load `path` as `colmat-probe/1` and validate every record. Returns `(records, errors)`."""
    path = pathlib.Path(path)
    try:
        source_schema = detect_probe_source_schema(path)
        records = read_probe_records(
            path, probe_class=probe_class, host_class=host_class, aggregate=aggregate
        )
    except (OSError, json.JSONDecodeError, ProbeRecordError) as exc:
        return [], [str(exc)]
    is_legacy = source_schema in LEGACY_SCHEMAS
    errors: list[str] = _check_run_manifest_status(path)
    if not records:
        errors.append(f"{path}: contains no records")
    for idx, rec in enumerate(records, 1):
        for err in validate_probe_record(
            rec,
            strict_binary_sha256=strict_binary_sha256 or not is_legacy,
            legacy=is_legacy,
        ):
            errors.append(f"{path}[{idx}]: {err}")
    return records, errors


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="validate a colmat-probe/1, colmat-tune/1, or driver-bench/1 path")
    p_val.add_argument("paths", nargs="+", help="record file(s) or run director(y/ies) to validate")
    p_val.add_argument("--class", dest="probe_class", default=None, help="override class for legacy colmat-tune/1 (B1 or T3)")
    p_val.add_argument("--host-class", default=None, help="override host_class when reading legacy records")
    p_val.add_argument("--strict-sha", action="store_true", help="require non-null 64-char binary_sha256")
    p_val.add_argument("--per-sample", action="store_true", help="do not aggregate colmat-tune/1 samples per cell")

    p_read = sub.add_parser("read", help="read a record path as colmat-probe/1 JSONL on stdout")
    p_read.add_argument("path", help="record file or run directory")
    p_read.add_argument("--class", dest="probe_class", default=None, help="override class for legacy colmat-tune/1 (B1 or T3)")
    p_read.add_argument("--host-class", default=None, help="override host_class when reading legacy records")
    p_read.add_argument("--per-sample", action="store_true", help="do not aggregate colmat-tune/1 samples per cell")
    p_read.add_argument("--limit", type=int, default=None, help="print at most N records")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "validate":
        failed = False
        for raw in args.paths:
            p = pathlib.Path(raw)
            records, errors = validate_probe_path(
                p,
                probe_class=args.probe_class,
                host_class=args.host_class,
                strict_binary_sha256=args.strict_sha,
                aggregate=not args.per_sample,
            )
            if errors:
                failed = True
                for err in errors:
                    print(f"FAIL: {err}", file=sys.stderr)
            else:
                classes = sorted({r["class"] for r in records})
                hcs = sorted({r["host_class"] for r in records})
                print(
                    f"OK: {raw} ({len(records)} colmat-probe/1 record(s), "
                    f"class={','.join(classes)}, host_class={','.join(hcs)})"
                )
        return 1 if failed else 0

    records, errors = validate_probe_path(
        pathlib.Path(args.path),
        probe_class=args.probe_class,
        host_class=args.host_class,
        aggregate=not args.per_sample,
    )
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    limit = args.limit if args.limit is not None else len(records)
    for rec in records[:limit]:
        print(json.dumps(rec, sort_keys=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

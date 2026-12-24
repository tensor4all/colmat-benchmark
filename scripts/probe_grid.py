#!/usr/bin/env python3
"""Declared YAML probe grids, execution planner, and grid-membership verifier (colmat-benchmark#267).

Implements design §8.2 step 1 (`kernel-selection.md`) and §3–§4 (`colmat-benchmark-probes.md`):
  - Every probe class has a declared YAML grid (`schema: colmat-probe-grid/1`).
  - What is timed must be in the declaration; nothing is timed that is not declared
    (`expand_probe_cells` refuses undeclared filters; `check_record_against_grid` refuses any
    record whose target, shape, dtype, layout, width, or candidate is not declared).
  - Counting probes (`S1`, `F1`, `C`) carry counters and no timing and skip the idle gate, so
    they can run on any host and in CI without a hardware profile or `pinned.sh`.
  - Timing probes reuse #152 (`scripts/tune_sweep.py`) and `campaign_toolkit` (`descriptor`,
    `hostinfo`, `frequency`, `record_run.frequency_observer`, `benchmarks/scripts/pinned.sh`).

CLI usage:
    python3 scripts/probe_grid.py validate [grid.yaml ...]
    python3 scripts/probe_grid.py dry-run --grid benchmarks/probes/T3-width-choice.yaml [--profile evo2-zen5-16c]
    python3 scripts/probe_grid.py check-records --grid benchmarks/probes/T3-width-choice.yaml <records>
"""
from __future__ import annotations

import argparse
import math
import pathlib
import sys
from typing import Any

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_record  # noqa: E402
import tune_sweep  # noqa: E402

SCHEMA_PROBE_GRID = "colmat-probe-grid/1"
SUPPORTED_IDLE_GATES = ("required", "skip")
SUPPORTED_CORRECTNESS_ON_FAILURE = ("drop_candidate_from_cell", "fail_run", "report")
SUPPORTED_PRODUCER_STATUSES = ("wired", "pending")


class ProbeGridError(tune_sweep.GridError):
    """Raised when a declared probe grid YAML is malformed, inconsistent, or violates class rules."""


def _is_pos_int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v > 0


def _is_nonneg_int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool) and v >= 0


def _is_nonempty_str(v: Any) -> bool:
    return isinstance(v, str) and bool(v.strip())


def _parse_probe_shape(entry: Any, group: str, *, allow_null_k: bool) -> dict[str, Any]:
    """Parse one declared shape, with its optional `targets` restriction and source stride `ld`.

    `targets: [...]` reserves the shape for those targets; a target named by any shape runs only on
    the shapes naming it. `ld` (which requires `targets`) is the column stride of a column-major
    operand: it replaces the `orders` axis for that shape.
    """
    shape = _parse_probe_dims(entry, group, allow_null_k=allow_null_k)
    if not isinstance(entry, dict):
        return shape
    targets = entry.get("targets")
    if targets is not None:
        if not isinstance(targets, list) or not targets or not all(_is_nonempty_str(t) for t in targets):
            raise ProbeGridError(f"shape {entry!r} in group {group!r}: 'targets' must be a non-empty list of names")
        shape["targets"] = [t.strip() for t in targets]
    ld = entry.get("ld")
    if ld is not None:
        if targets is None or not _is_pos_int(ld) or ld <= shape["m"]:
            raise ProbeGridError(f"shape {entry!r} in group {group!r}: 'ld' needs 'targets' and an int > m")
        shape["ld"] = ld
    return shape


def _parse_probe_dims(entry: Any, group: str, *, allow_null_k: bool) -> dict[str, Any]:
    """Parse `{m, n, k}`, `{m, n}`, int `N`, or `'MxKxN'` / `'MxN'`."""
    if isinstance(entry, dict):
        if "m" not in entry or "n" not in entry:
            raise ProbeGridError(f"shape {entry!r} in group {group!r}: requires 'm' and 'n'")
        m, n = entry["m"], entry["n"]
        k = entry.get("k")
        if not _is_pos_int(m) or not _is_pos_int(n):
            raise ProbeGridError(f"shape {entry!r} in group {group!r}: 'm' and 'n' must be positive ints")
        if k is None:
            if not allow_null_k:
                raise ProbeGridError(f"shape {entry!r} in group {group!r}: 'k' is required")
            return {"m": m, "n": n, "k": None, "group": group}
        if not _is_pos_int(k):
            raise ProbeGridError(f"shape {entry!r} in group {group!r}: 'k' must be a positive int or null")
        return {"m": m, "n": n, "k": k, "group": group}

    if isinstance(entry, int) and not isinstance(entry, bool):
        if entry <= 0:
            raise ProbeGridError(f"shape {entry!r} in group {group!r}: dimensions must be positive")
        return {"m": entry, "n": entry, "k": None if allow_null_k else entry, "group": group}

    if isinstance(entry, str):
        parts = entry.lower().split("x")
        if len(parts) == 2 and allow_null_k:
            try:
                m, n = int(parts[0]), int(parts[1])
            except ValueError as exc:
                raise ProbeGridError(f"shape {entry!r} in group {group!r}: invalid integers") from exc
            if m <= 0 or n <= 0:
                raise ProbeGridError(f"shape {entry!r} in group {group!r}: dimensions must be positive")
            return {"m": m, "n": n, "k": None, "group": group}
        return tune_sweep.parse_shape(entry, group)

    raise ProbeGridError(f"shape {entry!r} in group {group!r}: unsupported type {type(entry).__name__}")


def _parse_probe_order(entry: Any) -> dict[str, Any]:
    """Parse one declared layout/stride spec, reusing `tune_sweep.parse_order`."""
    if isinstance(entry, dict) and entry.get("order") in (None, "packed", "strided"):
        name = str(entry.get("name") or entry.get("layout_class") or entry.get("order") or "").strip()
        lc = str(entry.get("layout_class") or entry.get("order") or "").strip()
        if not name or lc not in probe_record.LAYOUT_CLASSES or lc == "none":
            raise ProbeGridError(f"order entry {entry!r}: invalid layout_class {lc!r}")
        ld_pad = entry.get("ld_pad", 0)
        if not _is_nonneg_int(ld_pad):
            raise ProbeGridError(f"order entry {name!r}: ld_pad must be a non-negative integer")
        return {"name": name, "order": entry.get("order") or lc, "ld_pad": ld_pad, "layout_class": lc}

    base = tune_sweep.parse_order(entry)
    explicit_lc = entry.get("layout_class") if isinstance(entry, dict) else None
    if explicit_lc is not None:
        if explicit_lc not in probe_record.LAYOUT_CLASSES or explicit_lc == "none":
            raise ProbeGridError(f"order entry {base['name']!r}: invalid layout_class {explicit_lc!r}")
        lc = explicit_lc
    else:
        lc = probe_record.classify_layout(base["order"], base["ld_pad"])
    return {**base, "layout_class": lc}


def _parse_target(raw_target: Any, rule: probe_record.ClassRule, ctx: str) -> dict[str, list[str]]:
    if not isinstance(raw_target, dict):
        raise ProbeGridError(f"{ctx}: 'target' must be a mapping")

    def _str_list(single_key: str, plural_key: str) -> list[str]:
        vals: list[str] = []
        if single_key in raw_target and raw_target[single_key] is not None:
            if not _is_nonempty_str(raw_target[single_key]):
                raise ProbeGridError(f"{ctx}: target.{single_key} must be a non-empty string")
            vals.append(raw_target[single_key].strip())
        if plural_key in raw_target and raw_target[plural_key] is not None:
            raw_list = raw_target[plural_key]
            if not isinstance(raw_list, list) or any(not _is_nonempty_str(x) for x in raw_list):
                raise ProbeGridError(f"{ctx}: target.{plural_key} must be a list of non-empty strings")
            vals.extend(x.strip() for x in raw_list)
        deduped = list(dict.fromkeys(vals))
        return deduped

    primitives = _str_list("primitive", "primitives")
    drivers = _str_list("driver", "drivers")

    if rule.target_kind == "primitive" and not primitives:
        raise ProbeGridError(f"{ctx}: class {rule.probe_class!r} requires non-empty target.primitive(s)")
    if rule.target_kind == "driver" and not drivers:
        raise ProbeGridError(f"{ctx}: class {rule.probe_class!r} requires non-empty target.driver(s)")
    if rule.target_kind == "either" and not (primitives or drivers):
        raise ProbeGridError(f"{ctx}: class {rule.probe_class!r} requires target.primitive(s) or target.driver(s)")
    return {"primitives": primitives, "drivers": drivers}


def _validate_producer(raw: Any, ctx: str) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ProbeGridError(f"{ctx}: 'producer' must be a mapping with 'status' in {SUPPORTED_PRODUCER_STATUSES}")
    status = raw.get("status")
    if not isinstance(status, str) or status.strip() not in SUPPORTED_PRODUCER_STATUSES:
        raise ProbeGridError(
            f"{ctx}: producer.status={status!r} not in {SUPPORTED_PRODUCER_STATUSES}"
        )
    status = status.strip()
    out: dict[str, Any] = {"status": status}
    if status == "wired" or "entrypoint" in raw:
        ep = raw.get("entrypoint")
        if not _is_nonempty_str(ep):
            raise ProbeGridError(f"{ctx}: producer requires non-empty 'entrypoint' when wired or specified")
        out["entrypoint"] = ep.strip()
    if "requires" in raw:
        requires = raw["requires"]
        if requires != ["slurm_job_id"]:
            raise ProbeGridError(f"{ctx}: producer.requires must be ['slurm_job_id'] when present")
        out["requires"] = list(requires)
    if status == "wired":
        if raw.get("grid") is not None:
            if not _is_nonempty_str(raw["grid"]):
                raise ProbeGridError(f"{ctx}: producer.grid must be a non-empty string when present")
            out["grid"] = raw["grid"].strip()
    else:
        ti = raw.get("tracking_issue")
        needed = raw.get("needed")
        if not _is_nonempty_str(ti):
            raise ProbeGridError(f"{ctx}: pending producer requires non-empty 'tracking_issue'")
        if not _is_nonempty_str(needed):
            raise ProbeGridError(f"{ctx}: pending producer requires non-empty 'needed'")
        out["tracking_issue"] = ti.strip()
        out["needed"] = needed.strip()
    return out


def _validate_probe_correctness(raw: Any, ctx: str) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ProbeGridError(f"{ctx}: 'correctness' must be a mapping")
    ref = raw.get("reference")
    if not _is_nonempty_str(ref):
        raise ProbeGridError(f"{ctx}: correctness.reference must be a non-empty string")
    on_failure = raw.get("on_failure", "fail_run")
    if not isinstance(on_failure, str) or on_failure.strip() not in SUPPORTED_CORRECTNESS_ON_FAILURE:
        raise ProbeGridError(
            f"{ctx}: correctness.on_failure={on_failure!r} not in {SUPPORTED_CORRECTNESS_ON_FAILURE}"
        )
    tol = raw.get("tol")
    if tol is not None:
        if isinstance(tol, bool) or not isinstance(tol, (int, float)) or not math.isfinite(float(tol)) or float(tol) <= 0.0:
            raise ProbeGridError(f"{ctx}: correctness.tol must be a finite number > 0, got {tol!r}")
        tol = float(tol)
    tf = raw.get("tolerance_formula")
    if tf is not None and not _is_nonempty_str(tf):
        raise ProbeGridError(f"{ctx}: correctness.tolerance_formula must be a non-empty string")
    return {
        "reference": ref.strip(),
        "tolerance_formula": tf.strip() if isinstance(tf, str) else None,
        "tol": tol,
        "on_failure": on_failure.strip(),
    }


def _validate_probe_repetitions(raw: Any, ctx: str) -> dict[str, Any]:
    if not isinstance(raw, dict):
        raise ProbeGridError(f"{ctx}: 'repetitions' must be a mapping")
    sets = raw.get("sets")
    prime_ms = raw.get("prime_ms")
    samples = raw.get("samples")
    min_sample_ms = raw.get("min_sample_ms", 0)
    max_samples = raw.get("max_samples", samples)
    interleave = raw.get("interleave", "abba")
    if not _is_pos_int(sets):
        raise ProbeGridError(f"{ctx}: repetitions.sets must be a positive integer")
    if not _is_nonneg_int(prime_ms):
        raise ProbeGridError(f"{ctx}: repetitions.prime_ms must be a non-negative integer")
    if not _is_pos_int(samples) or not _is_pos_int(max_samples) or max_samples < samples:
        raise ProbeGridError(f"{ctx}: repetitions.samples must be >= 1 and <= max_samples")
    if not _is_nonneg_int(min_sample_ms):
        raise ProbeGridError(f"{ctx}: repetitions.min_sample_ms must be a non-negative integer")
    if not isinstance(interleave, str) or interleave.strip().lower() not in tune_sweep.SUPPORTED_INTERLEAVE:
        raise ProbeGridError(
            f"{ctx}: repetitions.interleave={interleave!r} not in {tune_sweep.SUPPORTED_INTERLEAVE}"
        )
    return {
        "sets": sets,
        "prime_ms": prime_ms,
        "samples": samples,
        "min_sample_ms": min_sample_ms,
        "max_samples": max_samples,
        "interleave": interleave.strip().lower(),
    }


def load_probe_grid(path: pathlib.Path) -> dict[str, Any]:
    """Load, validate, and normalize a declared `colmat-probe-grid/1` YAML file."""
    path = pathlib.Path(path)
    ctx = str(path)
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ProbeGridError(f"{ctx}: top-level YAML must be a mapping")

    if raw.get("schema") != SCHEMA_PROBE_GRID:
        raise ProbeGridError(f"{ctx}: schema={raw.get('schema')!r}, expected {SCHEMA_PROBE_GRID!r}")
    if raw.get("schema_version") != 1:
        raise ProbeGridError(f"{ctx}: unsupported schema_version {raw.get('schema_version')!r} (expected 1)")

    for key in (
        "id",
        "class",
        "probe",
        "knob",
        "held_fixed",
        "target",
        "team_widths",
        "candidates",
        "correctness",
        "producer",
    ):
        if key not in raw:
            raise ProbeGridError(f"{ctx}: missing required top-level key {key!r}")

    producer = _validate_producer(raw["producer"], ctx)

    grid_id = str(raw["id"]).strip()
    if not grid_id:
        raise ProbeGridError(f"{ctx}: 'id' must be non-empty")

    cls = raw["class"]
    if not isinstance(cls, str) or cls not in probe_record.CLASS_RULES:
        raise ProbeGridError(f"{ctx}: class={cls!r} must be one of {probe_record.PROBE_CLASSES}")
    rule = probe_record.CLASS_RULES[cls]

    probe_name = raw["probe"]
    knob = raw["knob"]
    if not _is_nonempty_str(probe_name):
        raise ProbeGridError(f"{ctx}: 'probe' must be a non-empty string")
    if not _is_nonempty_str(knob):
        raise ProbeGridError(f"{ctx}: 'knob' must be a non-empty string")
    if not isinstance(raw["held_fixed"], dict):
        raise ProbeGridError(f"{ctx}: 'held_fixed' must be a mapping")

    # Refuse -C target-cpu=native in grid declarations.
    raw_tcpu = raw.get("target_cpu")
    if isinstance(raw_tcpu, str) and raw_tcpu.strip().lower() == "native":
        raise ProbeGridError(f"{ctx}: target_cpu='native' is forbidden")

    target = _parse_target(raw["target"], rule, ctx)

    # Idle gate and timing/counting discipline.
    idle_gate = raw.get("idle_gate", "skip" if rule.skip_idle_gate else "required")
    if idle_gate not in SUPPORTED_IDLE_GATES:
        raise ProbeGridError(f"{ctx}: idle_gate={idle_gate!r} not in {SUPPORTED_IDLE_GATES}")

    if rule.counting:
        if idle_gate != "skip":
            raise ProbeGridError(
                f"{ctx}: counting class {cls!r} must declare idle_gate='skip' so it can run on any host and in CI"
            )
        if raw.get("repetitions") is not None:
            raise ProbeGridError(f"{ctx}: counting class {cls!r} carries no timing; 'repetitions' must be omitted or null")
        if raw.get("noise_rule") is not None:
            raise ProbeGridError(f"{ctx}: counting class {cls!r} carries no timing; 'noise_rule' must be omitted or null")
        repetitions = None
        noise_rule = None
    else:
        expected_gate = "skip" if rule.skip_idle_gate else "required"
        if idle_gate != expected_gate:
            raise ProbeGridError(
                f"{ctx}: class {cls!r} must declare idle_gate={expected_gate!r}, got {idle_gate!r}"
            )
        if "repetitions" not in raw or raw["repetitions"] is None:
            raise ProbeGridError(f"{ctx}: timing class {cls!r} requires 'repetitions'")
        if "noise_rule" not in raw or raw["noise_rule"] is None:
            raise ProbeGridError(f"{ctx}: timing class {cls!r} requires 'noise_rule'")
        repetitions = _validate_probe_repetitions(raw["repetitions"], ctx)
        noise_rule = tune_sweep._validate_noise_rule(raw["noise_rule"], ctx)
        if noise_rule["min_sets"] > repetitions["sets"]:
            raise ProbeGridError(
                f"{ctx}: noise_rule.min_sets ({noise_rule['min_sets']}) exceeds repetitions.sets ({repetitions['sets']})"
            )

    default_profile = raw.get("default_profile")
    if not rule.counting and not _is_nonempty_str(default_profile):
        raise ProbeGridError(f"{ctx}: timing class {cls!r} requires non-empty 'default_profile'")
    if default_profile is not None and not _is_nonempty_str(default_profile):
        raise ProbeGridError(f"{ctx}: 'default_profile' must be null or a non-empty string")

    # Dtypes
    raw_dtypes = raw.get("dtypes")
    dtypes: list[str] = []
    if rule.requires_matrix:
        if not isinstance(raw_dtypes, list) or not raw_dtypes or any(not _is_nonempty_str(d) for d in raw_dtypes):
            raise ProbeGridError(f"{ctx}: class {cls!r} requires non-empty list 'dtypes'")
        dtypes = [d.strip().lower() for d in raw_dtypes]
    elif raw_dtypes is not None:
        if not isinstance(raw_dtypes, list) or any(not _is_nonempty_str(d) for d in raw_dtypes):
            raise ProbeGridError(f"{ctx}: 'dtypes' must be a list of non-empty strings")
        dtypes = [d.strip().lower() for d in raw_dtypes]
    if len(set(dtypes)) != len(dtypes):
        raise ProbeGridError(f"{ctx}: duplicate entries in 'dtypes': {dtypes}")

    # Orders / layouts
    raw_orders = raw.get("orders")
    orders: list[dict[str, Any]] = []
    if rule.requires_matrix:
        if not isinstance(raw_orders, list) or not raw_orders:
            raise ProbeGridError(f"{ctx}: class {cls!r} requires non-empty list 'orders'")
        orders = [_parse_probe_order(o) for o in raw_orders]
    elif raw_orders:
        if not isinstance(raw_orders, list):
            raise ProbeGridError(f"{ctx}: 'orders' must be a list")
        orders = [_parse_probe_order(o) for o in raw_orders]
    order_names = [o["name"] for o in orders]
    if len(set(order_names)) != len(order_names):
        raise ProbeGridError(f"{ctx}: duplicate order names in 'orders': {order_names}")

    # Prevent contradictory axes when ld_pad is the swept knob (must not also be an axis in orders).
    if knob.strip() == "ld_pad":
        for raw_o in raw_orders or []:
            if isinstance(raw_o, dict) and "ld_pad" in raw_o:
                raise ProbeGridError(
                    f"{ctx}: knob='ld_pad' must not also declare 'ld_pad' in 'orders' "
                    f"(sweep ld_pad via 'candidates' only)"
                )
        if any(o["ld_pad"] != 0 for o in orders):
            raise ProbeGridError(
                f"{ctx}: knob='ld_pad' must not set non-zero ld_pad in 'orders' "
                f"(sweep ld_pad via 'candidates' only)"
            )

    # Team widths
    raw_widths = raw["team_widths"]
    if not isinstance(raw_widths, list) or not raw_widths:
        raise ProbeGridError(f"{ctx}: 'team_widths' must be a non-empty list")
    widths: list[int] = []
    for w in raw_widths:
        if not _is_pos_int(w):
            raise ProbeGridError(f"{ctx}: invalid team_width {w!r}; expected positive integer")
        widths.append(w)
    if len(set(widths)) != len(widths):
        raise ProbeGridError(f"{ctx}: duplicate values in 'team_widths': {widths}")

    # Shapes
    allow_null_k = "gemm" not in target["primitives"]
    raw_shapes = raw.get("shapes")
    shapes: list[dict[str, Any]] = []
    if raw_shapes is not None:
        if isinstance(raw_shapes, dict):
            for group, entries in raw_shapes.items():
                if not isinstance(entries, list) or not entries:
                    raise ProbeGridError(f"{ctx}: shape group {group!r} must be a non-empty list")
                for entry in entries:
                    shapes.append(_parse_probe_shape(entry, str(group), allow_null_k=allow_null_k))
        elif isinstance(raw_shapes, list):
            for entry in raw_shapes:
                shapes.append(_parse_probe_shape(entry, "default", allow_null_k=allow_null_k))
        else:
            raise ProbeGridError(f"{ctx}: 'shapes' must be a mapping of groups or a list")
    if rule.requires_matrix and not shapes:
        raise ProbeGridError(f"{ctx}: class {cls!r} requires at least one declared shape")
    declared = set(target["primitives"]) | set(target.get("drivers") or [])
    for s in shapes:
        unknown = [t for t in s.get("targets") or [] if t not in declared]
        if unknown:
            raise ProbeGridError(f"{ctx}: shape {_shape_key(s)} targets undeclared {unknown}")
    seen_shapes: set[tuple[Any, ...]] = set()
    for s in shapes:
        for t in s.get("targets") or [None]:
            skey = (s["m"], s["n"], s["k"], t)
            if skey in seen_shapes:
                raise ProbeGridError(f"{ctx}: duplicate shape {skey} declared in 'shapes'")
            seen_shapes.add(skey)
    if any(s.get("ld") is not None for s in shapes) and not any(o["order"] == "f" for o in orders):
        raise ProbeGridError(f"{ctx}: shapes declaring 'ld' require at least one column-major ('f') entry in 'orders'")

    # Candidates
    raw_cands = raw["candidates"]
    if not isinstance(raw_cands, list) or not raw_cands:
        raise ProbeGridError(f"{ctx}: 'candidates' must be a non-empty list")
    candidates: list[dict[str, Any]] = []
    seen_names: set[str] = set()
    for entry in raw_cands:
        if not isinstance(entry, dict) or not _is_nonempty_str(entry.get("name")):
            raise ProbeGridError(f"{ctx}: candidate {entry!r} must be a mapping with non-empty 'name'")
        cname = entry["name"].strip()
        if cname in seen_names:
            raise ProbeGridError(f"{ctx}: duplicate candidate name {cname!r}")
        seen_names.add(cname)
        if "knob_value" not in entry or entry["knob_value"] is None:
            raise ProbeGridError(f"{ctx}: candidate {cname!r} must declare non-null 'knob_value'")
        kv = entry["knob_value"]
        if isinstance(kv, str) and not kv.strip():
            raise ProbeGridError(f"{ctx}: candidate {cname!r} string knob_value must be non-empty")
        elif isinstance(kv, float) and not math.isfinite(kv):
            raise ProbeGridError(f"{ctx}: candidate {cname!r} float knob_value must be finite")
        elif not isinstance(kv, (str, int, float, bool)):
            raise ProbeGridError(f"{ctx}: candidate {cname!r} knob_value must be scalar")

        cand_tcpu = entry.get("target_cpu")
        if isinstance(cand_tcpu, str) and cand_tcpu.strip().lower() == "native":
            raise ProbeGridError(f"{ctx}: candidate {cname!r} declares target_cpu='native' (forbidden)")

        fw = entry.get("forced_width")
        if fw is not None and not _is_pos_int(fw):
            raise ProbeGridError(f"{ctx}: candidate {cname!r} forced_width must be a positive int")

        # Optional applicability (#284): a candidate that is only meaningful for some targets or
        # from some width on declares it here, so the expected cells x candidates set is the grid's.
        c_targets = entry.get("targets")
        if c_targets is not None:
            if not isinstance(c_targets, list) or not c_targets or not all(_is_nonempty_str(t) for t in c_targets):
                raise ProbeGridError(f"{ctx}: candidate {cname!r} 'targets' must be a non-empty list of names")
        c_min_width = entry.get("min_width")
        if c_min_width is not None and not _is_pos_int(c_min_width):
            raise ProbeGridError(f"{ctx}: candidate {cname!r} min_width must be a positive int")

        if rule.requires_placement_policy and not _is_nonempty_str(entry.get("placement_policy")):
            raise ProbeGridError(f"{ctx}: class {cls!r} candidate {cname!r} requires non-empty 'placement_policy'")
        if cls == "S2" and not _is_nonempty_str(entry.get("kernel")):
            raise ProbeGridError(f"{ctx}: class 'S2' candidate {cname!r} requires non-empty 'kernel'")
        if knob.strip() == "ld_pad" and not _is_nonneg_int(kv):
            raise ProbeGridError(
                f"{ctx}: knob='ld_pad' candidate {cname!r} requires non-negative integer knob_value, got {kv!r}"
            )
        cand_lc = entry.get("layout_class")
        if cand_lc is not None:
            if cand_lc not in probe_record.LAYOUT_CLASSES or cand_lc == "none":
                raise ProbeGridError(
                    f"{ctx}: candidate {cname!r} invalid layout_class {cand_lc!r}"
                )

        cand_obj: dict[str, Any] = {
            "name": cname,
            "knob_value": kv,
            "description": str(entry.get("description", "")),
        }
        if fw is not None:
            cand_obj["forced_width"] = fw
        for opt_key in ("kernel", "placement_policy", "override_env", "residency", "layout_class", "targets", "min_width"):
            if opt_key in entry and entry[opt_key] is not None:
                cand_obj[opt_key] = entry[opt_key]
        candidates.append(cand_obj)

    declared_target_names = set(target["primitives"]) | set(target.get("drivers") or [])
    for cand_obj in candidates:
        unknown = [t for t in cand_obj.get("targets") or [] if t not in declared_target_names]
        if unknown:
            raise ProbeGridError(f"{ctx}: candidate {cand_obj['name']!r} targets undeclared {unknown}")

    correctness = _validate_probe_correctness(raw["correctness"], ctx)

    raw_counters = raw.get("counters_required")
    if raw_counters is None:
        counters_required = list(rule.required_counters)
    else:
        if not isinstance(raw_counters, list) or any(c not in probe_record.COUNTER_KEYS for c in raw_counters):
            raise ProbeGridError(
                f"{ctx}: 'counters_required' entries must be in {probe_record.COUNTER_KEYS}, got {raw_counters!r}"
            )
        counters_required = list(dict.fromkeys(raw_counters))
    missing_req_counters = [c for c in rule.required_counters if c not in counters_required]
    if missing_req_counters:
        raise ProbeGridError(
            f"{ctx}: class {cls!r} requires counters {list(rule.required_counters)}; missing {missing_req_counters}"
        )

    return {
        "schema": SCHEMA_PROBE_GRID,
        "schema_version": 1,
        "id": grid_id,
        "class": cls,
        "probe": probe_name.strip(),
        "description": str(raw.get("description", "")),
        "knob": knob.strip(),
        "held_fixed": dict(raw["held_fixed"]),
        "target": target,
        "dtypes": dtypes,
        "default_profile": default_profile.strip() if isinstance(default_profile, str) else None,
        "idle_gate": idle_gate,
        "orders": orders,
        "team_widths": widths,
        "shapes": shapes,
        "candidates": candidates,
        "repetitions": repetitions,
        "noise_rule": noise_rule,
        "correctness": correctness,
        "counters_required": counters_required,
        "cpu_sets": raw.get("cpu_sets") or {},
        "producer": producer,
    }


def requires_idle_gate(grid: dict[str, Any]) -> bool:
    """Return False for counting probes (`S1`, `F1`, `C`) and contention (`T1c`), True otherwise."""
    return grid["idle_gate"] == "required" and not probe_record.skips_idle_gate(grid["class"])


def requires_pinning(grid: dict[str, Any]) -> bool:
    """Return False for counting probes (`S1`, `F1`, `C`), True for timing probes."""
    return not probe_record.is_counting_class(grid["class"])


def eligible_probe_candidates(candidates: list[dict[str, Any]], width_requested: int) -> list[dict[str, Any]]:
    """Filter declared candidates so forced widths never oversubscribe `width_requested`."""
    out: list[dict[str, Any]] = []
    for cand in candidates:
        fw = cand.get("forced_width")
        if fw is not None and fw > width_requested:
            continue
        mw = cand.get("min_width")
        if mw is not None and width_requested < mw:
            continue
        out.append(dict(cand, width_effective=fw if fw is not None else width_requested))
    return out


def _shape_key(shape: dict[str, Any]) -> str:
    if shape["k"] is None:
        return f"{shape['m']}x{shape['n']}"
    return f"{shape['m']}x{shape['n']}x{shape['k']}"


def expand_probe_cells(
    grid: dict[str, Any],
    *,
    widths: list[int] | None = None,
    groups: list[str] | None = None,
    orders: list[str] | None = None,
    dtypes: list[str] | None = None,
    targets: list[str] | None = None,
    candidates: list[str] | None = None,
    shapes: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Expand a declared probe grid into concrete cells. Refuses any undeclared filter value."""
    declared_widths = grid["team_widths"]
    if widths is not None:
        bad = [w for w in widths if w not in declared_widths]
        if bad:
            raise ProbeGridError(f"undeclared width(s) {bad}; declared team_widths: {declared_widths}")
        use_widths = list(widths)
    else:
        use_widths = list(declared_widths)

    declared_targets = [("primitive", p) for p in grid["target"]["primitives"]] + [
        ("driver", d) for d in grid["target"]["drivers"]
    ]
    declared_target_names = {name for _, name in declared_targets}
    if targets is not None:
        bad = [t for t in targets if t not in declared_target_names]
        if bad:
            raise ProbeGridError(f"undeclared target(s) {bad}; declared targets: {sorted(declared_target_names)}")
        want_t = set(targets)
        use_targets = [(kind, name) for kind, name in declared_targets if name in want_t]
    else:
        use_targets = declared_targets

    declared_dtypes = grid["dtypes"]
    if dtypes is not None:
        bad = [d for d in dtypes if d not in declared_dtypes]
        if bad:
            raise ProbeGridError(f"undeclared dtype(s) {bad}; declared dtypes: {declared_dtypes}")
        use_dtypes: list[str | None] = list(dtypes)
    else:
        use_dtypes = list(declared_dtypes) if declared_dtypes else [None]

    declared_groups = {s["group"] for s in grid["shapes"]}
    if groups is not None:
        bad = [g for g in groups if g not in declared_groups]
        if bad:
            raise ProbeGridError(f"undeclared shape group(s) {bad}; declared groups: {sorted(declared_groups)}")
        use_shapes: list[dict[str, Any] | None] = [s for s in grid["shapes"] if s["group"] in set(groups)]
    else:
        use_shapes = list(grid["shapes"]) if grid["shapes"] else [None]

    if shapes is not None:
        declared_shape_keys = {_shape_key(s) for s in grid["shapes"]}
        norm_shapes = [s.strip().lower() for s in shapes if s.strip()]
        bad = [s for s in norm_shapes if s not in declared_shape_keys]
        if bad:
            raise ProbeGridError(f"undeclared shape(s) {bad}; declared shapes: {sorted(declared_shape_keys)}")
        want_s = set(norm_shapes)
        use_shapes = [s for s in use_shapes if s is not None and _shape_key(s) in want_s]
        if not use_shapes:
            raise ProbeGridError(f"no declared shape matches shapes={norm_shapes} within selected group(s)")

    declared_order_names = {o["name"] for o in grid["orders"]} | {o["order"] for o in grid["orders"]}
    if orders is not None:
        bad = [o for o in orders if o not in declared_order_names]
        if bad:
            raise ProbeGridError(f"undeclared order(s) {bad}; declared orders: {sorted(declared_order_names)}")
        want_o = set(orders)
        use_orders: list[dict[str, Any] | None] = [
            o for o in grid["orders"] if o["name"] in want_o or o["order"] in want_o
        ]
    else:
        use_orders = list(grid["orders"]) if grid["orders"] else [None]

    declared_cand_names = {c["name"] for c in grid["candidates"]}
    if candidates is not None:
        bad = [c for c in candidates if c not in declared_cand_names]
        if bad:
            raise ProbeGridError(
                f"undeclared candidate(s) {bad}; declared candidates: {sorted(declared_cand_names)}"
            )
        want_c = set(candidates)
        pool_cands = [c for c in grid["candidates"] if c["name"] in want_c]
    else:
        pool_cands = list(grid["candidates"])

    cells: list[dict[str, Any]] = []
    sweeps_ld_pad = grid["knob"] == "ld_pad"
    for width in use_widths:
        cands = eligible_probe_candidates(pool_cands, width)
        if not cands:
            raise ProbeGridError(f"no declared candidate is eligible for width_requested={width}")
        for kind, tname in use_targets:
            t_cands = [c for c in cands if c.get("targets") is None or tname in c["targets"]]
            if not t_cands:
                raise ProbeGridError(f"no declared candidate applies to target {tname!r} at width_requested={width}")
            reserved = any(tname in (s.get("targets") or []) for s in grid["shapes"])
            t_shapes = [
                s for s in use_shapes
                if s is None or (tname in (s.get("targets") or []) if reserved else not s.get("targets"))
            ]
            for dtype in use_dtypes:
                first_f = next((o for o in use_orders if o is not None and o["order"] == "f"), None)
                for order_spec in use_orders:
                    for shape in t_shapes:
                        ld = shape.get("ld") if shape else None
                        # A shape with its own stride is column-major: take it once, not per order.
                        if ld is not None and (first_f is None or order_spec is not first_f):
                            continue
                        if sweeps_ld_pad:
                            cell_cands = []
                            for c in t_cands:
                                c_copy = dict(c)
                                pad_val = int(c["knob_value"])
                                c_copy["ld_pad"] = pad_val
                                if "layout_class" not in c_copy and order_spec is not None:
                                    c_copy["layout_class"] = probe_record.classify_layout(
                                        order_spec["order"], pad_val
                                    )
                                cell_cands.append(c_copy)
                            cell_ld_pad: int | None = None
                        else:
                            cell_cands = t_cands
                            cell_ld_pad = order_spec["ld_pad"] if order_spec else 0
                        layout_class = order_spec["layout_class"] if order_spec else "none"
                        order_name = order_spec["name"] if order_spec else None
                        if ld is not None:
                            cell_ld_pad, layout_class, order_name = ld - shape["m"], "col-major-padded", "f"
                        cells.append(
                            {
                                "class": grid["class"],
                                "probe": grid["probe"],
                                "knob": grid["knob"],
                                "primitive": tname if kind == "primitive" else None,
                                "driver": tname if kind == "driver" else None,
                                "dtype": dtype,
                                "m": shape["m"] if shape else None,
                                "n": shape["n"] if shape else None,
                                "k": shape["k"] if shape else None,
                                "group": shape["group"] if shape else None,
                                "order": order_spec["order"] if order_spec else None,
                                "order_name": order_name,
                                "ld_pad": cell_ld_pad,
                                "layout_class": layout_class,
                                "width_requested": width,
                                "candidates": cell_cands,
                            }
                        )
    return cells


def plan_probe_run(
    grid: dict[str, Any],
    *,
    profile_name: str | None = None,
    widths: list[int] | None = None,
    groups: list[str] | None = None,
    orders: list[str] | None = None,
    dtypes: list[str] | None = None,
    targets: list[str] | None = None,
    candidates: list[str] | None = None,
    shapes: list[str] | None = None,
    target_cpu: str | None = None,
    root: pathlib.Path = ROOT,
) -> dict[str, Any]:
    """Build an execution plan for `grid` without measuring anything.

    Reuses `tune_sweep.resolve_profile_cpu_sets` and `campaign_toolkit`'s profile/frequency
    helpers for timing probes, and skips pinning / idle-gate / profile requirements for counting
    probes (`S1`, `F1`, `C`) so they can run on any host and in CI.
    """
    if isinstance(target_cpu, str) and target_cpu.strip().lower() == "native":
        raise ProbeGridError("target_cpu='native' is forbidden; every probe build must name a baseline/explicit target")

    cells = expand_probe_cells(
        grid,
        widths=widths,
        groups=groups,
        orders=orders,
        dtypes=dtypes,
        targets=targets,
        candidates=candidates,
        shapes=shapes,
    )
    active_widths = sorted({c["width_requested"] for c in cells})
    counting = probe_record.is_counting_class(grid["class"])
    idle_gate = requires_idle_gate(grid)

    if counting:
        return {
            "grid_id": grid["id"],
            "class": grid["class"],
            "probe": grid["probe"],
            "mode": "counting",
            "ci_eligible": True,
            "requires_idle_gate": False,
            "requires_pinning": False,
            "pinned_sh": None,
            "profile": profile_name or grid.get("default_profile"),
            "placement": "unpinned",
            "active_widths": active_widths,
            "cpu_sets": None,
            "frequency": None,
            "cells_count": len(cells),
            "counters_required": list(grid["counters_required"]),
            "producer_status": grid["producer"]["status"],
            "producer": dict(grid["producer"]),
        }

    eff_profile = profile_name or grid.get("default_profile")
    if not eff_profile:
        raise ProbeGridError(f"grid {grid['id']!r}: timing probe requires --profile or default_profile")

    resolved_cpu_sets, placement, profile_obj = tune_sweep.resolve_profile_cpu_sets(
        eff_profile, active_widths, grid=grid, root=root
    )
    freq_info: dict[str, Any] = {
        "min_freq_khz": profile_obj.get("min_freq_khz"),
        "observers": {},
    }
    try:
        from campaign_toolkit import record_run as ct_record_run

        for w in active_widths:
            row = resolved_cpu_sets[str(w)]
            measured = row["measured"]
            if row.get("source") == "profile_thread_row":
                obs = ct_record_run.frequency_observer(profile_obj, w, measured)
                freq_info["observers"][str(w)] = {
                    "cpus": sorted(obs["cpus"]),
                    "source": obs.get("source"),
                }
            elif row.get("observer"):
                import cpu_sets

                freq_info["observers"][str(w)] = {
                    "cpus": cpu_sets.parse_cpu_list(row["observer"]),
                    "source": row["source"],
                }
            else:
                try:
                    obs = ct_record_run.frequency_observer(profile_obj, w, measured)
                    freq_info["observers"][str(w)] = {
                        "cpus": sorted(obs["cpus"]),
                        "source": obs.get("source"),
                    }
                except (AttributeError, OSError):
                    freq_info["observers"][str(w)] = {"cpus": [], "source": "unavailable_offline"}
    except ImportError:
        pass

    return {
        "grid_id": grid["id"],
        "class": grid["class"],
        "probe": grid["probe"],
        "mode": "timing",
        "ci_eligible": False,
        "requires_idle_gate": idle_gate,
        "requires_pinning": requires_pinning(grid),
        "pinned_sh": str(root / "benchmarks" / "scripts" / "pinned.sh") if idle_gate else None,
        "profile": eff_profile,
        "placement": placement,
        "active_widths": active_widths,
        "cpu_sets": resolved_cpu_sets,
        "frequency": freq_info,
        "cells_count": len(cells),
        "repetitions": dict(grid["repetitions"]),
        "noise_rule": dict(grid["noise_rule"]),
        "counters_required": list(grid["counters_required"]),
        "producer_status": grid["producer"]["status"],
        "producer": dict(grid["producer"]),
    }


def check_record_against_grid(
    rec: dict[str, Any],
    grid: dict[str, Any],
    *,
    legacy: bool = False,
    collect_mode: bool = False,
) -> list[str]:
    """Verify that `rec` is a valid `colmat-probe/1` record AND belongs strictly to `grid`.

    Enforces design §8.2 step 1: nothing is timed that is not declared.
    Refuses records for grids whose producer is not wired (`producer.status != 'wired'`).
    """
    errors: list[str] = []
    prod = grid.get("producer") or {}
    if prod.get("status") != "wired":
        tracking = prod.get("tracking_issue") or "untracked"
        errors.append(
            f"grid {grid['id']!r} is producer-pending (producer.status={prod.get('status')!r}, "
            f"tracking={tracking}); refusing records until a producer is wired"
        )

    rec_errors = probe_record.validate_probe_record(
        rec,
        strict_binary_sha256=not legacy,
        legacy=legacy,
        collect_mode=collect_mode,
    )
    if rec_errors:
        errors.extend(rec_errors)
        return errors

    if rec["class"] != grid["class"]:
        errors.append(f"record class {rec['class']!r} != declared grid class {grid['class']!r}")
    if rec["probe"] != grid["probe"]:
        errors.append(f"record probe {rec['probe']!r} != declared grid probe {grid['probe']!r}")
    if rec["knob"] != grid["knob"]:
        errors.append(f"record knob {rec['knob']!r} != declared grid knob {grid['knob']!r}")

    # Check knob_value against declared candidates and cross-check candidate/kernel/placement_policy.
    matching_cands = [
        c
        for c in grid["candidates"]
        if type(c["knob_value"]) is type(rec["knob_value"]) and c["knob_value"] == rec["knob_value"]
    ]
    if not matching_cands:
        declared_vals = [c["knob_value"] for c in grid["candidates"]]
        errors.append(
            f"undeclared knob_value {rec['knob_value']!r} for knob {rec['knob']!r} "
            f"(declared: {declared_vals})"
        )
    else:
        if rec.get("candidate") is not None:
            rec_cand = rec["candidate"]
            by_name = [c for c in matching_cands if c["name"] == rec_cand]
            if not by_name:
                decl_names = [c["name"] for c in matching_cands]
                errors.append(
                    f"record candidate {rec_cand!r} disagrees with declared candidate(s) {decl_names} "
                    f"for knob_value={rec['knob_value']!r}"
                )
            else:
                matching_cands = by_name

        decl_kernels = [c["kernel"] for c in matching_cands if c.get("kernel") is not None]
        if decl_kernels:
            rec_kernel = rec.get("kernel")
            if rec_kernel not in decl_kernels:
                errors.append(
                    f"record kernel {rec_kernel!r} disagrees with declared candidate kernel(s) {decl_kernels} "
                    f"for knob_value={rec['knob_value']!r}"
                )
            else:
                matching_cands = [c for c in matching_cands if c.get("kernel") == rec_kernel]

        decl_policies = [c["placement_policy"] for c in matching_cands if c.get("placement_policy") is not None]
        if decl_policies:
            placement = rec.get("placement")
            rec_policy = placement.get("policy") if isinstance(placement, dict) else None
            if rec_policy not in decl_policies:
                errors.append(
                    f"record placement.policy {rec_policy!r} disagrees with declared candidate "
                    f"placement_policy {decl_policies} for knob_value={rec['knob_value']!r}"
                )
            else:
                matching_cands = [c for c in matching_cands if c.get("placement_policy") == rec_policy]

    # Check target.
    if rec.get("primitive") is not None and rec["primitive"] not in grid["target"]["primitives"]:
        errors.append(
            f"undeclared primitive {rec['primitive']!r} (declared: {grid['target']['primitives']})"
        )
    if rec.get("driver") is not None and rec["driver"] not in grid["target"]["drivers"]:
        errors.append(
            f"undeclared driver {rec['driver']!r} (declared: {grid['target']['drivers']})"
        )

    # Check width.
    if rec["width_requested"] not in grid["team_widths"]:
        errors.append(
            f"undeclared width_requested {rec['width_requested']} (declared: {grid['team_widths']})"
        )
    if matching_cands:
        fw_vals = [c["forced_width"] for c in matching_cands if "forced_width" in c]
        if fw_vals and rec["width_effective"] not in fw_vals:
            errors.append(
                f"width_effective {rec['width_effective']} disagrees with declared forced_width {fw_vals}"
            )

    # Check dtype, shape, and layout when declared.
    if grid["dtypes"]:
        if rec.get("dtype") not in grid["dtypes"]:
            errors.append(f"undeclared dtype {rec.get('dtype')!r} (declared: {grid['dtypes']})")

    if grid["shapes"]:
        shape_tuple = (rec.get("m"), rec.get("n"), rec.get("k"))
        target_name = rec.get("primitive") or rec.get("driver")
        reserved = any(target_name in (s.get("targets") or []) for s in grid["shapes"])
        target_shapes = [
            s for s in grid["shapes"]
            if (target_name in (s.get("targets") or []) if reserved else not s.get("targets"))
        ]
        declared_shapes = {(s["m"], s["n"], s["k"]) for s in target_shapes}
        if shape_tuple not in declared_shapes:
            errors.append(f"undeclared shape {shape_tuple} (not in declared grid {grid['id']!r})")

    if grid["orders"]:
        flags = rec.get("flags")
        lc = rec.get("layout_class")
        op_shapes = probe_record.operand_shapes_for_record(rec)
        strides = rec.get("strides") if isinstance(rec.get("strides"), dict) else {}

        def _observed_ld_pads() -> list[tuple[str, int]]:
            pads: list[tuple[str, int]] = []
            for op, pair in strides.items():
                exp_rows, exp_cols = op_shapes.get(op, (None, None))
                if lc in ("col-major", "col-major-padded", "col-major-pow2") and exp_rows is not None:
                    pads.append((op, pair[1] - exp_rows))
                elif lc in ("row-major", "row-major-padded", "row-major-pow2") and exp_cols is not None:
                    pads.append((op, pair[0] - exp_cols))
            return pads

        if grid["knob"] == "ld_pad":
            if isinstance(flags, dict) and "ld_pad" in flags and flags["ld_pad"] != rec["knob_value"]:
                errors.append(
                    f"flags.ld_pad ({flags['ld_pad']!r}) disagrees with knob_value ({rec['knob_value']!r})"
                )
            if _is_nonneg_int(rec.get("knob_value")):
                for op, obs_pad in _observed_ld_pads():
                    if obs_pad != rec["knob_value"]:
                        errors.append(
                            f"strides.{op} implies ld_pad={obs_pad}, which disagrees with knob_value={rec['knob_value']!r}"
                        )
            allowed_layouts: set[str] = set()
            for c in matching_cands:
                if c.get("layout_class"):
                    allowed_layouts.add(c["layout_class"])
            if not allowed_layouts and isinstance(rec.get("knob_value"), int) and not isinstance(rec.get("knob_value"), bool):
                for o in grid["orders"]:
                    allowed_layouts.add(probe_record.classify_layout(o["order"], rec["knob_value"]))
                    ld_for_order = (
                        (rec.get("row_stride") or rec.get("n"))
                        if str(o["order"]).strip().lower() in ("c", "row", "row-major")
                        else (rec.get("col_stride") or rec.get("m"))
                    )
                    allowed_layouts.add(
                        probe_record.classify_layout(
                            o["order"], rec["knob_value"], leading_dim=ld_for_order, mark_pow2=True
                        )
                    )
            if allowed_layouts and lc not in allowed_layouts:
                errors.append(
                    f"undeclared layout_class {lc!r} for ld_pad={rec['knob_value']!r} "
                    f"(allowed: {sorted(allowed_layouts)})"
                )
        else:
            own_strides = [
                s for s in grid["shapes"]
                if s.get("ld") is not None
                and (rec.get("primitive") or rec.get("driver")) in s["targets"]
                and (s["m"], s["n"], s["k"]) == (rec.get("m"), rec.get("n"), rec.get("k"))
            ]
            declared_layouts = (
                {"col-major-padded"} if own_strides else {o["layout_class"] for o in grid["orders"]}
            )
            if lc not in declared_layouts:
                errors.append(
                    f"undeclared layout_class {lc!r} (declared: {sorted(declared_layouts)})"
                )
            declared_pairs = (
                {("col-major-padded", s["ld"] - s["m"]) for s in own_strides}
                if own_strides
                else {(o["layout_class"], o["ld_pad"]) for o in grid["orders"]}
            )
            if isinstance(flags, dict) and "ld_pad" in flags:
                pair = (lc, flags.get("ld_pad", 0))
                if pair not in declared_pairs:
                    errors.append(
                        f"undeclared (layout_class, ld_pad)={pair!r} (declared: {sorted(declared_pairs)})"
                    )
            for op, obs_pad in _observed_ld_pads():
                if (lc, obs_pad) not in declared_pairs:
                    errors.append(
                        f"strides.{op} implies (layout_class, ld_pad)={(lc, obs_pad)!r} "
                        f"which is not declared (declared: {sorted(declared_pairs)})"
                    )

    # Check required counters from grid.
    if grid["counters_required"]:
        counters = rec.get("counters") or {}
        for key in grid["counters_required"]:
            if counters.get(key) is None:
                errors.append(f"grid {grid['id']!r} requires counters.{key}")

    # Check pinned placement on non-legacy timing grids.
    if not legacy and requires_pinning(grid):
        placement = rec.get("placement")
        mode = placement.get("mode") if isinstance(placement, dict) else None
        if mode not in ("declared", "allocated"):
            errors.append(
                f"grid {grid['id']!r} requires pinned placement ('declared' or 'allocated'), "
                f"got placement.mode={mode!r}"
            )

    # Check timing order, repetition sets, and sample count against declared repetitions & noise_rule.
    if grid["repetitions"] is not None and isinstance(rec.get("timing"), dict):
        timing = rec["timing"]
        reps = grid["repetitions"]
        noise_rule = grid.get("noise_rule") or {}
        rec_order = timing.get("order")
        decl_order = reps["interleave"]
        legacy_exempt = legacy and rec_order in ("single", "unknown")
        if not legacy_exempt and rec_order != decl_order:
            errors.append(
                f"timing.order {rec_order!r} disagrees with declared repetitions.interleave {decl_order!r}"
            )
        if not legacy:
            rep_meds = timing.get("rep_medians_ns")
            if isinstance(rep_meds, list):
                n_sets = len(rep_meds)
                min_sets = noise_rule.get("min_sets")
                decl_sets = reps["sets"]
                if isinstance(min_sets, int) and n_sets < min_sets:
                    errors.append(
                        f"len(timing.rep_medians_ns) ({n_sets}) is below declared noise_rule.min_sets ({min_sets})"
                    )
                if n_sets > decl_sets:
                    errors.append(
                        f"len(timing.rep_medians_ns) ({n_sets}) exceeds declared repetitions.sets ({decl_sets})"
                    )
                sc = timing.get("sample_count")
                if sc is None or not _is_pos_int(sc):
                    errors.append(
                        f"timing.sample_count must be a positive integer on native records, got {sc!r}"
                    )
                else:
                    min_samples = n_sets * reps["samples"]
                    max_samples = n_sets * reps["max_samples"]
                    if sc < min_samples:
                        errors.append(
                            f"timing.sample_count ({sc}) is below {n_sets} set(s) * "
                            f"repetitions.samples ({reps['samples']}) = {min_samples}"
                        )
                    if sc > max_samples:
                        errors.append(
                            f"timing.sample_count ({sc}) exceeds {n_sets} set(s) * "
                            f"repetitions.max_samples ({reps['max_samples']}) = {max_samples}"
                        )

    return errors


def collect_probe_host_metadata(
    *,
    isa: str | None = None,
    profile_name: str | None = None,
) -> dict[str, Any]:
    """Collect host metadata via `campaign_toolkit.hostinfo` and derive `host_class`."""
    from campaign_toolkit import hostinfo

    host_record = tune_sweep._collect_host_record()
    boost = hostinfo.boost_decision(host_record.get("power"))
    return {
        "host": host_record,
        "boost_decision": boost,
        "host_class": probe_record.derive_host_class(
            isa=isa,
            host=host_record,
            profile=profile_name,
        ),
    }


def validate_all_probe_grids(
    probes_dir: pathlib.Path = ROOT / "benchmarks" / "probes",
    *,
    root: pathlib.Path = ROOT,
    require_all_classes: bool = True,
) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """Load and validate every YAML grid in `probes_dir`, plus class coverage and profile planning."""
    probes_dir = pathlib.Path(probes_dir)
    errors: list[str] = []
    grids: dict[str, dict[str, Any]] = {}
    covered_classes: set[str] = set()

    yaml_files = sorted(probes_dir.rglob("*.yaml"))
    if not yaml_files:
        return {}, [f"no probe grid YAML files found under {probes_dir}"]

    for path in yaml_files:
        try:
            grid = load_probe_grid(path)
        except (OSError, yaml.YAMLError, tune_sweep.GridError) as exc:
            errors.append(f"{path}: {exc}")
            continue
        if grid["id"] in grids:
            errors.append(f"{path}: duplicate grid id {grid['id']!r}")
        grids[grid["id"]] = grid
        covered_classes.add(grid["class"])
        if grid["producer"]["status"] == "wired":
            ep_path = pathlib.Path(root) / grid["producer"]["entrypoint"]
            if not ep_path.is_file():
                errors.append(
                    f"{path}: wired producer entrypoint {grid['producer']['entrypoint']!r} is not a file under {root}"
                )
        try:
            plan_probe_run(grid, root=root)
        except (tune_sweep.GridError, ValueError) as exc:
            errors.append(f"{path}: plan failed: {exc}")

    if require_all_classes:
        missing = [c for c in probe_record.PROBE_CLASSES if c not in covered_classes]
        if missing:
            errors.append(f"{probes_dir}: missing declared YAML grid(s) for probe class(es): {missing}")

    return grids, errors


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="validate declared probe YAML grid(s)")
    p_val.add_argument("paths", nargs="*", help="YAML grid file(s) or directory (default: benchmarks/probes)")

    p_dry = sub.add_parser("dry-run", help="validate a grid and print its execution plan (no measurement)")
    p_dry.add_argument("--grid", required=True, help="path to declared probe grid YAML")
    p_dry.add_argument("--profile", default=None, help="override hardware profile")

    p_chk = sub.add_parser("check-records", help="verify records belong strictly to a declared probe grid")
    p_chk.add_argument("--grid", required=True, help="path to declared probe grid YAML")
    p_chk.add_argument("records", help="record JSONL or run directory")
    p_chk.add_argument("--class", dest="probe_class", default=None, help="override legacy colmat-tune/1 class")
    p_chk.add_argument("--host-class", default=None, help="override legacy host_class")
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "validate":
        if not args.paths:
            grids, errors = validate_all_probe_grids(ROOT / "benchmarks" / "probes", root=ROOT)
            if errors:
                for e in errors:
                    print(f"FAIL: {e}", file=sys.stderr)
                return 1
            wired = sum(1 for g in grids.values() if g["producer"]["status"] == "wired")
            pending = len(grids) - wired
            print(
                f"OK: {len(grids)} probe grid(s) validated covering all "
                f"{len(probe_record.PROBE_CLASSES)} classes ({wired} wired, {pending} producer-pending)"
            )
            return 0
        failed = False
        for raw in args.paths:
            p = pathlib.Path(raw)
            if p.is_dir():
                grids, errors = validate_all_probe_grids(p, root=ROOT, require_all_classes=False)
                if errors:
                    failed = True
                    for e in errors:
                        print(f"FAIL: {e}", file=sys.stderr)
                else:
                    print(f"OK: {p} ({len(grids)} grid(s))")
            else:
                try:
                    grid = load_probe_grid(p)
                    plan = plan_probe_run(grid, root=ROOT)
                    print(
                        f"OK: {p} (id={grid['id']}, class={grid['class']}, mode={plan['mode']}, "
                        f"idle_gate={grid['idle_gate']}, cells={plan['cells_count']})"
                    )
                except (OSError, yaml.YAMLError, tune_sweep.GridError) as exc:
                    failed = True
                    print(f"FAIL: {p}: {exc}", file=sys.stderr)
        return 1 if failed else 0

    if args.command == "dry-run":
        grid = load_probe_grid(pathlib.Path(args.grid))
        plan = plan_probe_run(grid, profile_name=args.profile, root=ROOT)
        print(f"grid: {plan['grid_id']} class={plan['class']} probe={plan['probe']}")
        print(
            f"mode={plan['mode']} ci_eligible={plan['ci_eligible']} "
            f"idle_gate={grid['idle_gate']} placement={plan['placement']} cells={plan['cells_count']}"
        )
        if plan["cpu_sets"]:
            for w in plan["active_widths"]:
                cs = plan["cpu_sets"][str(w)]
                print(f"  {w}T: cpus={cs['measured']} observer={cs['observer'] or '(none)'} ({cs['source']})")
        return 0

    grid = load_probe_grid(pathlib.Path(args.grid))
    rec_path = pathlib.Path(args.records)
    source_schema = probe_record.detect_probe_source_schema(rec_path)
    is_legacy = source_schema in probe_record.LEGACY_SCHEMAS
    records, load_errors = probe_record.validate_probe_path(
        rec_path,
        probe_class=args.probe_class,
        host_class=args.host_class,
    )
    if load_errors:
        for e in load_errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    bad = 0
    for idx, rec in enumerate(records, 1):
        errs = check_record_against_grid(rec, grid, legacy=is_legacy)
        if errs:
            bad += 1
            for e in errs:
                print(f"FAIL: {args.records}[{idx}]: {e}", file=sys.stderr)
    if bad:
        return 1
    print(f"OK: {len(records)} record(s) match declared grid {grid['id']!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Load, validate, and expand a declared tuning grid YAML (colmat-benchmark#152).

A cell that is not declared in the grid is never timed. Reuses `scripts/cpu_sets.py`
and `benchmarks/profiles.yaml` for CPU-set resolution.
"""
from __future__ import annotations

import dataclasses
import hashlib
from pathlib import Path
from typing import Any

import yaml

import cpu_sets

ROOT = Path(__file__).resolve().parents[1]

VALID_PRIMITIVES = ("gemm",)
VALID_DTYPES = ("f64", "f32", "c64", "c32")
VALID_ORDERS = ("f", "c")
VALID_CANDIDATE_KINDS = ("colmat",)
VALID_CANDIDATE_SOURCES = ("pin", "checkout", "binary")
VALID_NOISE_METHODS = ("pair_feature_arms",)


@dataclasses.dataclass(frozen=True)
class StrideSpec:
    name: str
    ld_pad: int


@dataclasses.dataclass(frozen=True)
class ShapeCase:
    group: str
    axis: str
    m: int
    k: int
    n: int

    @property
    def label(self) -> str:
        return f"{self.m}x{self.k}x{self.n}"

    @property
    def is_square(self) -> bool:
        return self.m == self.k == self.n


@dataclasses.dataclass(frozen=True)
class CandidateSpec:
    name: str
    kind: str
    source: str
    description: str
    baseline: bool = False
    checkout: str | None = None
    binary: str | None = None
    features: tuple[str, ...] = ()


def matrix_strides_padded(nrows: int, ncols: int, order: str, ld_pad: int) -> list[int]:
    """Return `[row_stride, col_stride]` matching `fbench/src/backend.rs::strides_padded`.

    - `order == 'f'` (column-major): `[1, nrows + ld_pad]`
    - `order == 'c'` (row-major): `[ncols + ld_pad, 1]`
    """
    if order == "f":
        return [1, nrows + ld_pad]
    if order == "c":
        return [ncols + ld_pad, 1]
    raise ValueError(f"invalid order {order!r}; expected one of {VALID_ORDERS}")


@dataclasses.dataclass(frozen=True)
class TuningCell:
    primitive: str
    dtype: str
    group: str
    axis: str
    m: int
    k: int
    n: int
    order: str
    stride_name: str
    ld_pad: int
    threads: int

    @property
    def shape(self) -> str:
        return f"{self.m}x{self.k}x{self.n}"

    def strides_dict(self) -> dict[str, list[int]]:
        return {
            "a": matrix_strides_padded(self.m, self.k, self.order, self.ld_pad),
            "b": matrix_strides_padded(self.k, self.n, self.order, self.ld_pad),
            "c": matrix_strides_padded(self.m, self.n, self.order, self.ld_pad),
        }


@dataclasses.dataclass(frozen=True)
class TuningGrid:
    schema_version: int
    id: str
    description: str
    primitive: str
    dtype: str
    host_profile: str
    orders: tuple[str, ...]
    strides: tuple[StrideSpec, ...]
    threads: tuple[int, ...]
    shapes: tuple[ShapeCase, ...]
    candidates: tuple[CandidateSpec, ...]
    timing: dict[str, Any]
    noise_rule: dict[str, Any]
    correctness: dict[str, Any]
    cpu_sets: dict[int, str]
    raw: dict[str, Any]
    sha256: str
    path: Path

    @property
    def baseline_candidate(self) -> str:
        for cand in self.candidates:
            if cand.baseline:
                return cand.name
        return self.candidates[0].name

    def expand_cells(
        self,
        *,
        only_groups: set[str] | None = None,
        only_threads: set[int] | None = None,
        only_orders: set[str] | None = None,
        only_strides: set[str] | None = None,
    ) -> list[TuningCell]:
        if only_groups is not None:
            known_groups = {s.group for s in self.shapes}
            unknown = sorted(only_groups - known_groups)
            if unknown:
                raise ValueError(f"unknown shape group(s): {', '.join(unknown)}")
        if only_threads is not None:
            unknown_t = sorted(only_threads - set(self.threads))
            if unknown_t:
                raise ValueError(f"undeclared thread width(s): {unknown_t}")
        if only_orders is not None:
            unknown_o = sorted(only_orders - set(self.orders))
            if unknown_o:
                raise ValueError(f"undeclared order(s): {', '.join(unknown_o)}")
        if only_strides is not None:
            known_s = {s.name for s in self.strides}
            unknown_s = sorted(only_strides - known_s)
            if unknown_s:
                raise ValueError(f"undeclared stride(s): {', '.join(unknown_s)}")

        cells: list[TuningCell] = []
        for t in self.threads:
            if only_threads is not None and t not in only_threads:
                continue
            for order in self.orders:
                if only_orders is not None and order not in only_orders:
                    continue
                for stride in self.strides:
                    if only_strides is not None and stride.name not in only_strides:
                        continue
                    for shape in self.shapes:
                        if only_groups is not None and shape.group not in only_groups:
                            continue
                        cells.append(
                            TuningCell(
                                primitive=self.primitive,
                                dtype=self.dtype,
                                group=shape.group,
                                axis=shape.axis,
                                m=shape.m,
                                k=shape.k,
                                n=shape.n,
                                order=order,
                                stride_name=stride.name,
                                ld_pad=stride.ld_pad,
                                threads=t,
                            )
                        )
        return cells


def _require_pos_int(val: Any, name: str) -> int:
    if not isinstance(val, int) or isinstance(val, bool) or val <= 0:
        raise ValueError(f"{name} must be a positive integer, got {val!r}")
    return val


def _require_nonneg_int(val: Any, name: str) -> int:
    if not isinstance(val, int) or isinstance(val, bool) or val < 0:
        raise ValueError(f"{name} must be a non-negative integer, got {val!r}")
    return val


def parse_gemm_shape(text: Any) -> tuple[int, int, int]:
    if isinstance(text, int) and not isinstance(text, bool):
        n = _require_pos_int(text, "shape")
        return n, n, n
    if not isinstance(text, str) or not text.strip():
        raise ValueError(f"invalid GEMM shape: {text!r}")
    parts = text.strip().split("x")
    if len(parts) == 1:
        n = _require_pos_int(int(parts[0]), f"shape {text!r}")
        return n, n, n
    if len(parts) == 3:
        m, k, n = (int(p) for p in parts)
        return (
            _require_pos_int(m, f"shape {text!r} m"),
            _require_pos_int(k, f"shape {text!r} k"),
            _require_pos_int(n, f"shape {text!r} n"),
        )
    raise ValueError(f"GEMM shape must be N or MxKxN, got {text!r}")


def load_grid(path: Path | str) -> TuningGrid:
    grid_path = Path(path)
    raw_bytes = grid_path.read_bytes()
    doc = yaml.safe_load(raw_bytes)
    if not isinstance(doc, dict):
        raise ValueError(f"{grid_path}: tuning grid must be a YAML mapping")

    schema_version = doc.get("schema_version")
    if schema_version != 1:
        raise ValueError(f"{grid_path}: unsupported schema_version {schema_version!r} (expected 1)")

    grid_id = str(doc.get("id", "")).strip()
    if not grid_id:
        raise ValueError(f"{grid_path}: missing non-empty 'id'")

    primitive = str(doc.get("primitive", "")).strip()
    if primitive not in VALID_PRIMITIVES:
        raise ValueError(f"{grid_path}: unsupported primitive {primitive!r}; expected one of {VALID_PRIMITIVES}")

    dtype = str(doc.get("dtype", "")).strip()
    if dtype not in VALID_DTYPES:
        raise ValueError(f"{grid_path}: unsupported dtype {dtype!r}; expected one of {VALID_DTYPES}")

    host_profile = str(doc.get("host_profile", "")).strip()
    if not host_profile:
        raise ValueError(f"{grid_path}: missing non-empty 'host_profile'")

    orders_raw = doc.get("orders")
    if not isinstance(orders_raw, list) or not orders_raw:
        raise ValueError(f"{grid_path}: 'orders' must be a non-empty list")
    orders: list[str] = []
    for o in orders_raw:
        os_ = str(o).strip().lower()
        if os_ not in VALID_ORDERS:
            raise ValueError(f"{grid_path}: invalid order {o!r}; expected one of {VALID_ORDERS}")
        if os_ not in orders:
            orders.append(os_)

    strides_raw = doc.get("strides")
    if not isinstance(strides_raw, list) or not strides_raw:
        raise ValueError(f"{grid_path}: 'strides' must be a non-empty list")
    strides: list[StrideSpec] = []
    seen_strides: set[str] = set()
    for entry in strides_raw:
        if not isinstance(entry, dict):
            raise ValueError(f"{grid_path}: stride entry must be a mapping, got {entry!r}")
        sname = str(entry.get("name", "")).strip()
        if not sname or sname in seen_strides:
            raise ValueError(f"{grid_path}: invalid or duplicate stride name {sname!r}")
        ld_pad = _require_nonneg_int(entry.get("ld_pad"), f"stride {sname!r} ld_pad")
        seen_strides.add(sname)
        strides.append(StrideSpec(name=sname, ld_pad=ld_pad))

    threads_raw = doc.get("threads")
    if not isinstance(threads_raw, list) or not threads_raw:
        raise ValueError(f"{grid_path}: 'threads' must be a non-empty list")
    threads: list[int] = []
    for t in threads_raw:
        ti = _require_pos_int(t, "threads entry")
        if ti not in threads:
            threads.append(ti)

    shapes_raw = doc.get("shapes")
    if not isinstance(shapes_raw, dict) or not shapes_raw:
        raise ValueError(f"{grid_path}: 'shapes' must be a non-empty mapping of groups")
    shapes: list[ShapeCase] = []
    seen_shapes: set[tuple[str, int, int, int]] = set()
    for group_name, group_spec in shapes_raw.items():
        if not isinstance(group_spec, dict):
            raise ValueError(f"{grid_path}: shape group {group_name!r} must be a mapping")
        cases = group_spec.get("cases")
        if not isinstance(cases, list) or not cases:
            raise ValueError(f"{grid_path}: shape group {group_name!r} must have non-empty 'cases'")
        axis = str(group_spec.get("axis", group_name)).strip() or str(group_name)
        for case_text in cases:
            m, k, n = parse_gemm_shape(case_text)
            key = (str(group_name), m, k, n)
            if key in seen_shapes:
                raise ValueError(f"{grid_path}: duplicate shape {m}x{k}x{n} in group {group_name!r}")
            seen_shapes.add(key)
            shapes.append(ShapeCase(group=str(group_name), axis=axis, m=m, k=k, n=n))

    candidates_raw = doc.get("candidates")
    if not isinstance(candidates_raw, list) or not candidates_raw:
        raise ValueError(f"{grid_path}: 'candidates' must be a non-empty list")
    candidates: list[CandidateSpec] = []
    seen_cands: set[str] = set()
    baselines = 0
    for entry in candidates_raw:
        if not isinstance(entry, dict):
            raise ValueError(f"{grid_path}: candidate entry must be a mapping, got {entry!r}")
        cname = str(entry.get("name", "")).strip()
        if not cname or cname in seen_cands:
            raise ValueError(f"{grid_path}: invalid or duplicate candidate name {cname!r}")
        kind = str(entry.get("kind", "colmat")).strip()
        if kind not in VALID_CANDIDATE_KINDS:
            raise ValueError(f"{grid_path}: unsupported candidate kind {kind!r}")
        source = str(entry.get("source", "pin")).strip()
        if source not in VALID_CANDIDATE_SOURCES:
            raise ValueError(f"{grid_path}: unsupported candidate source {source!r}")
        baseline = bool(entry.get("baseline", False))
        if baseline:
            baselines += 1
        feats_raw = entry.get("features") or []
        if not isinstance(feats_raw, list):
            raise ValueError(f"{grid_path}: candidate {cname!r} features must be a list")
        seen_cands.add(cname)
        candidates.append(
            CandidateSpec(
                name=cname,
                kind=kind,
                source=source,
                description=str(entry.get("description", "")).strip(),
                baseline=baseline,
                checkout=str(entry["checkout"]).strip() if entry.get("checkout") else None,
                binary=str(entry["binary"]).strip() if entry.get("binary") else None,
                features=tuple(str(f).strip() for f in feats_raw if str(f).strip()),
            )
        )
    if baselines > 1:
        raise ValueError(f"{grid_path}: at most one candidate may be marked baseline: true")

    timing_raw = doc.get("timing")
    if not isinstance(timing_raw, dict):
        raise ValueError(f"{grid_path}: 'timing' mapping is required")
    aa_val = _require_pos_int(timing_raw.get("aa", 3), "timing.aa")
    if aa_val < 2:
        raise ValueError(f"{grid_path}: timing.aa must be >= 2 for between-process spread, got {aa_val}")
    timing = {
        "reps": _require_pos_int(timing_raw.get("reps", 5), "timing.reps"),
        "aa": aa_val,
        "prime_ms": _require_nonneg_int(timing_raw.get("prime_ms", 250), "timing.prime_ms"),
        "cell_timeout_s": _require_nonneg_int(timing_raw.get("cell_timeout_s", 300), "timing.cell_timeout_s"),
        "rotate_candidates": bool(timing_raw.get("rotate_candidates", True)),
    }

    noise_raw = doc.get("noise_rule")
    if not isinstance(noise_raw, dict):
        raise ValueError(f"{grid_path}: 'noise_rule' mapping is required")
    method = str(noise_raw.get("method", "pair_feature_arms")).strip()
    if method not in VALID_NOISE_METHODS:
        raise ValueError(f"{grid_path}: unsupported noise_rule.method {method!r}")
    min_ratio = float(noise_raw.get("min_ratio", 1.0))
    cliff_drop_ratio = float(noise_raw.get("cliff_drop_ratio", 1.15))
    if min_ratio < 1.0:
        raise ValueError(f"{grid_path}: noise_rule.min_ratio must be >= 1.0, got {min_ratio}")
    if cliff_drop_ratio <= 1.0:
        raise ValueError(f"{grid_path}: noise_rule.cliff_drop_ratio must be > 1.0, got {cliff_drop_ratio}")
    noise_rule = {
        "method": method,
        "min_ratio": min_ratio,
        "cliff_drop_ratio": cliff_drop_ratio,
    }

    corr_raw = doc.get("correctness")
    if not isinstance(corr_raw, dict) or not str(corr_raw.get("reference", "")).strip():
        raise ValueError(f"{grid_path}: 'correctness.reference' is required")
    correctness = {
        "reference": str(corr_raw["reference"]).strip(),
        "drop_failing_candidate": bool(corr_raw.get("drop_failing_candidate", True)),
    }

    grid_cpu_sets: dict[int, str] = {}
    if doc.get("cpu_sets"):
        if not isinstance(doc["cpu_sets"], dict):
            raise ValueError(f"{grid_path}: 'cpu_sets' must be a mapping of threads -> cpu list")
        for k, v in doc["cpu_sets"].items():
            ti = _require_pos_int(int(k), "cpu_sets key")
            cpus = cpu_sets.parse_cpu_list(str(v))
            if len(cpus) != ti:
                raise ValueError(f"{grid_path}: cpu_sets[{ti}]={v!r} lists {len(cpus)} CPUs, expected {ti}")
            grid_cpu_sets[ti] = cpu_sets.fmt_cpu_list(cpus)

    return TuningGrid(
        schema_version=schema_version,
        id=grid_id,
        description=str(doc.get("description", "")).strip(),
        primitive=primitive,
        dtype=dtype,
        host_profile=host_profile,
        orders=tuple(orders),
        strides=tuple(strides),
        threads=tuple(threads),
        shapes=tuple(shapes),
        candidates=tuple(candidates),
        timing=timing,
        noise_rule=noise_rule,
        correctness=correctness,
        cpu_sets=grid_cpu_sets,
        raw=doc,
        sha256=hashlib.sha256(raw_bytes).hexdigest(),
        path=grid_path.resolve(),
    )


def resolve_profile_cpu_sets(
    profile_name: str,
    threads: tuple[int, ...] | list[int],
    *,
    grid_cpu_sets: dict[int, str] | None = None,
    sysfs_root: Path | None = None,
) -> dict[int, str]:
    """Resolve one CPU list per requested thread width.

    Resolution order for each width `t`:
    1. Explicit `cpu_sets[t]` declared in the grid YAML.
    2. Exact `thread_rows` match from `benchmarks/profiles.yaml` (or campaign-toolkit profile).
    3. Sub-slice `measured[:t]` of the smallest declared row with `len(measured) >= t` (e.g.,
       2T derived from the 4T L3-local row of `evo2-zen5-16c`).
    4. `cpu_sets.derive_row(t, l3_domains(sysfs_root))` when sysfs L3 topology is available.
    """
    resolved: dict[int, str] = {}
    explicit = grid_cpu_sets or {}

    declared_rows: list[tuple[int, list[int]]] = []
    prof = cpu_sets.local_profile(profile_name)
    if prof is None:
        try:
            prof = cpu_sets.toolkit_profile(profile_name)
        except (ImportError, ModuleNotFoundError, SystemExit):
            prof = None
    if prof:
        for row in prof.get("thread_rows") or []:
            cpus = cpu_sets.parse_cpu_list(str(row["measured"]))
            declared_rows.append((int(row["threads"]), cpus))

    declared_map = {t: cpus for t, cpus in declared_rows}
    declared_rows.sort(key=lambda item: item[0])

    domains = None
    for t in threads:
        if t in explicit:
            resolved[t] = explicit[t]
            continue
        if t in declared_map:
            resolved[t] = cpu_sets.fmt_cpu_list(declared_map[t])
            continue
        superset = next((cpus for _, cpus in declared_rows if len(cpus) >= t), None)
        if superset is not None:
            resolved[t] = cpu_sets.fmt_cpu_list(superset[:t])
            continue
        if domains is None:
            root = sysfs_root if sysfs_root is not None else Path("/")
            domains = cpu_sets.l3_domains(root)
        if domains:
            row = cpu_sets.derive_row(t, domains)
            resolved[t] = row["measured"]
            continue
        raise ValueError(
            f"cannot resolve a {t}T CPU set for profile {profile_name!r}; "
            f"declare cpu_sets[{t}] in the grid YAML or run on a Linux host with sysfs L3 topology"
        )
    return resolved

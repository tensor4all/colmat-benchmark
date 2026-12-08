#!/usr/bin/env python3
"""Stage 1 tuning runner: sweep declared candidates on a BLAS-like primitive (colmat-benchmark#152).

Usage:
    python3 scripts/tune_run.py benchmarks/tuning/colmat-gemm-f64.yaml \
        --candidate colmat-pin=extern/colmat \
        --candidate colmat-no-tile-split=/path/to/colmat-no-tile-split \
        [--upstream extern/upstream-faer] [--profile evo2-zen5-16c] [--label sweep1]

Or with prebuilt fbench binaries:
    python3 scripts/tune_run.py benchmarks/tuning/colmat-gemm-f64.yaml \
        --bin colmat-pin=/path/to/fbench-pin \
        --bin colmat-no-tile-split=/path/to/fbench-cand

Every timed cell must be declared in the grid YAML. Correctness (`fbench verify`) runs
before timing; a failing candidate is dropped from that cell and recorded in both
`manifest.yaml` and `samples.jsonl`. All raw samples are saved one JSONL record per
sample so `scripts/tune_analyze.py` can derive winners and crossovers offline.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import platform
import shlex
import subprocess
import sys
import tempfile
from typing import Any

import yaml

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import tune_grid

ROOT = SCRIPT_DIR.parent
DEFAULT_PINNED = ROOT / "benchmarks" / "scripts" / "pinned.sh"
DEFAULT_BUILD_SCRIPT = ROOT / "scripts" / "build_for_faer_rev.sh"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_rev_and_dirty(repo: Path) -> tuple[str | None, bool | None]:
    if not (repo / ".git").exists():
        return None, None
    rev = subprocess.run(
        ["git", "-C", str(repo), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    if rev.returncode != 0:
        return None, None
    dirty = subprocess.run(
        ["git", "-C", str(repo), "status", "--porcelain", "--untracked-files=no"],
        capture_output=True,
        text=True,
        check=False,
    )
    return rev.stdout.strip(), bool(dirty.stdout.strip())


def rustc_version() -> str:
    for exe in ("rustc", str(Path.home() / ".cargo" / "bin" / "rustc")):
        try:
            out = subprocess.run([exe, "--version"], capture_output=True, text=True, check=True)
            return out.stdout.strip()
        except (OSError, subprocess.SubprocessError):
            continue
    return "unknown"


def collect_host_record() -> dict[str, Any]:
    """Reuse campaign_toolkit.hostinfo when installed; otherwise read Linux sysfs/proc."""
    try:
        from campaign_toolkit import hostinfo  # type: ignore

        if hasattr(hostinfo, "collect"):
            rec = hostinfo.collect()
            if isinstance(rec, dict):
                return rec
    except Exception:
        pass

    record: dict[str, Any] = {
        "hostname": platform.node(),
        "os": f"{platform.system()} {platform.release()}",
        "arch": platform.machine(),
        "logical_cpus": os.cpu_count() or 0,
    }
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.is_file():
        for line in cpuinfo.read_text(errors="replace").splitlines():
            if line.startswith("model name"):
                record["cpu"] = line.split(":", 1)[1].strip()
                break
    power: dict[str, str] = {}
    for key, path in (
        ("cpufreq_boost", Path("/sys/devices/system/cpu/cpufreq/boost")),
        ("intel_no_turbo", Path("/sys/devices/system/cpu/intel_pstate/no_turbo")),
        ("governor", Path("/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor")),
        ("smt_active", Path("/sys/devices/system/cpu/smt/active")),
    ):
        if path.is_file():
            try:
                power[key] = path.read_text().strip()
            except OSError:
                pass
    if power:
        record["power"] = power
    return record


def load_vendor_env_names() -> list[str]:
    cfg_path = ROOT / "benchmarks" / "campaign.yaml"
    if cfg_path.is_file():
        doc = yaml.safe_load(cfg_path.read_text()) or {}
        names = doc.get("vendor_env") or []
        return [str(n) for n in names]
    return []


def clean_measurement_env(base_env: dict[str, str], *, order: str, profile: str) -> dict[str, str]:
    env = dict(base_env)
    for var in load_vendor_env_names():
        env.pop(var, None)
    for var in ("FBENCH_CELL_CAPS", "FBENCH_CELL_OMIT"):
        env.pop(var, None)
    env["FBENCH_ORDER"] = order
    env["FBENCH_PROFILE"] = profile
    return env


def parse_kv_file(text: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in ("'", '"'):
                v = v[1:-1]
            out[k] = v
        elif ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def probe_fbench_info(binary: Path) -> dict[str, str]:
    env = dict(os.environ)
    for var in load_vendor_env_names():
        env.pop(var, None)
    proc = subprocess.run([str(binary), "info"], env=env, capture_output=True, text=True, check=True)
    return parse_kv_file(proc.stdout)


def parse_mapping_args(items: list[str] | None, flag: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for item in items or []:
        if "=" not in item:
            raise ValueError(f"{flag} expects NAME=PATH, got {item!r}")
        name, val = item.split("=", 1)
        name = name.strip()
        val = val.strip()
        if not name or not val:
            raise ValueError(f"{flag} expects non-empty NAME=PATH, got {item!r}")
        if name in result:
            raise ValueError(f"duplicate {flag} entry for {name!r}")
        result[name] = val
    return result


def build_candidate_binary(
    cand: tune_grid.CandidateSpec,
    checkout: Path,
    upstream: Path,
    *,
    build_script: Path,
) -> dict[str, Any]:
    with tempfile.NamedTemporaryFile("r+", suffix=".vars", delete=False) as tmp:
        var_file = Path(tmp.name)
    try:
        env = dict(os.environ)
        if cand.features:
            env["COLMAT_FEATURES"] = ",".join(cand.features)
        cmd = [
            str(build_script),
            "--checkout",
            str(checkout),
            "--upstream",
            str(upstream),
            "--vendor",
            "none",
            "--out",
            str(var_file),
            "--bin",
            "fbench",
        ]
        subprocess.run(cmd, env=env, check=True)
        vars_map = parse_kv_file(var_file.read_text())
    finally:
        var_file.unlink(missing_ok=True)

    bin_path = Path(vars_map["BIN_DIR"]) / "fbench"
    if not bin_path.is_file():
        raise RuntimeError(f"build script did not produce {bin_path}")
    info = probe_fbench_info(bin_path)
    return {
        "name": cand.name,
        "kind": cand.kind,
        "source": cand.source,
        "description": cand.description,
        "checkout": str(checkout.resolve()),
        "commit": vars_map.get("FAER_FORK_REV"),
        "dirty": vars_map.get("FAER_FORK_DIRTY") == "true",
        "version": vars_map.get("FAER_FORK_VERSION"),
        "features": vars_map.get("FAER_FORK_FEATURES", ""),
        "upstream_commit": vars_map.get("FAER_UPSTREAM_REV"),
        "upstream_ref": vars_map.get("FAER_UPSTREAM_REF"),
        "binary_path": str(bin_path.resolve()),
        "binary_sha256": sha256_file(bin_path),
        "isa": info.get("host.isa", "unknown"),
        "fbench_info": info,
    }


def resolve_candidates(
    grid: tune_grid.TuningGrid,
    selected_names: list[str],
    *,
    checkout_overrides: dict[str, str],
    bin_overrides: dict[str, str],
    upstream: Path,
    allow_pin_drift: bool,
    build_script: Path,
) -> dict[str, dict[str, Any]]:
    pin_path = ROOT / "pins" / "colmat.rev"
    pinned_rev = pin_path.read_text().strip().splitlines()[0].strip() if pin_path.is_file() else None

    by_name = {c.name: c for c in grid.candidates}
    unknown_ov = (set(checkout_overrides) | set(bin_overrides)) - set(by_name)
    if unknown_ov:
        raise ValueError(f"override names undeclared candidate(s): {', '.join(sorted(unknown_ov))}")
    both_ov = set(checkout_overrides) & set(bin_overrides)
    if both_ov:
        raise ValueError(
            f"candidate(s) cannot specify both --candidate and --bin: {', '.join(sorted(both_ov))}"
        )

    resolved: dict[str, dict[str, Any]] = {}
    for name in selected_names:
        cand = by_name[name]
        if name in bin_overrides or (cand.source == "binary" and cand.binary):
            bin_path = Path(bin_overrides.get(name) or cand.binary or "").resolve()
            if not bin_path.is_file():
                raise FileNotFoundError(f"candidate {name!r} binary not found: {bin_path}")
            info = probe_fbench_info(bin_path)
            # A prebuilt binary was not compiled by this runner from local checkouts; never
            # copy an extern checkout's HEAD onto it.
            resolved[name] = {
                "name": cand.name,
                "kind": cand.kind,
                "source": "binary",
                "description": cand.description,
                "checkout": None,
                "commit": "unknown",
                "dirty": None,
                "version": None,
                "features": ",".join(cand.features),
                "upstream_commit": "unknown",
                "upstream_ref": None,
                "binary_path": str(bin_path),
                "binary_sha256": sha256_file(bin_path),
                "isa": info.get("host.isa", "unknown"),
                "fbench_info": info,
            }
            continue

        if name in checkout_overrides:
            checkout = Path(checkout_overrides[name]).resolve()
        elif cand.checkout:
            checkout = Path(cand.checkout)
            if not checkout.is_absolute():
                checkout = (ROOT / checkout).resolve()
        elif cand.source == "pin":
            checkout = (ROOT / "extern" / "colmat").resolve()
        else:
            raise ValueError(
                f"candidate {name!r} (source={cand.source!r}) needs --candidate {name}=<checkout> "
                f"or --bin {name}=<fbench>"
            )

        if not checkout.is_dir():
            raise FileNotFoundError(f"candidate {name!r} checkout not found: {checkout}")
        if cand.source == "pin" and pinned_rev and not allow_pin_drift:
            rev, _ = git_rev_and_dirty(checkout)
            if rev and rev != pinned_rev:
                raise ValueError(
                    f"candidate {name!r} checkout {checkout} is at {rev[:12]}, "
                    f"but pins/colmat.rev is {pinned_rev[:12]} (pass --allow-pin-drift to override)"
                )
        resolved[name] = build_candidate_binary(cand, checkout, upstream, build_script=build_script)
    return resolved


def run_verify(
    binary: Path,
    cell: tune_grid.TuningCell,
    *,
    env: dict[str, str],
    timeout_s: int,
) -> tuple[bool, str]:
    cmd = [
        str(binary),
        "verify",
        "--rows",
        "colmat",
        "--family",
        cell.primitive,
        "--dtype",
        cell.dtype,
        "--n",
        cell.shape,
        "--threads",
        str(cell.threads),
        "--ld-pad",
        str(cell.ld_pad),
    ]
    if timeout_s > 0:
        cmd.extend(["--cell-timeout", str(timeout_s)])
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True, check=False)
    skipped_lines = [line for line in proc.stdout.splitlines() if line.startswith("skip ")]
    if proc.returncode == 0 and "all comparisons within tolerance" in proc.stdout and not skipped_lines:
        return True, ""
    if skipped_lines:
        return False, f"verify skipped cell: {skipped_lines[0]}"
    detail = (proc.stderr.strip() or proc.stdout.strip() or f"exit {proc.returncode}").splitlines()[-1]
    return False, f"verify failed (rc={proc.returncode}): {detail}"


def run_measure(
    binary: Path,
    cell: tune_grid.TuningCell,
    *,
    csv_path: Path,
    reps: int,
    prime_ms: int,
    timeout_s: int,
    env: dict[str, str],
    pinned: bool,
    cpus: str | None,
    pinned_script: Path,
) -> tuple[bool, list[float], dict[str, Any], str]:
    fbench_cmd = [
        str(binary),
        "run",
        "--rows",
        "colmat",
        "--family",
        cell.primitive,
        "--dtype",
        cell.dtype,
        "--n",
        cell.shape,
        "--threads",
        str(cell.threads),
        "--ld-pad",
        str(cell.ld_pad),
        "--reps",
        str(reps),
        "--prime-ms",
        str(prime_ms),
        "--cell-timeout",
        str(timeout_s),
        "--statistic",
        "median",
        "--csv",
        str(csv_path),
    ]
    run_env = dict(env)
    if pinned:
        if not cpus:
            return False, [], {}, f"no CPU set resolved for {cell.threads}T"
        run_env["PINNED_CSV"] = str(csv_path)
        cmd = [str(pinned_script), cpus, "--", *fbench_cmd]
    else:
        cmd = fbench_cmd

    proc = subprocess.run(cmd, env=run_env, capture_output=True, text=True, check=False)
    affinity: dict[str, str] = {}
    aff_path = Path(f"{csv_path}.affinity")
    if aff_path.is_file():
        affinity = parse_kv_file(aff_path.read_text())

    if proc.returncode != 0:
        detail = (proc.stderr.strip() or proc.stdout.strip() or f"exit {proc.returncode}").splitlines()[-1]
        return False, [], {"affinity": affinity}, f"run failed (rc={proc.returncode}): {detail}"
    if not csv_path.is_file():
        return False, [], {"affinity": affinity}, f"fbench did not write {csv_path}"

    matched_row: dict[str, str] | None = None
    with csv_path.open(newline="") as fh:
        for row in csv.DictReader(fh):
            if row.get("row") == "colmat" and row.get("order") == cell.order:
                matched_row = row
                break
    if matched_row is None:
        return False, [], {"affinity": affinity}, "no colmat row in fbench CSV"
    if matched_row.get("status") != "ok":
        return (
            False,
            [],
            {"affinity": affinity},
            f"status={matched_row.get('status')}: {matched_row.get('note', '')}",
        )
    try:
        samples = json.loads(matched_row.get("samples_ms") or "[]")
    except json.JSONDecodeError as exc:
        return False, [], {"affinity": affinity}, f"invalid samples_ms JSON: {exc}"
    if not isinstance(samples, list) or not samples:
        return False, [], {"affinity": affinity}, "empty samples_ms"
    samples_f = [float(x) for x in samples]
    meta = {
        "affinity": affinity,
        "effective_width": int(matched_row.get("rayon_threads") or cell.threads),
        "note": matched_row.get("note", ""),
    }
    return True, samples_f, meta, ""


def gemm_gflops(m: int, k: int, n: int, time_ms: float) -> float | None:
    if time_ms <= 0.0:
        return None
    return (2.0 * m * k * n) / (time_ms * 1e6)


def run_sweep(args: argparse.Namespace) -> int:
    grid = tune_grid.load_grid(args.grid)
    profile = args.profile or grid.host_profile

    only_groups = (
        {g.strip() for g in args.only_groups.split(",") if g.strip()} if args.only_groups else None
    )
    only_threads = (
        {int(t.strip()) for t in args.only_threads.split(",") if t.strip()}
        if args.only_threads
        else None
    )
    only_orders = (
        {o.strip().lower() for o in args.only_orders.split(",") if o.strip()}
        if args.only_orders
        else None
    )
    only_strides = (
        {s.strip() for s in args.only_strides.split(",") if s.strip()} if args.only_strides else None
    )

    cells = grid.expand_cells(
        only_groups=only_groups,
        only_threads=only_threads,
        only_orders=only_orders,
        only_strides=only_strides,
    )
    if not cells:
        raise ValueError("selected filters produced zero declared cells")

    declared_cand_names = [c.name for c in grid.candidates]
    if args.only_candidates:
        selected_cands = [c.strip() for c in args.only_candidates.split(",") if c.strip()]
        unknown = [c for c in selected_cands if c not in declared_cand_names]
        if unknown:
            raise ValueError(f"undeclared candidate(s): {', '.join(unknown)}")
    else:
        selected_cands = declared_cand_names

    declared_groups = list(dict.fromkeys(s.group for s in grid.shapes))
    selected_groups = [g for g in declared_groups if only_groups is None or g in only_groups]
    selected_threads = [t for t in grid.threads if only_threads is None or t in only_threads]
    selected_orders = [o for o in grid.orders if only_orders is None or o in only_orders]
    selected_strides = [s.name for s in grid.strides if only_strides is None or s.name in only_strides]
    selection_record = {
        "groups": selected_groups,
        "threads": selected_threads,
        "orders": selected_orders,
        "strides": selected_strides,
        "candidates": list(selected_cands),
    }

    active_threads = sorted({c.threads for c in cells})
    pinned = not args.unpinned
    cpu_sets_map: dict[int, str] = {}
    if pinned:
        cpu_sets_map = tune_grid.resolve_profile_cpu_sets(
            profile,
            active_threads,
            grid_cpu_sets=grid.cpu_sets,
        )

    aa = args.aa if args.aa is not None else int(grid.timing["aa"])
    if aa < 2:
        raise ValueError(
            f"--aa must be >= 2 (between-process spread requires at least 2 process sets, got {aa})"
        )
    reps = args.reps if args.reps is not None else int(grid.timing["reps"])
    if reps < 1:
        raise ValueError(f"--reps must be >= 1, got {reps}")
    prime_ms = args.prime_ms if args.prime_ms is not None else int(grid.timing["prime_ms"])
    if prime_ms < 0:
        raise ValueError(f"--prime-ms must be >= 0, got {prime_ms}")
    timeout_s = int(grid.timing["cell_timeout_s"])
    rotate = bool(grid.timing.get("rotate_candidates", True))

    if args.dry_run:
        print(f"grid: {grid.id} ({grid.path})")
        print(f"profile: {profile}  pinned: {pinned}  cpu_sets: {cpu_sets_map}")
        print(f"candidates: {', '.join(selected_cands)}")
        print(f"cells: {len(cells)}  aa: {aa}  reps: {reps}  prime_ms: {prime_ms}")
        return 0

    checkout_overrides = parse_mapping_args(args.candidate, "--candidate")
    bin_overrides = parse_mapping_args(args.bin, "--bin")
    upstream = Path(args.upstream).resolve()
    candidates = resolve_candidates(
        grid,
        selected_cands,
        checkout_overrides=checkout_overrides,
        bin_overrides=bin_overrides,
        upstream=upstream,
        allow_pin_drift=args.allow_pin_drift,
        build_script=Path(args.build_script),
    )

    now = dt.datetime.now(dt.timezone.utc)
    ts = now.strftime("%Y%m%dT%H%M%SZ")
    run_id = f"{ts}-{args.label}" if args.label else ts
    out_dir = Path(args.out_dir) if args.out_dir else (ROOT / "data" / "tuning" / grid.id / run_id)
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_csv_dir = out_dir / "raw_csv"
    raw_csv_dir.mkdir(parents=True, exist_ok=True)
    samples_path = out_dir / "samples.jsonl"

    harness_rev, harness_dirty = git_rev_and_dirty(ROOT)
    toolchain = {
        "rustc": rustc_version(),
        "python": platform.python_version(),
    }
    host_record = collect_host_record()

    verified_cache: dict[tuple[str, tune_grid.TuningCell], tuple[bool, str]] = {}
    dropped_cells: list[dict[str, Any]] = []
    ok_samples = 0
    failed_records = 0

    with samples_path.open("w", encoding="utf-8") as jsonl_fh:
        for aa_idx in range(aa):
            order_cands = list(selected_cands)
            if rotate and len(order_cands) > 1:
                shift = aa_idx % len(order_cands)
                order_cands = order_cands[shift:] + order_cands[:shift]

            for cell_idx, cell in enumerate(cells):
                env = clean_measurement_env(os.environ, order=cell.order, profile=profile)
                for cand_name in order_cands:
                    cinfo = candidates[cand_name]
                    binary = Path(cinfo["binary_path"])
                    source_revs = {
                        "colmat": cinfo.get("commit") or "unknown",
                        "colmat_dirty": cinfo.get("dirty"),
                        "upstream_faer": cinfo.get("upstream_commit") or "unknown",
                        "harness": harness_rev,
                        "harness_dirty": harness_dirty,
                    }
                    base_record: dict[str, Any] = {
                        "schema_version": 1,
                        "run_id": run_id,
                        "aa_index": aa_idx,
                        "primitive": cell.primitive,
                        "dtype": cell.dtype,
                        "group": cell.group,
                        "axis": cell.axis,
                        "m": cell.m,
                        "k": cell.k,
                        "n": cell.n,
                        "order": cell.order,
                        "stride_name": cell.stride_name,
                        "ld_pad": cell.ld_pad,
                        "strides": cell.strides_dict(),
                        "flags": {"accum": "replace", "trans_a": False, "trans_b": False},
                        "candidate": cand_name,
                        "requested_width": cell.threads,
                        "effective_width": cell.threads,
                        "observed_cpus": None,
                        "placement": None,
                        "isa": cinfo.get("isa", "unknown"),
                        "toolchain": toolchain,
                        "source_revisions": source_revs,
                        "scratch_bytes": None,
                    }

                    # Correctness precedes timing: verify each (candidate, cell) before its first timed run.
                    vkey = (cand_name, cell)
                    if vkey not in verified_cache:
                        ok_v, err_v = run_verify(binary, cell, env=env, timeout_s=timeout_s)
                        verified_cache[vkey] = (ok_v, err_v)
                        if not ok_v:
                            dropped_cells.append(
                                {
                                    "candidate": cand_name,
                                    "shape": cell.shape,
                                    "order": cell.order,
                                    "stride_name": cell.stride_name,
                                    "ld_pad": cell.ld_pad,
                                    "threads": cell.threads,
                                    "stage": "verify",
                                    "reason": err_v,
                                }
                            )
                            print(
                                f"DROP {cand_name} {cell.shape} {cell.order} {cell.stride_name} "
                                f"{cell.threads}T: {err_v}",
                                file=sys.stderr,
                            )
                    ok_v, err_v = verified_cache[vkey]
                    if not ok_v:
                        rec = dict(base_record)
                        rec.update(
                            rep_index=None,
                            time_ms=None,
                            gflops=None,
                            status="failed_verify",
                            verified=False,
                            note=err_v,
                        )
                        jsonl_fh.write(json.dumps(rec, sort_keys=True) + "\n")
                        failed_records += 1
                        continue

                    csv_name = (
                        f"aa{aa_idx}-{cell_idx:04d}-{cand_name}-{cell.shape}-"
                        f"{cell.order}-{cell.stride_name}-{cell.threads}t.csv"
                    )
                    csv_path = raw_csv_dir / csv_name
                    ok_m, samples, meta, err_m = run_measure(
                        binary,
                        cell,
                        csv_path=csv_path,
                        reps=reps,
                        prime_ms=prime_ms,
                        timeout_s=timeout_s,
                        env=env,
                        pinned=pinned,
                        cpus=cpu_sets_map.get(cell.threads),
                        pinned_script=Path(args.pinned_script),
                    )
                    aff = meta.get("affinity") or {}
                    if not ok_m:
                        dropped_cells.append(
                            {
                                "candidate": cand_name,
                                "aa_index": aa_idx,
                                "shape": cell.shape,
                                "order": cell.order,
                                "stride_name": cell.stride_name,
                                "ld_pad": cell.ld_pad,
                                "threads": cell.threads,
                                "stage": "run",
                                "reason": err_m,
                            }
                        )
                        rec = dict(base_record)
                        rec.update(
                            rep_index=None,
                            observed_cpus=aff.get("observed_cpus"),
                            placement=aff.get("placement"),
                            time_ms=None,
                            gflops=None,
                            status="failed_run",
                            verified=None,
                            note=err_m,
                        )
                        jsonl_fh.write(json.dumps(rec, sort_keys=True) + "\n")
                        failed_records += 1
                        print(
                            f"DROP {cand_name} aa={aa_idx} {cell.shape} {cell.order} "
                            f"{cell.stride_name} {cell.threads}T: {err_m}",
                            file=sys.stderr,
                        )
                        continue

                    for rep_idx, t_ms in enumerate(samples):
                        rec = dict(base_record)
                        rec.update(
                            rep_index=rep_idx,
                            effective_width=meta.get("effective_width", cell.threads),
                            observed_cpus=aff.get("observed_cpus"),
                            placement=aff.get("placement"),
                            time_ms=t_ms,
                            gflops=gemm_gflops(cell.m, cell.k, cell.n, t_ms),
                            status="ok",
                            verified=True,
                            note=meta.get("note", ""),
                        )
                        jsonl_fh.write(json.dumps(rec, sort_keys=True) + "\n")
                        ok_samples += 1

    manifest = {
        "schema_version": 1,
        "run_id": run_id,
        "timestamp": now.isoformat().replace("+00:00", "Z"),
        "command": " ".join(shlex.quote(a) for a in sys.argv),
        "grid_path": str(grid.path),
        "grid_sha256": grid.sha256,
        "grid": grid.raw,
        "selection": selection_record,
        "profile": profile,
        "pinned": pinned,
        "cpu_sets": {str(k): v for k, v in sorted(cpu_sets_map.items())},
        "effective_timing": {
            "aa": aa,
            "reps": reps,
            "prime_ms": prime_ms,
            "cell_timeout_s": timeout_s,
            "rotate_candidates": rotate,
        },
        "host": host_record,
        "toolchain": toolchain,
        "harness": {"commit": harness_rev, "dirty": harness_dirty},
        "candidates": candidates,
        "dropped_cells": dropped_cells,
        "samples_file": "samples.jsonl",
        "summary": {
            "declared_cells": len(cells),
            "selected_candidates": selected_cands,
            "ok_samples": ok_samples,
            "failed_records": failed_records,
            "dropped_count": len(dropped_cells),
        },
    }
    (out_dir / "manifest.yaml").write_text(
        yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8"
    )
    print(f"wrote {out_dir} ({ok_samples} ok samples, {len(dropped_cells)} dropped)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("grid", type=Path, help="Path to declared tuning grid YAML")
    ap.add_argument("--profile", default=None, help="Hardware profile override (default: grid host_profile)")
    ap.add_argument("--out-dir", default=None, help="Output directory (default: data/tuning/<grid-id>/<ts>)")
    ap.add_argument("--label", default=None, help="Optional label suffix for the run directory")
    ap.add_argument(
        "--candidate",
        action="append",
        default=[],
        help="Candidate checkout override NAME=PATH (repeatable)",
    )
    ap.add_argument(
        "--bin",
        action="append",
        default=[],
        help="Prebuilt fbench binary override NAME=PATH (repeatable; skips build)",
    )
    ap.add_argument(
        "--upstream",
        default=str(ROOT / "extern" / "upstream-faer"),
        help="Upstream faer checkout path for build_for_faer_rev.sh",
    )
    ap.add_argument("--only-candidates", default=None, help="Comma-separated subset of declared candidates")
    ap.add_argument("--only-groups", default=None, help="Comma-separated subset of declared shape groups")
    ap.add_argument("--only-threads", default=None, help="Comma-separated subset of declared thread widths")
    ap.add_argument("--only-orders", default=None, help="Comma-separated subset of declared orders (f,c)")
    ap.add_argument("--only-strides", default=None, help="Comma-separated subset of declared stride names")
    ap.add_argument("--aa", type=int, default=None, help="Override process-set count")
    ap.add_argument("--reps", type=int, default=None, help="Override repetitions per cell")
    ap.add_argument("--prime-ms", type=int, default=None, help="Override priming window in ms")
    ap.add_argument(
        "--unpinned",
        action="store_true",
        help="Run without benchmarks/scripts/pinned.sh (recorded in manifest; for dev/testing only)",
    )
    ap.add_argument(
        "--allow-pin-drift",
        action="store_true",
        help="Allow a source:pin checkout whose HEAD differs from pins/colmat.rev",
    )
    ap.add_argument("--pinned-script", default=str(DEFAULT_PINNED), help=argparse.SUPPRESS)
    ap.add_argument("--build-script", default=str(DEFAULT_BUILD_SCRIPT), help=argparse.SUPPRESS)
    ap.add_argument("--dry-run", action="store_true", help="Validate grid and print sweep plan without running")
    return ap


def main(argv: list[str] | None = None) -> int:
    ap = build_parser()
    args = ap.parse_args(argv)
    try:
        return run_sweep(args)
    except (OSError, ValueError, KeyError, RuntimeError, yaml.YAMLError, subprocess.SubprocessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Offline validate / import / replay / holdout / candidate evaluation for collect bundles (#274).

A bundle is one inspectable `probe-<hostclass>-<date>.tar.zst` produced by `colmat-probe collect`.
It carries `bundle.json` (`schema: colmat-probe/1`, `kind: collect-bundle`, content digest, host
facts, sets, skipped cells, self-check), `records.jsonl` (one `colmat-probe/1` record per line) and
`grids/<id>.yaml` (the adaptive `colmat-probe-grid/1` declaration each record validates against).

Subcommands:
  validate BUNDLE
  import BUNDLE --store DIR
  replay BUNDLE --out DIR
  holdout BUNDLE [--root DIR]
  candidate BUNDLE --out FILE [--root DIR]
"""
from __future__ import annotations

import argparse
import csv
import getpass
import hashlib
import io
import json
import os
import pathlib
import re
import shutil
import socket
import subprocess
import sys
import tarfile
import tempfile
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_grid  # noqa: E402
import probe_record  # noqa: E402

BUNDLE_SCHEMA = "colmat-probe/1"
FORBIDDEN_KEYS = {
    "hostname", "host_name", "username", "user_name", "user", "path", "paths",
    "cwd", "home", "homedir", "host_user",
}
PATH_RE = re.compile(r"(^|[\s\"'])(/(home|Users|root|tmp|var|mnt|opt|etc|usr|proc|sys)/|[A-Za-z]:\\)")
ALLOWED_TOP = {"bundle.json", "records.jsonl"}


class BundleError(RuntimeError):
    pass


def _zstd_decompress(path: pathlib.Path) -> bytes:
    exe = shutil.which("zstd")
    if exe is None:
        raise BundleError("zstd is required to read a .tar.zst bundle")
    proc = subprocess.run([exe, "-dc", str(path)], capture_output=True)
    if proc.returncode != 0:
        raise BundleError(f"zstd failed: {proc.stderr.decode(errors='replace').strip()}")
    return proc.stdout


def read_bundle_files(path: pathlib.Path) -> tuple[bytes, dict[str, bytes]]:
    raw = path.read_bytes()
    if path.name.endswith(".tar.zst") or path.suffix == ".zst":
        tar_bytes = _zstd_decompress(path)
    else:
        tar_bytes = raw
    files: dict[str, bytes] = {}
    try:
        with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as tf:
            for member in tf.getmembers():
                name = member.name
                if member.isdir():
                    continue
                if name.startswith("/") or ".." in pathlib.PurePosixPath(name).parts:
                    raise BundleError(f"unsafe bundle member path {name!r}")
                if not member.isfile():
                    raise BundleError(f"non-regular bundle member {name!r}")
                if name not in ALLOWED_TOP and not name.startswith("grids/") and not name.startswith("sets/"):
                    raise BundleError(f"unexpected bundle member {name!r}")
                if name in files:
                    raise BundleError(f"duplicate bundle member {name!r}")
                fh = tf.extractfile(member)
                if fh is None:
                    raise BundleError(f"cannot read member {name!r}")
                files[name] = fh.read()
    except tarfile.TarError as exc:
        raise BundleError(f"invalid bundle archive: {exc}") from exc
    if "bundle.json" not in files:
        raise BundleError("bundle has no bundle.json")
    if "records.jsonl" not in files:
        raise BundleError("bundle has no records.jsonl")
    return raw, files


def content_digest(files: dict[str, bytes]) -> str:
    names = sorted(["records.jsonl"] + [n for n in files if n.startswith("grids/")])
    h = hashlib.sha256()
    for name in names:
        h.update(name.encode("utf-8"))
        h.update(b"\0")
        h.update(files.get(name, b""))
        h.update(b"\0")
    return h.hexdigest()


def _scan_privacy(value: Any, ctx: str, errors: list[str], hostname: str, username: str, home: str) -> None:
    if isinstance(value, dict):
        for k, v in value.items():
            if isinstance(k, str) and k.lower() in FORBIDDEN_KEYS:
                errors.append(f"privacy: forbidden metadata key {k!r} at {ctx}")
            _scan_privacy(v, f"{ctx}.{k}", errors, hostname, username, home)
    elif isinstance(value, list):
        for i, v in enumerate(value):
            _scan_privacy(v, f"{ctx}[{i}]", errors, hostname, username, home)
    elif isinstance(value, str):
        if PATH_RE.search(value):
            errors.append(f"privacy: path-like string at {ctx}: {value!r}")
        if hostname and len(hostname) >= 4 and hostname.lower() in value.lower():
            errors.append(f"privacy: host name appears at {ctx}")
        if username and len(username) >= 3 and re.search(rf"(?<![a-z0-9]){re.escape(username.lower())}(?![a-z0-9])", value.lower()):
            errors.append(f"privacy: user name appears at {ctx}")
        if home and home != "/" and home in value:
            errors.append(f"privacy: home path appears at {ctx}")


def _grid_candidates_for_record(record: dict[str, Any], grids: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    out = []
    for grid in grids.values():
        if grid["class"] != record.get("class"):
            continue
        if grid["probe"] != record.get("probe") or grid["knob"] != record.get("knob"):
            continue
        prim = record.get("primitive")
        drv = record.get("driver")
        if prim is not None and prim not in grid["target"]["primitives"]:
            continue
        if drv is not None and drv not in grid["target"]["drivers"]:
            continue
        out.append(grid)
    return out


def validate_bundle_files(files: dict[str, bytes], *, forbid_host: bool = True) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, dict[str, Any]], list[str]]:
    errors: list[str] = []
    try:
        bundle = json.loads(files["bundle.json"].decode("utf-8"))
    except Exception as exc:
        raise BundleError(f"bundle.json is not valid JSON: {exc}") from exc
    if not isinstance(bundle, dict):
        raise BundleError("bundle.json must be a JSON object")
    if bundle.get("schema") != BUNDLE_SCHEMA:
        errors.append(f"bundle schema={bundle.get('schema')!r}, expected {BUNDLE_SCHEMA!r}")
    if bundle.get("kind") != "collect-bundle":
        errors.append(f"bundle kind={bundle.get('kind')!r}, expected 'collect-bundle'")
    digest = content_digest(files)
    if bundle.get("content_digest") != digest:
        errors.append(
            f"content digest mismatch: bundle says {bundle.get('content_digest')!r}, computed {digest!r}"
        )
    hostname = socket.gethostname() if forbid_host else ""
    username = getpass.getuser() if forbid_host else ""
    home = str(pathlib.Path.home()) if forbid_host else ""
    _scan_privacy(bundle, "bundle", errors, hostname, username, home)
    for name in files:
        if name == "bundle.json":
            continue
        if hostname and len(hostname) >= 4 and hostname.lower() in name.lower():
            errors.append(f"privacy: host name appears in filename {name!r}")
        if username and len(username) >= 3 and username.lower() in name.lower():
            errors.append(f"privacy: user name appears in filename {name!r}")

    records: list[dict[str, Any]] = []
    try:
        for lineno, line in enumerate(files["records.jsonl"].decode("utf-8").splitlines(), 1):
            if not line.strip():
                continue
            rec = json.loads(line)
            if not isinstance(rec, dict):
                errors.append(f"records.jsonl:{lineno}: record must be an object")
                continue
            records.append(rec)
            _scan_privacy(rec, f"records[{lineno}]", errors, hostname, username, home)
    except Exception as exc:
        errors.append(f"records.jsonl is not valid JSONL: {exc}")

    grids: dict[str, dict[str, Any]] = {}
    with tempfile.TemporaryDirectory(prefix="colmat-probe-grids-") as tmp:
        tmpdir = pathlib.Path(tmp)
        for name, body in files.items():
            if not name.startswith("grids/"):
                continue
            if name.endswith("/"):
                continue
            p = tmpdir / pathlib.Path(name).name
            try:
                p.write_bytes(body)
                grid = probe_grid.load_probe_grid(p)
                grids[grid["id"]] = grid
            except Exception as exc:
                errors.append(f"{name}: invalid grid: {exc}")
    if not records:
        errors.append("bundle contains no records")
    for i, rec in enumerate(records):
        rec_errors = probe_record.validate_probe_record(rec, strict_binary_sha256=True)
        if rec_errors:
            errors.extend(f"record {i} ({rec.get('class')}): {e}" for e in rec_errors)
            continue
        cands = _grid_candidates_for_record(rec, grids)
        if not cands:
            errors.append(
                f"record {i} ({rec.get('class')} {rec.get('probe')} {rec.get('knob')}): no declared grid in bundle"
            )
            continue
        grid_errors: list[str] = []
        for g in cands:
            errs = probe_grid.check_record_against_grid(rec, g, legacy=False)
            if not errs:
                grid_errors = []
                break
            grid_errors = errs
        if grid_errors:
            errors.extend(f"record {i}: {e}" for e in grid_errors)
    # completed sets must have a record or a skipped reason (an explicit, inspectable skip)
    completed = bundle.get("sets_completed") or []
    skipped = bundle.get("skipped_cells") or []
    for s in completed:
        has_rec = any(
            isinstance(r.get("collect"), dict) and r["collect"].get("set") == s for r in records
        )
        has_skip = any(isinstance(k, dict) and k.get("set") == s for k in skipped)
        if not has_rec and not has_skip:
            errors.append(f"completed set {s!r} has neither records nor a skipped-cell reason")
    return bundle, records, grids, errors


def validate_bundle(path: pathlib.Path) -> tuple[dict[str, Any], list[dict[str, Any]], dict[str, dict[str, Any]], bytes]:
    raw, files = read_bundle_files(path)
    bundle, records, grids, errors = validate_bundle_files(files)
    if errors:
        raise BundleError("\n".join(errors))
    return bundle, records, grids, raw


def table_rows(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for rec in records:
        timing = rec.get("timing") or {}
        placement = rec.get("placement") or {}
        shape = f"{rec.get('m')}x{rec.get('n')}"
        if rec.get("k") is not None:
            shape += f"x{rec.get('k')}"
        target = rec.get("primitive") or rec.get("driver") or ""
        rows.append(
            {
                "host_class": rec.get("host_class", ""),
                "class": rec.get("class", ""),
                "probe": rec.get("probe", ""),
                "target": target,
                "shape": shape if rec.get("m") is not None else "",
                "dtype": rec.get("dtype") or "",
                "layout_class": rec.get("layout_class") or "",
                "width_requested": rec.get("width_requested"),
                "width_effective": rec.get("width_effective"),
                "knob": rec.get("knob", ""),
                "knob_value": json.dumps(rec.get("knob_value"), sort_keys=True) if isinstance(rec.get("knob_value"), (dict, list)) else rec.get("knob_value"),
                "candidate": rec.get("candidate") or "",
                "placement_cpus": placement.get("cpus") or "",
                "l3_domain": placement.get("l3_domain"),
                "node": placement.get("node"),
                "median_ns": timing.get("median_ns", ""),
                "iqr_ns": timing.get("iqr_ns", ""),
                "min_ns": timing.get("min_ns", ""),
                "sample_count": timing.get("sample_count", ""),
                "order": timing.get("order", ""),
                "residual": rec.get("residual", ""),
                "cycles_median": (rec.get("cycles") or {}).get("median", ""),
                "status": rec.get("status", ""),
            }
        )
    rows.sort(
        key=lambda r: (
            str(r["host_class"]), str(r["class"]), str(r["probe"]), str(r["target"]),
            str(r["shape"]), str(r["width_requested"]), str(r["width_effective"]),
            str(r["knob"]), str(r["knob_value"]), str(r["candidate"]), str(r["median_ns"]),
        )
    )
    return rows


def render_rows_csv(rows: list[dict[str, Any]]) -> str:
    if not rows:
        return ""
    cols = list(rows[0].keys())
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator="\n")
    w.writeheader()
    for row in rows:
        w.writerow(row)
    return buf.getvalue()


def render_rows_md(rows: list[dict[str, Any]]) -> str:
    cols = ["class", "probe", "target", "shape", "width_effective", "knob", "knob_value", "candidate", "median_ns", "iqr_ns", "status"]
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join("---" for _ in cols) + " |"]
    for r in rows:
        lines.append("| " + " | ".join(str(r.get(c, "")) for c in cols) + " |")
    return "\n".join(lines) + "\n"


def skipped_csv(bundle: dict[str, Any]) -> str:
    skipped = bundle.get("skipped_cells") or []
    if not skipped:
        return "set,class,cell,reason\n"
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=["set", "class", "cell", "reason"], lineterminator="\n")
    w.writeheader()
    for item in skipped:
        w.writerow({k: item.get(k, "") for k in ("set", "class", "cell", "reason")})
    return buf.getvalue()


def cmd_validate(args: argparse.Namespace) -> int:
    bundle, records, grids, _raw = validate_bundle(pathlib.Path(args.bundle))
    print(json.dumps({
        "valid": True,
        "schema": bundle.get("schema"),
        "kind": bundle.get("kind"),
        "content_digest": bundle.get("content_digest"),
        "host_class": (bundle.get("host") or {}).get("host_class"),
        "records": len(records),
        "grids": sorted(grids),
        "sets_completed": bundle.get("sets_completed"),
        "skipped_cells": len(bundle.get("skipped_cells") or []),
        "self_check_quiet": (bundle.get("self_check") or {}).get("quiet"),
    }, indent=2, sort_keys=True))
    return 0


def cmd_replay(args: argparse.Namespace) -> int:
    bundle, records, _grids, _raw = validate_bundle(pathlib.Path(args.bundle))
    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = table_rows(records)
    (out / "table_rows.csv").write_text(render_rows_csv(rows), encoding="utf-8")
    (out / "table_rows.md").write_text(render_rows_md(rows), encoding="utf-8")
    (out / "skipped_cells.csv").write_text(skipped_csv(bundle), encoding="utf-8")
    summary = {
        "content_digest": bundle.get("content_digest"),
        "records": len(records),
        "rows": len(rows),
        "files": ["table_rows.csv", "table_rows.md", "skipped_cells.csv"],
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


def cmd_import(args: argparse.Namespace) -> int:
    path = pathlib.Path(args.bundle)
    bundle, records, _grids, raw = validate_bundle(path)
    digest = bundle["content_digest"]
    store = pathlib.Path(args.store)
    (store / "blobs").mkdir(parents=True, exist_ok=True)
    (store / "rows").mkdir(parents=True, exist_ok=True)
    index_path = store / "index.json"
    if index_path.exists():
        index = json.loads(index_path.read_text(encoding="utf-8"))
    else:
        index = {"schema": "colmat-probe-import-index/1", "bundles": {}}
    bundles = index.setdefault("bundles", {})
    duplicate = digest in bundles
    if duplicate:
        entry = bundles[digest]
        entry["duplicate_imports"] = int(entry.get("duplicate_imports", 0)) + 1
        weight = entry.get("weight", 1)
        # Re-import of identical data must not increase its weight.
        entry["weight"] = weight
    else:
        blob = store / "blobs" / f"{digest}.tar.zst"
        if not blob.exists():
            blob.write_bytes(raw)
        rows = table_rows(records)
        rows_path = store / "rows" / f"{digest}.csv"
        rows_path.write_text(render_rows_csv(rows), encoding="utf-8")
        skipped_path = store / "rows" / f"{digest}-skipped.csv"
        skipped_path.write_text(skipped_csv(bundle), encoding="utf-8")
        entry = {
            "digest": digest,
            "retrieval_reference": f"blobs/{digest}.tar.zst",
            "completed_sets": bundle.get("sets_completed") or [],
            "validation_status": "valid",
            "host_class": (bundle.get("host") or {}).get("host_class"),
            "record_count": len(records),
            "skipped_cells": len(bundle.get("skipped_cells") or []),
            "rows_file": f"rows/{digest}.csv",
            "skipped_file": f"rows/{digest}-skipped.csv",
            "weight": 1,
            "duplicate_imports": 0,
            "self_check_quiet": (bundle.get("self_check") or {}).get("quiet"),
        }
        bundles[digest] = entry
        weight = 1
    index_path.write_text(json.dumps(index, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "imported": not duplicate,
        "duplicate": duplicate,
        "digest": digest,
        "weight": weight,
        "completed_sets": entry["completed_sets"],
        "rows_file": entry["rows_file"],
        "store": str(store),
    }, indent=2, sort_keys=True))
    return 0


def known_host_classes(root: pathlib.Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    for base in (root / "data",):
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if p.suffix not in (".json", ".jsonl") or not p.is_file():
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except OSError:
                continue
            candidates: list[Any] = []
            if p.suffix == ".jsonl":
                for line in text.splitlines():
                    try:
                        candidates.append(json.loads(line))
                    except Exception:
                        pass
            else:
                try:
                    obj = json.loads(text)
                    if isinstance(obj, dict):
                        candidates.append(obj)
                except Exception:
                    pass
            for obj in candidates:
                if isinstance(obj, dict) and obj.get("schema") == "colmat-probe/1":
                    hc = obj.get("host_class")
                    if isinstance(hc, str) and hc:
                        counts[hc] = counts.get(hc, 0) + 1
    return counts


def cmd_holdout(args: argparse.Namespace) -> int:
    bundle, records, _grids, _raw = validate_bundle(pathlib.Path(args.bundle))
    root = pathlib.Path(args.root)
    known = known_host_classes(root)
    host_class = (bundle.get("host") or {}).get("host_class")
    status = "known" if host_class in known else "unseen"
    # compare any comparable cell against known records of the same host class, if present
    overlap = 0
    disagreements = []
    if status == "known":
        known_records = []
        for p in (root / "data").rglob("*.jsonl"):
            try:
                for line in p.read_text(encoding="utf-8").splitlines():
                    obj = json.loads(line)
                    if isinstance(obj, dict) and obj.get("schema") == "colmat-probe/1" and obj.get("host_class") == host_class:
                        known_records.append(obj)
            except Exception:
                pass
        by_cell: dict[tuple, list[float]] = {}
        for r in known_records:
            t = (r.get("timing") or {}).get("median_ns")
            if t:
                key = (r.get("class"), r.get("probe"), r.get("primitive"), r.get("driver"), r.get("m"), r.get("n"), r.get("k"), str(r.get("knob_value")), r.get("candidate"))
                by_cell.setdefault(key, []).append(float(t))
        for r in records:
            t = (r.get("timing") or {}).get("median_ns")
            if not t:
                continue
            key = (r.get("class"), r.get("probe"), r.get("primitive"), r.get("driver"), r.get("m"), r.get("n"), r.get("k"), str(r.get("knob_value")), r.get("candidate"))
            if key in by_cell:
                overlap += 1
                ref = sum(by_cell[key]) / len(by_cell[key])
                ratio = float(t) / ref
                if ratio < 0.5 or ratio > 2.0:
                    disagreements.append({"cell": list(key), "bundle_median_ns": t, "known_median_ns": ref, "ratio": ratio})
    decision = "keep-default" if status == "unseen" or not records else ("compare" if overlap else "keep-default-no-overlap")
    print(json.dumps({
        "host_class": host_class,
        "status": status,
        "known_host_classes": sorted(known),
        "known_host_count": len(known),
        "overlap_cells": overlap,
        "disagreements": disagreements,
        "decision": decision,
    }, indent=2, sort_keys=True))
    return 0


def _best_record(records: list[dict[str, Any]]) -> dict[str, Any] | None:
    valid = [r for r in records if r.get("status") == "ok" and (r.get("timing") or {}).get("median_ns")]
    if not valid:
        return None
    return min(valid, key=lambda r: (float(r["timing"]["median_ns"]), str(r.get("candidate") or r.get("knob_value"))))


def _default_candidate(records: list[dict[str, Any]], host: dict[str, Any]) -> dict[str, Any] | None:
    cls = records[0].get("class")
    ok = [r for r in records if r.get("status") == "ok"]
    if not ok:
        return None
    if cls == "B1":
        for r in ok:
            if r.get("candidate") == "pack-auto" or r.get("knob_value") == "auto":
                return r
    if cls == "B2":
        for r in ok:
            if r.get("knob_value") == 0:
                return r
    if cls == "S2":
        for r in ok:
            if r.get("candidate") == "auto":
                return r
    if cls == "T3":
        for r in ok:
            if r.get("knob_value") == 1:
                return r
    if cls == "D":
        for r in ok:
            if r.get("knob_value") == 32:
                return r
    return ok[0]


def _hardware_rule_candidate(records: list[dict[str, Any]], host: dict[str, Any]) -> dict[str, Any] | None:
    cls = records[0].get("class")
    ok = [r for r in records if r.get("status") == "ok"]
    caches = host.get("caches") or {}
    l3 = int(caches.get("l3") or 0)
    l2 = int(caches.get("l2") or 0)
    if cls == "B2":
        for r in ok:
            if r.get("knob_value") == (8 if l3 >= 16 * 1024 * 1024 else 0):
                return r
    if cls == "T3":
        width = 4 if l3 >= 16 * 1024 * 1024 and int(records[0].get("m") or 0) >= 256 else 1
        for r in ok:
            if r.get("knob_value") == width:
                return r
    if cls == "D":
        block = 64 if l2 >= 1024 * 1024 else 32
        for r in ok:
            if r.get("knob_value") == block:
                return r
    return _default_candidate(records, host)


def candidate_table(bundle: dict[str, Any], records: list[dict[str, Any]]) -> dict[str, Any]:
    host = bundle.get("host") or {}
    host_class = host.get("host_class")
    groups: dict[tuple, list[dict[str, Any]]] = {}
    for r in records:
        if not r.get("timing"):
            continue
        if r.get("class") not in {"B1", "B2", "S2", "T3", "D"}:
            continue
        key = (
            r.get("host_class"), r.get("class"), r.get("probe"),
            r.get("primitive") or r.get("driver"),
            r.get("m"), r.get("n"), r.get("k"),
            r.get("width_requested"), r.get("knob"),
        )
        groups.setdefault(key, []).append(r)
    rows = []
    proposed = []
    for key in sorted(groups, key=lambda k: tuple("" if x is None else str(x) for x in k)):
        grp = groups[key]
        best = _best_record(grp)
        default = _default_candidate(grp, host)
        rule = _hardware_rule_candidate(grp, host)
        if not best or not default:
            continue
        best_t = float(best["timing"]["median_ns"])
        def_t = float(default["timing"]["median_ns"])
        rule_t = float(rule["timing"]["median_ns"]) if rule else def_t
        spread = float(default["timing"].get("iqr_ns", 0.0)) / max(def_t, 1.0)
        adequate = len(grp) >= 2 and all(len((r.get("timing") or {}).get("rep_medians_ns") or []) >= 2 for r in grp)
        ratio = def_t / best_t - 1.0
        margin = max(0.05, spread)
        row = {
            "cell": {
                "host_class": key[0], "class": key[1], "probe": key[2], "target": key[3],
                "m": key[4], "n": key[5], "k": key[6], "width_requested": key[7], "knob": key[8],
            },
            "measured_candidates": len(grp),
            "default": {"candidate": default.get("candidate") or str(default.get("knob_value")), "median_ns": def_t},
            "hardware_rule": {"candidate": (rule or default).get("candidate") or str((rule or default).get("knob_value")), "median_ns": rule_t},
            "best_valid": {"candidate": best.get("candidate") or str(best.get("knob_value")), "median_ns": best_t},
            "ratio_selected_over_best_minus_1": ratio,
            "adequate_evidence": adequate,
            "beyond_noise": ratio > margin,
        }
        rows.append(row)
        best_id = best.get("candidate") or str(best.get("knob_value"))
        def_id = default.get("candidate") or str(default.get("knob_value"))
        if adequate and ratio > margin and best_id != def_id:
            proposed.append({
                "cell": row["cell"],
                "from": def_id,
                "to": best_id,
                "expected_ratio_minus_1": ratio,
            })
    decision = "propose-exceptions" if proposed else "no-change"
    diff_lines = []
    if proposed:
        for p in proposed:
            diff_lines.append(f"- {p['cell']}: default={p['from']}")
            diff_lines.append(f"+ {p['cell']}: proposed={p['to']} (ratio={p['expected_ratio_minus_1']:.4f})")
    else:
        diff_lines.append("no-change: the shipped default is retained for every cell in this bundle")
    return {
        "schema": "colmat-probe-candidate-table/1",
        "bundle_digest": bundle.get("content_digest"),
        "host_class": host_class,
        "decision": decision,
        "rows": rows,
        "proposed_diff": "\n".join(diff_lines) + "\n",
        "proposed_exceptions": proposed,
        "missing_candidates": [
            {"cell": r["cell"], "measured_candidates": r["measured_candidates"]}
            for r in rows if not r["adequate_evidence"]
        ],
    }


def cmd_candidate(args: argparse.Namespace) -> int:
    bundle, records, _grids, _raw = validate_bundle(pathlib.Path(args.bundle))
    out = candidate_table(bundle, records)
    path = pathlib.Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    diff_path = path.with_suffix(path.suffix + ".diff")
    diff_path.write_text(out["proposed_diff"], encoding="utf-8")
    print(json.dumps({
        "decision": out["decision"],
        "rows": len(out["rows"]),
        "proposed_exceptions": len(out["proposed_exceptions"]),
        "out": str(path),
        "diff": str(diff_path),
    }, indent=2, sort_keys=True))
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("validate")
    p.add_argument("bundle")
    p.set_defaults(func=cmd_validate)
    p = sub.add_parser("replay")
    p.add_argument("bundle")
    p.add_argument("--out", required=True)
    p.set_defaults(func=cmd_replay)
    p = sub.add_parser("import")
    p.add_argument("bundle")
    p.add_argument("--store", required=True)
    p.set_defaults(func=cmd_import)
    p = sub.add_parser("holdout")
    p.add_argument("bundle")
    p.add_argument("--root", default=str(ROOT))
    p.set_defaults(func=cmd_holdout)
    p = sub.add_parser("candidate")
    p.add_argument("bundle")
    p.add_argument("--out", required=True)
    p.add_argument("--root", default=str(ROOT))
    p.set_defaults(func=cmd_candidate)
    args = ap.parse_args(argv)
    try:
        return args.func(args)
    except BundleError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

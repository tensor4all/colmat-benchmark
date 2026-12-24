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
import math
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
KNOWN_SET_NAMES = {"core", "tables", "drivers", "placement", "contention", "repeat"}
CREDENTIAL_PATTERNS = [
    re.compile(r"(?i)\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"(?i)\b(?:password|passwd|secret|api[_-]?key|access[_-]?token|auth[_-]?token)\s*[:=]\s*\S+"),
    re.compile(r"(?i)\bAuthorization\s*:\s*Bearer\s+\S+"),
    re.compile(r"(?i)[a-z][a-z0-9+.-]*://[^\s/@:]+:[^\s/@]+@"),
]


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
                if name.startswith("sets/"):
                    raise BundleError(
                        f"unexpected bundle member {name!r}: raw set checkpoints are not shipped"
                    )
                if name not in ALLOWED_TOP and not (
                    name.startswith("grids/")
                    and len(name) > len("grids/")
                    and "/" not in name[len("grids/"):]
                ):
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


def _bundle_manifest_for_digest(files: dict[str, bytes]) -> bytes:
    """Canonicalize bundle.json for hashing by zeroing content_digest in place.

    The manifest (completed sets, self-check, skipped cells, record counts) is therefore covered
    by the digest, while the digest itself is not part of its own input. The replacement keeps
    the JSON text byte-for-byte identical except for the digest value, so Rust and Python hash the
    same bytes without relying on cross-language float formatting.
    """
    raw = files.get("bundle.json", b"")
    text = raw.decode("utf-8")
    zeroed, n = re.subn(
        r'("content_digest"\s*:\s*")([0-9a-fA-F]{64})(")',
        lambda m: m.group(1) + "0" * 64 + m.group(3),
        text,
    )
    if n > 1:
        raise BundleError("bundle.json has more than one content_digest field")
    return zeroed.encode("utf-8")


def content_digest(files: dict[str, bytes]) -> str:
    names = sorted(["bundle.json", "records.jsonl"] + [n for n in files if n.startswith("grids/")])
    h = hashlib.sha256()
    for name in names:
        h.update(name.encode("utf-8"))
        h.update(b"\0")
        if name == "bundle.json":
            body = _bundle_manifest_for_digest(files)
        else:
            body = files.get(name, b"")
        h.update(body)
        h.update(b"\0")
    return h.hexdigest()


def _scan_privacy_text(text: str, ctx: str, errors: list[str], hostname: str, username: str, home: str) -> None:
    if PATH_RE.search(text):
        errors.append(f"privacy: path-like string at {ctx}")
    if home and home != "/" and home in text:
        errors.append(f"privacy: home path appears at {ctx}")
    if hostname and len(hostname) >= 4 and hostname.lower() in text.lower():
        errors.append(f"privacy: host name appears at {ctx}")
    if username and len(username) >= 3 and re.search(
        rf"(?<![a-z0-9]){re.escape(username.lower())}(?![a-z0-9])", text.lower()
    ):
        errors.append(f"privacy: user name appears at {ctx}")
    for pat in CREDENTIAL_PATTERNS:
        if pat.search(text):
            errors.append(f"privacy: credential-like string at {ctx}")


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
        _scan_privacy_text(value, ctx, errors, hostname, username, home)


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


def _is_hex_digest(value: Any, length: int) -> bool:
    return isinstance(value, str) and re.fullmatch(rf"[0-9a-f]{{{length}}}", value) is not None


def _is_str_list(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(x, str) and x.strip() for x in value)


def _validate_manifest(
    bundle: dict[str, Any],
    records: list[dict[str, Any]],
    grids: dict[str, dict[str, Any]],
    errors: list[str],
) -> None:
    if not _is_hex_digest(bundle.get("content_digest"), 64):
        errors.append("manifest: content_digest must be a 64-character lowercase hex string")
    if not _is_hex_digest(bundle.get("binary_sha256"), 64):
        errors.append("manifest: binary_sha256 must be a 64-character lowercase hex string")

    host = bundle.get("host")
    if not isinstance(host, dict):
        errors.append("manifest: host must be a mapping")
        host = {}
    host_class = host.get("host_class")
    if not isinstance(host_class, str) or not host_class.strip():
        errors.append("manifest: host.host_class must be a non-empty string")
    if not isinstance(host.get("caches"), dict):
        errors.append("manifest: host.caches must be a mapping")
    if not isinstance(host.get("topology"), dict):
        errors.append("manifest: host.topology must be a mapping")

    requested = bundle.get("sets_requested")
    completed = bundle.get("sets_completed")
    resumed = bundle.get("sets_resumed")
    if not _is_str_list(requested) or not requested:
        errors.append("manifest: sets_requested must be a non-empty list of set names")
        requested = []
    if len(set(requested)) != len(requested):
        errors.append("manifest: sets_requested contains duplicate set names")
    unknown_req = sorted(set(requested) - KNOWN_SET_NAMES)
    if unknown_req:
        errors.append(f"manifest: sets_requested has unknown set names {unknown_req}")
    if not _is_str_list(completed) or not completed:
        errors.append("manifest: sets_completed must be a non-empty list of set names")
        completed = []
    if len(set(completed)) != len(completed):
        errors.append("manifest: sets_completed contains duplicate set names")
    if not set(completed).issubset(set(requested)):
        errors.append(
            f"manifest: sets_completed {completed!r} is not a subset of sets_requested {requested!r}"
        )
    if not _is_str_list(resumed):
        errors.append("manifest: sets_resumed must be a list of set names")
        resumed = []
    if len(set(resumed)) != len(resumed):
        errors.append("manifest: sets_resumed contains duplicate set names")
    if not set(resumed).issubset(set(completed)):
        errors.append(f"manifest: sets_resumed {resumed!r} is not a subset of sets_completed")

    skipped = bundle.get("skipped_cells")
    if not isinstance(skipped, list):
        errors.append("manifest: skipped_cells must be a list")
        skipped = []
    for i, item in enumerate(skipped):
        if not isinstance(item, dict):
            errors.append(f"manifest: skipped_cells[{i}] must be a mapping")
            continue
        for key in ("set", "class", "cell", "reason"):
            if not isinstance(item.get(key), str) or not item.get(key).strip():
                errors.append(f"manifest: skipped_cells[{i}].{key} must be a non-empty string")
        if isinstance(item.get("set"), str) and item["set"] not in completed:
            errors.append(
                f"manifest: skipped_cells[{i}].set={item['set']!r} is not in sets_completed"
            )

    grid_ids = bundle.get("grids")
    if not _is_str_list(grid_ids):
        errors.append("manifest: grids must be a list of grid ids")
    else:
        if len(set(grid_ids)) != len(grid_ids):
            errors.append("manifest: grids contains duplicate ids")
        if set(grid_ids) != set(grids):
            errors.append(
                f"manifest: grids list {sorted(grid_ids)!r} disagrees with grid files {sorted(grids)!r}"
            )

    revisions = bundle.get("revisions")
    if not isinstance(revisions, dict):
        errors.append("manifest: revisions must be a mapping")
        revisions = {}
    for key in ("harness", "colmat"):
        if not _is_hex_digest(revisions.get(key), 40):
            errors.append(f"manifest: revisions.{key} must be a 40-character lowercase hex SHA")
    if "colmat_probe" in revisions and not _is_hex_digest(revisions.get("colmat_probe"), 40):
        errors.append("manifest: revisions.colmat_probe must be a 40-character lowercase hex SHA")

    # Records of an external producer (next-probes/, b1-probe/) carry that executable's digest.
    producers = bundle.get("producer_binaries", {})
    if not isinstance(producers, dict) or not all(_is_hex_digest(v, 64) for v in producers.values()):
        errors.append("manifest: producer_binaries must map producer names to 64-character sha256 digests")
        producers = {}

    counts = bundle.get("record_counts")
    if not isinstance(counts, dict):
        errors.append("manifest: record_counts must be a mapping")
        counts = {}
    total = counts.get("total")
    if not isinstance(total, int) or isinstance(total, bool) or total != len(records):
        errors.append(
            f"manifest: record_counts.total={total!r} disagrees with {len(records)} records"
        )
    by_set = counts.get("by_set")
    actual_by_set: dict[str, int] = {}
    for i, rec in enumerate(records):
        collect = rec.get("collect") if isinstance(rec, dict) else None
        if not isinstance(collect, dict):
            continue
        set_name = collect.get("set")
        if not isinstance(set_name, str) or not set_name.strip():
            errors.append(f"manifest: record {i} has no collect.set name")
            continue
        if set_name not in completed:
            errors.append(
                f"manifest: record {i} belongs to set {set_name!r} which is not in sets_completed"
            )
        actual_by_set[set_name] = actual_by_set.get(set_name, 0) + 1
        if isinstance(rec.get("host_class"), str) and host_class and rec["host_class"] != host_class:
            errors.append(
                f"manifest: record {i} host_class={rec['host_class']!r} disagrees with bundle host_class={host_class!r}"
            )
        rec_revs = rec.get("revisions")
        if isinstance(rec_revs, dict):
            if rec_revs.get("harness") != revisions.get("harness"):
                errors.append(
                    f"manifest: record {i} revisions.harness disagrees with bundle revisions.harness"
                )
            if rec_revs.get("colmat") != revisions.get("colmat"):
                errors.append(
                    f"manifest: record {i} revisions.colmat disagrees with bundle revisions.colmat"
                )
        producer = collect.get("producer")
        expected = bundle.get("binary_sha256") if producer is None else producers.get(str(producer))
        if expected is None or rec.get("binary_sha256") != expected:
            errors.append(f"manifest: record {i} binary_sha256 disagrees with bundle binary_sha256")
    if not isinstance(by_set, dict):
        errors.append("manifest: record_counts.by_set must be a mapping")
    else:
        if any(not isinstance(k, str) or not isinstance(v, int) or isinstance(v, bool) for k, v in by_set.items()):
            errors.append("manifest: record_counts.by_set must map set names to integer counts")
        elif by_set != actual_by_set:
            errors.append(
                f"manifest: record_counts.by_set={by_set!r} disagrees with records {actual_by_set!r}"
            )

    self_check = bundle.get("self_check")
    if not isinstance(self_check, dict):
        errors.append("manifest: self_check must be a mapping")
        self_check = {}
    quiet = self_check.get("quiet")
    topology_ok = self_check.get("topology_ok")
    flagged = self_check.get("flagged")
    cells = self_check.get("cells")
    if not isinstance(quiet, bool):
        errors.append("manifest: self_check.quiet must be a boolean")
    if not isinstance(topology_ok, bool):
        errors.append("manifest: self_check.topology_ok must be a boolean")
    if not isinstance(flagged, list):
        errors.append("manifest: self_check.flagged must be a list")
        flagged = []
    if not isinstance(cells, list):
        errors.append("manifest: self_check.cells must be a list")
        cells = []
    for i, item in enumerate(flagged):
        if not isinstance(item, dict):
            errors.append(f"manifest: self_check.flagged[{i}] must be a mapping")
            continue
        if not isinstance(item.get("cell"), str) or not item["cell"].strip():
            errors.append(f"manifest: self_check.flagged[{i}].cell must be a non-empty string")
        if not isinstance(item.get("reason"), str) or not item["reason"].strip():
            errors.append(f"manifest: self_check.flagged[{i}].reason must be a non-empty string")
    for i, item in enumerate(cells):
        if not isinstance(item, dict):
            errors.append(f"manifest: self_check.cells[{i}] must be a mapping")
            continue
        if not isinstance(item.get("cell"), str) or not item["cell"].strip():
            errors.append(f"manifest: self_check.cells[{i}].cell must be a non-empty string")
        if not isinstance(item.get("flagged"), bool):
            errors.append(f"manifest: self_check.cells[{i}].flagged must be a boolean")
        for key in ("start_median_ns", "end_median_ns", "start_spread_ns", "relative_drift"):
            val = item.get(key)
            if not isinstance(val, (int, float)) or isinstance(val, bool) or not math.isfinite(float(val)):
                errors.append(f"manifest: self_check.cells[{i}].{key} must be a finite number")
    comparisons = self_check.get("comparisons")
    if not isinstance(comparisons, int) or isinstance(comparisons, bool) or comparisons < 0:
        errors.append("manifest: self_check.comparisons must be a non-negative integer")
    else:
        if comparisons == 0 and quiet is True:
            errors.append("manifest: self_check.quiet=true with zero start/end comparisons")
        if isinstance(cells, list) and comparisons != len(cells):
            errors.append(
                f"manifest: self_check.comparisons={comparisons} disagrees with {len(cells)} cell(s)"
            )
    if isinstance(quiet, bool) and isinstance(flagged, list) and quiet != (len(flagged) == 0):
        errors.append(
            f"manifest: self_check.quiet={quiet!r} disagrees with flagged={len(flagged)}"
        )
    if quiet is True and any(isinstance(c, dict) and c.get("flagged") is True for c in cells):
        errors.append("manifest: self_check.quiet=true but a cell is flagged")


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
    for name, body in files.items():
        _scan_privacy_text(name, f"filename {name!r}", errors, hostname, username, home)
        try:
            text = body.decode("utf-8")
        except UnicodeDecodeError:
            errors.append(f"privacy: bundle member {name!r} is not UTF-8 text")
            continue
        _scan_privacy_text(text, f"member {name!r}", errors, hostname, username, home)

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
        rec_errors = probe_record.validate_probe_record(
            rec, strict_binary_sha256=True, collect_mode=True
        )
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
            errs = probe_grid.check_record_against_grid(rec, g, legacy=False, collect_mode=True)
            if not errs:
                grid_errors = []
                break
            grid_errors = errs
        if grid_errors:
            errors.extend(f"record {i}: {e}" for e in grid_errors)
    _validate_manifest(bundle, records, grids, errors)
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


def _library_rev(rec: dict[str, Any]) -> str:
    """The revision that separates an external producer's record from a colmat baseline one."""
    revs = rec.get("revisions") or {}
    return revs.get("candidate") or revs.get("t4a_private_gemm_x86") or ""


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
                "candidate_rev": _library_rev(rec),
                "placement_mode": placement.get("mode") or "",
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
    # Same-host-class absolute-time comparison is only a diagnostic; it is not an independent
    # held-out evaluation, so it never changes the shipped default.
    decision = "keep-default"
    print(json.dumps({
        "host_class": host_class,
        "status": status,
        "known_host_classes": sorted(known),
        "known_host_count": len(known),
        "overlap_cells": overlap,
        "disagreements": disagreements,
        "comparison_kind": "same-host-class-absolute-time-diagnostic-only",
        "independent_host_evaluation": False,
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
        # Forced kernels have no shipped-default arm: there is nothing to compare against.
        return None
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


def _candidate_eligibility(
    bundle: dict[str, Any],
    records: list[dict[str, Any]],
    root: pathlib.Path,
) -> tuple[dict[str, int], str | None, bool, list[dict[str, Any]], list[dict[str, Any]], list[str], dict[str, Any]]:
    known = known_host_classes(root)
    host_class = (bundle.get("host") or {}).get("host_class")
    host_known = isinstance(host_class, str) and host_class in known
    blocked: list[str] = []
    if not host_known:
        blocked.append(f"unseen host class {host_class!r}; known classes: {sorted(known)}")
    requested = bundle.get("sets_requested")
    completed = bundle.get("sets_completed")
    if not isinstance(requested, list) or not isinstance(completed, list) or not requested or not completed:
        blocked.append("incomplete sets: missing requested/completed set manifest")
        completed_set: set[str] = set()
    else:
        completed_set = set(completed)
        if set(completed) != set(requested):
            missing = sorted(set(requested) - set(completed))
            blocked.append(
                f"incomplete sets: requested={requested!r} completed={completed!r} missing={missing!r}"
            )
    self_check = bundle.get("self_check") or {}
    if self_check.get("quiet") is not True:
        blocked.append("self-check is not quiet")
    if self_check.get("topology_ok") is not True:
        blocked.append("self-check topology_ok is not true")
    if self_check.get("flagged"):
        blocked.append(f"self-check flagged {len(self_check['flagged'])} issue(s)")
    eligible: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    for i, rec in enumerate(records):
        collect = rec.get("collect") if isinstance(rec, dict) else None
        if not isinstance(collect, dict):
            excluded.append({"index": i, "reason": "missing collect provenance"})
            continue
        set_name = collect.get("set")
        if set_name not in completed_set:
            excluded.append({"index": i, "reason": f"set {set_name!r} is not completed"})
            continue
        idle = collect.get("idle") or {}
        if idle.get("skipped") is not True and (
            idle.get("before_ok") is not True or idle.get("during_ok") is not True
        ):
            excluded.append({"index": i, "reason": "idle check failed"})
            continue
        eligible.append(rec)
    independent = {
        "available": False,
        "reason": "no independent-host candidate evaluation is available; decision pinned to no-change",
    }
    return known, host_class, host_known, eligible, excluded, blocked, independent


def candidate_table(
    bundle: dict[str, Any],
    records: list[dict[str, Any]],
    *,
    root: pathlib.Path | None = None,
) -> dict[str, Any]:
    root = root or ROOT
    _known, host_class, host_known, eligible_records, excluded, blocked, independent = (
        _candidate_eligibility(bundle, records, root)
    )
    host = bundle.get("host") or {}
    groups: dict[tuple, list[dict[str, Any]]] = {}
    for r in eligible_records:
        if not r.get("timing"):
            continue
        if r.get("class") not in {"B1", "B2", "S2", "T3", "D"}:
            continue
        key = (
            r.get("host_class"), r.get("class"), r.get("probe"),
            r.get("primitive") or r.get("driver"),
            r.get("m"), r.get("n"), r.get("k"),
            r.get("width_requested"), r.get("knob"),
            _library_rev(r), r.get("layout_class"),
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
        if (
            adequate
            and ratio > margin
            and best_id != def_id
            and not blocked
            and independent["available"]
        ):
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
        reasons = list(blocked)
        if not independent["available"]:
            reasons.append(independent["reason"])
        if not reasons:
            reasons.append("the shipped default is retained for every cell in this bundle")
        diff_lines.append("no-change: " + "; ".join(reasons))
    return {
        "schema": "colmat-probe-candidate-table/1",
        "bundle_digest": bundle.get("content_digest"),
        "host_class": host_class,
        "host_known": host_known,
        "decision": decision,
        "decision_reason": "; ".join(blocked + [independent["reason"]]) if decision == "no-change" else "proposed exceptions",
        "independent_host_evaluation": independent,
        "blocked_reasons": blocked,
        "eligible_records": len(eligible_records),
        "excluded_records": excluded,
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
    out = candidate_table(bundle, records, root=pathlib.Path(args.root))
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

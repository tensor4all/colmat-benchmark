"""Fixed-input tests for the collaborator collect workflow (#274).

Fixtures under `tests/fixtures/collect/` are static bundles produced by `colmat-probe collect`
with fixed inputs. The tests cover validation, redaction, offline replay, duplicate import,
invalid-data rejection, interrupted-set resume, holdout and the candidate-table no-change result.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
FIXTURES = ROOT / "tests" / "fixtures" / "collect"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import probe_import  # noqa: E402

RETURNED = FIXTURES / "returned-bundle.tar.zst"
KNOWN = FIXTURES / "known-host-bundle.tar.zst"
PILOT = FIXTURES / "llt-pilot-training.tar.zst"


def _read_files(path: pathlib.Path) -> dict[str, bytes]:
    _raw, files = probe_import.read_bundle_files(path)
    return files


def _write_bundle(path: pathlib.Path, files: dict[str, bytes]) -> None:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as tf:
        for name in sorted(files):
            data = files[name]
            ti = tarfile.TarInfo(name)
            ti.size = len(data)
            ti.mode = 0o644
            ti.mtime = 0
            tf.addfile(ti, io.BytesIO(data))
    proc = subprocess.run(["zstd", "-q", "-3", "-c"], input=buf.getvalue(), capture_output=True, check=True)
    path.write_bytes(proc.stdout)


def _built_collector() -> pathlib.Path | None:
    for profile in ("release", "debug"):
        exe = ROOT / "target" / profile / "colmat-probe"
        if exe.is_file():
            return exe
    return None


# Stand-ins for `cargo build` and the producers it builds, for the collect wiring test. The fake
# cargo reports one copy of the fake producer per requested `--bin`; the producer answers in the
# row formats of `next-probes/` with values no measurement would give.
_FAKE_CARGO = """
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
for i, arg in enumerate(sys.argv):
    if arg == "--bin":
        name = sys.argv[i + 1]
        exe = os.path.join(here, name)
        print(json.dumps({"reason": "compiler-artifact", "target": {"name": name}, "executable": exe}))
"""

_FAKE_PRODUCER = """
import json, os, sys

def boundary(event):
    if os.getenv("COLMAT_PROBE_FREQ_SCOPE") == "1":
        print("colmat-frequency:" + event, flush=True)
        if sys.stdin.readline().strip() != "ok":
            sys.exit("frequency boundary was not acknowledged")

opts = dict(zip(sys.argv[1::2], sys.argv[2::2]))
rows = []
for line in open(opts["--cells-file"]):
    cell = line.rstrip("\\n").split("\\t")
    if "--candidates" not in opts:  # F1: driver, dtype, m, n, width
        driver, dtype, m, n, _width = cell
        rows.append({
            "driver": driver, "dtype": dtype, "m": int(m), "n": int(n), "k": None,
            "strides": {"a": [1, int(n)]}, "row_stride": 1, "col_stride": int(n),
            "layout_class": "col-major", "residual": 0.5, "passed": True,
            "counters": {"calls": 7001, "plan_builds": 1, "scratch_queries": 1,
                         "validations": 1, "dispatches": 1},
        })
        continue
    # F2: primitive, m, n, k, order, group. K2: primitive, dtype, m, n, "null", order, group.
    primitive = cell[0]
    dtype = cell[1] if len(cell) == 7 else "f64"
    m, n, k = (None if v == "null" else int(v) for v in cell[-5:-2])
    for candidate in opts["--candidates"].split(","):
        boundary("start")
        samples = [424242] * int(opts["--samples"])
        boundary("stop")
        rows.append({
            "candidate": candidate.split(":")[0], "passed": True, "samples_ns": samples,
            "primitive": primitive, "dtype": dtype, "m": m, "n": n, "k": k,
            "strides": {"a": [1, m]}, "row_stride": 1, "col_stride": m,
            "layout_class": "col-major", "order": "f", "group": cell[-1],
            "kernel": "fake", "residual": 0.0,
        })
with open(opts["--out"], "w") as out:
    out.writelines(json.dumps(row) + "\\n" for row in rows)
"""


def _write_executable(path: pathlib.Path, body: str) -> None:
    path.write_text(f"#!{sys.executable} -I\n{body}", encoding="utf-8")
    path.chmod(0o755)


def _fake_cargo_env(directory: pathlib.Path) -> dict[str, str]:
    _write_executable(directory / "cargo", _FAKE_CARGO)
    for name in ("probe_f1", "probe_f2", "probe_k2", "probe_s2", "probe_v", "probe_b1"):
        _write_executable(directory / name, _FAKE_PRODUCER)
    env = {**os.environ, "CARGO": str(directory / "cargo")}
    env.pop("COLMAT_PROBE_FREQ_SCOPE", None)
    return env


def _run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / "probe_import.py"), *args],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )


def _set_bundle_json(files: dict[str, bytes], bundle: dict) -> None:
    bundle["content_digest"] = "0" * 64
    files["bundle.json"] = (json.dumps(bundle, indent=2, sort_keys=True) + "\n").encode()
    digest = probe_import.content_digest(files)
    bundle["content_digest"] = digest
    files["bundle.json"] = (json.dumps(bundle, indent=2, sort_keys=True) + "\n").encode()


def _with_frequency_evidence(record: dict, peak_khz: int | None) -> dict:
    """Return a copy of `record` with deterministic frequency evidence."""
    rec = json.loads(json.dumps(record))
    floor = probe_import.probe_record.MIN_FREQ_ACTIVE_PEAK_KHZ
    cpu = str(rec["placement"]["cpus"]).split(",")[0].split("-")[0]
    if peak_khz is None:
        rec["freq_active_peak_min_khz"] = None
        rec["freq_active_core_ok"] = False
        rec["frequency"] = {
            "min_freq_khz": floor,
            "sample_count": 0,
            "per_cpu_peak_khz": {},
            "raw_cpu_readings": 0,
            "raw_min_khz": None,
            "raw_max_khz": None,
            "idle_min_freq_khz": None,
            "idle_min_freq_readings": None,
            "active_readings_ge_floor": 0,
            "freq_active_peak_min_khz": None,
            "freq_active_core_ok": False,
            "rep_peaks_khz": [],
            "temp_max_c": None,
        }
        return rec
    ok = peak_khz >= floor
    rec["freq_active_peak_min_khz"] = peak_khz
    rec["freq_active_core_ok"] = ok
    rec["frequency"] = {
        "min_freq_khz": floor,
        "sample_count": 1,
        "per_cpu_peak_khz": {cpu: peak_khz},
        "raw_cpu_readings": 1,
        "raw_min_khz": peak_khz,
        "raw_max_khz": peak_khz,
        "idle_min_freq_khz": None,
        "idle_min_freq_readings": None,
        "active_readings_ge_floor": 1 if ok else 0,
        "freq_active_peak_min_khz": peak_khz,
        "freq_active_core_ok": ok,
        "rep_peaks_khz": [peak_khz],
        "temp_max_c": None,
    }
    return rec


def _bundle_with_records(files: dict[str, bytes], records: list[dict]) -> dict[str, bytes]:
    updated = dict(files)
    updated["records.jsonl"] = ("\n".join(json.dumps(r) for r in records) + "\n").encode("utf-8")
    bundle = json.loads(updated["bundle.json"].decode("utf-8"))
    by_set: dict[str, int] = {}
    for rec in records:
        set_name = rec.get("collect", {}).get("set")
        if isinstance(set_name, str) and set_name:
            by_set[set_name] = by_set.get(set_name, 0) + 1
    bundle["record_counts"] = {"total": len(records), "by_set": by_set}
    _set_bundle_json(updated, bundle)
    return updated


def _with_undeclared_cell(record: dict, m: int, n: int, k: int | None) -> dict:
    """Return a copy of a column-major F2/K2 record moved to an undeclared grid cell shape."""
    rec = json.loads(json.dumps(record))
    rec["m"] = m
    rec["n"] = n
    rec["k"] = k
    rec["row_stride"] = 1
    rec["col_stride"] = m
    rec["strides"] = {"a": [1, m]}
    return rec


def _as_slurm_record(record: dict, job_id: str = "4242") -> dict:
    """Return a copy of a collect record converted to standard Slurm provenance."""
    rec = json.loads(json.dumps(record))
    rec.pop("collect", None)
    rec["slurm_job_id"] = job_id
    return rec


def _deterministic_f2_k2_bundle() -> tuple[dict[str, bytes], list[dict]]:
    """Build a fixed-input collect bundle containing sampled above-floor F2 and K2 records and their grids."""
    base_files = _read_files(RETURNED)
    base_bundle = json.loads(base_files["bundle.json"].decode("utf-8"))
    base_recs = [json.loads(line) for line in base_files["records.jsonl"].decode("utf-8").splitlines() if line.strip()]
    f2_template = next(r for r in base_recs if r["class"] == "F2")
    above_floor = probe_import.probe_record.MIN_FREQ_ACTIVE_PEAK_KHZ + 50_000
    f2_digest = "a" * 64
    k2_digest = "b" * 64

    f2_rec = _with_frequency_evidence(f2_template, above_floor)
    f2_rec.update({
        "binary_sha256": f2_digest,
        "primitive": "trsm",
        "raw_samples_ns": [[50] * 21] * 5,
        "residual": 0.0,
        "row_stride": 1,
        "col_stride": 1,
        "strides": {"a": [1, 1]},
    })
    f2_rec["collect"]["producer"] = "probe_f2"
    f2_rec["collect"]["set"] = "core"
    f2_rec["timing"]["sample_count"] = 105

    k2_rec = _with_frequency_evidence(f2_template, above_floor)
    k2_rec.update({
        "binary_sha256": k2_digest,
        "candidate": "default",
        "class": "K2",
        "dtype": "f64",
        "flags": {"order": "f", "ld_pad": 0},
        "held_fixed": {"width_requested": 1, "width_effective": 1},
        "k": None,
        "kernel": "fake",
        "knob": "kernel_variant",
        "knob_value": "default",
        "layout_class": "col-major",
        "m": 8,
        "n": 8,
        "primitive": "potrf_leaf",
        "probe": "leaf-kernels",
        "raw_samples_ns": [[50] * 11] * 5,
        "residual": 0.0,
        "row_stride": 1,
        "col_stride": 8,
        "strides": {"a": [1, 8]},
        "timing": {
            "iqr_ns": 0.0,
            "median_ns": 50.0,
            "min_ns": 50.0,
            "order": "abba",
            "q25_ns": 50.0,
            "q75_ns": 50.0,
            "rep_medians_ns": [50.0, 50.0, 50.0, 50.0, 50.0],
            "sample_count": 55,
        },
    })
    k2_rec["collect"]["producer"] = "probe_k2"
    k2_rec["collect"]["set"] = "core"

    records = [f2_rec, k2_rec]
    bundle = json.loads(json.dumps(base_bundle))
    bundle["grids"] = ["F2-fixed-cost", "K2-leaf-kernels"]
    bundle["producer_binaries"] = {"probe_f2": f2_digest, "probe_k2": k2_digest}
    bundle["sets_requested"] = ["core"]
    bundle["sets_completed"] = ["core"]
    bundle["sets_resumed"] = []
    bundle["skipped_cells"] = []
    bundle["record_counts"] = {"total": len(records), "by_set": {"core": len(records)}}

    def _collect_grid_bytes(grid_path: pathlib.Path) -> bytes:
        lines = [
            "default_profile: collect" if line.startswith("default_profile:") else line
            for line in grid_path.read_text(encoding="utf-8").splitlines()
        ]
        return ("\n".join(lines) + "\n").encode("utf-8")

    files = {
        "bundle.json": b"",
        "records.jsonl": ("\n".join(json.dumps(r) for r in records) + "\n").encode("utf-8"),
        "grids/F2-fixed-cost.yaml": _collect_grid_bytes(ROOT / "benchmarks" / "probes" / "F2-fixed-cost.yaml"),
        "grids/K2-leaf-kernels.yaml": _collect_grid_bytes(ROOT / "benchmarks" / "probes" / "K2-leaf-kernels.yaml"),
    }
    _set_bundle_json(files, bundle)
    return files, records


class TestCollectBundleWorkflow(unittest.TestCase):
    def test_fixture_bundles_validate(self):
        for path in (RETURNED, KNOWN, PILOT):
            with self.subTest(path=path.name):
                bundle, records, grids, _raw = probe_import.validate_bundle(path)
                self.assertEqual(bundle["schema"], "colmat-probe/1")
                self.assertEqual(bundle["kind"], "collect-bundle")
                self.assertEqual(bundle["content_digest"], probe_import.content_digest(_read_files(path)))
                self.assertTrue(records)
                self.assertTrue(grids)
                self.assertTrue(bundle["self_check"]["quiet"])

    def test_redaction_fixture_and_leak_rejected(self):
        files = _read_files(RETURNED)
        for name, body in files.items():
            self.assertNotIn("/home/", body.decode("utf-8", errors="ignore"))
            self.assertNotIn("/Users/", body.decode("utf-8", errors="ignore"))
        bundle = json.loads(files["bundle.json"])
        self.assertNotIn('"hostname":', json.dumps(bundle))
        # A leak in bundle metadata is rejected (even if the digest is also stale).
        leaky = dict(files)
        b = json.loads(leaky["bundle.json"])
        b["host"]["hostname"] = "secret-host"
        leaky["bundle.json"] = json.dumps(b).encode()
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "leaky.tar.zst"
            _write_bundle(p, leaky)
            proc = _run_cli("validate", str(p))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("privacy", proc.stderr)
        # A path in a record is rejected too.
        leaky2 = dict(files)
        recs = [json.loads(l) for l in leaky2["records.jsonl"].decode().splitlines() if l.strip()]
        recs[0]["collect"]["note"] = "/home/someone/probe"
        leaky2["records.jsonl"] = ("\n".join(json.dumps(r) for r in recs) + "\n").encode()
        b2 = json.loads(leaky2["bundle.json"])
        b2["content_digest"] = probe_import.content_digest(leaky2)
        leaky2["bundle.json"] = json.dumps(b2).encode()
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "leaky2.tar.zst"
            _write_bundle(p, leaky2)
            proc = _run_cli("validate", str(p))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("privacy", proc.stderr)

    def test_invalid_data_rejected(self):
        files = _read_files(RETURNED)
        # 1. bad content digest
        bad_digest = dict(files)
        b = json.loads(bad_digest["bundle.json"])
        b["content_digest"] = "0" * 64
        bad_digest["bundle.json"] = json.dumps(b).encode()
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "bad-digest.tar.zst"
            _write_bundle(p, bad_digest)
            proc = _run_cli("validate", str(p))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("content digest mismatch", proc.stderr)
        # 2. invalid record (missing schema) with a matching digest
        bad_rec = dict(files)
        recs = [json.loads(l) for l in bad_rec["records.jsonl"].decode().splitlines() if l.strip()]
        recs[0]["schema"] = "colmat-probe/0"
        bad_rec["records.jsonl"] = ("\n".join(json.dumps(r) for r in recs) + "\n").encode()
        b2 = json.loads(bad_rec["bundle.json"])
        b2["content_digest"] = probe_import.content_digest(bad_rec)
        bad_rec["bundle.json"] = json.dumps(b2).encode()
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "bad-record.tar.zst"
            _write_bundle(p, bad_rec)
            proc = _run_cli("validate", str(p))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("schema", proc.stderr)
        # 3. path traversal member
        evil = dict(files)
        evil["../escape"] = b"x"
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "evil.tar.zst"
            _write_bundle(p, evil)
            proc = _run_cli("validate", str(p))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("unsafe bundle member", proc.stderr)

    def test_offline_replay_is_deterministic(self):
        with tempfile.TemporaryDirectory() as td:
            a = pathlib.Path(td) / "a"
            b = pathlib.Path(td) / "b"
            pa = _run_cli("replay", str(RETURNED), "--out", str(a))
            pb = _run_cli("replay", str(RETURNED), "--out", str(b))
            self.assertEqual(pa.returncode, 0, pa.stderr)
            self.assertEqual(pb.returncode, 0, pb.stderr)
            for name in ("table_rows.csv", "table_rows.md", "skipped_cells.csv"):
                self.assertEqual((a / name).read_bytes(), (b / name).read_bytes(), name)
            self.assertIn("table_rows.csv", pa.stdout)
            self.assertTrue((a / "table_rows.csv").read_text().startswith("host_class,class,probe"))
            self.assertEqual((a / "skipped_cells.csv").read_text().splitlines()[0], "set,class,cell,reason")

    def test_duplicate_import_does_not_increase_weight(self):
        with tempfile.TemporaryDirectory() as td:
            store = pathlib.Path(td) / "store"
            p1 = _run_cli("import", str(RETURNED), "--store", str(store))
            self.assertEqual(p1.returncode, 0, p1.stderr)
            out1 = json.loads(p1.stdout)
            self.assertTrue(out1["imported"])
            self.assertEqual(out1["weight"], 1)
            p2 = _run_cli("import", str(RETURNED), "--store", str(store))
            self.assertEqual(p2.returncode, 0, p2.stderr)
            out2 = json.loads(p2.stdout)
            self.assertTrue(out2["duplicate"])
            self.assertEqual(out2["weight"], 1)
            index = json.loads((store / "index.json").read_text())
            entry = index["bundles"][out1["digest"]]
            self.assertEqual(entry["weight"], 1)
            self.assertEqual(entry["duplicate_imports"], 1)
            self.assertEqual(entry["validation_status"], "valid")
            self.assertTrue((store / entry["retrieval_reference"]).is_file())
            self.assertTrue((store / entry["rows_file"]).is_file())

    def test_candidate_table_reproducible_and_no_change(self):
        with tempfile.TemporaryDirectory() as td:
            out1 = pathlib.Path(td) / "c1.json"
            out2 = pathlib.Path(td) / "c2.json"
            p1 = _run_cli("candidate", str(RETURNED), "--out", str(out1))
            p2 = _run_cli("candidate", str(RETURNED), "--out", str(out2))
            self.assertEqual(p1.returncode, 0, p1.stderr)
            self.assertEqual(p2.returncode, 0, p2.stderr)
            self.assertEqual(out1.read_bytes(), out2.read_bytes())
            self.assertEqual(out1.with_suffix(".json.diff").read_bytes(), out2.with_suffix(".json.diff").read_bytes())
            data = json.loads(out1.read_text())
            self.assertEqual(data["decision"], "no-change")
            self.assertEqual(data["proposed_exceptions"], [])
            self.assertIn("no-change", out1.with_suffix(".json.diff").read_text())
            self.assertEqual(data["bundle_digest"], json.loads(_read_files(RETURNED)["bundle.json"])["content_digest"])

    def test_holdout_unseen_keeps_default_and_known_is_reported(self):
        p_unseen = _run_cli("holdout", str(RETURNED))
        self.assertEqual(p_unseen.returncode, 0, p_unseen.stderr)
        unseen = json.loads(p_unseen.stdout)
        self.assertEqual(unseen["status"], "unseen")
        self.assertEqual(unseen["decision"], "keep-default")
        p_known = _run_cli("holdout", str(KNOWN))
        self.assertEqual(p_known.returncode, 0, p_known.stderr)
        known = json.loads(p_known.stdout)
        self.assertEqual(known["status"], "known")
        self.assertIn(known["host_class"], known["known_host_classes"])

    def test_bundle_ships_no_raw_checkpoints_and_manifest_is_in_digest(self):
        files = _read_files(RETURNED)
        self.assertFalse([n for n in files if n.startswith("sets/")])
        with_sets = dict(files)
        with_sets["sets/core.json"] = b'{"records": []}'
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "with-sets.tar.zst"
            _write_bundle(p, with_sets)
            proc = _run_cli("validate", str(p))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("raw set checkpoints are not shipped", proc.stderr)
        # Tampering with the manifest (self-check) without updating the digest must fail the digest.
        tampered = dict(files)
        b = json.loads(tampered["bundle.json"])
        b["self_check"]["quiet"] = False
        tampered["bundle.json"] = (json.dumps(b, indent=2, sort_keys=True) + "\n").encode()
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "tampered-manifest.tar.zst"
            _write_bundle(p, tampered)
            proc = _run_cli("validate", str(p))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("content digest mismatch", proc.stderr)

    def test_manifest_type_and_consistency_are_validated(self):
        files = _read_files(RETURNED)
        cases = []
        b_counts = json.loads(files["bundle.json"])
        b_counts["record_counts"]["total"] = 999
        cases.append(("bad-counts", b_counts, "record_counts.total"))
        b_self = json.loads(files["bundle.json"])
        b_self["self_check"]["quiet"] = False
        cases.append(("bad-selfcheck-consistency", b_self, "self_check.quiet"))
        b_sets = json.loads(files["bundle.json"])
        b_sets["sets_completed"] = ["not-a-set"]
        cases.append(("bad-sets", b_sets, "not a subset"))
        b_zero = json.loads(files["bundle.json"])
        b_zero["self_check"]["comparisons"] = 0
        b_zero["self_check"]["quiet"] = True
        cases.append(("zero-comparisons-quiet", b_zero, "zero start/end comparisons"))
        b_missing_cmp = json.loads(files["bundle.json"])
        del b_missing_cmp["self_check"]["comparisons"]
        cases.append(("missing-comparisons", b_missing_cmp, "self_check.comparisons"))
        b_cmp_cells = json.loads(files["bundle.json"])
        b_cmp_cells["self_check"]["comparisons"] = 1
        cases.append(("comparisons-cells-mismatch", b_cmp_cells, "self_check.comparisons=1"))
        for label, bundle, needle in cases:
            with self.subTest(label=label):
                tampered = dict(files)
                _set_bundle_json(tampered, bundle)
                with tempfile.TemporaryDirectory() as td:
                    p = pathlib.Path(td) / f"{label}.tar.zst"
                    _write_bundle(p, tampered)
                    proc = _run_cli("validate", str(p))
                    self.assertNotEqual(proc.returncode, 0)
                    self.assertIn(needle, proc.stderr)

    def test_producer_record_must_carry_its_producers_digest(self):
        files = _read_files(FIXTURES / "returned-bundle.tar.zst")
        bundle = json.loads(files["bundle.json"])
        lines = files["records.jsonl"].decode().splitlines()
        rec = json.loads(lines[0])
        rec["collect"]["producer"] = "probe_f2"
        rec["binary_sha256"] = "a" * 64
        lines[0] = json.dumps(rec)
        files["records.jsonl"] = ("\n".join(lines) + "\n").encode()
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "b.tar.zst"
            for producers, ok in (({"probe_f2": "a" * 64}, True), ({"probe_f2": "b" * 64}, False), ({}, False)):
                bundle["producer_binaries"] = producers
                _set_bundle_json(files, bundle)
                _write_bundle(path, files)
                proc = _run_cli("validate", str(path))
                self.assertEqual(proc.returncode == 0, ok, proc.stderr)

    def test_privacy_scans_every_member_and_rejects_credentials(self):
        files = _read_files(RETURNED)
        grid_name = next(n for n in files if n.startswith("grids/"))
        # A path leak in a grid member must be rejected even though records/bundle are clean.
        leaky_grid = dict(files)
        leaky_grid[grid_name] = leaky_grid[grid_name] + b"# leaked /home/someone/private\n"
        b = json.loads(leaky_grid["bundle.json"])
        _set_bundle_json(leaky_grid, b)
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "grid-leak.tar.zst"
            _write_bundle(p, leaky_grid)
            proc = _run_cli("validate", str(p))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("privacy", proc.stderr)
        # The current user name in any member must be rejected too.
        username = probe_import.getpass.getuser()
        if len(username) >= 3:
            user_grid = dict(files)
            user_grid[grid_name] = user_grid[grid_name] + f"# owner {username}\n".encode()
            b_user = json.loads(user_grid["bundle.json"])
            _set_bundle_json(user_grid, b_user)
            with tempfile.TemporaryDirectory() as td:
                p = pathlib.Path(td) / "user-leak.tar.zst"
                _write_bundle(p, user_grid)
                proc = _run_cli("validate", str(p))
                self.assertNotEqual(proc.returncode, 0)
                self.assertIn("user name", proc.stderr)
        # A credential in a record member must be rejected too.
        cred = dict(files)
        recs = [json.loads(l) for l in cred["records.jsonl"].decode().splitlines() if l.strip()]
        recs[0]["collect"]["note"] = "token=ghp_" + "A" * 36
        cred["records.jsonl"] = ("\n".join(json.dumps(r) for r in recs) + "\n").encode()
        b2 = json.loads(cred["bundle.json"])
        _set_bundle_json(cred, b2)
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "credential-leak.tar.zst"
            _write_bundle(p, cred)
            proc = _run_cli("validate", str(p))
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("credential", proc.stderr)

    def test_candidate_uses_root_and_excludes_idle_self_check_incomplete(self):
        returned = json.loads(_read_files(RETURNED)["bundle.json"])
        host_class = returned["host"]["host_class"]
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td) / "root"
            (root / "data").mkdir(parents=True)
            (root / "data" / "known.jsonl").write_text(
                json.dumps({"schema": "colmat-probe/1", "host_class": host_class}) + "\n",
                encoding="utf-8",
            )
            out = pathlib.Path(td) / "candidate.json"
            proc = _run_cli("candidate", str(RETURNED), "--out", str(out), "--root", str(root))
            self.assertEqual(proc.returncode, 0, proc.stderr)
            data = json.loads(out.read_text())
            self.assertTrue(data["host_known"])
            self.assertNotIn("unseen host", " ".join(data["blocked_reasons"]))
            self.assertEqual(data["decision"], "no-change")
            self.assertFalse(data["independent_host_evaluation"]["available"])
        # Idle failure record is excluded from candidate rows/proposals.
        files = _read_files(RETURNED)
        recs = [json.loads(l) for l in files["records.jsonl"].decode().splitlines() if l.strip()]
        timing_idx = next(
            i for i, r in enumerate(recs)
            if r.get("collect", {}).get("idle", {}).get("skipped") is not True
            and r.get("timing")
        )
        recs[timing_idx]["collect"]["idle"]["before_ok"] = False
        files["records.jsonl"] = ("\n".join(json.dumps(r) for r in recs) + "\n").encode()
        bundle = json.loads(files["bundle.json"])
        _set_bundle_json(files, bundle)
        _, records, _grids, errors = probe_import.validate_bundle_files(files)
        self.assertEqual(errors, [])
        table = probe_import.candidate_table(bundle, records, root=ROOT)
        self.assertEqual(table["decision"], "no-change")
        self.assertTrue(any("idle" in item["reason"] for item in table["excluded_records"]))
        # Incomplete sets and self-check failures block proposals even with a known host.
        bundle2 = json.loads(json.dumps(bundle))
        bundle2["sets_requested"] = ["core", "tables"]
        bundle2["sets_completed"] = ["core"]
        bundle2["sets_resumed"] = []
        table2 = probe_import.candidate_table(bundle2, records, root=ROOT)
        self.assertEqual(table2["decision"], "no-change")
        self.assertTrue(any("incomplete sets" in r for r in table2["blocked_reasons"]))
        bundle3 = json.loads(json.dumps(bundle))
        bundle3["self_check"]["quiet"] = False
        bundle3["self_check"]["flagged"] = [{"cell": "idle", "reason": "foreign load"}]
        table3 = probe_import.candidate_table(bundle3, records, root=ROOT)
        self.assertEqual(table3["decision"], "no-change")
        self.assertTrue(any("self-check" in r for r in table3["blocked_reasons"]))

    def _collect_fake_core(self, directory, *, split_l3):
        exe = _built_collector()
        if exe is None:
            self.skipTest("colmat-probe binary not built; run cargo build --release -p colmat-probe first")
        cpus = sorted(os.sched_getaffinity(0))
        if split_l3 and len(cpus) < 2:
            self.skipTest("two allowed CPUs are required for separate measured and sampler domains")
        midpoint = len(cpus) // 2
        topology = directory / "topology.json"
        topology.write_text(json.dumps({
            "allowed_cpus": cpus,
            "sockets": [cpus],
            "l3_domains": [cpus[:midpoint], cpus[midpoint:]] if split_l3 else [cpus],
            "cores": [[cpu] for cpu in cpus],
        }), encoding="utf-8")
        return subprocess.run(
            [str(exe), "collect", "--sets", "core", "--topology", str(topology),
             "--out", str(directory / "out"), "--bundle", str(directory / "bundle.tar.zst")],
            capture_output=True, text=True, cwd=str(ROOT), env=_fake_cargo_env(directory),
        )

    def test_collect_refuses_frequency_sampling_on_single_l3(self):
        with tempfile.TemporaryDirectory() as td:
            directory = pathlib.Path(td)
            proc = self._collect_fake_core(directory, split_l3=False)
            self.assertNotEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("frequency sampler has no CPUs outside the measured shared-cache domains", proc.stderr)
            self.assertFalse((directory / "bundle.tar.zst").exists())

    def test_collect_record_without_cpufreq_is_rejected(self):
        records = _read_files(RETURNED)["records.jsonl"].splitlines()
        record = next(r for r in map(json.loads, records) if r.get("timing"))
        record["freq_active_peak_min_khz"] = None
        record["freq_active_core_ok"] = False
        record["frequency"] = {
            "sample_count": 0,
            "per_cpu_peak_khz": {},
            "freq_active_peak_min_khz": None,
            "freq_active_core_ok": False,
        }
        self.assertEqual(
            probe_import.probe_record.validate_probe_record(record, collect_mode=True),
            [self._missing_frequency_peak_error()],
        )

    @staticmethod
    def _missing_frequency_peak_error():
        floor = probe_import.probe_record.MIN_FREQ_ACTIVE_PEAK_KHZ
        return f"missing required 'freq_active_peak_min_khz' (must be present and >= {floor})"

    def test_collect_f2_k2_undeclared_grid_cell_rejected(self):
        """Sampled above-floor F2/K2 external records off-grid fail with the exact grid error, never missing-peak."""
        files, records = _deterministic_f2_k2_bundle()
        _, _, _, baseline_errors = probe_import.validate_bundle_files(files)
        self.assertEqual(baseline_errors, [])

        cases = (
            (
                0,
                "probe_f2",
                "F2-fixed-cost",
                (16, 16, 16),
                "entry_stage",
                "undeclared-stage",
                ["plan", "scratch", "full_entry"],
            ),
            (
                1,
                "probe_k2",
                "K2-leaf-kernels",
                (12, 12, None),
                "kernel_variant",
                "undeclared-variant",
                ["default", "candidate"],
            ),
        )
        missing_peak = self._missing_frequency_peak_error()
        for idx, producer, grid_id, bad_shape, knob, bad_knob_value, declared in cases:
            self.assertEqual(records[idx]["collect"]["producer"], producer)
            self.assertGreater(
                records[idx]["freq_active_peak_min_khz"],
                probe_import.probe_record.MIN_FREQ_ACTIVE_PEAK_KHZ,
            )
            self.assertIs(records[idx]["freq_active_core_ok"], True)

            with self.subTest(producer=producer, case="undeclared-shape"):
                off_grid = json.loads(json.dumps(records))
                off_grid[idx] = _with_undeclared_cell(off_grid[idx], *bad_shape)
                _, _, _, errors = probe_import.validate_bundle_files(_bundle_with_records(files, off_grid))
                self.assertEqual(
                    errors,
                    [f"record {idx}: undeclared shape {bad_shape} (not in declared grid {grid_id!r})"],
                )
                self.assertTrue(all(missing_peak not in err for err in errors))

            with self.subTest(producer=producer, case="undeclared-knob-value"):
                bad_knob = json.loads(json.dumps(records))
                bad_knob[idx]["knob_value"] = bad_knob_value
                _, _, _, errors = probe_import.validate_bundle_files(_bundle_with_records(files, bad_knob))
                self.assertEqual(
                    errors,
                    [
                        f"record {idx}: undeclared knob_value {bad_knob_value!r} for knob {knob!r} "
                        f"(declared: {declared})"
                    ],
                )
                self.assertTrue(all(missing_peak not in err for err in errors))

    def test_collect_f2_k2_frequency_gate_rejects_zero_sample_and_below_floor(self):
        """Zero-sample and below-floor F2/K2 external rows are rejected at their enforcing gates with exact diagnostics."""
        files, records = _deterministic_f2_k2_bundle()
        _, _, grids, baseline_errors = probe_import.validate_bundle_files(files)
        self.assertEqual(baseline_errors, [])

        floor = probe_import.probe_record.MIN_FREQ_ACTIVE_PEAK_KHZ
        below_floor = floor - 1
        expected_below_peak = f"freq_active_peak_min_khz ({below_floor}) is below required floor {floor} kHz"
        expected_core_ok_false = "freq_active_core_ok must be true, got False"
        expected_collect_outside = (
            "collect provenance is only accepted when the importer declares collect mode "
            "(mixed provenance rejected)"
        )
        expected_mixed = "mixed provenance: a collect-mode record must not carry 'slurm_job_id' or 'slurm'"

        cases = (
            (0, "probe_f2", "F2", "F2-fixed-cost", (16, 16, 16)),
            (1, "probe_k2", "K2", "K2-leaf-kernels", (12, 12, None)),
        )
        for idx, producer, cls, grid_id, bad_shape in cases:
            grid = grids[grid_id]
            self.assertEqual(records[idx]["collect"]["producer"], producer)

            with self.subTest(producer=producer, case="zero-sample-rejected"):
                zero_rec = _with_frequency_evidence(records[idx], None)
                self.assertEqual(zero_rec["frequency"]["sample_count"], 0)
                self.assertEqual(zero_rec["frequency"]["per_cpu_peak_khz"], {})
                self.assertIsNone(zero_rec["freq_active_peak_min_khz"])
                self.assertIs(zero_rec["freq_active_core_ok"], False)

                zero_records = json.loads(json.dumps(records))
                zero_records[idx] = zero_rec
                _, _, _, bundle_errors = probe_import.validate_bundle_files(_bundle_with_records(files, zero_records))
                self.assertEqual(bundle_errors, [f"record {idx} ({cls}): {self._missing_frequency_peak_error()}"])
                self.assertEqual(
                    probe_import.probe_record.validate_probe_record(
                        zero_rec, strict_binary_sha256=True, collect_mode=True
                    ),
                    [self._missing_frequency_peak_error()],
                )
                self.assertEqual(
                    probe_import.probe_grid.check_record_against_grid(
                        zero_rec, grid, legacy=False, collect_mode=True
                    ),
                    [self._missing_frequency_peak_error()],
                )

            with self.subTest(producer=producer, case="below-floor-rejected-at-floor-gate"):
                below_rec = _with_frequency_evidence(records[idx], below_floor)
                self.assertEqual(below_rec["frequency"]["sample_count"], 1)
                self.assertEqual(below_rec["freq_active_peak_min_khz"], below_floor)
                self.assertIs(below_rec["freq_active_core_ok"], False)
                self.assertEqual(below_rec["frequency"]["freq_active_peak_min_khz"], below_floor)
                self.assertIs(below_rec["frequency"]["freq_active_core_ok"], False)

                # Standard (non-collect) validation enforces the exact freq_active_peak_min_khz boundary.
                below_standard = _as_slurm_record(below_rec)
                self.assertEqual(
                    probe_import.probe_record.validate_probe_record(below_standard, strict_binary_sha256=True),
                    [expected_below_peak, expected_core_ok_false],
                )
                self.assertEqual(
                    probe_import.probe_grid.check_record_against_grid(below_standard, grid, legacy=False),
                    [expected_below_peak, expected_core_ok_false],
                )

                # Even with freq_active_core_ok=True, peak == floor - 1 is rejected on the numeric boundary.
                below_flag_true = json.loads(json.dumps(below_standard))
                below_flag_true["freq_active_core_ok"] = True
                below_flag_true["frequency"]["freq_active_core_ok"] = True
                self.assertEqual(
                    probe_import.probe_record.validate_probe_record(below_flag_true, strict_binary_sha256=True),
                    [expected_below_peak],
                )
                self.assertEqual(
                    probe_import.probe_grid.check_record_against_grid(below_flag_true, grid, legacy=False),
                    [expected_below_peak],
                )

                # At the exact floor boundary (peak == floor, freq_active_core_ok=True), the same row passes.
                at_floor_standard = _as_slurm_record(_with_frequency_evidence(records[idx], floor))
                self.assertEqual(
                    probe_import.probe_record.validate_probe_record(at_floor_standard, strict_binary_sha256=True),
                    [],
                )
                self.assertEqual(
                    probe_import.probe_grid.check_record_against_grid(at_floor_standard, grid, legacy=False),
                    [],
                )

                # A collect-provenance below-floor row submitted outside collect mode gets no floor exception.
                self.assertEqual(
                    probe_import.probe_record.validate_probe_record(below_rec, strict_binary_sha256=True),
                    [expected_collect_outside, expected_below_peak, expected_core_ok_false],
                )
                self.assertEqual(
                    probe_import.probe_grid.check_record_against_grid(below_rec, grid, legacy=False),
                    [expected_collect_outside, expected_below_peak, expected_core_ok_false],
                )

                # Mixed provenance inside a collect bundle also loses the collect-mode floor exception.
                mixed_records = json.loads(json.dumps(records))
                mixed_records[idx] = json.loads(json.dumps(below_rec))
                mixed_records[idx]["slurm_job_id"] = "4242"
                _, _, _, mixed_errors = probe_import.validate_bundle_files(_bundle_with_records(files, mixed_records))
                self.assertEqual(
                    mixed_errors,
                    [
                        f"record {idx} ({cls}): {expected_mixed}",
                        f"record {idx} ({cls}): {expected_below_peak}",
                        f"record {idx} ({cls}): {expected_core_ok_false}",
                    ],
                )

            with self.subTest(producer=producer, case="below-floor-collect-mode-still-checks-grid"):
                below_records = json.loads(json.dumps(records))
                below_records[idx] = _with_frequency_evidence(records[idx], below_floor)
                _, _, _, below_errors = probe_import.validate_bundle_files(_bundle_with_records(files, below_records))
                self.assertEqual(below_errors, [])

                below_off_grid = json.loads(json.dumps(below_records))
                below_off_grid[idx] = _with_undeclared_cell(below_off_grid[idx], *bad_shape)
                _, _, _, below_grid_errors = probe_import.validate_bundle_files(
                    _bundle_with_records(files, below_off_grid)
                )
                self.assertEqual(
                    below_grid_errors,
                    [f"record {idx}: undeclared shape {bad_shape} (not in declared grid {grid_id!r})"],
                )

    def test_collect_turns_producer_rows_into_bundle_records(self):
        """Producer rows reach the bundle; in-process timing values are not checked."""
        with tempfile.TemporaryDirectory() as td:
            fake = pathlib.Path(td)
            bundle_path = fake / "bundle.tar.zst"
            proc = self._collect_fake_core(fake, split_l3=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            files = _read_files(bundle_path)
            bundle, records, grids, errors = probe_import.validate_bundle_files(files)
            digest = hashlib.sha256((fake / "probe_f2").read_bytes()).hexdigest()
        missing_peaks = []
        for i, record in enumerate(records):
            producer = record["collect"].get("producer")
            if producer not in ("probe_f2", "probe_k2"):
                continue
            with self.subTest(record=i, producer=producer):
                freq = record["frequency"]
                peaks = freq["per_cpu_peak_khz"]
                self.assertEqual(freq["sample_count"], freq["raw_cpu_readings"])
                self.assertGreaterEqual(freq["sample_count"], len(peaks))
                # F2 and K2 measure one CPU. A short window can yield no readings.
                self.assertLessEqual(len(peaks), 1)
                self.assertEqual(bool(freq["sample_count"]), bool(peaks))
                peak = min(peaks.values(), default=None)
                self.assertEqual(record["freq_active_peak_min_khz"], peak)
                self.assertEqual(freq["freq_active_peak_min_khz"], peak)
                self.assertEqual(freq["min_freq_khz"], probe_import.probe_record.MIN_FREQ_ACTIVE_PEAK_KHZ)
                ok = peak is not None and peak >= freq["min_freq_khz"]
                self.assertIs(record["freq_active_core_ok"], ok)
                self.assertIs(freq["freq_active_core_ok"], ok)
                if peak is None:
                    missing_peaks.append(f"record {i} ({record['class']}): {self._missing_frequency_peak_error()}")
        self.assertEqual(errors, missing_peaks)
        # Verify every emitted F2/K2 record matches its emitted grid even when host sampling yields 0 readings,
        # and verify appending a sampled above-floor off-grid external record to the unmodified bundle fails
        # with the exact grid error (never missing-peak).
        above_floor = probe_import.probe_record.MIN_FREQ_ACTIVE_PEAK_KHZ + 50_000
        for producer, grid_id, primitive, bad_shape in (
            ("probe_f2", "F2-fixed-cost-next", "trsm", (16, 16, 16)),
            ("probe_k2", "K2-leaf-kernels", "potrf_leaf", (12, 12, None)),
        ):
            grid = grids[grid_id]
            for i, rec in enumerate(records):
                if rec["collect"].get("producer") != producer:
                    continue
                self.assertEqual(
                    probe_import.probe_grid.check_record_against_grid(
                        _with_frequency_evidence(rec, above_floor),
                        grid,
                        legacy=False,
                        collect_mode=True,
                    ),
                    [],
                    f"record {i} ({producer}) failed grid {grid_id!r}",
                )
            template = next(
                r for r in records if r["collect"].get("producer") == producer and r.get("primitive") == primitive
            )
            off_grid_record = _with_undeclared_cell(_with_frequency_evidence(template, above_floor), *bad_shape)
            extended = json.loads(json.dumps(records)) + [off_grid_record]
            _, _, _, off_grid_errors = probe_import.validate_bundle_files(_bundle_with_records(files, extended))
            self.assertEqual(
                off_grid_errors,
                missing_peaks
                + [f"record {len(records)}: undeclared shape {bad_shape} (not in declared grid {grid_id!r})"],
            )
        by_producer: dict[str, list[dict]] = {}
        for record in records:
            by_producer.setdefault(record["collect"].get("producer"), []).append(record)
        # One record per cell of F1, per cell and candidate of F2 and K2.
        for producer, count in (("probe_f1", 16), ("probe_f2", 45), ("probe_k2", 64)):
            self.assertEqual(len(by_producer.get(producer, [])), count, producer)
            self.assertEqual(bundle["producer_binaries"][producer], digest)
            self.assertEqual({r["binary_sha256"] for r in by_producer[producer]}, {digest})
        pin = (ROOT / "pins" / "colmat-next.rev").read_text().strip()
        self.assertEqual({r["revisions"]["candidate"] for r in by_producer["probe_f2"]}, {pin})
        self.assertEqual({r["counters"]["calls"] for r in by_producer["probe_f1"]}, {7001})
        for producer, samples in (("probe_f2", 21), ("probe_k2", 11)):
            for record in by_producer[producer]:
                self.assertEqual(record["raw_samples_ns"], [[424242] * samples] * 5)
        self.assertLessEqual({"F1-call-counts", "F2-fixed-cost-next", "K2-leaf-kernels"}, {g["id"] for g in grids.values()})

    def test_interrupted_set_resume_skips_completed_set(self):
        exe = _built_collector()
        if exe is None:
            self.skipTest("colmat-probe binary not built; run cargo build -p colmat-probe first")
        files = _read_files(RETURNED)
        recs = [json.loads(l) for l in files["records.jsonl"].decode().splitlines() if l.strip()]
        core_recs = [r for r in recs if r["collect"]["set"] == "core"]
        grids = {}
        for name, body in files.items():
            if name.startswith("grids/"):
                grid = json.loads(body.decode("utf-8"))
                grids[grid["id"]] = grid
        fake = tempfile.TemporaryDirectory()
        self.addCleanup(fake.cleanup)
        directory = pathlib.Path(fake.name)
        env = _fake_cargo_env(directory)
        plan = subprocess.run(
            [str(exe), "collect", "--plan", "--sets", "core,tables", "--out", str(directory / "plan")],
            capture_output=True, text=True, cwd=str(ROOT), env=env,
        )
        self.assertEqual(plan.returncode, 0, plan.stderr)
        plan_data = json.loads(plan.stdout)
        tables = next(row for row in plan_data["sets"] if row["set"] == "tables")
        self.assertEqual(len(tables["forced_s2"]), 24)
        identity = plan_data["execution_identity"]
        # Re-stamp the fixture records with the current execution identity (as a real interrupted
        # run of this binary would have recorded them).
        for r in core_recs:
            r["host_class"] = identity["host_class"]
            r["revisions"] = {
                "harness": identity["harness_rev"],
                "colmat": identity["colmat_rev"],
                "colmat_probe": identity["harness_rev"],
            }
            r["binary_sha256"] = identity["binary_sha256"]
            r["collect"]["revision"] = identity["harness_rev"]
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "run"
            (out / "sets").mkdir(parents=True)
            (out / "sets" / "core.json").write_text(json.dumps({
                "execution_identity": identity,
                "records": core_recs,
                "grids": grids,
                "skipped": [],
            }), encoding="utf-8")
            (out / "state.json").write_text(json.dumps({
                "completed_sets": ["core"],
                "execution_identity": identity,
            }), encoding="utf-8")
            bundle_path = pathlib.Path(td) / "resumed.tar.zst"
            proc = subprocess.run(
                [str(exe), "collect", "--sets", "core", "--resume", "--out", str(out), "--bundle", str(bundle_path)],
                capture_output=True, text=True, cwd=str(ROOT), env=env,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("resumed set core", proc.stderr)
            self.assertNotIn("collecting set core", proc.stderr)
            bundle, records, _grids, _raw = probe_import.validate_bundle(bundle_path)
            self.assertEqual(bundle["sets_resumed"], ["core"])
            self.assertEqual(len(records), len(core_recs))
            # No raw checkpoint member is shipped.
            raw_files = _read_files(bundle_path)
            self.assertFalse([n for n in raw_files if n.startswith("sets/")])
            # A mismatched resume identity is refused.
            bad = pathlib.Path(td) / "bad"
            (bad / "sets").mkdir(parents=True)
            (bad / "sets" / "core.json").write_bytes((out / "sets" / "core.json").read_bytes())
            wrong = dict(identity)
            wrong["binary_sha256"] = "0" * 64
            (bad / "state.json").write_text(json.dumps({
                "completed_sets": ["core"],
                "execution_identity": wrong,
            }), encoding="utf-8")
            bad_proc = subprocess.run(
                [str(exe), "collect", "--sets", "core", "--resume", "--out", str(bad), "--bundle", str(pathlib.Path(td) / "bad.tar.zst")],
                capture_output=True, text=True, cwd=str(ROOT), env=env,
            )
            self.assertNotEqual(bad_proc.returncode, 0)
            self.assertIn("resume execution identity mismatch", bad_proc.stderr)

if __name__ == "__main__":
    unittest.main()

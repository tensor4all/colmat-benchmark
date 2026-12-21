"""Fixed-input tests for the collaborator collect workflow (#274).

Fixtures under `tests/fixtures/collect/` are static bundles produced by `colmat-probe collect`
with fixed inputs. The tests cover validation, redaction, offline replay, duplicate import,
invalid-data rejection, interrupted-set resume, holdout and the candidate-table no-change result.
"""
from __future__ import annotations

import io
import json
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


def _run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / "probe_import.py"), *args],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )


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
        # A leak in bundle metadata is rejected even though the content digest does not cover it.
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

    def test_interrupted_set_resume_skips_completed_set(self):
        exe = None
        for cand in (ROOT / "target" / "release" / "colmat-probe", ROOT / "target" / "debug" / "colmat-probe"):
            if cand.is_file():
                exe = cand
                break
        if exe is None:
            self.skipTest("colmat-probe binary not built; run cargo build -p colmat-probe first")
        files = _read_files(RETURNED)
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td) / "run"
            (out / "sets").mkdir(parents=True)
            # The fixture carries a completed `core` set file. Simulate a run interrupted after core.
            (out / "sets" / "core.json").write_bytes(files["sets/core.json"])
            (out / "state.json").write_text(json.dumps({"completed_sets": ["core"]}))
            bundle_path = pathlib.Path(td) / "resumed.tar.zst"
            proc = subprocess.run(
                [str(exe), "collect", "--sets", "core", "--resume", "--out", str(out), "--bundle", str(bundle_path)],
                capture_output=True, text=True, cwd=str(ROOT),
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn("resumed set core", proc.stderr)
            self.assertNotIn("collecting set core", proc.stderr)
            bundle, records, _grids, _raw = probe_import.validate_bundle(bundle_path)
            self.assertEqual(bundle["sets_resumed"], ["core"])
            self.assertEqual(len(records), len([r for r in json.loads(files["sets/core.json"])["records"]]))


if __name__ == "__main__":
    unittest.main()

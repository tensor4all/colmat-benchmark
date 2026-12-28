"""Offline checks for the six-cell ql-polar first small set route (#84)."""
import importlib.machinery
import importlib.util
import io
import contextlib
import json
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load():
    path = str(ROOT / "scripts" / "evo2" / "submit_ql_polar_small.py")
    loader = importlib.machinery.SourceFileLoader("submit_ql_polar_small", path)
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(module)
    return module


M = load()


class PlanTest(unittest.TestCase):
    def test_six_families_are_declared_on_the_small_square_grid(self):
        plan = M.load_plan(ROOT)
        self.assertEqual(plan["families"], ["ql", "rq", "lq", "qp3", "polar_svd", "polar_qdwh"])
        self.assertEqual(plan["orders"], ["c", "f"])
        self.assertEqual(plan["observer"], "8-15")

    def test_missing_family_is_refused(self):
        with mock.patch.object(M, "FAMILIES", ("ql", "not_a_family")):
            with self.assertRaises(SystemExit) as ctx:
                M.load_plan(ROOT)
            self.assertEqual(ctx.exception.code, 2)


class SubmitTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        self.work = self.tmp / "work" / "p14.23-colmat84"
        (self.work / "ql-polar-mkl").mkdir(parents=True)
        self.log = self.tmp / "sbatch.jsonl"
        self.fake = self.tmp / "sbatch"
        self.fake.write_text(
            f"#!{sys.executable}\n"
            "import json, os, pathlib, sys\n"
            "args = sys.argv[1:]\n"
            "env = {k: os.environ.get(k) for k in (\n"
            "    'EVO2_PYTHON', 'EVO2_PROFILE', 'EVO2_RECORDER_TASKSET')}\n"
            "with open(os.environ['FAKE_SBATCH_LOG'], 'a') as fh:\n"
            "    fh.write(json.dumps({'args': args, 'env': env}) + '\\n')\n"
            "if '--test-only' in args:\n"
            "    sys.exit(0)\n"
            "counter = pathlib.Path(os.environ['FAKE_SBATCH_COUNTER'])\n"
            "n = int(counter.read_text()) + 1 if counter.exists() else 5000\n"
            "counter.write_text(str(n))\n"
            "print(f'{n};cluster')\n"
        )
        self.fake.chmod(0o755)
        self.counter = self.tmp / "counter"

    def run_route(self, *extra, validate=True):
        env = {
            "SBATCH_BIN": str(self.fake),
            "FAKE_SBATCH_LOG": str(self.log),
            "FAKE_SBATCH_COUNTER": str(self.counter),
        }
        self.toolkit_profiles = []

        def fake_toolkit(profile, *args):
            self.toolkit_profiles.append(profile)
            return ("python3", "allocated")

        out, err = io.StringIO(), io.StringIO()
        patches = [mock.patch.dict(os.environ, env, clear=False)]
        if validate:
            patches.append(mock.patch.object(M, "validate_checkout", lambda *a: None))
            patches.append(mock.patch.object(M.core, "check_toolkit_import", fake_toolkit))
        for p in patches:
            p.start()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = M.main(["--work-dir", str(self.work), "--vendor", "mkl", *extra])
        finally:
            for p in reversed(patches):
                p.stop()
        return code, out.getvalue(), err.getvalue()

    def calls(self):
        if not self.log.exists():
            return []
        return [json.loads(line) for line in self.log.read_text().splitlines() if line.strip()]

    def test_dry_run_tests_six_exclusive_cells_and_submits_nothing(self):
        code, out, err = self.run_route("--dry-run")
        self.assertEqual(code, 0, err)
        calls = self.calls()
        self.assertEqual(len(calls), 6)
        for family, record in zip(M.FAMILIES, calls):
            call = record["args"]
            self.assertEqual(call[0], "--test-only")
            self.assertNotIn("--parsable", call)
            self.assertIn("--exclusive", call)
            self.assertIn(f"--job-name=colmat84-{family}-mkl-1t", call)
            self.assertEqual(call[call.index("--families") + 1], family)
            self.assertEqual(call[call.index("--shapes") + 1], "64")
            self.assertEqual(call[call.index("--dtypes") + 1], "f64")
            self.assertEqual(call[call.index("--threads") + 1], "1")
            self.assertEqual(call[call.index("--regimes") + 1], "ql-polar-square")
            self.assertIn("--no-publish", call)
            self.assertEqual(record["env"]["EVO2_RECORDER_TASKSET"], "8-15")
            self.assertEqual(record["env"]["EVO2_PROFILE"], M.PROFILE)
            self.assertFalse(any(a.startswith("--dependency=") for a in call))
        self.assertIn("dry-run PASS: 6 ql-polar cells", out)
        self.assertFalse((self.work / "jobs.tsv").exists())

    def test_submit_chains_afterany_and_records_ids(self):
        code, out, err = self.run_route("--submit")
        self.assertEqual(code, 0, err)
        calls = [record["args"] for record in self.calls()]
        self.assertEqual(len(calls), 12)
        self.assertTrue(all("--test-only" in c for c in calls[:6]))
        live = calls[6:]
        self.assertFalse(any(a.startswith("--dependency=") for a in live[0]))
        for idx, (family, call) in enumerate(zip(M.FAMILIES, live), start=5000):
            self.assertIn(f"--job-name=colmat84-{family}-mkl-1t", call)
            if idx == 5000:
                self.assertFalse(any(a.startswith("--dependency=") for a in call))
            else:
                self.assertIn(f"--dependency=afterany:{idx - 1}", call)
        rows = (self.work / "jobs.tsv").read_text().splitlines()
        self.assertEqual(rows[0].split("\t")[0], "family")
        self.assertEqual([r.split("\t")[0] for r in rows[1:]], list(M.FAMILIES))
        self.assertEqual([r.split("\t")[5] for r in rows[1:]],
                         [str(n) for n in range(5000, 5006)])
        self.assertIn("submitted family=ql job_id=5000", out)

    def test_symlinked_python_preserves_venv_path(self):
        venv_bin = self.tmp / "venv" / "bin"
        venv_bin.mkdir(parents=True)
        venv_python = venv_bin / "python3"
        venv_python.symlink_to(pathlib.Path(sys.executable).resolve())
        self.assertNotEqual(venv_python.resolve(), venv_python)
        code, out, err = self.run_route("--dry-run", "--python", str(venv_python))
        self.assertEqual(code, 0, err)
        self.assertEqual(self.toolkit_profiles[-1]["toolkit"]["python"], str(venv_python))
        calls = self.calls()
        self.assertTrue(calls)
        self.assertEqual(calls[0]["env"]["EVO2_PYTHON"], str(venv_python))

    def test_invalid_or_over_ceiling_time_is_refused_before_sbatch(self):
        for bad in ("not-a-duration", "12:00:01", "13:00:00", "UNLIMITED"):
            with self.subTest(time=bad):
                with self.assertRaises(SystemExit) as ctx:
                    self.run_route("--dry-run", "--time", bad)
                self.assertEqual(ctx.exception.code, 2)
        self.assertEqual(self.calls(), [])

    def test_ambient_fbench_order_is_refused(self):
        with mock.patch.dict(os.environ, {"FBENCH_ORDER": "f"}):
            with self.assertRaises(SystemExit) as ctx:
                M.main(["--work-dir", str(self.work), "--dry-run"])
        self.assertEqual(ctx.exception.code, 2)
        self.assertEqual(self.calls(), [])

    def test_test_only_oserror_exits_through_die(self):
        env = {
            "SBATCH_BIN": str(self.fake),
            "FAKE_SBATCH_LOG": str(self.log),
            "FAKE_SBATCH_COUNTER": str(self.counter),
        }
        with mock.patch.dict(os.environ, env, clear=False), \
                mock.patch.object(M, "validate_checkout", lambda *a: None), \
                mock.patch.object(M.core, "check_toolkit_import",
                                  lambda *a: ("python3", "allocated")), \
                mock.patch.object(M.subprocess, "run", side_effect=OSError("boom")):
            with self.assertRaises(SystemExit) as ctx:
                M.main(["--work-dir", str(self.work), "--vendor", "mkl", "--dry-run"])
        self.assertEqual(ctx.exception.code, M.core.EXIT_SUBMIT)

    def test_worker_slot_work_dir_is_refused(self):
        bad = self.tmp / "projects" / "workers" / "evo-w13" / "colmat-benchmark"
        with self.assertRaises(SystemExit) as ctx:
            M.main(["--work-dir", str(bad), "--dry-run"])
        self.assertEqual(ctx.exception.code, 2)

    def test_existing_jobs_tsv_even_empty_refuses_submit(self):
        (self.work / "jobs.tsv").write_text("")
        with self.assertRaises(SystemExit) as ctx:
            self.run_route("--submit")
        self.assertEqual(ctx.exception.code, 2)
        self.assertEqual(len(self.calls()), 6)  # dry-run only; no live sbatch

    def test_ambient_sbatch_dependency_is_refused(self):
        with mock.patch.dict(os.environ, {"SBATCH_DEPENDENCY": "afterok:1"}):
            with self.assertRaises(SystemExit) as ctx:
                M.main(["--work-dir", str(self.work), "--dry-run"])
        self.assertEqual(ctx.exception.code, 2)

    def test_results_and_evidence_symlinks_outside_work_dir_are_refused(self):
        outside = self.tmp / "outside"
        outside.mkdir()
        with self.assertRaises(SystemExit) as ctx:
            M.require_inside(outside, self.work, "results directory")
        self.assertEqual(ctx.exception.code, 2)
        evidence = self.work / "ql-polar-mkl" / "failed-evidence"
        evidence.symlink_to(outside)
        with self.assertRaises(SystemExit) as ctx:
            M.check_evidence_destinations(evidence, self.work)
        self.assertEqual(ctx.exception.code, 2)


if __name__ == "__main__":
    unittest.main()

"""Offline tests for the `ql-polar` cell and `submit-evo2-new-suite` (colmat-benchmark#84)."""
import contextlib
import importlib.machinery
import importlib.util
import io
import pathlib
import subprocess
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load():
    path = str(ROOT / "scripts" / "submit" / "submit-evo2-new-suite")
    loader = importlib.machinery.SourceFileLoader("submit_new_suite", path)
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(module)
    return module


M = load()


class CellTest(unittest.TestCase):
    def parse(self, cell, *extra):
        script = ('source "$1"; shift; evo2_parse_args bench "$@"; '
                  'echo "$EVO2_SUITE"')
        return subprocess.run(["bash", "-c", script, "_", str(ROOT / "scripts/evo2/common.sh"),
                               cell, "mkl", *extra], text=True, capture_output=True)

    def test_ql_polar_cell_selects_the_suite(self):
        res = self.parse("ql-polar")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout.strip(), "colmat-kernels-ql-polar")

    def test_suite_token_cannot_be_smuggled(self):
        res = self.parse("small", "--", "--no-publish", "colmat-kernels-ql-polar")
        self.assertEqual(res.returncode, 2)


class SubmitTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name)
        (self.tmp / "ql-polar-mkl").mkdir()
        self.receipt = self.tmp / "receipt"
        self.submitted = []
        self.state = ("COMPLETED", "0:0")

    def submit(self, *extra, errors=()):
        def sbatch(profile, named, args=None, env_overrides=None):
            self.submitted.append(named["job_name"])
            if "smoke" in named["job_name"]:
                run = self.tmp / "ql-polar-mkl/data/results/evo2-zen5-16c-smt-off"
                run = run / "colmat-kernels-ql-polar" / "smoke"
                run.mkdir(parents=True)
                (run / "run.yaml").write_text("x: 1\n")
            return str(len(self.submitted))

        argv = ["--cell", "ql-polar", "--vendor", "mkl", "--work-root", str(self.tmp),
                "--walltime", "12:00:00", "--dry-run-receipt", str(self.receipt), *extra]
        ok = subprocess.CompletedProcess([], 0, "", "")
        with mock.patch.object(M.core, "check_pins", return_value=["a" * 40]), \
                mock.patch.object(M.core, "check_one_pin", return_value="a" * 40), \
                mock.patch.object(M.core, "check_toolkit_import",
                                  return_value=("/usr/bin/python3", "allocated")), \
                mock.patch.object(M.core, "submit_sbatch", sbatch), \
                mock.patch.object(M.core, "validate_record", return_value=list(errors)), \
                mock.patch.object(M, "job_state", lambda job_id: self.state), \
                mock.patch.object(M.subprocess, "run", return_value=ok) as run, \
                contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            code = M.main(argv)
        self.commands = [call.args[0] for call in run.call_args_list]
        return code

    def test_dry_run_only_tests_and_submits_nothing(self):
        self.assertEqual(self.submit("--dry-run"), 0)
        self.assertEqual(self.submitted, [])
        self.assertEqual(len(self.commands), 2)
        for command in self.commands:
            self.assertEqual(command[:2], ["sbatch", "--test-only"])
            self.assertIn("--exclusive", command)

    def test_submission_needs_a_receipt(self):
        self.assertNotEqual(self.submit(), 0)
        self.assertEqual(self.submitted, [])

    def test_production_follows_a_passing_smoke(self):
        self.submit("--dry-run")
        self.assertEqual(self.submit(), 0)
        self.assertEqual(self.submitted,
                         ["colmat-evo2-smoke-ql-polar-mkl", "colmat-evo2-ql-polar-mkl"])

    def test_failed_smoke_blocks_production(self):
        self.submit("--dry-run")
        self.state = ("FAILED", "2:0")
        self.assertNotEqual(self.submit(), 0)
        self.assertEqual(len(self.submitted), 1)

    def test_invalid_smoke_output_blocks_production(self):
        self.submit("--dry-run")
        self.assertNotEqual(self.submit(errors=["bad"]), 0)
        self.assertEqual(len(self.submitted), 1)


if __name__ == "__main__":
    unittest.main()

"""Bench-host setting: default evo2 output and cross-host comparison refusal."""
import csv
import pathlib
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
COLUMNS = ["regime", "family", "dtype", "order", "m", "n", "k", "batch", "row",
           "threads", "total_ms", "per_item_us", "status", "note"]


def write_run(directory, hostname):
    directory.mkdir(parents=True, exist_ok=True)
    manifest = {
        "schema_version": 1,
        "target_profile": "evo2-zen5-16c-smt-off",
        "suite_id": "colmat-kernels",
        "vendor": {"name": "mkl"},
        "host": {"hostname": hostname, "cpu": "AMD Ryzen AI MAX+ 395",
                 "os": "Linux", "arch": "x86_64", "logical_cpus": 16},
        "timing_policy": {"version": 1, "repetitions": 5, "statistic": "best",
                          "minimum_untimed_priming_ms": 250},
        "result_files": ["run0-cells.csv"],
    }
    (directory / "run.yaml").write_text(yaml.safe_dump(manifest, sort_keys=False))
    with (directory / "run0-cells.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, COLUMNS)
        writer.writeheader()
        writer.writerow({
            "regime": "gemm-small", "family": "gemm", "dtype": "f64", "order": "c",
            "m": "32", "n": "32", "k": "32", "batch": "1", "row": "colmat",
            "threads": "1", "total_ms": "1.0", "per_item_us": "1000", "status": "ok",
            "note": "",
        })


class CompareRunsHostTest(unittest.TestCase):
    def test_wrapper_refuses_before_and_after_from_different_hosts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            before = root / "before"
            after = root / "after"
            write_run(before, "EVO-X2")
            write_run(after, "EVO-X3")
            script = str(ROOT / "scripts/compare_runs.py")
            refused = subprocess.run(
                [sys.executable, script, str(before), str(after)],
                text=True, capture_output=True, timeout=30)
            self.assertNotEqual(0, refused.returncode, refused.stdout + refused.stderr)
            message = refused.stdout + refused.stderr
            self.assertIn("different hosts", message)
            self.assertIn("EVO-X2", message)
            self.assertIn("EVO-X3", message)
            # The same two runs recorded on one host still compare.
            write_run(after, "EVO-X2")
            accepted = subprocess.run(
                [sys.executable, script, str(before), str(after)],
                text=True, capture_output=True, timeout=30)
            self.assertEqual(0, accepted.returncode, accepted.stdout + accepted.stderr)
            self.assertIn("## Per cell", accepted.stdout)


if __name__ == "__main__":
    unittest.main()

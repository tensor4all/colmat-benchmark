"""Contract tests for suite `svd-thin-271` (colmat-rs#372 / #271)."""
import csv
import pathlib
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import svd_thin_271  # noqa: E402


class SvdThin271SuiteTest(unittest.TestCase):
    def setUp(self):
        self.suite = yaml.safe_load((ROOT / "benchmarks/suites/svd-thin-271.yaml").read_text())

    def test_suite_declares_expected_id_grid_and_populations(self):
        self.assertEqual(self.suite["id"], "svd-thin-271")
        self.assertEqual(self.suite["required_profiles"], [])
        self.assertIn("evo2-zen5-16c-smt-off", self.suite["optional_profiles"])
        self.assertEqual(self.suite["family_groups"], {"svd_thin_271": ["svd_thin"]})

        run = self.suite["runs"][0]
        self.assertEqual(run["threads"], [1, 4, 8])
        self.assertEqual(run["dtypes"], ["f64", "c64"])
        self.assertEqual(run["order"], ["f"])
        self.assertIn("colmat", run["engines"])
        self.assertIn("lapack-openblas", run["engines"])

        pops = {p["regime"]: p["n"] for p in run["populations"]}
        self.assertEqual(pops["svd-thin-271-small"], ["32", "64"])
        self.assertEqual(pops["svd-thin-271-pureblas"], ["96", "128"])
        self.assertEqual(pops["svd-thin-271-guard"], ["256"])

    def test_cell_grid_matches_all_four_blocks(self):
        grid = svd_thin_271.build_cell_grid()
        self.assertEqual(len(grid), 20)
        by_block = {}
        for c in grid:
            by_block.setdefault(c.block, []).append(c)
        self.assertEqual(len(by_block["A"]), 6)
        self.assertEqual(len(by_block["B"]), 2)
        self.assertEqual(len(by_block["C"]), 6)
        self.assertEqual(len(by_block["D"]), 6)
        self.assertEqual([(c.n, c.threads, c.backends) for c in by_block["B"]], [
            (96, 1, ("pureblas", "colmat")),
            (128, 1, ("pureblas", "colmat")),
        ])

    def test_dry_run_plan_and_sbatch_syntax(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/svd_thin_271.py"), "plan", "--dry-run"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 21)  # header + 20 cells
        self.assertIn("dry-run OK: suite=svd-thin-271", proc.stderr)
        self.assertIn(svd_thin_271.TARGET_COLMAT_SHA, proc.stderr)

        for script in ("scripts/evo2/svd_thin_271.sbatch", "scripts/evo2/submit_svd_thin_271.sh"):
            chk = subprocess.run(["bash", "-n", str(ROOT / script)], capture_output=True, text=True)
            self.assertEqual(chk.returncode, 0, f"{script}: {chk.stderr}")

        sbatch_text = (ROOT / "scripts/evo2/svd_thin_271.sbatch").read_text()
        self.assertIn("#SBATCH -p perf", sbatch_text)
        self.assertIn("#SBATCH --exclusive", sbatch_text)
        self.assertIn("#SBATCH -c 16", sbatch_text)
        self.assertIn("#SBATCH -t 00:30:00", sbatch_text)

    def test_governor_boost_and_idle_freq_guards_fail_closed(self):
        good_power = {"governor": "performance", "boost": "0", "scaling_max_freq_khz": "3000000"}
        good_freq = {"freq_verdict": "PASS", "mhz_min": 2955.0, "active_samples": 12}
        ok, reasons = svd_thin_271.evaluate_power_and_freq_guard(good_power, good_power, good_freq)
        self.assertTrue(ok, reasons)

        # Boost on -> FAIL
        bad_boost = {**good_power, "boost": "1"}
        ok, reasons = svd_thin_271.evaluate_power_and_freq_guard(bad_boost, good_power, good_freq)
        self.assertFalse(ok)
        self.assertTrue(any("boost_before" in r for r in reasons))

        # Idle minimum MHz (2000 MHz) -> FAIL
        idle_freq = {"freq_verdict": "FAIL", "mhz_min": 2000.0, "active_samples": 10}
        ok, reasons = svd_thin_271.evaluate_power_and_freq_guard(good_power, good_power, idle_freq)
        self.assertFalse(ok)
        self.assertTrue(any("idle minimum" in r or "freq_verdict" in r for r in reasons))

        # Zero active samples -> FAIL
        empty_freq = {"freq_verdict": "UNMEASURED", "mhz_min": None, "active_samples": 0}
        ok, reasons = svd_thin_271.evaluate_power_and_freq_guard(good_power, good_power, empty_freq)
        self.assertFalse(ok)

    def test_submit_helper_dry_run_with_fake_sbatch(self):
        with tempfile.TemporaryDirectory() as td:
            td_p = pathlib.Path(td)
            fake_sbatch = td_p / "sbatch"
            log_file = td_p / "sbatch.calls"
            fake_sbatch.write_text(
                f"#!/usr/bin/env bash\nprintf '%s\\n' \"$*\" >> {log_file}\nexit 0\n"
            )
            fake_sbatch.chmod(0o755)
            work = td_p / "work"
            no_scontrol_bin = td_p / "bin-no-scontrol"
            no_scontrol_bin.mkdir()
            for tool in ("awk", "bash", "cat", "dirname", "env", "mkdir", "rm", "sed", "sh", "tr"):
                src = shutil.which(tool)
                if src:
                    (no_scontrol_bin / tool).symlink_to(src)
            (no_scontrol_bin / "python3").write_text(
                f"#!/bin/sh\nexec {shlex.quote(sys.executable)} \"$@\"\n",
                encoding="utf-8",
            )
            (no_scontrol_bin / "python3").chmod(0o755)
            self.assertIsNone(shutil.which("scontrol", path=str(no_scontrol_bin)))

            # Default --dry-run without scontrol or --partition-time-limit must fail closed
            # with zero sbatch calls (including --test-only).
            no_limit = subprocess.run(
                [
                    "bash", str(ROOT / "scripts/evo2/submit_svd_thin_271.sh"),
                    "--work-dir", str(work),
                    "--dry-run",
                ],
                env={"PATH": str(no_scontrol_bin), "SBATCH_BIN": str(fake_sbatch)},
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(no_limit.returncode, 0)
            self.assertIn("--partition-time-limit", no_limit.stderr)
            self.assertFalse(log_file.exists())

            proc = subprocess.run(
                [
                    "bash", str(ROOT / "scripts/evo2/submit_svd_thin_271.sh"),
                    "--work-dir", str(work),
                    "--partition-time-limit", "00:30:00",
                    "--all",
                    "--allow-batch",
                    "--dry-run",
                ],
                env={"PATH": str(no_scontrol_bin), "SBATCH_BIN": str(fake_sbatch)},
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            calls = log_file.read_text().splitlines()
            self.assertEqual(len(calls), 21)  # 1 build-verify + 20 cells
            self.assertTrue(all("--test-only" in c for c in calls))

    def test_summarize_flags_guard_fail_and_computes_acceptance(self):
        with tempfile.TemporaryDirectory() as td:
            cells_dir = pathlib.Path(td) / "cells"
            cells_dir.mkdir()
            # Write synthetic A-f64-n32-1t with valid guards and colmat < openblas
            row_base = {
                "suite": "svd-thin-271", "block": "A", "cell_id": "A-f64-n32-1t",
                "slurm_job_id": "999", "host": "EVO-X2", "profile": "evo2-zen5-16c-smt-off",
                "nproc": "16", "governor": "performance", "boost": "0",
                "scaling_max_freq_khz": "3000000", "cpus_measured": "8", "cpus_observer": "0-7",
                "colmat_sha": svd_thin_271.TARGET_COLMAT_SHA, "upstream_faer_sha": "0" * 40,
                "harness_sha": "1" * 40, "family": "svd_thin", "dtype": "f64", "order": "f",
                "m": "32", "n": "32", "threads": "1", "aa_repeat": "1", "prime_ms": "250",
                "reps": "5", "statistic": "median", "mhz_min": "2960.0", "mhz_median": "2975.0",
                "mhz_max": "2985.0", "freq_source": "scaling_cur_freq", "active_samples": "15",
                "idle_samples": "0", "freq_verdict": "PASS", "status": "ok", "note": "",
            }
            with (cells_dir / "A-f64-n32-1t.tsv").open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=svd_thin_271.TSV_COLUMNS, delimiter="\t")
                w.writeheader()
                w.writerow({**row_base, "backend": "colmat", "time_ms": "0.095"})
                w.writerow({**row_base, "backend": "lapack-openblas", "time_ms": "0.115"})
            out_md = pathlib.Path(td) / "README.md"
            res = svd_thin_271.summarize_cells(cells_dir, ROOT, out_md=out_md)
            self.assertEqual(res["recorded"], 1)
            self.assertEqual(res["guard_fails"], [])
            self.assertEqual(res["rows"][0]["verdict"], "PASS")
            self.assertIn(
                "(`1T`: measured `8` / observer `0-7`)",
                out_md.read_text(),
            )

    def _write_cell(self, cells_dir, cell_id, placement, block, dtype, n):
        base = {
            "block": block, "cell_id": cell_id, "slurm_job_id": "999", "host": "EVO-X2",
            "nproc": "16", "governor": "performance", "boost": "0", "cpus_measured": "8",
            "cpus_observer": "0-7", "placement": placement, "colmat_sha": svd_thin_271.TARGET_COLMAT_SHA,
            "dtype": dtype, "n": str(n), "threads": "1", "mhz_min": "2960.0", "mhz_median": "2975.0",
            "freq_verdict": "PASS", "status": "ok", "note": "",
        }
        with (cells_dir / f"{cell_id}.tsv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=svd_thin_271.TSV_COLUMNS, delimiter="\t")
            w.writeheader()
            w.writerow({**base, "backend": "colmat", "time_ms": "0.001"})
            w.writerow({**base, "backend": "lapack-openblas", "time_ms": "0.002"})

    def test_block_d_allocated_is_not_compared_with_declared_baseline(self):
        with tempfile.TemporaryDirectory() as td:
            cells_dir = pathlib.Path(td)
            self._write_cell(cells_dir, "D-f64-n256-1t", "allocated", "D", "f64", 256)
            out_md = cells_dir / "README.md"
            row = svd_thin_271.summarize_cells(cells_dir, ROOT, out_md=out_md)["rows"][0]
            self.assertEqual(row["verdict"], "NOT_COMPARABLE")
            self.assertEqual(row["ratio_colmat_over_ref"], "")
            self.assertIn("1 NOT_COMPARABLE", out_md.read_text())

    def test_summarize_refuses_mixed_placement(self):
        with tempfile.TemporaryDirectory() as td:
            cells_dir = pathlib.Path(td)
            # A pre-p62.5 cell (no placement) beside an allocated one.
            self._write_cell(cells_dir, "A-f64-n32-1t", "", "A", "f64", 32)
            self._write_cell(cells_dir, "A-f64-n64-1t", "allocated", "A", "f64", 64)
            out_tsv = cells_dir / "summary.tsv"
            with self.assertRaisesRegex(SystemExit, "mixed placement"):
                svd_thin_271.summarize_cells(cells_dir, ROOT, out_tsv=out_tsv)
            self.assertFalse(out_tsv.exists())

    def test_committed_svd_thin_271_records_validate_fail_closed(self):
        cells_dir = ROOT / "docs/svd-thin-271/cells"
        self.assertTrue(cells_dir.is_dir())
        res = svd_thin_271.summarize_cells(cells_dir, ROOT)
        self.assertEqual(res["total_expected"], 20)
        self.assertEqual(res["recorded"], 20)
        self.assertEqual(res["missing_cells"], [])
        self.assertEqual(res["guard_fails"], [])
        for row in res["rows"]:
            self.assertEqual(row["colmat_sha"], svd_thin_271.TARGET_COLMAT_SHA)
            self.assertEqual(row["governor"], "performance")
            self.assertEqual(row["boost"], "0")
            self.assertEqual(row["nproc"], "16")
            self.assertEqual(row["guard_ok"], "True")
            self.assertGreaterEqual(float(row["mhz_min"]), 2850.0)


if __name__ == "__main__":
    unittest.main()

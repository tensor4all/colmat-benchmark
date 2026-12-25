"""Contract tests for tensor4all/colmat-rs#82 QR re-baseline runner and evo2 submitter."""
import csv
import os
import pathlib
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import qr_rebaseline_82  # noqa: E402
from p100 import measure as p100_measure  # noqa: E402


class QrRebaseline82Test(unittest.TestCase):
    def test_cell_grid_covers_1_4_8_threads_mkl_f64_f(self):
        grid = qr_rebaseline_82.build_cell_grid()
        self.assertEqual([c.threads for c in grid], [1, 4, 8])
        self.assertEqual(
            [c.cell_id for c in grid],
            [
                "qr-4096x256-f64-f-1t",
                "qr-4096x256-f64-f-4t",
                "qr-4096x256-f64-f-8t",
            ],
        )
        for c in grid:
            self.assertEqual(c.shape, "4096x256")
            self.assertEqual(c.dtype, "f64")
            self.assertEqual(c.order, "f")
            self.assertEqual(c.vendor, "mkl")
            self.assertEqual(c.families, ("qr_factor", "qr"))
            self.assertEqual(c.rows, ("colmat", "faer", "lapack-mkl"))

    def test_dry_run_plan_and_sbatch_syntax(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/qr_rebaseline_82.py"), "plan", "--dry-run"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 4)  # header + 3 thread cells
        self.assertIn("dry-run OK: campaign=qr-rebaseline-82", proc.stderr)
        self.assertIn(qr_rebaseline_82.TARGET_COLMAT_SHA, proc.stderr)

        for script in ("scripts/evo2/qr_rebaseline_82.sbatch", "scripts/evo2/submit_qr_rebaseline_82.sh"):
            chk = subprocess.run(["bash", "-n", str(ROOT / script)], capture_output=True, text=True)
            self.assertEqual(chk.returncode, 0, f"{script}: {chk.stderr}")

        sbatch_text = (ROOT / "scripts/evo2/qr_rebaseline_82.sbatch").read_text()
        self.assertIn("#SBATCH -p perf", sbatch_text)
        self.assertIn("#SBATCH --exclusive", sbatch_text)
        self.assertIn("#SBATCH -c 16", sbatch_text)
        self.assertIn("#SBATCH -t 00:30:00", sbatch_text)

    def test_clean_measurement_env_strips_vendor_thread_vars(self):
        dirty = {
            "PATH": "/usr/bin",
            "OMP_NUM_THREADS": "16",
            "MKL_NUM_THREADS": "16",
            "MKL_DYNAMIC": "TRUE",
            "RAYON_NUM_THREADS": "8",
            "KEEP_ME": "1",
        }
        cleaned = qr_rebaseline_82.clean_measurement_env(dirty, ROOT, {"FBENCH_ORDER": "f"})
        self.assertNotIn("OMP_NUM_THREADS", cleaned)
        self.assertNotIn("MKL_NUM_THREADS", cleaned)
        self.assertNotIn("MKL_DYNAMIC", cleaned)
        self.assertNotIn("RAYON_NUM_THREADS", cleaned)
        self.assertEqual(cleaned["KEEP_ME"], "1")
        self.assertEqual(cleaned["FBENCH_ORDER"], "f")

    def test_idle_2000mhz_filtered_and_2850mhz_threshold_enforced(self):
        # Simulate scaling_cur_freq with idle 2_000_000 kHz samples alongside active ~2_970_000 kHz
        seq = iter([
            {"8": 2_000_000},
            {"8": 2_970_000},
            {"8": 2_980_000},
            {"8": 2_000_000},
        ])
        fs = p100_measure.FreqSampler([8], source="scaling_cur_freq", reader=lambda cpus: next(seq))
        fs.begin_attempt()
        for _ in range(4):
            fs.sample_once()
        fs.end_attempt()
        fs.accept_attempt()
        stats = fs.stats()
        self.assertEqual(stats["idle_samples"], 2)
        self.assertEqual(stats["active_samples"], 2)
        self.assertEqual(stats["freq_threshold_khz"], 2_850_000)
        self.assertEqual(stats["freq_verdict"], "PASS")
        self.assertEqual(stats["mhz_min"], 2970.0)

        good_power = {"governor": "performance", "boost": "0", "scaling_max_freq_khz": "3000000"}
        ok, reasons = qr_rebaseline_82.evaluate_power_and_freq_guard(good_power, good_power, stats)
        self.assertTrue(ok, reasons)

        # Active sample below 2850 MHz -> FAIL
        low_stats = {**stats, "freq_verdict": "FAIL", "mhz_min": 2700.0}
        ok, reasons = qr_rebaseline_82.evaluate_power_and_freq_guard(good_power, good_power, low_stats)
        self.assertFalse(ok)
        self.assertTrue(any("2850" in r or "freq_verdict" in r for r in reasons))

        # Only idle 2000 MHz samples -> UNMEASURED -> FAIL
        idle_only = {**stats, "freq_verdict": "UNMEASURED", "active_samples": 0, "mhz_min": None}
        ok, _ = qr_rebaseline_82.evaluate_power_and_freq_guard(good_power, good_power, idle_only)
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
                    "bash", str(ROOT / "scripts/evo2/submit_qr_rebaseline_82.sh"),
                    "--work-dir", str(work),
                    "--dry-run",
                ],
                env={
                    "PATH": str(no_scontrol_bin),
                    "SBATCH_BIN": str(fake_sbatch),
                    "EVO2_PYTHON": sys.executable,
                    "QR82_SKIP_TOOLKIT_CHECK": "1",
                },
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(no_limit.returncode, 0)
            self.assertIn("--partition-time-limit", no_limit.stderr)
            self.assertFalse(log_file.exists())

            proc = subprocess.run(
                [
                    "bash", str(ROOT / "scripts/evo2/submit_qr_rebaseline_82.sh"),
                    "--work-dir", str(work),
                    "--partition-time-limit", "00:30:00",
                    "--all",
                    "--allow-batch",
                    "--dry-run",
                ],
                env={
                    **os.environ,
                    "SBATCH_BIN": str(fake_sbatch),
                    "EVO2_PYTHON": sys.executable,
                    "QR82_SKIP_TOOLKIT_CHECK": "1",
                },
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            calls = log_file.read_text().splitlines()
            self.assertEqual(len(calls), 4)  # 1 build-verify + 3 thread cells
            self.assertTrue(all("--test-only" in c for c in calls))

    def test_summarize_outputs_colmat_sha_first_and_all_threads(self):
        with tempfile.TemporaryDirectory() as td:
            td_p = pathlib.Path(td)
            cells_dir = td_p / "cells"
            cells_dir.mkdir()
            for idx, t in enumerate((1, 4, 8), start=1):
                cid = f"qr-4096x256-f64-f-{t}t"
                base = {
                    "colmat_sha": qr_rebaseline_82.TARGET_COLMAT_SHA,
                    "upstream_faer_sha": "0" * 40,
                    "harness_sha": "1" * 40,
                    "campaign": qr_rebaseline_82.CAMPAIGN_ID,
                    "cell_id": cid,
                    "slurm_job_id": str(1400 + idx),
                    "host": "EVO-X2",
                    "profile": qr_rebaseline_82.DEFAULT_PROFILE,
                    "nproc": "16",
                    "governor": "performance",
                    "boost": "0",
                    "scaling_max_freq_khz": "3000000",
                    "cpus_measured": "8" if t == 1 else f"0-{t-1}",
                    "cpus_observer": "0-7" if t == 1 else "8-15",
                    "vendor": "mkl",
                    "dtype": "f64",
                    "order": "f",
                    "m": "4096",
                    "n": "256",
                    "threads": str(t),
                    "aa_repeat": "1",
                    "prime_ms": "250",
                    "reps": "5",
                    "statistic": "median",
                    "mhz_min": "2950.0",
                    "mhz_median": "2975.0",
                    "mhz_max": "2990.0",
                    "freq_threshold_khz": "2850000",
                    "freq_source": "scaling_cur_freq",
                    "active_samples": "25",
                    "idle_samples": "1",
                    "freq_verdict": "PASS",
                    "status": "ok",
                    "note": "",
                }
                with (cells_dir / f"{cid}.tsv").open("w", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=qr_rebaseline_82.TSV_COLUMNS, delimiter="\t")
                    w.writeheader()
                    for fam in ("qr_factor", "qr"):
                        w.writerow({**base, "family": fam, "backend": "colmat", "time_ms": str(10.0 / t)})
                        w.writerow({**base, "family": fam, "backend": "faer", "time_ms": str(14.0 / t)})
                        w.writerow({**base, "family": fam, "backend": "lapack-mkl", "time_ms": str(11.0 / t)})
                        if fam == "qr":
                            w.writerow({
                                **base, "family": fam, "backend": "colmat",
                                "time_ms": str(10.5 / t), "note": "api-inclusive",
                            })

            out_tsv = td_p / "summary.tsv"
            out_md = td_p / "README.md"
            res = qr_rebaseline_82.summarize_cells(cells_dir, out_tsv=out_tsv, out_md=out_md)
            self.assertEqual(res["recorded_cells"], 3)
            self.assertEqual(res["missing_cells"], [])
            self.assertEqual(res["guard_fails"], [])
            self.assertEqual(len(res["rows"]), 6)  # 3 threads x 2 families
            self.assertEqual(list(res["rows"][0].keys())[0], "colmat_sha")
            md = out_md.read_text()
            self.assertIn(qr_rebaseline_82.TARGET_COLMAT_SHA, md)
            self.assertIn("EVO-X2", md)
            self.assertIn("2850000", md)

            # An allocated sample among the pre-p62.5 (declared) rows of one cell is refused.
            path = cells_dir / "qr-4096x256-f64-f-1t.tsv"
            with path.open(newline="") as f:
                rows = list(csv.DictReader(f, delimiter="\t"))
            rows[0]["placement"] = "allocated"
            with path.open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=qr_rebaseline_82.TSV_COLUMNS, delimiter="\t")
                w.writeheader()
                w.writerows(rows)
            with self.assertRaisesRegex(SystemExit, "mixed placement"):
                qr_rebaseline_82.summarize_cells(cells_dir)


if __name__ == "__main__":
    unittest.main()

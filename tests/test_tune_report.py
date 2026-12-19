import contextlib
import csv
import io
import json
import pathlib
import shutil
import statistics
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import tune_report  # noqa: E402


class TestTuneReport(unittest.TestCase):
    def test_flat_selection_uses_candidate_median_and_retains_all_passes(self):
        cell = {"status": "flat", "candidates": {
            "team-1": {"median_ns": 110, "set_values_ns": [90, 130]},
            "team-2": {"median_ns": 105, "set_values_ns": [100, 110]},
        }}
        winner, evidence = tune_report.select_flat(cell, [2850000, 2900000])
        self.assertEqual(winner, "team-2")
        self.assertEqual([(r["set_ns"], r["active_min_khz"]) for r in evidence],
                         [(90, 2850000), (130, 2900000), (100, 2850000), (110, 2900000)])
        with self.assertRaises(ValueError):
            tune_report.select_flat(cell, [2850000])

    def test_committed_tuning_page_matches_its_evidence(self):
        for date in ("2026-12-16", "2026-12-18", "2026-12-19"):
            page_dir = ROOT / "data/tuning/gemm-f64" / date
            with self.subTest(date=date), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(tune_report.main([str(page_dir), "--check"]), 0)

    def test_active_measurement_rows_start_with_job_manifest_revision(self):
        source = ROOT / "data/tuning/gemm-f64/2026-12-19/jobs"
        with tempfile.TemporaryDirectory() as tmp:
            page = pathlib.Path(tmp)
            for job in ("343", "366"):
                shutil.copytree(source / job, page / "jobs" / job)
            manifest_path = page / "jobs/366/manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["revisions"]["colmat"]["commit"] = "a" * 40
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            self.assert_active_measurement_revisions(page)

    def assert_active_measurement_revisions(self, page):
        cells, passes, jobs = tune_report.collect(page)
        for columns, rows, table in (
            (tune_report.ACTIVE_CELL_COLUMNS, cells, tune_report._cell_table),
            (tune_report.ACTIVE_PASS_COLUMNS, passes, tune_report._pass_table),
        ):
            self.assertIn("host_logical_cpus", columns)
            self.assertNotIn("nproc", columns)
            fixtures = [next(row for row in rows if row["job"] == job) for job in ("343", "366")]
            header, *records = csv.reader(io.StringIO(tune_report._csv_text(columns, fixtures)))
            self.assertEqual(header[:2], ["rev", "job"])
            lines = table(fixtures, active=True).splitlines()
            self.assertTrue(lines[0].startswith("| rev | Job |"))
            self.assertIn("| Host logical CPUs |", lines[0])
            self.assertNotIn("| nproc |", lines[0])
            for record, line in zip(records, lines[2:], strict=True):
                rev, job = record[:2]
                manifest = json.loads((page / "jobs" / job / "manifest.json").read_text(encoding="utf-8"))
                self.assertRegex(rev, r"\A[0-9a-fA-F]{40}\Z")
                self.assertEqual(rev, manifest["revisions"]["colmat"]["commit"])
                self.assertTrue(line.startswith(f"| `{rev}` | `{job}` |"))
        job_fixtures = [next(row for row in jobs if row["job"] == job) for job in ("343", "366")]
        job_lines = tune_report._jobs_table(job_fixtures, active=True).splitlines()
        self.assertTrue(job_lines[0].startswith("| rev | Job |"))
        self.assertIn("| Host logical CPUs |", job_lines[0])
        self.assertNotIn("| nproc |", job_lines[0])
        for row, line in zip(job_fixtures, job_lines[2:], strict=True):
            manifest = json.loads((page / "jobs" / row["job"] / "manifest.json").read_text(encoding="utf-8"))
            rev = manifest["revisions"]["colmat"]["commit"]
            self.assertEqual(row["rev"], rev)
            self.assertEqual(row["host_logical_cpus"], manifest["host"]["logical_cpus"])
            self.assertTrue(line.startswith(f"| `{rev}` | `{row['job']}` |"))

    def test_legacy_measurement_rows_start_with_job_manifest_revision(self):
        page = ROOT / "data/tuning/gemm-f64/2026-12-16"
        cells, passes, jobs = tune_report.collect(page, legacy_floor=True)
        for name, rows, table in (
            ("cells.csv", cells, tune_report._cell_table),
            ("passes.csv", passes, tune_report._pass_table),
        ):
            with (page / name).open(newline="", encoding="utf-8") as f:
                header, *records = csv.reader(f)
            self.assertEqual(header[:2], ["rev", "job"])
            for record, line, row in zip(records, table(rows).splitlines()[2:], rows, strict=True):
                job = row["job"]
                manifest = json.loads((page / "jobs" / job / "manifest.json").read_text(encoding="utf-8"))
                rev = manifest["revisions"]["colmat"]["commit"]
                self.assertEqual(record[:2], [rev, job])
                self.assertTrue(line.startswith(f"| `{rev}` | `{job}` |"))
        job_lines = tune_report._jobs_table(jobs).splitlines()
        self.assertTrue(job_lines[0].startswith("| rev | Job |"))
        for row, line in zip(jobs, job_lines[2:], strict=True):
            manifest = json.loads((page / "jobs" / row["job"] / "manifest.json").read_text(encoding="utf-8"))
            rev = manifest["revisions"]["colmat"]["commit"]
            self.assertEqual(row["rev"], rev)
            self.assertTrue(line.startswith(f"| `{rev}` | `{row['job']}` |"))
        report = (page / "REPORT.md").read_text(encoding="utf-8")
        job154_rows = [line for line in report.splitlines() if "| `154` |" in line]
        self.assertEqual(len(job154_rows), 11)
        for line in job154_rows:
            self.assertRegex(line, r"\A\| `[0-9a-fA-F]{40}` \| `154` \|")

    def test_active_floor_verdict_labels_host_logical_cpus_not_nproc(self):
        page = ROOT / "data/tuning/gemm-f64/2026-12-19"
        cells, passes, jobs = tune_report.collect(page)
        verdict = tune_report._active_floor_verdict(cells, passes, jobs)
        self.assertIn("`host_logical_cpus`", verdict)
        self.assertNotIn("nproc", verdict)

    def test_generation_requires_resolvable_revision(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = pathlib.Path(tmp)
            job = page / "jobs" / "123"
            job.mkdir(parents=True)
            report = page / "REPORT.md"
            manifest_path = job / "manifest.json"
            for marker in ("", tune_report.LEGACY_FLOOR):
                report.write_text(marker, encoding="utf-8")
                for manifest in (None, "{", "[]", "{}", '{"revisions":{"colmat":{"commit":"abc123"}}}'):
                    with self.subTest(legacy=bool(marker), manifest=manifest):
                        if manifest is None:
                            manifest_path.unlink(missing_ok=True)
                        else:
                            manifest_path.write_text(manifest, encoding="utf-8")
                        with self.assertRaisesRegex(SystemExit, r"job 123: .*rev"):
                            tune_report.main([str(page), "--write"])
                        self.assertFalse((page / "cells.csv").exists())
                        self.assertFalse((page / "passes.csv").exists())
                        self.assertEqual(report.read_text(encoding="utf-8"), marker)

    def test_generated_cell_uses_flat_selection_and_pass_evidence(self):
        page = ROOT / "data/tuning/gemm-f64/2026-12-16"
        cells, passes, _ = tune_report.collect(page)
        cell = next(row for row in cells if row["status"] == "flat")
        evidence = json.loads(cell["retained_samples"])
        self.assertEqual(cell["selection"], "fastest_of_flat")
        self.assertEqual(cell["winner"], min(
            {item["candidate"] for item in evidence},
            key=lambda name: (statistics.median(
                item["set_ns"] for item in evidence if item["candidate"] == name), name),
        ))
        by_rep = {row["rep"]: row["active_min_freq_khz"] for row in passes
                  if row["job"] == cell["job"] and row["width"] == cell["pass_width"]}
        self.assertTrue(by_rep)
        for item in evidence:
            self.assertEqual(item["active_min_khz"], by_rep[item["rep"]])
        self.assertIn(f"{evidence[0]['candidate']}/r0:", tune_report._cell_table([cell]))

    def test_placement_flags_distinguish_measured_mismatch_and_observer_overlap(self):
        manifest = {
            "cpu_sets": {"1": {"measured": "8", "observer": "0-7"}},
            "observed_affinity": {"1": {"observed_cpus": "0"}},
        }
        declared = manifest["cpu_sets"]["1"]
        for measured, observer, flag in (
            ("8", "0-7", "outside-measured, observer-overlap"),
            ("8", "1-7", "outside-measured"),
            ("0-1", "0-7", "observer-overlap"),
            ("0-1", "2-7", ""),
        ):
            with self.subTest(measured=measured, observer=observer):
                declared.update(measured=measured, observer=observer)
                self.assertEqual(tune_report._placement(manifest, "1")["placement_flag"], flag)

    def test_floor_verdict_uses_samples_and_recorded_settings(self):
        with tempfile.TemporaryDirectory() as tmp:
            sidecar = pathlib.Path(tmp) / "freq-8T-rep0.csv"
            sidecar.write_text(
                "freq_khz,temp_max_c\n2000000,30\n2000000,30\n2449600,30\n2600000,30\n",
                encoding="utf-8",
            )
            _, below = tune_report._freq_stats(sidecar, 2600000)
        verdict = tune_report._floor_verdict([{
            "job": "1", "floor": "FAIL", "min_freq_floor_khz": 2600000,
            "interval_s": 0.1, "below_floor_values": below,
        }])
        self.assertIn("2 at `2,000,000` kHz, 1 at `2,449,600` kHz.", verdict)
        self.assertIn("`min_freq_khz=2,600,000` kHz at `interval_s: 0.1`", verdict)

    def test_frequency_is_presented_per_pass_not_per_cell(self):
        page_dir = ROOT / "data/tuning/gemm-f64/2026-12-16"
        with (page_dir / "cells.csv").open(encoding="utf-8") as handle:
            header = handle.readline().strip().split(",")
        self.assertNotIn("freq_khz_min", header)
        self.assertNotIn("temp_max_c", header)
        with (page_dir / "passes.csv").open(encoding="utf-8") as handle:
            header = handle.readline().strip().split(",")
        for column in ("width", "rep", "file", "min_freq_khz", "median_freq_khz", "mean_freq_khz", "temp_max_c"):
            self.assertIn(column, header)


if __name__ == "__main__":
    unittest.main()

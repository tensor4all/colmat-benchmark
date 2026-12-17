import contextlib
import io
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import tune_report  # noqa: E402


class TestTuneReport(unittest.TestCase):
    def test_committed_tuning_page_matches_its_evidence(self):
        page_dir = ROOT / "data/tuning/gemm-f64/2026-12-16"
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(tune_report.main([str(page_dir), "--check"]), 0)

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

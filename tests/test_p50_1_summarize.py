"""Unit tests for scripts/p50_1/summarize.py."""
import importlib.util
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("p50_1_summarize", ROOT / "scripts/p50_1/summarize.py")
summarize = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(summarize)


class P501SummarizeTest(unittest.TestCase):
    def test_pairs_unblocked_blocked_auto_and_keeps_mhz(self):
        rows = [
            {
                "dtype": "f64", "order": "f", "m": "48", "n": "48", "threads_req": "1",
                "cpus": "8", "nproc": "16", "repo_rev": "abc123", "governor": "performance",
                "boost": "0", "freq_source": "scaling_cur_freq", "mhz_min": "2960.0",
                "mhz_median": "2975.0", "mhz_max": "2980.0", "freq_verdict": "PASS",
                "status": "ok", "note": "unblocked", "median_ms": "0.020",
            },
            {
                "dtype": "f64", "order": "f", "m": "48", "n": "48", "threads_req": "1",
                "cpus": "8", "nproc": "16", "repo_rev": "abc123", "governor": "performance",
                "boost": "0", "freq_source": "scaling_cur_freq", "mhz_min": "2965.0",
                "mhz_median": "2976.0", "mhz_max": "2981.0", "freq_verdict": "PASS",
                "status": "ok", "note": "unblocked", "median_ms": "0.021",
            },
            {
                "dtype": "f64", "order": "f", "m": "48", "n": "48", "threads_req": "1",
                "cpus": "8", "nproc": "16", "repo_rev": "abc123", "governor": "performance",
                "boost": "0", "freq_source": "scaling_cur_freq", "mhz_min": "2960.0",
                "mhz_median": "2975.0", "mhz_max": "2980.0", "freq_verdict": "PASS",
                "status": "ok", "note": "blocked", "median_ms": "0.025",
            },
            {
                "dtype": "f64", "order": "f", "m": "48", "n": "48", "threads_req": "1",
                "cpus": "8", "nproc": "16", "repo_rev": "abc123", "governor": "performance",
                "boost": "0", "freq_source": "scaling_cur_freq", "mhz_min": "2965.0",
                "mhz_median": "2976.0", "mhz_max": "2981.0", "freq_verdict": "PASS",
                "status": "ok", "note": "blocked", "median_ms": "0.026",
            },
            {
                "dtype": "f64", "order": "f", "m": "48", "n": "48", "threads_req": "1",
                "cpus": "8", "nproc": "16", "repo_rev": "abc123", "governor": "performance",
                "boost": "0", "freq_source": "scaling_cur_freq", "mhz_min": "2960.0",
                "mhz_median": "2975.0", "mhz_max": "2980.0", "freq_verdict": "PASS",
                "status": "ok", "note": "auto", "median_ms": "0.0205",
            },
        ]
        summary = summarize.summarize_grid(rows)
        self.assertEqual(len(summary), 1)
        cell = summary[0]
        self.assertEqual(cell["min_mn"], 48)
        self.assertEqual(cell["winner"], "unblocked")
        self.assertAlmostEqual(cell["mhz_min"], 2960.0)
        self.assertEqual(cell["freq_verdict"], "PASS")
        md = summarize.render_markdown_table(summary)
        self.assertIn("| 48 | 48 | 48 | 1 | 8 |", md)
        self.assertIn("2960.0/2975.0", md)

    def test_cli_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = pathlib.Path(tmp)
            inp = t / "rows.csv"
            inp.write_text(
                "dtype,order,m,n,threads_req,cpus,nproc,repo_rev,governor,boost,"
                "freq_source,mhz_min,mhz_median,mhz_max,freq_verdict,status,note,median_ms\n"
                "c64,f,64,64,16,0-15,16,abc,performance,0,scaling_cur_freq,2950,2970,2980,PASS,ok,unblocked,0.50\n"
                "c64,f,64,64,16,0-15,16,abc,performance,0,scaling_cur_freq,2950,2970,2980,PASS,ok,blocked,0.20\n"
                "c64,f,64,64,16,0-15,16,abc,performance,0,scaling_cur_freq,2950,2970,2980,PASS,ok,auto,0.20\n"
            )
            rc = summarize.main(["--input", str(inp), "--csv-out", str(t / "out.csv"), "--md-out", str(t / "out.md")])
            self.assertEqual(rc, 0)
            self.assertIn("blocked", (t / "out.csv").read_text())
            self.assertIn("| 64 | 64 | 64 | 16 | 0-15 |", (t / "out.md").read_text())


if __name__ == "__main__":
    unittest.main()

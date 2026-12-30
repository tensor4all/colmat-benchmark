"""Contract tests for suite `gemm-nano-gate-438` (colmat-rs#438)."""
import csv
from decimal import Decimal
import json
import pathlib
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import types
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import gemm_nano_gate_438  # noqa: E402


class GemmNanoGate438SuiteTest(unittest.TestCase):
    def setUp(self):
        self.suite = yaml.safe_load(
            (ROOT / "benchmarks/suites/gemm-nano-gate-438.yaml").read_text(encoding="utf-8")
        )

    def test_suite_declares_expected_id_grid_and_populations(self):
        self.assertEqual(self.suite["id"], "gemm-nano-gate-438")
        self.assertEqual(self.suite["required_profiles"], [])
        self.assertIn("evo2-zen5-16c-smt-off", self.suite["optional_profiles"])
        self.assertEqual(self.suite["family_groups"], {"gemm": ["gemm"]})

        run = self.suite["runs"][0]
        self.assertEqual(run["threads"], [1])
        self.assertEqual(run["dtypes"], ["f64"])
        self.assertEqual(run["order"], ["f"])
        self.assertEqual(run["engines"], ["colmat", "faer", "lapack-openblas"])

        pops = {p["regime"]: p["n"] for p in run["populations"]}
        self.assertEqual(pops["gemm-nano-gate-a"], ["256x2x2", "1024x2x2", "1025x2x2", "4096x2x2"])
        self.assertEqual(
            pops["gemm-nano-gate-b"],
            ["256x2x3", "682x2x3", "683x2x3", "1024x2x3", "1025x2x3", "4096x2x3"],
        )

    def test_cell_grid_and_gate_boundaries(self):
        grid = gemm_nano_gate_438.build_cell_grid()
        self.assertEqual(len(grid), 10)
        by_id = {c.cell_id: c for c in grid}
        self.assertEqual(by_id["A-f64-1024x2x2-1t"].expected_gate, "nano_gemm")
        self.assertEqual(by_id["A-f64-1025x2x2-1t"].expected_gate, "general")
        self.assertEqual(by_id["B-f64-682x2x3-1t"].expected_gate, "nano_gemm")
        self.assertEqual(by_id["B-f64-683x2x3-1t"].expected_gate, "general")

    def test_colmat_sha_is_first_column(self):
        self.assertEqual(gemm_nano_gate_438.TSV_COLUMNS[0], "colmat_sha")
        self.assertEqual(gemm_nano_gate_438.SUMMARY_COLUMNS[0], "colmat_sha")

    def test_dry_run_plan_and_sbatch_syntax(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/gemm_nano_gate_438.py"), "plan", "--dry-run"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 11)  # header + 10 cells
        self.assertIn("dry-run OK: suite=gemm-nano-gate-438", proc.stderr)
        self.assertIn(gemm_nano_gate_438.TARGET_COLMAT_SHA, proc.stderr)

        for script in ("scripts/evo2/gemm_nano_gate_438.sbatch", "scripts/evo2/submit_gemm_nano_gate_438.sh"):
            chk = subprocess.run(["bash", "-n", str(ROOT / script)], capture_output=True, text=True)
            self.assertEqual(chk.returncode, 0, f"{script}: {chk.stderr}")

        sbatch_text = (ROOT / "scripts/evo2/gemm_nano_gate_438.sbatch").read_text(encoding="utf-8")
        self.assertIn("#SBATCH -p perf", sbatch_text)
        self.assertIn("#SBATCH --exclusive", sbatch_text)
        self.assertIn("#SBATCH -c 16", sbatch_text)
        self.assertIn("#SBATCH -t 00:30:00", sbatch_text)
        self.assertIn("CARGO_BUILD_JOBS=4", sbatch_text)
        self.assertIn("OMP_NUM_THREADS=4", sbatch_text)
        self.assertIn('evo2_check_power_state "$host_root" "before"', sbatch_text)
        self.assertIn('evo2_check_power_state "$host_root" "after"', sbatch_text)

    def test_governor_boost_and_idle_freq_guards_fail_closed(self):
        good_power = {"governor": "performance", "boost": "0", "scaling_max_freq_khz": "3000000"}
        good_freq = {"freq_verdict": "PASS", "mhz_min": 2970.0, "active_samples": 15}
        ok, reasons = gemm_nano_gate_438.evaluate_power_and_freq_guard(good_power, good_power, good_freq)
        self.assertTrue(ok, reasons)

        bad_boost = {**good_power, "boost": "1"}
        ok, reasons = gemm_nano_gate_438.evaluate_power_and_freq_guard(bad_boost, good_power, good_freq)
        self.assertFalse(ok)
        self.assertTrue(any("boost_before" in r for r in reasons))

        idle_freq = {"freq_verdict": "FAIL", "mhz_min": 2000.0, "active_samples": 10}
        ok, reasons = gemm_nano_gate_438.evaluate_power_and_freq_guard(good_power, good_power, idle_freq)
        self.assertFalse(ok)
        self.assertTrue(any("idle minimum" in r or "freq_verdict" in r for r in reasons))

        empty_freq = {"freq_verdict": "UNMEASURED", "mhz_min": None, "active_samples": 0}
        ok, reasons = gemm_nano_gate_438.evaluate_power_and_freq_guard(good_power, good_power, empty_freq)
        self.assertFalse(ok)

    def test_submit_helper_dry_run_with_fake_sbatch_and_slot_refusal(self):
        with tempfile.TemporaryDirectory() as td:
            td_p = pathlib.Path(td)
            fake_sbatch = td_p / "sbatch"
            log_file = td_p / "sbatch.calls"
            fake_sbatch.write_text(
                f"#!/usr/bin/env bash\nprintf '%s\\n' \"$*\" >> {log_file}\nexit 0\n",
                encoding="utf-8",
            )
            fake_sbatch.chmod(0o755)
            work = td_p / "work"
            fake_bad_py = td_p / "bad_python"
            fake_bad_py.write_text("#!/usr/bin/env bash\nexit 1\n", encoding="utf-8")
            fake_bad_py.chmod(0o755)
            bad_py_proc = subprocess.run(
                [
                    "bash", str(ROOT / "scripts/evo2/submit_gemm_nano_gate_438.sh"),
                    "--work-dir", str(work),
                    "--python", str(fake_bad_py),
                    "--dry-run",
                ],
                env={"PATH": "/usr/bin:/bin", "SBATCH_BIN": str(fake_sbatch)},
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(bad_py_proc.returncode, 8, bad_py_proc.stdout + bad_py_proc.stderr)
            self.assertFalse(log_file.exists())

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
                    "bash", str(ROOT / "scripts/evo2/submit_gemm_nano_gate_438.sh"),
                    "--work-dir", str(work),
                    "--dry-run",
                ],
                env={"PATH": str(no_scontrol_bin), "SBATCH_BIN": str(fake_sbatch), "NANO438_SKIP_TOOLKIT_CHECK": "1"},
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(no_limit.returncode, 0)
            self.assertIn("--partition-time-limit", no_limit.stderr)
            self.assertFalse(log_file.exists())

            proc = subprocess.run(
                [
                    "bash", str(ROOT / "scripts/evo2/submit_gemm_nano_gate_438.sh"),
                    "--work-dir", str(work),
                    "--partition-time-limit", "00:30:00",
                    "--all",
                    "--allow-batch",
                    "--dry-run",
                ],
                env={"PATH": str(no_scontrol_bin), "SBATCH_BIN": str(fake_sbatch), "NANO438_SKIP_TOOLKIT_CHECK": "1"},
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            calls = log_file.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(calls), 11)  # 1 build-verify + 10 cells
            self.assertTrue(all("--test-only" in c for c in calls))

            bad = subprocess.run(
                [
                    "bash", str(ROOT / "scripts/evo2/submit_gemm_nano_gate_438.sh"),
                    "--work-dir", str(td_p / "projects/workers/evo-w1/out"),
                    "--dry-run",
                ],
                env={"PATH": "/usr/bin:/bin", "SBATCH_BIN": str(fake_sbatch), "NANO438_SKIP_TOOLKIT_CHECK": "1"},
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(bad.returncode, 2)

    def test_read_affinity_sidecar_handles_observed_cpus_and_legacy_key(self):
        with tempfile.TemporaryDirectory() as td:
            td_p = pathlib.Path(td)
            csv1 = td_p / "a.csv"
            pathlib.Path(f"{csv1}.affinity").write_text(
                "observed_cpus: 8\ncpu_count: 1\nthreads: 1\nplacement: declared\n",
                encoding="utf-8",
            )
            self.assertEqual(gemm_nano_gate_438.read_affinity_sidecar(csv1), ("8", "declared"))

            csv2 = td_p / "b.csv"
            pathlib.Path(f"{csv2}.affinity").write_text(
                "Cpus_allowed_list: 8\nplacement: allocated\n",
                encoding="utf-8",
            )
            self.assertEqual(gemm_nano_gate_438.read_affinity_sidecar(csv2), ("8", "allocated"))

    def test_probe_s1_cells_file_format_and_summarize(self):
        with tempfile.TemporaryDirectory() as td:
            td_p = pathlib.Path(td)
            grid = gemm_nano_gate_438.build_cell_grid()
            cf = td_p / "cells.tsv"
            gemm_nano_gate_438.write_probe_s1_cells_file(grid[:2], cf)
            rows = [ln.split("\t") for ln in cf.read_text(encoding="utf-8").splitlines() if not ln.startswith("#")]
            self.assertEqual(len(rows), 2)
            # primitive, dtype, m, n, k, order, group, width
            self.assertEqual(rows[0], ["gemm", "f64", "256", "2", "2", "f", "gemm-nano-gate-a", "1"])

            cells_dir = td_p / "cells"
            cells_dir.mkdir()
            row_base = {
                "colmat_sha": gemm_nano_gate_438.TARGET_COLMAT_SHA,
                "suite": "gemm-nano-gate-438", "family_group": "A", "cell_id": "A-f64-256x2x2-1t",
                "slurm_job_id": "1234", "host": "EVO-X2", "profile": "evo2-zen5-16c-smt-off",
                "nproc": "16", "governor": "performance", "boost": "0",
                "scaling_max_freq_khz": "3000000", "cpus_measured": "8", "cpus_observer": "0-7",
                "cpus_affinity": "8", "placement": "declared",
                "upstream_faer_sha": "0" * 40, "harness_sha": "1" * 40, "colmat_next_sha": "2" * 40,
                "family": "gemm", "dtype": "f64", "order": "f",
                "m": "256", "k": "2", "n": "2", "volume": "1024",
                "expected_gate": "nano_gemm", "probe_s1_route": "nano_gemm",
                "probe_s1_routes_json": '{"nano_gemm":1}', "threads": "1",
                "aa_repeat": "1", "prime_ms": "250", "reps": "25", "statistic": "best",
                "mhz_min": "2975.0", "mhz_median": "2985.0", "mhz_max": "2995.0",
                "khz_min": "2975000", "khz_median": "2985000", "khz_max": "2995000",
                "freq_source": "scaling_cur_freq", "active_samples": "20", "idle_samples": "0",
                "freq_verdict": "PASS", "status": "ok", "note": "",
            }
            with (cells_dir / "A-f64-256x2x2-1t.tsv").open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=gemm_nano_gate_438.TSV_COLUMNS, delimiter="\t")
                w.writeheader()
                w.writerow({**row_base, "backend": "colmat", "time_ms": "0.000256", "ns_per_call": "256.000", "ns_per_row": "1.000000"})
                w.writerow({**row_base, "backend": "faer", "time_ms": "0.000256", "ns_per_call": "256.000", "ns_per_row": "1.000000"})
            res = gemm_nano_gate_438.summarize_cells(cells_dir, ROOT)
            self.assertEqual(res["recorded"], 1)
            self.assertEqual(res["guard_fails"], [])
            self.assertEqual(res["rows"][0]["colmat_sha"], gemm_nano_gate_438.TARGET_COLMAT_SHA)
            self.assertEqual(res["rows"][0]["probe_s1_route"], "nano_gemm")
            self.assertEqual(res["rows"][0]["khz_min"], "2975000")
            self.assertEqual(res["rows"][0]["khz_median"], "2985000")
            self.assertEqual(res["rows"][0]["khz_max"], "2995000")

    def test_archive_has_no_private_paths_and_emits_exact_khz_columns(self):
        archive = ROOT / "data/probes/p127.2-nano-gemm-438"
        self.assertTrue(archive.is_dir())
        private_re = re.compile("/" "home/|~" "/work/")
        for path in sorted(archive.rglob("*")):
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(
                private_re.search(text),
                f"private path found in {path.relative_to(ROOT)}",
            )
            if path.suffix == ".json":
                json.loads(text)

        self.assertIsNone(
            private_re.search(pathlib.Path(__file__).read_text(encoding="utf-8")),
            "private path found in test_gemm_nano_gate_438_suite.py",
        )

        tsv_files = [archive / "summary.tsv", *sorted((archive / "cells").glob("*.tsv"))]
        self.assertEqual(len(tsv_files), 11)
        for tsv in tsv_files:
            with tsv.open(newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f, delimiter="\t")
                fields = reader.fieldnames or []
                for col in ("mhz_min", "mhz_median", "mhz_max", "khz_min", "khz_median", "khz_max"):
                    self.assertIn(col, fields, f"{tsv.name} missing {col}")
                rows = list(reader)
                self.assertGreater(len(rows), 0)
                for row in rows:
                    for stat in ("min", "median", "max"):
                        expected_khz = Decimal(row[f"mhz_{stat}"]) * Decimal(1000)
                        self.assertEqual(
                            Decimal(row[f"khz_{stat}"]),
                            expected_khz,
                            f"{tsv.name}: khz_{stat} != mhz_{stat} * 1000",
                        )

    def test_index_links_probe_archive_while_keeping_missing_status(self):
        index_text = (ROOT / "result/INDEX.md").read_text(encoding="utf-8")
        expected_row = (
            "| `gemm-nano-gate-438` | `evo2-zen5-16c-smt-off` (optional) | `openblas` | - | - | - | - | "
            "missing (no published result; probe archive) | "
            "[data/probes/p127.2-nano-gemm-438/README.md](../data/probes/p127.2-nano-gemm-438/README.md) |"
        )
        self.assertIn(expected_row, index_text)

        # Verify scripts/gen_index.py's annotate_probe_archives produces the exact same row.
        raw_row = "| `gemm-nano-gate-438` | `evo2-zen5-16c-smt-off` (optional) | `openblas` | - | - | - | - | missing | - |\n"
        injected = False
        if "campaign_toolkit" not in sys.modules:
            try:
                import campaign_toolkit  # noqa: F401
            except ImportError:
                fake_pkg = types.ModuleType("campaign_toolkit")
                fake_gi = types.ModuleType("campaign_toolkit.gen_index")
                for attr in ("collect", "_row", "render", "render_history"):
                    setattr(fake_gi, attr, lambda *a, **kw: None)
                fake_pkg.gen_index = fake_gi
                sys.modules["campaign_toolkit"] = fake_pkg
                sys.modules["campaign_toolkit.gen_index"] = fake_gi
                injected = True
        try:
            import gen_index  # noqa: E402
            rendered = gen_index.annotate_probe_archives(raw_row, root=ROOT)
            self.assertEqual(rendered, expected_row + "\n")
        finally:
            if injected:
                sys.modules.pop("gen_index", None)
                sys.modules.pop("campaign_toolkit.gen_index", None)
                sys.modules.pop("campaign_toolkit", None)


if __name__ == "__main__":
    unittest.main()

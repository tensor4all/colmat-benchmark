"""Fixed-input tests for the p100 frequency sampler and verdict (no measurement host).

Pins the #300 review finding: zero active in-computation samples must never be PASS,
and prep/teardown/gap values must never enter the verdict. Also pins APERF/MPERF
effective-frequency sampling, profile-driven 1T core placement, and below-floor
records that keep samples/min/median and do not abort the job.
"""
import collections
import csv
import importlib.util
import json
import pathlib
import statistics
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

_spec = importlib.util.spec_from_file_location("p100_measure", ROOT / "scripts/p100/measure.py")
measure = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(measure)

FLOOR = measure.FREQ_THRESHOLD_KHZ
IDLE = measure.IDLE_FREQ_KHZ


def scaling_sampler(values):
    queue = collections.deque(values)
    return measure.FreqSampler(
        [0], source="scaling_cur_freq",
        reader=lambda cpus: {"0": queue.popleft()} if queue else {},
    )


def accepted_stats(sampler, samples):
    sampler.begin_attempt()
    for value in samples:
        sampler.sample_once()
    sampler.end_attempt()
    sampler.accept_attempt()
    return sampler.stats()


class P100ResumePlacementTest(unittest.TestCase):
    def test_pre_p625_cell_resumes_as_declared_without_rewriting_it(self):
        with tempfile.TemporaryDirectory() as td:
            store = measure.CellStore(pathlib.Path(td))
            store.save("fbench-t1-r1", {"freq_verdict": "PASS"}, [{"cell_id": "fbench-t1-r1"}])
            path = store.dir / "fbench-t1-r1.json"
            before = path.read_bytes()
            run, meta, rows = measure._cell_gate(store, "fbench-t1-r1", True)
            self.assertFalse(run)
            self.assertEqual(meta["placement"], "declared")
            self.assertEqual([r["placement"] for r in rows], ["declared"])
            manifest = json.loads(store.write_manifest().read_text())
            self.assertEqual(manifest["cells"]["fbench-t1-r1"]["placement"], "declared")
            self.assertEqual(path.read_bytes(), before)


class P100FrequencyVerdictTest(unittest.TestCase):
    def test_zero_active_samples_is_unmeasured_not_pass(self):
        # (a) Empty window and idle-only window are both unmeasured, never PASS.
        for values in ([], [IDLE, IDLE]):
            with self.subTest(values=values):
                sampler = scaling_sampler(values)
                stats = accepted_stats(sampler, values)
                self.assertEqual(stats["freq_verdict"], "UNMEASURED")
                self.assertNotEqual(stats["freq_verdict"], "PASS")
                self.assertFalse(stats["freq_floor_ok"])
                self.assertEqual(stats["active_samples"], 0)
                self.assertEqual(stats["freq_active_samples_khz"], [])
                self.assertIsNone(stats["mhz_min"])
                self.assertIsNone(stats["mhz_median"])

    def test_all_active_samples_at_or_above_floor_pass(self):
        # (b) Multiple active samples all >= floor -> PASS with min and median kept.
        values = [2_950_000, 2_990_000, 3_010_000]
        stats = accepted_stats(scaling_sampler(values), values)
        self.assertEqual(stats["freq_verdict"], "PASS")
        self.assertTrue(stats["freq_floor_ok"])
        self.assertEqual(stats["active_samples"], 3)
        self.assertEqual(stats["freq_active_samples_khz"], values)
        self.assertAlmostEqual(stats["mhz_min"], 2950.0)
        self.assertAlmostEqual(stats["mhz_median"], 2990.0)

    def test_partial_below_floor_records_fail_and_samples_without_aborting(self):
        # (c) One active sample below floor -> FAIL, samples/min/median recorded in the
        # per-cell and run manifest; the caller does not raise and --only-fail reruns it.
        values = [2_950_000, 2_400_000, 2_980_000]
        meta = accepted_stats(scaling_sampler(values), values)
        self.assertEqual(meta["freq_verdict"], "FAIL")
        self.assertFalse(meta["freq_floor_ok"])
        self.assertEqual(meta["active_samples"], 3)
        self.assertEqual(meta["freq_active_samples_khz"], values)
        self.assertAlmostEqual(meta["mhz_min"], 2400.0)
        self.assertAlmostEqual(meta["mhz_median"], 2950.0)

        with tempfile.TemporaryDirectory() as tmp:
            store = measure.CellStore(pathlib.Path(tmp))
            rows = [{"cell_id": "c1", **measure._cell_row_fields(meta)}]
            store.save("c1", meta, rows)
            manifest_path = store.write_manifest({"job": "test"})
            manifest = json.loads(manifest_path.read_text())
            cell = manifest["cells"]["c1"]
            self.assertEqual(cell["freq_verdict"], "FAIL")
            self.assertEqual(cell["freq_active_samples_khz"], values)
            self.assertAlmostEqual(cell["mhz_min"], 2400.0)
            self.assertAlmostEqual(cell["mhz_median"], 2950.0)
            saved = store.load("c1")
            self.assertEqual(saved["meta"]["freq_verdict"], "FAIL")
            self.assertEqual(saved["rows"][0]["freq_verdict"], "FAIL")
            self.assertAlmostEqual(saved["rows"][0]["mhz_min"], 2400.0)
            self.assertAlmostEqual(saved["rows"][0]["mhz_median"], 2950.0)
            should_run, _, _ = measure._cell_gate(store, "c1", only_fail=True)
            self.assertTrue(should_run)

    def test_fail_cell_does_not_abort_measurement_loop(self):
        # A below-floor cell must be recorded and the caller must continue to later cells.
        from types import SimpleNamespace
        from unittest import mock

        def meta(verdict, active):
            return {
                "freq_source": "scaling_cur_freq",
                "freq_tsc_khz": None,
                "freq_samples": len(active),
                "active_samples": len(active),
                "idle_samples": 0,
                "freq_threshold_khz": FLOOR,
                "freq_verdict": verdict,
                "freq_floor_ok": verdict == "PASS",
                "freq_active_samples_khz": active,
                "mhz_min": min(active) / 1000.0 or None,
                "mhz_median": statistics.median(active) / 1000.0 or None,
                "mhz_max": max(active) / 1000.0 or None,
                "wall_s": 0.1,
                "nproc": 1,
                "cpus": "8",
                "rc": 0,
            }

        def fake_build(harness, repo, upstream, out_dir, profile, vendor="openblas"):
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "build.env").write_text("FAER_FORK_REV=deadbeef\n")
            return out_dir / "fbench"

        timed_verdicts = ["FAIL", "PASS"]
        timed_calls = []

        def fake_run_guarded(cmd, cpus, log, *args, pinned_csv=None, **kwargs):
            if cmd[1] == "verify":
                return 0, meta("PASS", [2_950_000])
            verdict = timed_verdicts[len(timed_calls)]
            timed_calls.append(verdict)
            pinned_csv.write_text("metric,value\nx,1\n")
            return 0, meta(verdict, [2_400_000] if verdict == "FAIL" else [2_950_000])

        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "out"
            args = SimpleNamespace(
                harness=pathlib.Path(tmp) / "harness",
                repo=pathlib.Path(tmp) / "repo",
                upstream=pathlib.Path(tmp) / "upstream",
                out=str(out), profile="evo2-zen5-16c-smt-off",
                vendor="openblas", threads="1", cpus_override=None,
                families="gemm", shapes="16", dtypes="f64",
                rows="colmat", regime="p100", repeats=2, reps=1,
                prime_ms=0, resume=False, only_fail=False)
            with mock.patch.object(measure, "build_fbench", fake_build), \
                    mock.patch.object(measure, "run_guarded", fake_run_guarded):
                rc = measure.cmd_colmat_fbench(args)
            self.assertEqual(rc, 0)
            self.assertEqual(timed_calls, ["FAIL", "PASS"])
            with (out / "rows.csv").open(newline="") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual([r["freq_verdict"] for r in rows], ["FAIL", "PASS"])
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["cells"]["fbench-t1-r1"]["freq_verdict"], "FAIL")
            self.assertEqual(manifest["cells"]["fbench-t1-r2"]["freq_verdict"], "PASS")

    def test_prep_gap_and_teardown_low_values_are_not_judged(self):
        # (d) Low values before start, in a discarded attempt, between attempts and after
        # stop are excluded; only the accepted in-cell active samples decide PASS.
        values = collections.deque([
            1_200_000,  # prep before start
            2_400_000,  # rejected attempt
            1_500_000,  # gap between attempts
            2_950_000,  # accepted attempt
            2_990_000,  # accepted attempt
            1_300_000,  # teardown after stop
        ])
        sampler = measure.FreqSampler(
            [0], source="scaling_cur_freq",
            reader=lambda cpus: {"0": values.popleft()},
        )
        sampler.sample_once()  # outside any boundary
        sampler.begin_attempt()
        sampler.sample_once()
        sampler.end_attempt()
        sampler.discard_attempt()
        sampler.sample_once()  # gap
        sampler.begin_attempt()
        sampler.sample_once()
        sampler.sample_once()
        sampler.end_attempt()
        sampler.accept_attempt()
        sampler.sample_once()  # teardown
        stats = sampler.stats()
        self.assertEqual(stats["freq_verdict"], "PASS")
        self.assertEqual(stats["active_samples"], 2)
        self.assertEqual(stats["freq_active_samples_khz"], [2_950_000, 2_990_000])
        self.assertAlmostEqual(stats["mhz_min"], 2950.0)
        self.assertAlmostEqual(stats["mhz_median"], 2970.0)

    def test_aperf_mperf_effective_frequency_excludes_halted_intervals(self):
        # tsc=2 GHz; APERF/MPERF ratio 150/100 -> 3 GHz. Equal counters (dm=0) are
        # halted intervals and contribute no active sample.
        counters = collections.deque([
            (0, 0),        # baseline at boundary
            (150, 100),    # 3.0 GHz
            (300, 200),    # 3.0 GHz
            (300, 200),    # halted -> skipped
            (450, 300),    # 3.0 GHz
        ])
        sampler = measure.FreqSampler(
            [0], source="aperf_mperf", tsc_khz=2_000_000,
            reader=lambda cpus: {"0": counters.popleft()},
        )
        sampler.begin_attempt()
        for _ in range(4):
            sampler.sample_once()
        sampler.end_attempt()
        sampler.accept_attempt()
        stats = sampler.stats()
        self.assertEqual(stats["freq_source"], "aperf_mperf")
        self.assertEqual(stats["freq_verdict"], "PASS")
        self.assertEqual(stats["active_samples"], 3)
        self.assertEqual(stats["freq_active_samples_khz"], [3_000_000] * 3)

        # Halted-only APERF window is UNMEASURED, never PASS.
        idle_counters = collections.deque([(10, 10), (10, 10)])
        idle_sampler = measure.FreqSampler(
            [0], source="aperf_mperf", tsc_khz=2_000_000,
            reader=lambda cpus: {"0": idle_counters.popleft()},
        )
        idle_sampler.begin_attempt()
        idle_sampler.sample_once()
        idle_sampler.end_attempt()
        idle_sampler.accept_attempt()
        idle_stats = idle_sampler.stats()
        self.assertEqual(idle_stats["active_samples"], 0)
        self.assertEqual(idle_stats["freq_verdict"], "UNMEASURED")

        # Effective frequency below floor (ratio 120/100 * 2 GHz = 2.4 GHz) -> FAIL.
        low_counters = collections.deque([(0, 0), (120, 100)])
        low_sampler = measure.FreqSampler(
            [0], source="aperf_mperf", tsc_khz=2_000_000,
            reader=lambda cpus: {"0": low_counters.popleft()},
        )
        low_sampler.begin_attempt()
        low_sampler.sample_once()
        low_sampler.end_attempt()
        low_sampler.accept_attempt()
        self.assertEqual(low_sampler.stats()["freq_verdict"], "FAIL")

    def test_profile_1t_matches_allocated_cpu0(self):
        cpus, observers = measure.load_profile_thread_rows("evo2-zen5-16c-smt-off")
        self.assertEqual(cpus[1], "0")
        self.assertEqual(observers[1], "8-15")
        self.assertEqual(cpus[4], "0-3")
        self.assertEqual(cpus[8], "0-7")
        self.assertEqual(cpus[16], "0-15")

    def test_colmat_fbench_order_option_forwards_fbench_order(self):
        import unittest.mock as mock

        captured_envs = []

        def fake_run_guarded(cmd, cpus, log, profile=None, env_extra=None, harness=None, pinned_csv=None,
                             injected_khz=None, observer_spec=None):
            captured_envs.append((cmd[1], env_extra))
            if pinned_csv is not None:
                pinned_csv.write_text("family,dtype,order,m,n,row,note,median_ms\n"
                                      "trsyl,f64,f,48,48,colmat,unblocked,0.01\n")
            return 0, {
                "nproc": 16, "cpus": cpus, "wall_s": 0.5, "rc": 0,
                "mhz_min": 2970.0, "mhz_median": 2975.0, "mhz_max": 2980.0,
                "freq_source": "scaling_cur_freq", "freq_samples": 5,
                "active_samples": 5, "idle_samples": 0,
                "freq_threshold_khz": FLOOR, "freq_verdict": "PASS",
                "freq_active_samples_khz": [2_975_000] * 5,
            }

        with tempfile.TemporaryDirectory() as tmp:
            t = pathlib.Path(tmp)
            out = t / "out"
            with mock.patch.object(measure, "build_fbench", return_value=t / "fbench"), \
                 mock.patch.object(measure, "shell_source", return_value={"FAER_FORK_REV": "deadbeef"}), \
                 mock.patch.object(measure, "run_guarded", side_effect=fake_run_guarded):
                rc = measure.main([
                    "colmat-fbench",
                    "--harness", str(ROOT),
                    "--repo", str(t),
                    "--upstream", str(t),
                    "--out", str(out),
                    "--threads", "1",
                    "--families", "trsyl",
                    "--shapes", "48",
                    "--dtypes", "f64",
                    "--order", "f",
                    "--rows", "colmat",
                    "--repeats", "1",
                ])
            self.assertEqual(rc, 0)
            self.assertEqual(captured_envs, [
                ("verify", {"FBENCH_ORDER": "f"}),
                ("run", {"FBENCH_ORDER": "f"}),
            ])


if __name__ == "__main__":
    unittest.main()

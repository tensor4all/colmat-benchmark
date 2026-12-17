"""Fixed-input tests for the p100 frequency sampler and verdict (no measurement host).

Pins the #300 review finding: zero active in-computation samples must never be PASS,
and prep/teardown/gap values must never enter the verdict. Also pins APERF/MPERF
effective-frequency sampling, profile-driven 1T core placement, and below-floor
records that keep samples/min/median and do not abort the job.
"""
import collections
import importlib.util
import json
import pathlib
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

    def test_profile_pins_1t_off_cpu0(self):
        cpus, observers = measure.load_profile_thread_rows("evo2-zen5-16c-smt-off")
        self.assertNotEqual(cpus[1], "0")
        self.assertNotIn(0, measure.parse_cpus(cpus[1]))
        self.assertEqual(cpus[1], "8")
        self.assertEqual(observers[1], "0-7")
        self.assertEqual(cpus[4], "0-3")
        self.assertEqual(cpus[8], "0-7")
        self.assertEqual(cpus[16], "0-15")


if __name__ == "__main__":
    unittest.main()

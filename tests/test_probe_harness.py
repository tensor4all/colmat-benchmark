"""Fixed-input tests for colmat-probe/1 schema, validator, legacy readers, and declared YAML grids (#267)."""
from __future__ import annotations

import copy
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import probe_grid  # noqa: E402
import probe_record  # noqa: E402
import tune_sweep  # noqa: E402

PROBES_DIR = ROOT / "benchmarks" / "probes"
TUNE_FIXTURE = ROOT / "tests" / "fixtures" / "tuning_gemm_f64_fixture.jsonl"
DRIVER_BENCH_RUN = ROOT / "driver-bench" / "results" / "m1pro" / "20261212T041305Z-7e451e54"


def _base_timing_record(**overrides):
    rec = {
        "schema": "colmat-probe/1",
        "class": "B1",
        "probe": "gemm-pack-rhs",
        "knob": "pack_rhs",
        "knob_value": "always",
        "held_fixed": {"order": "f", "width_requested": 1},
        "primitive": "gemm",
        "driver": None,
        "dtype": "f64",
        "m": 512,
        "n": 512,
        "k": 512,
        "row_stride": 1,
        "col_stride": 512,
        "strides": {"a": [1, 512], "b": [1, 512], "c": [1, 512]},
        "layout_class": "col-major",
        "width_requested": 1,
        "width_effective": 1,
        "placement": {"mode": "declared", "cpus": "0", "l3_domain": "0", "node": "0"},
        "host_class": "x86_64-avx512-amd-zen5",
        "isa": "x86_64+avx512f+avx2+fma",
        "kernel": "avx512-f64-8x6",
        "revisions": {"colmat": "7b9ad9af145a" + "0" * 28, "harness": "a" * 40},
        "toolchain": "rustc 1.90.0 (1159e78c4 2025-09-14)",
        "binary_sha256": "b" * 64,
        "timing": {
            "median_ns": 120000.0,
            "iqr_ns": 800.0,
            "min_ns": 119000.0,
            "rep_medians_ns": [119800.0, 120000.0, 120200.0],
            "sample_count": 33,
            "order": "rotate",
        },
        "counters": None,
    }
    rec.update(overrides)
    return rec


def _base_counting_record(probe_class="F1", **overrides):
    if probe_class == "F1":
        rec = {
            "schema": "colmat-probe/1",
            "class": "F1",
            "probe": "driver-call-counts",
            "knob": "counter_profile",
            "knob_value": "default",
            "held_fixed": {"width_requested": 1, "layout_class": "col-major"},
            "primitive": None,
            "driver": "llt",
            "dtype": "f64",
            "m": 64,
            "n": 64,
            "k": None,
            "strides": {"a": [1, 64]},
            "layout_class": "col-major",
            "width_requested": 1,
            "width_effective": 1,
            "placement": {"mode": "unpinned", "cpus": None, "l3_domain": None, "node": None},
            "host_class": "x86_64-avx2",
            "isa": "x86_64+avx2+fma",
            "kernel": None,
            "revisions": {"colmat-next": "7e451e547bb1", "harness": "a" * 40},
            "toolchain": "rustc 1.90.0",
            "binary_sha256": "c" * 64,
            "timing": None,
            "counters": {
                "calls": 18,
                "plan_builds": 18,
                "scratch_queries": 36,
                "validations": 18,
                "dispatches": 0,
                "allocations": 0,
                "scratch_bytes": 32768,
                "scratch_high_water_bytes": 24576,
            },
        }
    elif probe_class == "S1":
        rec = {
            "schema": "colmat-probe/1",
            "class": "S1",
            "probe": "gemm-kernel-route",
            "knob": "route",
            "knob_value": "auto",
            "held_fixed": {"trace_plans": True},
            "primitive": "gemm",
            "driver": None,
            "dtype": "f64",
            "m": 64,
            "n": 64,
            "k": 64,
            "strides": {"a": [1, 64], "b": [1, 64], "c": [1, 64]},
            "layout_class": "col-major",
            "width_requested": 4,
            "width_effective": 4,
            "placement": {"mode": "unpinned", "cpus": None, "l3_domain": None, "node": None},
            "host_class": "aarch64-sme-apple-m4",
            "isa": "aarch64+neon+sme",
            "kernel": "sme-f64",
            "revisions": {"colmat-next": "7e451e547bb1", "harness": "a" * 40},
            "toolchain": "rustc 1.90.0",
            "binary_sha256": "d" * 64,
            "timing": None,
            "counters": {"calls": 1, "dispatches": 1, "routes": {"sme-f64": 4}},
        }
    else:
        rec = {
            "schema": "colmat-probe/1",
            "class": "C",
            "probe": "backend-contract",
            "knob": "contract_check",
            "knob_value": "conformance",
            "held_fixed": {"layout_class": "col-major"},
            "primitive": "gemm",
            "driver": None,
            "dtype": "f64",
            "m": 64,
            "n": 64,
            "k": 64,
            "strides": {"a": [1, 64], "b": [1, 64], "c": [1, 64]},
            "layout_class": "col-major",
            "width_requested": 4,
            "width_effective": 4,
            "placement": {"mode": "unpinned", "cpus": None, "l3_domain": None, "node": None},
            "host_class": "x86_64-avx512-amd-zen5",
            "isa": "x86_64+avx512f+avx2+fma",
            "kernel": "avx512-f64-8x6",
            "revisions": {"colmat-next": "7e451e547bb1", "harness": "a" * 40},
            "toolchain": "rustc 1.90.0",
            "binary_sha256": "e" * 64,
            "timing": None,
            "counters": {
                "allocations": 0,
                "scratch_bytes": 65536,
                "scratch_high_water_bytes": 49152,
            },
        }
    rec.update(overrides)
    return rec


class TestProbeRecordSchema(unittest.TestCase):
    def test_valid_records_across_classes(self):
        # Timing classes (matrix and non-matrix)
        self.assertEqual(probe_record.validate_probe_record(_base_timing_record(), strict_binary_sha256=True), [])
        self.assertEqual(
            probe_record.validate_probe_record(
                _base_timing_record(
                    **{
                        "class": "T1",
                        "probe": "team-sync-overhead",
                        "knob": "sync_op",
                        "knob_value": "empty_dispatch",
                        "primitive": "team_sync",
                        "dtype": None,
                        "m": None,
                        "n": None,
                        "k": None,
                        "row_stride": None,
                        "col_stride": None,
                        "strides": None,
                        "layout_class": "none",
                        "width_requested": 8,
                        "width_effective": 8,
                        "kernel": None,
                    }
                )
            ),
            [],
        )
        self.assertEqual(
            probe_record.validate_probe_record(
                _base_timing_record(
                    **{
                        "class": "O",
                        "probe": "lu-lookahead-stages",
                        "knob": "lookahead",
                        "knob_value": True,
                        "primitive": None,
                        "driver": "lu",
                        "k": None,
                        "strides": {"a": [1, 512]},
                        "timing": {
                            "median_ns": 500000.0,
                            "iqr_ns": 2000.0,
                            "min_ns": 495000.0,
                            "rep_medians_ns": [499000.0, 501000.0],
                            "sample_count": 22,
                            "order": "abba",
                            "stages_ns": {"panel": 110000.0, "trailing_update": 350000.0, "swap": 25000.0, "idle": 15000.0},
                        },
                    }
                )
            ),
            [],
        )
        self.assertEqual(
            probe_record.validate_probe_record(
                _base_timing_record(
                    **{
                        "class": "T4p",
                        "probe": "team-placement-policy",
                        "knob": "placement_policy",
                        "knob_value": "close",
                        "placement": {"mode": "declared", "cpus": "0-7", "l3_domain": "0", "node": "0", "policy": "close"},
                        "width_requested": 8,
                        "width_effective": 8,
                    }
                )
            ),
            [],
        )
        self.assertEqual(
            probe_record.validate_probe_record(
                _base_timing_record(
                    **{
                        "class": "F3",
                        "probe": "scratch-bounds",
                        "knob": "scratch_policy",
                        "knob_value": "default",
                        "counters": {"scratch_bytes": 65536, "scratch_high_water_bytes": 32768},
                    }
                )
            ),
            [],
        )

        # Counting classes (S1, F1, C)
        for cls in ("S1", "F1", "C"):
            with self.subTest(cls=cls):
                self.assertEqual(
                    probe_record.validate_probe_record(_base_counting_record(cls), strict_binary_sha256=True),
                    [],
                )

    def test_absent_or_invalid_host_class_is_refused(self):
        for bad_hc in (None, "", "   ", "unknown", "native", "Bad Upper"):
            rec = _base_timing_record(host_class=bad_hc)
            errs = probe_record.validate_probe_record(rec)
            self.assertTrue(any("host_class" in e for e in errs), (bad_hc, errs))

        rec_missing = _base_timing_record()
        del rec_missing["host_class"]
        errs = probe_record.validate_probe_record(rec_missing)
        self.assertTrue(any("host_class" in e for e in errs), errs)

    def test_per_class_required_fields_and_counting_no_timing_enforced(self):
        # Counting probes MUST NOT carry timing
        for cls in ("S1", "F1", "C"):
            rec = _base_counting_record(cls, timing=_base_timing_record()["timing"])
            errs = probe_record.validate_probe_record(rec)
            self.assertTrue(any("no timing" in e for e in errs), (cls, errs))

        # F1 missing a required counter
        f1_missing = _base_counting_record("F1")
        del f1_missing["counters"]["scratch_queries"]
        errs = probe_record.validate_probe_record(f1_missing)
        self.assertTrue(any("scratch_queries" in e for e in errs), errs)

        # C missing allocations
        c_missing = _base_counting_record("C")
        del c_missing["counters"]["allocations"]
        errs = probe_record.validate_probe_record(c_missing)
        self.assertTrue(any("allocations" in e for e in errs), errs)

        # S1 / K1 / S2 missing kernel
        for cls, rec in (
            ("S1", _base_counting_record("S1", kernel=None)),
            ("K1", _base_timing_record(**{"class": "K1", "kernel": None})),
            ("S2", _base_timing_record(**{"class": "S2", "kernel": None})),
        ):
            errs = probe_record.validate_probe_record(rec)
            self.assertTrue(any("kernel" in e for e in errs), (cls, errs))

        # O missing stages_ns
        o_missing = _base_timing_record(**{"class": "O", "primitive": None, "driver": "lu", "k": None, "strides": {"a": [1, 512]}})
        errs = probe_record.validate_probe_record(o_missing)
        self.assertTrue(any("stages_ns" in e for e in errs), errs)

        # T4 missing all placement details; T4p missing policy
        t4_empty = _base_timing_record(
            **{"class": "T4", "placement": {"mode": "unpinned", "cpus": None, "l3_domain": None, "node": None}}
        )
        self.assertTrue(any("placement" in e for e in probe_record.validate_probe_record(t4_empty)))
        t4p_nopolicy = _base_timing_record(**{"class": "T4p"})
        self.assertTrue(any("placement.policy" in e for e in probe_record.validate_probe_record(t4p_nopolicy)))

        # Unknown counter key typo refused
        bad_counter = _base_counting_record("F1")
        bad_counter["counters"]["plan_build"] = 1
        self.assertTrue(any("unknown counter" in e for e in probe_record.validate_probe_record(bad_counter)))

        # Oversubscribed width refused
        oversub = _base_timing_record(width_requested=2, width_effective=4)
        self.assertTrue(any("width_effective" in e for e in probe_record.validate_probe_record(oversub)))

    def test_target_cpu_native_is_refused(self):
        cases = [
            _base_timing_record(toolchain="rustc 1.90.0 -C target-cpu=native"),
            _base_timing_record(toolchain={"rustc": "rustc 1.90.0", "target_cpu": "native"}),
            _base_timing_record(target_cpu="native"),
            _base_timing_record(flags={"target_cpu": "native"}),
        ]
        for rec in cases:
            errs = probe_record.validate_probe_record(rec)
            self.assertTrue(any("target-cpu=native" in e for e in errs), errs)


class TestLegacyReaders(unittest.TestCase):
    def test_existing_152_colmat_tune_fixture_validates_as_t3_and_b1(self):
        before_bytes = TUNE_FIXTURE.read_bytes()

        records_t3, errs_t3 = probe_record.validate_probe_path(TUNE_FIXTURE)
        self.assertEqual(errs_t3, [])
        self.assertEqual(len(records_t3), 25)
        self.assertEqual({r["class"] for r in records_t3}, {"T3"})
        self.assertEqual({r["host_class"] for r in records_t3}, {"x86_64-avx512"})

        first = records_t3[0]
        self.assertEqual(first["schema"], "colmat-probe/1")
        self.assertEqual(first["source_schema"], "colmat-tune/1")
        self.assertEqual((first["m"], first["n"], first["k"]), (32, 32, 32))
        self.assertEqual(first["knob"], "width_effective")
        self.assertEqual(first["knob_value"], 1)
        self.assertEqual(first["layout_class"], "col-major")
        self.assertEqual(first["timing"]["median_ns"], 1010.0)
        self.assertEqual(first["timing"]["min_ns"], 1000.0)
        self.assertEqual(first["timing"]["iqr_ns"], 10.0)
        self.assertEqual(first["timing"]["rep_medians_ns"], [1000.0, 1020.0, 1010.0])
        self.assertEqual(first["timing"]["sample_count"], 3)

        # Also readable as B1 without modifying the file
        records_b1, errs_b1 = probe_record.validate_probe_path(TUNE_FIXTURE, probe_class="B1")
        self.assertEqual(errs_b1, [])
        self.assertEqual({r["class"] for r in records_b1}, {"B1"})
        self.assertEqual(records_b1[0]["knob"], "candidate")
        self.assertEqual(records_b1[0]["knob_value"], "team-1")

        # Matches declared T3 grid strictly
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        for rec in records_t3:
            self.assertEqual(probe_grid.check_record_against_grid(rec, t3_grid), [])

        # Legacy file untouched
        self.assertEqual(TUNE_FIXTURE.read_bytes(), before_bytes)

    def test_existing_224_driver_bench_run_validates_as_v(self):
        manifest_bytes = (DRIVER_BENCH_RUN / "manifest.json").read_bytes()
        summary_bytes = (DRIVER_BENCH_RUN / "summary.md").read_bytes()

        records, errs = probe_record.validate_probe_path(DRIVER_BENCH_RUN)
        self.assertEqual(errs, [])
        self.assertEqual(len(records), 136)
        self.assertEqual({r["class"] for r in records}, {"V"})
        self.assertEqual({r["host_class"] for r in records}, {"aarch64-neon-apple-m1-pro"})

        first = records[0]
        self.assertEqual(first["schema"], "colmat-probe/1")
        self.assertEqual(first["source_schema"], "driver-bench/1")
        self.assertEqual(first["driver"], "llt")
        self.assertEqual(first["dtype"], "c64")
        self.assertEqual((first["m"], first["n"], first["k"]), (16, 16, None))
        self.assertEqual(first["knob"], "candidate")
        self.assertEqual(first["knob_value"], "colmat-next")
        self.assertEqual(first["timing"]["median_ns"], 750.0)
        self.assertEqual(first["timing"]["iqr_ns"], 42.0)
        self.assertEqual(first["timing"]["min_ns"], 708.0)
        self.assertEqual(first["timing"]["rep_medians_ns"], [750.0, 750.0])
        self.assertEqual(first["timing"]["order"], "abba")

        # Matches declared V grid strictly
        v_grid = probe_grid.load_probe_grid(PROBES_DIR / "V-driver-validation.yaml")
        for rec in records:
            self.assertEqual(probe_grid.check_record_against_grid(rec, v_grid), [])

        # Legacy files untouched
        self.assertEqual((DRIVER_BENCH_RUN / "manifest.json").read_bytes(), manifest_bytes)
        self.assertEqual((DRIVER_BENCH_RUN / "summary.md").read_bytes(), summary_bytes)

    def test_raw_driver_bench_samples_jsonl_reads_and_validates_as_v(self):
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            manifest = {
                "schema": "driver-bench/1",
                "harness": {"commit": "8281493b974f6825d84c1154688394602bfbde1d", "dirty": False, "path": "driver-bench"},
                "host": {"model": "AMD Ryzen AI MAX+ 395", "os": "Linux", "machine": "x86_64", "cpus": 16},
                "binaries": {"colmat-next": "bin/next", "colmat-rs": "bin/rs"},
                "environment": {},
                "placement": "0",
            }
            (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            samples = [
                {
                    "schema": "driver-bench/1",
                    "primitive": "lu",
                    "dtype": "f64",
                    "m": 64,
                    "n": 64,
                    "k": None,
                    "row_stride": 1,
                    "col_stride": 64,
                    "flags": {"layout": "col-major"},
                    "candidate": "colmat-next",
                    "width_requested": 1,
                    "width_effective": 1,
                    "isa": "x86_64+avx512f+avx2+fma",
                    "toolchain": "rustc 1.90.0",
                    "revisions": {"colmat-next": "7e451e547bb1"},
                    "scratch_bytes": 4096,
                    "residual": 0.5,
                    "rep": 0,
                    "sample": 0,
                    "ns": 16400,
                },
                {
                    "schema": "driver-bench/1",
                    "primitive": "lu",
                    "dtype": "f64",
                    "m": 64,
                    "n": 64,
                    "k": None,
                    "row_stride": 1,
                    "col_stride": 64,
                    "flags": {"layout": "col-major"},
                    "candidate": "colmat-next",
                    "width_requested": 1,
                    "width_effective": 1,
                    "isa": "x86_64+avx512f+avx2+fma",
                    "toolchain": "rustc 1.90.0",
                    "revisions": {"colmat-next": "7e451e547bb1"},
                    "scratch_bytes": 4096,
                    "residual": 0.5,
                    "rep": 1,
                    "sample": 0,
                    "ns": 16600,
                },
            ]
            (run_dir / "samples.jsonl").write_text(
                "\n".join(json.dumps(s) for s in samples) + "\n", encoding="utf-8"
            )

            records, errs = probe_record.validate_probe_path(run_dir)
            self.assertEqual(errs, [])
            self.assertEqual(len(records), 1)
            r = records[0]
            self.assertEqual(r["class"], "V")
            self.assertEqual(r["host_class"], "x86_64-avx512-amd-ryzen-ai-max-395")
            self.assertEqual(r["placement"]["mode"], "declared")
            self.assertEqual(r["placement"]["cpus"], "0")
            self.assertEqual(r["timing"]["median_ns"], 16500.0)
            self.assertEqual(r["timing"]["min_ns"], 16400.0)
            self.assertEqual(r["timing"]["sample_count"], 2)
            self.assertEqual(r["counters"], {"scratch_bytes": 4096})

    def test_tune_run_dir_with_native_target_cpu_in_manifest_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            first_line = TUNE_FIXTURE.read_text(encoding="utf-8").splitlines()[0]
            (run_dir / "samples.jsonl").write_text(first_line + "\n", encoding="utf-8")
            manifest = {
                "schema": tune_sweep.SCHEMA_MANIFEST,
                "profile": "evo2-zen5-16c-smt-off",
                "placement": "declared",
                "host": {"model": "AMD Ryzen AI MAX+ 395"},
                "toolchain": {"rustc": "rustc 1.100.0", "target_cpu": "native"},
                "binaries": {"pinned": {"sha256": "a" * 64}},
            }
            (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            _, errs = probe_record.validate_probe_path(run_dir)
            self.assertTrue(any("target-cpu=native" in e for e in errs), errs)


class TestDeclaredProbeGrids(unittest.TestCase):
    def test_all_21_probe_classes_have_valid_declared_grids(self):
        grids, errs = probe_grid.validate_all_probe_grids(PROBES_DIR, root=ROOT)
        self.assertEqual(errs, [])
        self.assertEqual(len(grids), len(probe_record.PROBE_CLASSES))
        self.assertEqual({g["class"] for g in grids.values()}, set(probe_record.PROBE_CLASSES))

    def test_counting_probes_skip_idle_gate_and_run_without_profile(self):
        for fname, cls in (
            ("S1-kernel-route.yaml", "S1"),
            ("F1-call-counts.yaml", "F1"),
            ("C-contract.yaml", "C"),
        ):
            grid = probe_grid.load_probe_grid(PROBES_DIR / fname)
            self.assertEqual(grid["class"], cls)
            self.assertEqual(grid["idle_gate"], "skip")
            self.assertIsNone(grid["repetitions"])
            self.assertIsNone(grid["noise_rule"])
            self.assertFalse(probe_grid.requires_idle_gate(grid))

            plan = probe_grid.plan_probe_run(grid, root=ROOT)
            self.assertEqual(plan["mode"], "counting")
            self.assertTrue(plan["ci_eligible"])
            self.assertFalse(plan["requires_idle_gate"])
            self.assertFalse(plan["requires_pinning"])
            self.assertIsNone(plan["pinned_sh"])
            self.assertIsNone(plan["cpu_sets"])
            self.assertGreater(plan["cells_count"], 0)

    def test_timing_and_contention_grid_plans_reuse_profiles_and_frequency(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        plan = probe_grid.plan_probe_run(t3_grid, root=ROOT)
        self.assertEqual(plan["mode"], "timing")
        self.assertFalse(plan["ci_eligible"])
        self.assertTrue(plan["requires_idle_gate"])
        self.assertEqual(plan["placement"], "declared")
        self.assertEqual(plan["cpu_sets"]["8"]["measured"], "0-7")
        self.assertEqual(plan["frequency"]["min_freq_khz"], 2_850_000)
        self.assertEqual(plan["frequency"]["observers"]["8"]["cpus"], list(range(8, 16)))

        # T1c skips idle gate (synthetic load, design §6) but remains a timing probe
        t1c_grid = probe_grid.load_probe_grid(PROBES_DIR / "T1c-team-contention.yaml")
        t1c_plan = probe_grid.plan_probe_run(t1c_grid, root=ROOT)
        self.assertEqual(t1c_plan["mode"], "timing")
        self.assertFalse(t1c_plan["requires_idle_gate"])
        self.assertIsNone(t1c_plan["pinned_sh"])

    def test_grid_refuses_invalid_idle_gate_timing_or_native_cpu(self):
        f1_base = yaml.safe_load((PROBES_DIR / "F1-call-counts.yaml").read_text(encoding="utf-8"))
        b1_base = yaml.safe_load((PROBES_DIR / "B1-cache-blocking.yaml").read_text(encoding="utf-8"))

        bad_cases = [
            ("counting_requires_idle_gate", f1_base, lambda d: d.__setitem__("idle_gate", "required")),
            ("counting_has_repetitions", f1_base, lambda d: d.__setitem__("repetitions", {"sets": 1, "prime_ms": 0, "samples": 1})),
            ("timing_skips_idle_gate", b1_base, lambda d: d.__setitem__("idle_gate", "skip")),
            ("timing_missing_profile", b1_base, lambda d: d.__setitem__("default_profile", None)),
            ("native_target_cpu", b1_base, lambda d: d.__setitem__("target_cpu", "native")),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for label, src, mutate in bad_cases:
                doc = copy.deepcopy(src)
                mutate(doc)
                p = pathlib.Path(tmp) / f"{label}.yaml"
                p.write_text(yaml.safe_dump(doc), encoding="utf-8")
                with self.subTest(label=label):
                    with self.assertRaises(probe_grid.ProbeGridError):
                        probe_grid.load_probe_grid(p)

        b1_grid = probe_grid.load_probe_grid(PROBES_DIR / "B1-cache-blocking.yaml")
        with self.assertRaises(probe_grid.ProbeGridError):
            probe_grid.plan_probe_run(b1_grid, target_cpu="native", root=ROOT)

    def test_nothing_timed_that_is_not_declared(self):
        b1_grid = probe_grid.load_probe_grid(PROBES_DIR / "B1-cache-blocking.yaml")
        with self.assertRaises(probe_grid.ProbeGridError):
            probe_grid.expand_probe_cells(b1_grid, widths=[16])
        with self.assertRaises(probe_grid.ProbeGridError):
            probe_grid.expand_probe_cells(b1_grid, dtypes=["f32"])
        with self.assertRaises(probe_grid.ProbeGridError):
            probe_grid.expand_probe_cells(b1_grid, candidates=["undeclared-arm"])

        good = _base_timing_record()
        self.assertEqual(probe_grid.check_record_against_grid(good, b1_grid), [])

        undeclared_shape = _base_timing_record(
            m=333, n=333, k=333, col_stride=333, strides={"a": [1, 333], "b": [1, 333], "c": [1, 333]}
        )
        errs_shape = probe_grid.check_record_against_grid(undeclared_shape, b1_grid)
        self.assertTrue(any("undeclared shape" in e for e in errs_shape), errs_shape)

        undeclared_knob = _base_timing_record(knob_value="sometimes")
        errs_knob = probe_grid.check_record_against_grid(undeclared_knob, b1_grid)
        self.assertTrue(any("undeclared knob_value" in e for e in errs_knob), errs_knob)

        undeclared_width = _base_timing_record(width_requested=4, width_effective=4)
        errs_w = probe_grid.check_record_against_grid(undeclared_width, b1_grid)
        self.assertTrue(any("undeclared width_requested" in e for e in errs_w), errs_w)

        # Counting grid F1 matches a valid F1 record and rejects undeclared driver
        f1_grid = probe_grid.load_probe_grid(PROBES_DIR / "F1-call-counts.yaml")
        self.assertEqual(probe_grid.check_record_against_grid(_base_counting_record("F1"), f1_grid), [])
        undeclared_drv = _base_counting_record("F1", driver="svd")
        self.assertTrue(any("undeclared driver" in e for e in probe_grid.check_record_against_grid(undeclared_drv, f1_grid)))


class TestProbeCLI(unittest.TestCase):
    def test_cli_validate_and_check_records(self):
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS / "probe_record.py"), "validate", str(TUNE_FIXTURE), str(DRIVER_BENCH_RUN)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("class=T3", proc.stdout)
        self.assertIn("class=V", proc.stdout)

        proc_grids = subprocess.run(
            [sys.executable, str(SCRIPTS / "probe_grid.py"), "validate"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc_grids.returncode, 0, proc_grids.stderr)
        self.assertIn("21 probe grid(s)", proc_grids.stdout)

        proc_chk = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS / "probe_grid.py"),
                "check-records",
                "--grid",
                str(PROBES_DIR / "V-driver-validation.yaml"),
                str(DRIVER_BENCH_RUN),
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc_chk.returncode, 0, proc_chk.stderr)
        self.assertIn("136 record(s)", proc_chk.stdout)


if __name__ == "__main__":
    unittest.main()

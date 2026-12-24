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
        "slurm_job_id": "4242",
        "freq_active_peak_min_khz": 2965000,
        "freq_active_core_ok": True,
        "status": "ok",
        "failed_cells": [],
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


def _base_t3_record(**overrides):
    rec = _base_timing_record(
        **{
            "class": "T3",
            "probe": "gemm-f64",
            "knob": "width_effective",
            "knob_value": 1,
            "held_fixed": {"primitive": "gemm", "dtype": "f64", "order": "f", "ld_pad": 0, "width_requested": 8},
            "width_requested": 8,
            "width_effective": 1,
            "candidate": "team-1",
            "flags": {"order": "f", "ld_pad": 0},
        }
    )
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
            "status": "ok",
            "failed_cells": [],
            "revisions": {"colmat": "7e451e547bb1" + "0" * 28, "harness": "a" * 40},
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
            "status": "ok",
            "failed_cells": [],
            "revisions": {"colmat": "7e451e547bb1" + "0" * 28, "harness": "a" * 40},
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
            "status": "ok",
            "failed_cells": [],
            "revisions": {"colmat": "7e451e547bb1" + "0" * 28, "harness": "a" * 40},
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

    def test_missing_or_invalid_slurm_job_id_is_refused(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        rec_missing = _base_t3_record()
        del rec_missing["slurm_job_id"]
        errs_rec = probe_record.validate_probe_record(rec_missing)
        self.assertTrue(any("slurm_job_id" in e for e in errs_rec), errs_rec)
        errs_grid = probe_grid.check_record_against_grid(rec_missing, t3_grid)
        self.assertTrue(any("slurm_job_id" in e for e in errs_grid), errs_grid)

        for bad_id in (None, "", "   ", "0", "unknown", 0, -5, True):
            with self.subTest(bad_id=bad_id):
                rec_bad = _base_t3_record(slurm_job_id=bad_id)
                self.assertTrue(
                    any("slurm_job_id" in e for e in probe_record.validate_probe_record(rec_bad))
                )
                self.assertTrue(
                    any("slurm_job_id" in e for e in probe_grid.check_record_against_grid(rec_bad, t3_grid))
                )

        # Forging source_schema on a native colmat-probe/1 record or file must not bypass the check.
        forged = copy.deepcopy(rec_missing)
        forged["source_schema"] = "colmat-tune/1"
        self.assertTrue(any("slurm_job_id" in e for e in probe_record.validate_probe_record(forged)))
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "forged.jsonl"
            p.write_text(json.dumps(forged) + "\n", encoding="utf-8")
            _, path_errs = probe_record.validate_probe_path(p)
            self.assertTrue(any("slurm_job_id" in e for e in path_errs), path_errs)

        # Positive int and Slurm array job id pass.
        self.assertEqual(probe_record.validate_probe_record(_base_t3_record(slurm_job_id=4242)), [])
        self.assertEqual(probe_record.validate_probe_record(_base_t3_record(slurm_job_id="4242_1")), [])

    def test_frequency_evidence_is_required_and_enforced(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        # Exact review regression case: low peak freq and core_ok=False
        low_and_false = _base_t3_record(freq_active_peak_min_khz=1000000, freq_active_core_ok=False)
        for errs in (
            probe_record.validate_probe_record(low_and_false),
            probe_grid.check_record_against_grid(low_and_false, t3_grid),
        ):
            self.assertTrue(any("freq_active_peak_min_khz" in e for e in errs), errs)
            self.assertTrue(any("freq_active_core_ok" in e for e in errs), errs)

        # Missing frequency fields
        no_freq = _base_t3_record()
        del no_freq["freq_active_peak_min_khz"]
        del no_freq["freq_active_core_ok"]
        for errs in (
            probe_record.validate_probe_record(no_freq),
            probe_grid.check_record_against_grid(no_freq, t3_grid),
        ):
            self.assertTrue(any("freq_active_peak_min_khz" in e for e in errs), errs)
            self.assertTrue(any("freq_active_core_ok" in e for e in errs), errs)

        # Just below floor and non-bool core_ok refused; exact floor accepted.
        below_floor = _base_t3_record(freq_active_peak_min_khz=2849999)
        self.assertTrue(any("freq_active_peak_min_khz" in e for e in probe_record.validate_probe_record(below_floor)))
        non_bool_ok = _base_t3_record(freq_active_core_ok="true")
        self.assertTrue(any("freq_active_core_ok" in e for e in probe_record.validate_probe_record(non_bool_ok)))
        at_floor = _base_t3_record(freq_active_peak_min_khz=2850000, freq_active_core_ok=True)
        self.assertEqual(probe_record.validate_probe_record(at_floor), [])
        self.assertEqual(probe_grid.check_record_against_grid(at_floor, t3_grid), [])

    def test_collect_frequency_exception_is_collect_mode_only_and_rejects_mixed(self):
        collect = {
            "collector": "colmat-probe",
            "version": "0.1.0",
            "revision": "c" * 40,
            "set": "core",
            "idle": {"before_ok": True, "during_ok": True, "paused_ms": 0, "max_busy_ratio": 0.0},
        }
        rec = _base_t3_record(freq_active_peak_min_khz=1000000, freq_active_core_ok=False)
        del rec["slurm_job_id"]
        rec["collect"] = collect
        # Without the importer declaring collect mode, a collect-shaped record gets no exception.
        errs = probe_record.validate_probe_record(rec)
        self.assertTrue(any("collect provenance" in e for e in errs), errs)
        self.assertTrue(any("freq_active_peak_min_khz" in e for e in errs), errs)
        self.assertTrue(any("freq_active_core_ok" in e for e in errs), errs)
        # In importer-declared collect mode the below-floor collect record is accepted truthfully.
        self.assertEqual(probe_record.validate_probe_record(rec, collect_mode=True), [])

        # Mixed provenance (collect + slurm_job_id) is rejected in both modes and gets no floor exception.
        mixed = copy.deepcopy(rec)
        mixed["slurm_job_id"] = "4242"
        for collect_mode in (False, True):
            with self.subTest(collect_mode=collect_mode):
                errs = probe_record.validate_probe_record(mixed, collect_mode=collect_mode)
                self.assertTrue(any("mixed provenance" in e for e in errs), errs)
                self.assertTrue(any("freq_active_peak_min_khz" in e for e in errs), errs)
                self.assertTrue(any("freq_active_core_ok" in e for e in errs), errs)

        # A native Slurm record is not accepted inside collect mode (mixed bundle provenance).
        native = _base_t3_record()
        errs = probe_record.validate_probe_record(native, collect_mode=True)
        self.assertTrue(any("collect mode requires" in e for e in errs), errs)

    def test_revisions_require_40_char_lowercase_hex(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        valid_hex = "0123456789abcdef" * 2 + "01234567"
        bad_revs = [
            ("short_colmat", {"colmat": "7b9ad9af145a", "harness": valid_hex}),
            ("unknown_colmat", {"colmat": "unknown", "harness": valid_hex}),
            ("uppercase_colmat", {"colmat": "A" * 40, "harness": valid_hex}),
            ("missing_lib", {"harness": valid_hex}),
            ("short_base", {"base": "deadbeef", "candidate": valid_hex, "harness": valid_hex}),
            ("unknown_candidate", {"base": valid_hex, "candidate": "unknown", "harness": valid_hex}),
            ("unpaired_base", {"base": valid_hex, "harness": valid_hex}),
            ("unpaired_candidate", {"candidate": valid_hex, "harness": valid_hex}),
            ("short_harness", {"colmat": valid_hex, "harness": "abcd1234"}),
            ("unknown_harness", {"colmat": valid_hex, "harness": "unknown"}),
        ]
        for label, revs in bad_revs:
            with self.subTest(label=label):
                rec = _base_t3_record(revisions=revs)
                errs_rec = probe_record.validate_probe_record(rec)
                self.assertTrue(any("revisions" in e for e in errs_rec), (label, errs_rec))
                errs_grid = probe_grid.check_record_against_grid(rec, t3_grid)
                self.assertTrue(any("revisions" in e for e in errs_grid), (label, errs_grid))

        # Paired 40-char lowercase hex base + candidate passes.
        paired = _base_t3_record(revisions={"base": valid_hex, "candidate": "b" * 40, "harness": "c" * 40})
        self.assertEqual(probe_record.validate_probe_record(paired), [])
        self.assertEqual(probe_grid.check_record_against_grid(paired, t3_grid), [])

    def test_failed_superseded_status_or_failed_cells_is_refused(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        bad_cases = [
            ("status_failed", _base_t3_record(status="failed")),
            ("status_superseded", _base_t3_record(status="superseded")),
            ("row_status_failed", _base_t3_record(row_status="failed")),
            ("failed_cells_nonempty", _base_t3_record(failed_cells=["gemm-f64-512-8t"])),
            ("failed_cells_wrong_type", _base_t3_record(failed_cells={"cell": "err"})),
        ]
        for label, rec in bad_cases:
            with self.subTest(label=label):
                errs_rec = probe_record.validate_probe_record(rec)
                self.assertTrue(errs_rec, label)
                errs_grid = probe_grid.check_record_against_grid(rec, t3_grid)
                self.assertTrue(errs_grid, label)

        # Also refused at the run-directory manifest level via validate_probe_path.
        for label, m_extra in (
            ("manifest_failed", {"status": "failed"}),
            ("manifest_superseded", {"status": "superseded"}),
            ("manifest_failed_cells", {"failed_cells": ["cell-0"]}),
        ):
            with self.subTest(label=label), tempfile.TemporaryDirectory() as tmp:
                run_dir = pathlib.Path(tmp)
                (run_dir / "records.jsonl").write_text(json.dumps(_base_t3_record()) + "\n", encoding="utf-8")
                (run_dir / "manifest.json").write_text(json.dumps(m_extra), encoding="utf-8")
                _, path_errs = probe_record.validate_probe_path(run_dir)
                self.assertTrue(path_errs, (label, path_errs))

    def test_native_null_binary_sha256_is_refused(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        rec_null = _base_t3_record(binary_sha256=None)

        errs_rec = probe_record.validate_probe_record(rec_null)
        self.assertTrue(any("binary_sha256" in e for e in errs_rec), errs_rec)

        errs_grid = probe_grid.check_record_against_grid(rec_null, t3_grid)
        self.assertTrue(any("binary_sha256" in e for e in errs_grid), errs_grid)

        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "native_null_sha.jsonl"
            p.write_text(json.dumps(rec_null) + "\n", encoding="utf-8")
            _, path_errs = probe_record.validate_probe_path(p)
            self.assertTrue(any("binary_sha256" in e for e in path_errs), path_errs)

        # Legacy records remain permitted to have null binary_sha256 unless strict_binary_sha256=True.
        self.assertEqual(probe_record.validate_probe_record(rec_null, legacy=True), [])
        strict_legacy_errs = probe_record.validate_probe_record(
            rec_null, legacy=True, strict_binary_sha256=True
        )
        self.assertTrue(any("binary_sha256" in e for e in strict_legacy_errs), strict_legacy_errs)

    def test_toolchain_rustflags_native_is_refused(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        bad_cases = [
            ("toolchain_rustflags_eq", _base_t3_record(toolchain={"rustc": "rustc 1.90.0", "rustflags": "-C target-cpu=native"})),
            ("toolchain_rustflags_space", _base_t3_record(toolchain={"rustc": "rustc 1.90.0", "rustflags": "-C target-cpu native"})),
            ("toolchain_rustflags_list", _base_t3_record(toolchain={"rustc": "rustc 1.90.0", "rustflags": ["-C", "target-cpu=native"]})),
            ("toolchain_encoded_rustflags", _base_t3_record(toolchain={"rustc": "rustc 1.90.0", "encoded_rustflags": "-C\x1ftarget-cpu=native"})),
            ("top_rustflags", _base_t3_record(rustflags="-C target-cpu=native")),
            ("flags_rustflags", _base_t3_record(flags={"order": "f", "ld_pad": 0, "rustflags": "-C target-cpu=native"})),
        ]
        for label, rec in bad_cases:
            with self.subTest(label=label):
                errs_rec = probe_record.validate_probe_record(rec)
                self.assertTrue(any("target-cpu=native" in e for e in errs_rec), (label, errs_rec))
                errs_grid = probe_grid.check_record_against_grid(rec, t3_grid)
                self.assertTrue(any("target-cpu=native" in e for e in errs_grid), (label, errs_grid))

        # Explicit non-native target-cpu in toolchain.rustflags is accepted.
        good = _base_t3_record(toolchain={"rustc": "rustc 1.90.0", "rustflags": "-C target-cpu=znver5"})
        self.assertEqual(probe_record.validate_probe_record(good), [])
        self.assertEqual(probe_grid.check_record_against_grid(good, t3_grid), [])

    def test_timing_positive_bounds_quantile_order_and_iqr_consistency(self):
        base_timing = {
            "median_ns": 120000.0,
            "iqr_ns": 1000.0,
            "q25_ns": 119500.0,
            "q75_ns": 120500.0,
            "min_ns": 119000.0,
            "rep_medians_ns": [119800.0, 120000.0, 120200.0],
            "sample_count": 33,
            "order": "rotate",
        }
        self.assertEqual(probe_record.validate_probe_record(_base_timing_record(timing=base_timing)), [])

        # Zero IQR with identical positive samples is valid.
        zero_iqr = dict(base_timing, min_ns=1000.0, q25_ns=1000.0, median_ns=1000.0, q75_ns=1000.0, iqr_ns=0.0, rep_medians_ns=[1000.0])
        self.assertEqual(probe_record.validate_probe_record(_base_timing_record(timing=zero_iqr)), [])

        bad_cases = [
            ("median_and_min_zero", dict(base_timing, median_ns=0.0, min_ns=0.0, iqr_ns=0.0, q25_ns=None, q75_ns=None), "median_ns"),
            ("min_zero", dict(base_timing, min_ns=0.0, q25_ns=None, q75_ns=None), "min_ns"),
            ("rep_median_zero", dict(base_timing, rep_medians_ns=[0.0, 120000.0]), "rep_medians_ns"),
            ("min_gt_q25", dict(base_timing, min_ns=119600.0), "q25_ns"),
            ("q25_gt_median", dict(base_timing, q25_ns=120100.0, iqr_ns=400.0), "q25_ns"),
            ("median_gt_q75", dict(base_timing, q75_ns=119900.0, iqr_ns=400.0), "q75_ns"),
            ("iqr_inconsistent", dict(base_timing, iqr_ns=500.0), "iqr_ns"),
        ]
        for label, bad_timing, expected_substr in bad_cases:
            with self.subTest(label=label):
                errs = probe_record.validate_probe_record(_base_timing_record(timing=bad_timing))
                self.assertTrue(any(expected_substr in e for e in errs), (label, errs))

    def test_sibling_manifest_status_checked_for_arbitrary_filename(self):
        for label, fname, content in (
            ("manifest_json_failed", "manifest.json", json.dumps({"status": "failed"})),
            ("run_yaml_failed_cells", "run.yaml", yaml.safe_dump({"failed_cells": ["gemm-f64-512-8t"]})),
        ):
            with self.subTest(label=label), tempfile.TemporaryDirectory() as tmp:
                run_dir = pathlib.Path(tmp)
                rec_file = run_dir / "custom_probe_output.jsonl"
                rec_file.write_text(json.dumps(_base_t3_record()) + "\n", encoding="utf-8")
                (run_dir / fname).write_text(content, encoding="utf-8")
                _, errs = probe_record.validate_probe_path(rec_file)
                self.assertTrue(errs, (label, errs))

    def test_native_dirty_revisions_are_refused(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        valid_hex = "0123456789abcdef" * 2 + "01234567"
        for label, revs in (
            ("colmat_dirty", {"colmat": valid_hex, "colmat_dirty": True, "harness": "a" * 40, "harness_dirty": False}),
            ("harness_dirty", {"colmat": valid_hex, "colmat_dirty": False, "harness": "a" * 40, "harness_dirty": True}),
        ):
            with self.subTest(label=label):
                rec = _base_t3_record(revisions=revs)
                errs_rec = probe_record.validate_probe_record(rec)
                self.assertTrue(any("dirty" in e for e in errs_rec), (label, errs_rec))
                errs_grid = probe_grid.check_record_against_grid(rec, t3_grid)
                self.assertTrue(any("dirty" in e for e in errs_grid), (label, errs_grid))
                # Legacy imports keep read-only compatibility.
                self.assertEqual(probe_record.validate_probe_record(rec, legacy=True), [])

        clean = _base_t3_record(
            revisions={"colmat": valid_hex, "colmat_dirty": False, "harness": "a" * 40, "harness_dirty": False}
        )
        self.assertEqual(probe_record.validate_probe_record(clean), [])
        self.assertEqual(probe_grid.check_record_against_grid(clean, t3_grid), [])

    def test_layout_class_contradicting_strides_or_flags_is_refused(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")

        # Exact review regression case: row-major 3-operand GEMM mislabelled col-major (with and without flags).
        for label, flags in (
            ("row_major_with_flags", {"order": "c", "ld_pad": 0}),
            ("row_major_empty_flags", {}),
        ):
            with self.subTest(label=label):
                bad = _base_t3_record(
                    m=64,
                    n=64,
                    k=64,
                    row_stride=64,
                    col_stride=1,
                    strides={"a": [64, 1], "b": [64, 1], "c": [64, 1]},
                    layout_class="col-major",
                    flags=flags,
                )
                errs_rec = probe_record.validate_probe_record(bad)
                self.assertTrue(any("layout_class" in e for e in errs_rec), (label, errs_rec))
                errs_grid = probe_grid.check_record_against_grid(bad, t3_grid)
                self.assertTrue(any("layout_class" in e for e in errs_grid), (label, errs_grid))

        # Additional stride & flag contradictions.
        more_bad = [
            (
                "col_strides_labelled_row_major",
                _base_t3_record(
                    m=64,
                    n=64,
                    k=64,
                    row_stride=1,
                    col_stride=64,
                    strides={"a": [1, 64], "b": [1, 64], "c": [1, 64]},
                    layout_class="row-major",
                    flags={},
                ),
            ),
            (
                "padded_strides_labelled_unpadded",
                _base_t3_record(
                    m=64,
                    n=64,
                    k=64,
                    row_stride=1,
                    col_stride=72,
                    strides={"a": [1, 72], "b": [1, 72], "c": [1, 72]},
                    layout_class="col-major",
                    flags={},
                ),
            ),
            (
                "unpadded_strides_labelled_padded",
                _base_t3_record(
                    m=64,
                    n=64,
                    k=64,
                    row_stride=1,
                    col_stride=64,
                    strides={"a": [1, 64], "b": [1, 64], "c": [1, 64]},
                    layout_class="col-major-padded",
                    flags={},
                ),
            ),
            (
                "non_pow2_labelled_pow2",
                _base_t3_record(
                    m=96,
                    n=96,
                    k=96,
                    row_stride=1,
                    col_stride=96,
                    strides={"a": [1, 96], "b": [1, 96], "c": [1, 96]},
                    layout_class="col-major-pow2",
                    flags={},
                ),
            ),
            (
                "contiguous_false_with_col_major",
                _base_t3_record(flags={"order": "f", "ld_pad": 0, "contiguous": False}),
            ),
            (
                "contiguous_true_with_padded",
                _base_timing_record(
                    m=64,
                    n=64,
                    k=64,
                    row_stride=1,
                    col_stride=72,
                    strides={"a": [1, 72], "b": [1, 72], "c": [1, 72]},
                    layout_class="col-major-padded",
                    flags={"order": "f", "ld_pad": 8, "contiguous": True},
                ),
            ),
            (
                "transpose_true_with_col_major",
                _base_t3_record(flags={"order": "f", "ld_pad": 0, "transpose": True}),
            ),
        ]
        for label, rec in more_bad:
            with self.subTest(label=label):
                errs = probe_record.validate_probe_record(rec)
                self.assertTrue(any("layout_class" in e for e in errs), (label, errs))

        # Consistent row-major GEMM passes both schema and T3 grid validation.
        good_rm = _base_t3_record(
            m=64,
            n=64,
            k=64,
            row_stride=64,
            col_stride=1,
            strides={"a": [64, 1], "b": [64, 1], "c": [64, 1]},
            layout_class="row-major",
            flags={"order": "c", "ld_pad": 0},
        )
        self.assertEqual(probe_record.validate_probe_record(good_rm), [])
        self.assertEqual(probe_grid.check_record_against_grid(good_rm, t3_grid), [])

        # String transpose flag ("T") on col-major order flips effective order to row-major consistently.
        good_trans_str = _base_t3_record(
            m=64,
            n=64,
            k=64,
            row_stride=64,
            col_stride=1,
            strides={"a": [64, 1], "b": [64, 1], "c": [64, 1]},
            layout_class="row-major",
            flags={"order": "f", "ld_pad": 0, "transpose": "T"},
        )
        self.assertEqual(probe_record.validate_probe_record(good_trans_str), [])

        # Single-sided col_stride mismatch (row_stride=None) is also rejected.
        bad_half_stride = _base_t3_record(
            m=64,
            n=64,
            k=64,
            row_stride=None,
            col_stride=72,
            strides={"a": [1, 64], "b": [1, 64], "c": [1, 64]},
            layout_class="col-major",
            flags={},
        )
        errs_half = probe_record.validate_probe_record(bad_half_stride)
        self.assertTrue(any("col_stride" in e for e in errs_half), errs_half)

        # Consistent padded & pow2 layouts pass schema validation.
        good_padded = _base_timing_record(
            m=512,
            n=512,
            k=512,
            row_stride=1,
            col_stride=520,
            strides={"a": [1, 520], "b": [1, 520], "c": [1, 520]},
            layout_class="col-major-padded",
            flags={"order": "f", "ld_pad": 8, "contiguous": False},
        )
        self.assertEqual(probe_record.validate_probe_record(good_padded), [])

        good_pow2 = _base_timing_record(
            m=512,
            n=512,
            k=512,
            row_stride=1,
            col_stride=512,
            strides={"a": [1, 512], "b": [1, 512], "c": [1, 512]},
            layout_class="col-major-pow2",
            flags={"order": "f", "ld_pad": 0, "contiguous": True},
        )
        self.assertEqual(probe_record.validate_probe_record(good_pow2), [])

        # Grid-level ld_pad check catches stride pad mismatch even with empty flags={}.
        b2_wired = copy.deepcopy(probe_grid.load_probe_grid(PROBES_DIR / "B2-stride-sensitivity.yaml"))
        b2_wired["producer"] = {"status": "wired", "entrypoint": "scripts/probe_grid.py"}
        b2_wrong_pad = _base_timing_record(
            **{
                "class": "B2",
                "probe": "trsm-gemm-stride-aliasing",
                "knob": "ld_pad",
                "knob_value": 8,
                "candidate": "pad-8",
                "m": 512,
                "n": 512,
                "k": 512,
                "row_stride": 1,
                "col_stride": 516,
                "strides": {"a": [1, 516], "b": [1, 516], "c": [1, 516]},
                "layout_class": "col-major-padded",
                "flags": {},
                "timing": {
                    "median_ns": 120000.0,
                    "iqr_ns": 800.0,
                    "min_ns": 119000.0,
                    "rep_medians_ns": [119800.0, 120000.0, 120200.0],
                    "sample_count": 33,
                    "order": "abba",
                },
            }
        )
        errs_b2 = probe_grid.check_record_against_grid(b2_wrong_pad, b2_wired)
        self.assertTrue(any("ld_pad=4" in e for e in errs_b2), errs_b2)

    def test_primitive_and_driver_are_mutually_exclusive(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        f3_wired = copy.deepcopy(probe_grid.load_probe_grid(PROBES_DIR / "F3-scratch-bounds.yaml"))
        f3_wired["producer"] = {"status": "wired", "entrypoint": "scripts/probe_grid.py"}

        # Primitive-only class (T3) with both primitive and driver -> rejected.
        t3_both = _base_t3_record(primitive="gemm", driver="llt")
        for errs in (
            probe_record.validate_probe_record(t3_both),
            probe_grid.check_record_against_grid(t3_both, t3_grid),
        ):
            self.assertTrue(any("mutually exclusive" in e for e in errs), errs)

        # Driver-only class (F1) with both primitive and driver -> rejected.
        f1_both = _base_counting_record("F1", primitive="gemm", driver="llt")
        errs_f1 = probe_record.validate_probe_record(f1_both)
        self.assertTrue(any("mutually exclusive" in e for e in errs_f1), errs_f1)

        # Mixed-target class (F3, target_kind="either") with both primitive and driver -> rejected.
        f3_both = _base_timing_record(
            **{
                "class": "F3",
                "probe": "scratch-bounds",
                "knob": "scratch_policy",
                "knob_value": "default",
                "primitive": "gemm",
                "driver": "llt",
                "dtype": "f64",
                "m": 64,
                "n": 64,
                "k": 64,
                "row_stride": 1,
                "col_stride": 64,
                "strides": {"a": [1, 64], "b": [1, 64], "c": [1, 64]},
                "candidate": "default",
                "counters": {"scratch_bytes": 65536, "scratch_high_water_bytes": 32768},
                "timing": {
                    "median_ns": 12000.0,
                    "iqr_ns": 200.0,
                    "min_ns": 11800.0,
                    "rep_medians_ns": [11900.0, 12000.0, 12100.0],
                    "sample_count": 33,
                    "order": "fixed",
                },
            }
        )
        for errs in (
            probe_record.validate_probe_record(f3_both),
            probe_grid.check_record_against_grid(f3_both, f3_wired),
        ):
            self.assertTrue(any("mutually exclusive" in e for e in errs), errs)

        # Neither primitive nor driver on mixed-target class (F3) -> rejected.
        f3_neither = copy.deepcopy(f3_both)
        f3_neither["primitive"] = None
        f3_neither["driver"] = None
        errs_neither = probe_record.validate_probe_record(f3_neither)
        self.assertTrue(any("exactly one" in e for e in errs_neither), errs_neither)

    def test_scratch_bytes_validated_when_counters_is_none(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        for bad_sb in (-1, "bad", True, 1.5):
            with self.subTest(scratch_bytes=bad_sb):
                rec = _base_t3_record(counters=None, scratch_bytes=bad_sb)
                errs_rec = probe_record.validate_probe_record(rec)
                self.assertTrue(any("scratch_bytes" in e for e in errs_rec), (bad_sb, errs_rec))
                errs_grid = probe_grid.check_record_against_grid(rec, t3_grid)
                self.assertTrue(any("scratch_bytes" in e for e in errs_grid), (bad_sb, errs_grid))

        for good_sb in (None, 0, 4096):
            with self.subTest(scratch_bytes=good_sb):
                rec = _base_t3_record(counters=None, scratch_bytes=good_sb)
                self.assertEqual(probe_record.validate_probe_record(rec), [])
                self.assertEqual(probe_grid.check_record_against_grid(rec, t3_grid), [])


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

        # Matches declared T3 grid strictly (probe='gemm-f64')
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        self.assertEqual(t3_grid["probe"], "gemm-f64")
        self.assertEqual(first["probe"], "gemm-f64")
        for rec in records_t3:
            self.assertEqual(probe_grid.check_record_against_grid(rec, t3_grid, legacy=True), [])

        # Legacy file untouched
        self.assertEqual(TUNE_FIXTURE.read_bytes(), before_bytes)

    def test_real_152_run_dir_with_manifest_validates_against_t3_grid(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "samples.jsonl").write_text(TUNE_FIXTURE.read_text(encoding="utf-8"), encoding="utf-8")
            manifest = {
                "schema": tune_sweep.SCHEMA_MANIFEST,
                "profile": "evo2-zen5-16c-smt-off",
                "placement": "declared",
                "grid": {"id": "gemm-f64", "repetitions": {"interleave": "rotate"}},
                "host": {"model": "AMD Ryzen AI MAX+ 395"},
                "toolchain": {"rustc": "rustc 1.100.0", "target_cpu": "default"},
                "binaries": {"pinned": {"sha256": "a" * 64}},
                "slurm_job_id": "4242",
                "freq_active_peak_min_khz": 2965000,
                "freq_active_core_ok": True,
                "status": "ok",
                "failed_cells": [],
            }
            (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            records, errs = probe_record.validate_probe_path(run_dir)
            self.assertEqual(errs, [])
            self.assertEqual(len(records), 25)
            for rec in records:
                self.assertEqual(rec["probe"], "gemm-f64")
                # Legacy 1-sample-per-rep fixture validates with legacy=True (matching check-records CLI).
                self.assertEqual(probe_grid.check_record_against_grid(rec, t3_grid, legacy=True), [])

        # A complete #152 run with >= repetitions.samples (11) per set also passes strict native validation.
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            base_sample = json.loads(TUNE_FIXTURE.read_text(encoding="utf-8").splitlines()[0])
            full_lines = []
            for rep in range(3):
                for sample_idx in range(11):
                    row = copy.deepcopy(base_sample)
                    row["rep"] = rep
                    row["sample"] = sample_idx
                    row["ns"] = 1000 + rep * 10 + sample_idx
                    full_lines.append(json.dumps(row))
            (run_dir / "samples.jsonl").write_text("\n".join(full_lines) + "\n", encoding="utf-8")
            (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            records, errs = probe_record.validate_probe_path(run_dir)
            self.assertEqual(errs, [])
            self.assertEqual(len(records), 1)
            self.assertEqual(probe_grid.check_record_against_grid(records[0], t3_grid, legacy=False), [])

    def test_existing_224_driver_bench_run_without_provenance_is_refused(self):
        manifest_bytes = (DRIVER_BENCH_RUN / "manifest.json").read_bytes()
        summary_bytes = (DRIVER_BENCH_RUN / "summary.md").read_bytes()

        # The historical m1pro manifest records neither width, layout_class, nor timing.order;
        # the reader must refuse it explicitly rather than inventing V-grid defaults.
        with self.assertRaises(probe_record.ProbeRecordError) as ctx:
            probe_record.load_driver_bench_as_probe(DRIVER_BENCH_RUN)
        self.assertIn("refusing to invent", str(ctx.exception))

        records, errs = probe_record.validate_probe_path(DRIVER_BENCH_RUN)
        self.assertEqual(records, [])
        self.assertTrue(any("refusing to invent" in e for e in errs), errs)

        # Legacy files untouched
        self.assertEqual((DRIVER_BENCH_RUN / "manifest.json").read_bytes(), manifest_bytes)
        self.assertEqual((DRIVER_BENCH_RUN / "summary.md").read_bytes(), summary_bytes)

    def test_driver_bench_summary_with_recorded_provenance_validates_and_enforces_grid(self):
        v_grid = probe_grid.load_probe_grid(PROBES_DIR / "V-driver-validation.yaml")
        base_manifest = json.loads((DRIVER_BENCH_RUN / "manifest.json").read_text(encoding="utf-8"))
        summary_text = (DRIVER_BENCH_RUN / "summary.md").read_text(encoding="utf-8")

        def _make_summary_dir(tmp_dir: pathlib.Path, provenance: dict | None) -> pathlib.Path:
            m = copy.deepcopy(base_manifest)
            if provenance is not None:
                m["provenance"] = provenance
            (tmp_dir / "manifest.json").write_text(json.dumps(m), encoding="utf-8")
            (tmp_dir / "summary.md").write_text(summary_text, encoding="utf-8")
            return tmp_dir

        full_prov = {
            "width_requested": 1,
            "width_effective": 1,
            "layout_class": "col-major",
            "order": "abba",
        }
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = _make_summary_dir(pathlib.Path(tmp), full_prov)
            records, errs = probe_record.validate_probe_path(run_dir)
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
            self.assertEqual(first["width_requested"], 1)
            self.assertEqual(first["width_effective"], 1)
            self.assertEqual(first["layout_class"], "col-major")
            self.assertEqual(first["timing"]["median_ns"], 750.0)
            self.assertEqual(first["timing"]["iqr_ns"], 42.0)
            self.assertEqual(first["timing"]["min_ns"], 708.0)
            self.assertEqual(first["timing"]["rep_medians_ns"], [750.0, 750.0])
            self.assertEqual(first["timing"]["order"], "abba")

            for rec in records:
                self.assertEqual(probe_grid.check_record_against_grid(rec, v_grid, legacy=True), [])

        # Missing any single required provenance field must refuse rather than invent defaults.
        for missing_key in ("width_requested", "width_effective", "layout_class", "order"):
            with self.subTest(missing=missing_key), tempfile.TemporaryDirectory() as tmp:
                partial = dict(full_prov)
                del partial[missing_key]
                run_dir = _make_summary_dir(pathlib.Path(tmp), partial)
                with self.assertRaises(probe_record.ProbeRecordError) as ctx:
                    probe_record.load_driver_bench_as_probe(run_dir)
                self.assertIn("refusing to invent", str(ctx.exception))

        # Undeclared manifest provenance must be preserved honestly and rejected by V-grid check.
        undeclared_cases = [
            ("multi_threaded", {**full_prov, "width_requested": 4, "width_effective": 4}, "width_requested"),
            ("row_major", {**full_prov, "layout_class": "row-major"}, "layout_class"),
            ("padded", {**full_prov, "layout_class": "col-major-padded", "ld_pad": 8}, "layout_class"),
            ("wrong_order", {**full_prov, "order": "rotate"}, "timing.order"),
        ]
        for label, prov, expected_err in undeclared_cases:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                run_dir = _make_summary_dir(pathlib.Path(tmp), prov)
                records, errs = probe_record.validate_probe_path(run_dir)
                self.assertEqual(errs, [], (label, errs))
                grid_errs = probe_grid.check_record_against_grid(records[0], v_grid, legacy=True)
                self.assertTrue(any(expected_err in e for e in grid_errs), (label, grid_errs))

        # Padded layout_class without positive ld_pad cannot invent strides.
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = _make_summary_dir(pathlib.Path(tmp), {**full_prov, "layout_class": "col-major-padded"})
            with self.assertRaises(probe_record.ProbeRecordError) as ctx:
                probe_record.load_driver_bench_as_probe(run_dir)
            self.assertIn("ld_pad", str(ctx.exception))

    def test_driver_bench_run_sh_writes_provenance_manifest(self):
        run_sh = (ROOT / "driver-bench" / "run.sh").read_text(encoding="utf-8")
        marker = 'python3 - "$out/manifest.json" <<\'PY\'\n'
        self.assertIn(marker, run_sh)
        snippet = run_sh.split(marker, 1)[1].split("\nPY\n", 1)[0]
        v_grid = probe_grid.load_probe_grid(PROBES_DIR / "V-driver-validation.yaml")
        summary_text = (DRIVER_BENCH_RUN / "summary.md").read_text(encoding="utf-8")

        for reps_str, expected_order, should_match_v_grid in (("2", "abba", True), ("1", "fixed", False)):
            with self.subTest(reps=reps_str), tempfile.TemporaryDirectory() as tmp:
                run_dir = pathlib.Path(tmp)
                manifest_path = run_dir / "manifest.json"
                env = {
                    "DB_HARNESS": "8281493b974f6825d84c1154688394602bfbde1d",
                    "DB_DIRTY": "0",
                    "DB_MODEL": "Apple M1 Pro",
                    "DB_NEXT": "driver-bench/colmat-next/target/release/driver-bench-colmat-next",
                    "DB_RS": "driver-bench/colmat-rs/target/release/driver-bench-colmat-rs",
                    "DB_REPS": reps_str,
                }
                proc = subprocess.run(
                    [sys.executable, "-", str(manifest_path)],
                    input=snippet,
                    env=env,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr)
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                self.assertEqual(
                    manifest["provenance"],
                    {
                        "width_requested": 1,
                        "width_effective": 1,
                        "layout_class": "col-major",
                        "reps": int(reps_str),
                        "order": expected_order,
                    },
                )
                (run_dir / "summary.md").write_text(summary_text, encoding="utf-8")
                records, errs = probe_record.validate_probe_path(run_dir)
                self.assertEqual(errs, [])
                self.assertEqual(len(records), 136)
                grid_errs = probe_grid.check_record_against_grid(records[0], v_grid, legacy=True)
                if should_match_v_grid:
                    self.assertEqual(grid_errs, [])
                else:
                    self.assertTrue(any("timing.order" in e for e in grid_errs), grid_errs)

    def test_raw_driver_bench_samples_jsonl_reads_and_validates_as_v(self):
        v_grid = probe_grid.load_probe_grid(PROBES_DIR / "V-driver-validation.yaml")
        base_manifest = {
            "schema": "driver-bench/1",
            "harness": {"commit": "8281493b974f6825d84c1154688394602bfbde1d", "dirty": False, "path": "driver-bench"},
            "host": {"model": "AMD Ryzen AI MAX+ 395", "os": "Linux", "machine": "x86_64", "cpus": 16},
            "binaries": {"colmat-next": "bin/next", "colmat-rs": "bin/rs"},
            "environment": {},
            "placement": "0",
            "provenance": {"order": "abba"},
        }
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
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "manifest.json").write_text(json.dumps(base_manifest), encoding="utf-8")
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
            self.assertEqual(r["timing"]["order"], "abba")
            self.assertEqual(r["counters"], {"scratch_bytes": 4096})
            self.assertEqual(probe_grid.check_record_against_grid(r, v_grid, legacy=True), [])

        # Missing timing order in manifest must refuse rather than invent "abba".
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            m_no_order = copy.deepcopy(base_manifest)
            del m_no_order["provenance"]
            (run_dir / "manifest.json").write_text(json.dumps(m_no_order), encoding="utf-8")
            (run_dir / "samples.jsonl").write_text(
                "\n".join(json.dumps(s) for s in samples) + "\n", encoding="utf-8"
            )
            with self.assertRaises(probe_record.ProbeRecordError) as ctx:
                probe_record.load_driver_bench_as_probe(run_dir)
            self.assertIn("timing.order", str(ctx.exception))

        # Non-abba timing order in manifest is preserved honestly and rejected by V-grid check.
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            m_rotate = copy.deepcopy(base_manifest)
            m_rotate["provenance"] = {"order": "rotate"}
            (run_dir / "manifest.json").write_text(json.dumps(m_rotate), encoding="utf-8")
            (run_dir / "samples.jsonl").write_text(
                "\n".join(json.dumps(s) for s in samples) + "\n", encoding="utf-8"
            )
            records, errs = probe_record.validate_probe_path(run_dir)
            self.assertEqual(errs, [])
            self.assertEqual(records[0]["timing"]["order"], "rotate")
            grid_errs = probe_grid.check_record_against_grid(records[0], v_grid, legacy=True)
            self.assertTrue(any("timing.order" in e for e in grid_errs), grid_errs)

    def test_driver_bench_samples_wide_absent_col_stride_defaults_to_m(self):
        manifest = {
            "schema": "driver-bench/1",
            "harness": {"commit": "8281493b974f6825d84c1154688394602bfbde1d", "dirty": False, "path": "driver-bench"},
            "host": {"model": "AMD Ryzen AI MAX+ 395", "os": "Linux", "machine": "x86_64", "cpus": 16},
            "binaries": {"colmat-next": "bin/next"},
            "environment": {},
            "placement": "0",
            "provenance": {"order": "abba"},
        }
        wide_absent_cs = {
            "schema": "driver-bench/1",
            "primitive": "lu",
            "dtype": "f64",
            "m": 32,
            "n": 128,
            "k": None,
            "row_stride": 1,
            "flags": {"layout": "col-major"},
            "candidate": "colmat-next",
            "width_requested": 1,
            "width_effective": 1,
            "isa": "x86_64+avx512f+avx2+fma",
            "toolchain": "rustc 1.90.0",
            "revisions": {"colmat-next": "7e451e547bb1"},
            "rep": 0,
            "sample": 0,
            "ns": 12000,
        }
        wide_explicit_pad = dict(wide_absent_cs, col_stride=40, rep=0, sample=0, ns=13000)

        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            (run_dir / "samples.jsonl").write_text(
                json.dumps(wide_absent_cs) + "\n" + json.dumps(wide_explicit_pad) + "\n",
                encoding="utf-8",
            )
            records, errs = probe_record.validate_probe_path(run_dir)
            self.assertEqual(errs, [])
            self.assertEqual(len(records), 2)

            r_absent, r_padded = records
            self.assertEqual(r_absent["col_stride"], 32)
            self.assertEqual(r_absent["strides"], {"a": [1, 32]})
            self.assertEqual(r_absent["layout_class"], "col-major")

            self.assertEqual(r_padded["col_stride"], 40)
            self.assertEqual(r_padded["strides"], {"a": [1, 40]})
            self.assertEqual(r_padded["layout_class"], "col-major-padded")

    def test_driver_bench_samples_missing_layout_and_strides_is_refused(self):
        manifest = {
            "schema": "driver-bench/1",
            "harness": {"commit": "8281493b974f6825d84c1154688394602bfbde1d", "dirty": False, "path": "driver-bench"},
            "host": {"model": "AMD Ryzen AI MAX+ 395", "os": "Linux", "machine": "x86_64", "cpus": 16},
            "binaries": {"colmat-next": "bin/next"},
            "environment": {},
            "placement": "0",
            "provenance": {"order": "abba"},
        }
        bare_sample = {
            "schema": "driver-bench/1",
            "primitive": "lu",
            "dtype": "f64",
            "m": 64,
            "n": 64,
            "k": None,
            "candidate": "colmat-next",
            "width_requested": 1,
            "width_effective": 1,
            "isa": "x86_64+avx512f+avx2+fma",
            "toolchain": "rustc 1.90.0",
            "revisions": {"colmat-next": "7e451e547bb1"},
            "rep": 0,
            "sample": 0,
            "ns": 12000,
        }
        bad_cases = [
            ("neither_flags_nor_strides", {}),
            ("empty_flags_no_strides", {"flags": {}}),
            ("ld_pad_only_no_layout_or_strides", {"flags": {"ld_pad": 0}}),
            ("single_stride_no_flags", {"row_stride": 1}),
            ("padded_layout_without_stride_or_ld_pad", {"flags": {"layout": "col-major-padded"}, "row_stride": 1}),
            ("ambiguous_1x1_strides_no_flags", {"m": 1, "n": 1, "row_stride": 1, "col_stride": 1}),
        ]
        for label, extra in bad_cases:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                run_dir = pathlib.Path(tmp)
                (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
                sample = {**bare_sample, **extra}
                (run_dir / "samples.jsonl").write_text(json.dumps(sample) + "\n", encoding="utf-8")
                with self.assertRaises(probe_record.ProbeRecordError) as ctx:
                    probe_record.load_driver_bench_as_probe(run_dir)
                self.assertIn("refusing to invent", str(ctx.exception))

        # Unambiguous recorded strides without flags succeed and do not fabricate a flags dict.
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            sample = {**bare_sample, "row_stride": 1, "col_stride": 64}
            (run_dir / "samples.jsonl").write_text(json.dumps(sample) + "\n", encoding="utf-8")
            records, errs = probe_record.validate_probe_path(run_dir)
            self.assertEqual(errs, [])
            self.assertEqual(len(records), 1)
            self.assertIsNone(records[0]["flags"])
            self.assertEqual(records[0]["layout_class"], "col-major")
            self.assertEqual(records[0]["strides"], {"a": [1, 64]})

    def test_driver_bench_summary_malformed_rows_refused_and_spaced_separator_accepted(self):
        base_manifest = json.loads((DRIVER_BENCH_RUN / "manifest.json").read_text(encoding="utf-8"))
        base_manifest["provenance"] = {
            "width_requested": 1,
            "width_effective": 1,
            "layout_class": "col-major",
            "order": "abba",
        }
        header_and_row = "\n".join(
            [
                "Host: Apple M1 Pro (arm64, aarch64+neon), placement: unpinned. rustc 1.90.0 (1159e78c4 2025-09-14).",
                "Revisions: colmat-next `7e451e547bb1`, colmat-rs `55bf149f2270`; harness `8281493b974f`.",
                "",
                "| primitive | dtype | n | candidate | median µs | IQR µs | min µs | rep medians µs | ratio |",
                "| --- | --- | ---: | --- | ---: | ---: | ---: | --- | ---: |",
                "| llt | c64 | 16 | colmat-next | 0.75 | 0.75–0.792 | 0.708 | 0.75 / 0.75 | 1.12 |",
            ]
        )
        # Spaced separator (`| --- | ... |`) must be accepted.
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "manifest.json").write_text(json.dumps(base_manifest), encoding="utf-8")
            (run_dir / "summary.md").write_text(header_and_row + "\n", encoding="utf-8")
            records, errs = probe_record.validate_probe_path(run_dir)
            self.assertEqual(errs, [])
            self.assertEqual(len(records), 1)

        # Partially corrupt summary with a short, over-wide, or non-ratio 9th cell must raise.
        for label, bad_row, expected_err in (
            ("short_row", "| llt | c64 | 16 | colmat-rs | 0.667 |", "malformed summary table row"),
            (
                "extra_col_row",
                "| llt | c64 | 16 | colmat-rs | 0.667 | 0.667–0.708 | 0.625 | 0.708 / 0.667 |  | extra |",
                "malformed summary table row",
            ),
            (
                "garbage_9th_cell",
                "| llt | c64 | 16 | colmat-rs | 0.667 | 0.667–0.708 | 0.625 | 0.708 / 0.667 | not-a-ratio |",
                "invalid 9th column",
            ),
        ):
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                run_dir = pathlib.Path(tmp)
                (run_dir / "manifest.json").write_text(json.dumps(base_manifest), encoding="utf-8")
                (run_dir / "summary.md").write_text(header_and_row + "\n" + bad_row + "\n", encoding="utf-8")
                with self.assertRaises(probe_record.ProbeRecordError) as ctx:
                    probe_record.load_driver_bench_as_probe(run_dir)
                self.assertIn(expected_err, str(ctx.exception))

        # 8-column header followed by a 9-column row must raise.
        header_8col = "\n".join(
            [
                "Host: Apple M1 Pro (arm64, aarch64+neon), placement: unpinned. rustc 1.90.0 (1159e78c4 2025-09-14).",
                "Revisions: colmat-next `7e451e547bb1`; harness `8281493b974f`.",
                "",
                "| primitive | dtype | n | candidate | median µs | IQR µs | min µs | rep medians µs |",
                "| --- | --- | ---: | --- | ---: | ---: | ---: | --- |",
                "| llt | c64 | 16 | colmat-next | 0.75 | 0.75–0.792 | 0.708 | 0.75 / 0.75 | 1.12 |",
            ]
        )
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "manifest.json").write_text(json.dumps(base_manifest), encoding="utf-8")
            (run_dir / "summary.md").write_text(header_8col + "\n", encoding="utf-8")
            with self.assertRaises(probe_record.ProbeRecordError) as ctx:
                probe_record.load_driver_bench_as_probe(run_dir)
            self.assertIn("malformed summary table row", str(ctx.exception))

    def test_grouping_does_not_merge_disagreeing_metadata(self):
        # 1. driver-bench/1 samples path: disagreeing stride / flags / scratch_bytes / residual stay distinct.
        manifest = {
            "schema": "driver-bench/1",
            "harness": {"commit": "8281493b974f6825d84c1154688394602bfbde1d", "dirty": False, "path": "driver-bench"},
            "host": {"model": "AMD Ryzen AI MAX+ 395", "os": "Linux", "machine": "x86_64", "cpus": 16},
            "binaries": {"colmat-next": "bin/next"},
            "environment": {},
            "placement": "0",
            "provenance": {"order": "abba"},
        }
        base_db = {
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
            "ns": 10000,
        }
        for label, overrides in (
            ("col_stride", {"col_stride": 72}),
            ("flags", {"flags": {"layout": "col-major", "note": "alt"}}),
            ("scratch_bytes", {"scratch_bytes": 8192}),
            ("residual", {"residual": 1.25}),
        ):
            with self.subTest(path="driver-bench", diff=label), tempfile.TemporaryDirectory() as tmp:
                run_dir = pathlib.Path(tmp)
                (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
                other = {**copy.deepcopy(base_db), **overrides, "rep": 1, "ns": 20000}
                (run_dir / "samples.jsonl").write_text(
                    json.dumps(base_db) + "\n" + json.dumps(other) + "\n", encoding="utf-8"
                )
                recs = probe_record.load_driver_bench_as_probe(run_dir)
                self.assertEqual(len(recs), 2, (label, recs))
                self.assertEqual([r["timing"]["median_ns"] for r in recs], [10000.0, 20000.0])

        # 2. colmat-tune/1 path: disagreeing strides / flags / scratch_bytes / residual stay distinct.
        base_tune = json.loads(TUNE_FIXTURE.read_text(encoding="utf-8").splitlines()[0])
        for label, overrides in (
            ("strides", {"strides": {**base_tune["strides"], "d": [1, 32]}}),
            ("flags", {"flags": {**base_tune["flags"], "accum": "add"}}),
            ("scratch_bytes", {"scratch_bytes": 4096}),
            ("residual", {"residual": 9.9e-15}),
        ):
            with self.subTest(path="colmat-tune", diff=label), tempfile.TemporaryDirectory() as tmp:
                p = pathlib.Path(tmp) / "samples.jsonl"
                other = {**copy.deepcopy(base_tune), **overrides, "rep": 1, "ns": 9000}
                p.write_text(json.dumps(base_tune) + "\n" + json.dumps(other) + "\n", encoding="utf-8")
                recs = probe_record.load_colmat_tune_as_probe(p)
                self.assertEqual(len(recs), 2, (label, recs))
                self.assertEqual([r["timing"]["median_ns"] for r in recs], [1000.0, 9000.0])

    def test_driver_bench_missing_harness_commit_raises_explicit_error(self):
        # 1. samples path without harness commit in manifest or harness_rev
        manifest_no_harness = {
            "schema": "driver-bench/1",
            "host": {"model": "AMD Ryzen AI MAX+ 395", "os": "Linux", "machine": "x86_64", "cpus": 16},
            "binaries": {"colmat-next": "bin/next"},
            "environment": {},
            "placement": "0",
            "provenance": {
                "width_requested": 1,
                "width_effective": 1,
                "layout_class": "col-major",
                "order": "abba",
            },
        }
        sample = {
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
            "rep": 0,
            "sample": 0,
            "ns": 16400,
        }
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "manifest.json").write_text(json.dumps(manifest_no_harness), encoding="utf-8")
            (run_dir / "samples.jsonl").write_text(json.dumps(sample) + "\n", encoding="utf-8")
            with self.assertRaises(probe_record.ProbeRecordError) as ctx:
                probe_record.load_driver_bench_as_probe(run_dir)
            self.assertEqual(str(ctx.exception), "harness commit not recorded in manifest/summary")

        # 2. summary path without harness commit in manifest or summary Revisions header
        summary_no_harness = "\n".join(
            [
                "Host: Apple M1 Pro (arm64, aarch64+neon), placement: unpinned. rustc 1.90.0 (1159e78c4 2025-09-14).",
                "Revisions: colmat-next `7e451e547bb1`, colmat-rs `55bf149f2270`.",
                "",
                "| primitive | dtype | n | candidate | median µs | IQR µs | min µs | rep medians µs | ratio |",
                "|---|---|---:|---|---:|---:|---:|---|---:|",
                "| llt | c64 | 16 | colmat-next | 0.75 | 0.75–0.792 | 0.708 | 0.75 / 0.75 | 1.12 |",
            ]
        )
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "manifest.json").write_text(json.dumps(manifest_no_harness), encoding="utf-8")
            (run_dir / "summary.md").write_text(summary_no_harness + "\n", encoding="utf-8")
            with self.assertRaises(probe_record.ProbeRecordError) as ctx:
                probe_record.load_driver_bench_as_probe(run_dir)
            self.assertEqual(str(ctx.exception), "harness commit not recorded in manifest/summary")

    def test_driver_bench_samples_conflicting_harness_commit_is_refused(self):
        h_manifest = "8281493b974f6825d84c1154688394602bfbde1d"
        h_other = "1111111111111111111111111111111111111111"
        manifest = {
            "schema": "driver-bench/1",
            "harness": {"commit": h_manifest, "dirty": False, "path": "driver-bench"},
            "host": {"model": "AMD Ryzen AI MAX+ 395", "os": "Linux", "machine": "x86_64", "cpus": 16},
            "binaries": {"colmat-next": "bin/next"},
            "environment": {},
            "placement": "0",
            "provenance": {"order": "abba"},
        }
        base_sample = {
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
            "revisions": {"colmat-next": "7e451e547bb1", "harness": h_manifest, "harness_dirty": False},
            "rep": 0,
            "sample": 0,
            "ns": 16400,
        }
        # Matching sample revisions.harness succeeds.
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            (run_dir / "samples.jsonl").write_text(json.dumps(base_sample) + "\n", encoding="utf-8")
            records, errs = probe_record.validate_probe_path(run_dir)
            self.assertEqual(errs, [])
            self.assertEqual(records[0]["revisions"]["harness"], h_manifest)

        # Conflicting sample revisions.harness or revisions.harness_dirty is refused.
        for label, bad_revs, expected_err in (
            (
                "harness_commit",
                {"colmat-next": "7e451e547bb1", "harness": h_other},
                "conflicting harness commit",
            ),
            (
                "harness_dirty",
                {"colmat-next": "7e451e547bb1", "harness": h_manifest, "harness_dirty": True},
                "conflicting harness_dirty",
            ),
        ):
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                run_dir = pathlib.Path(tmp)
                (run_dir / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
                bad = {**copy.deepcopy(base_sample), "revisions": bad_revs}
                (run_dir / "samples.jsonl").write_text(json.dumps(bad) + "\n", encoding="utf-8")
                with self.assertRaises(probe_record.ProbeRecordError) as ctx:
                    probe_record.load_driver_bench_as_probe(run_dir)
                self.assertIn(expected_err, str(ctx.exception))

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
        self.assertEqual(len(grids), 23)
        self.assertIn("B2-stride-270", grids)
        self.assertIn("B2-trsm-upanel-234", grids)
        self.assertEqual({g["class"] for g in grids.values()}, set(probe_record.PROBE_CLASSES))
        sub_grids, sub_errs = probe_grid.validate_all_probe_grids(
            PROBES_DIR / "b2-stride", root=ROOT, require_all_classes=False
        )
        self.assertEqual(sub_errs, [])
        self.assertEqual(set(sub_grids), {"B2-stride-270", "B2-trsm-upanel-234"})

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
        # evo2-zen5-16c-smt-off is recorded inside evo2 Slurm jobs (#246).
        self.assertEqual(plan["placement"], "allocated")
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

    def test_b2_stride_sensitivity_has_no_ld_pad_contradiction(self):
        b2_grid = probe_grid.load_probe_grid(PROBES_DIR / "B2-stride-sensitivity.yaml")
        cells = probe_grid.expand_probe_cells(b2_grid)
        # 1 width x 2 primitives (gemm, trsm) x 1 dtype x 1 base order (f) x 4 shapes = 8 cells
        self.assertEqual(len(cells), 8)
        for cell in cells:
            self.assertIsNone(cell["ld_pad"])
            self.assertEqual(cell["order"], "f")
            cand_pairs = {(c["name"], c["knob_value"], c["ld_pad"]) for c in cell["candidates"]}
            self.assertEqual(cand_pairs, {("pad-0", 0, 0), ("pad-8", 8, 8)})

        # Putting ld_pad in both orders and candidates must be refused by load_probe_grid.
        b2_bad = yaml.safe_load((PROBES_DIR / "B2-stride-sensitivity.yaml").read_text(encoding="utf-8"))
        b2_bad["orders"] = [
            {"name": "f-pow2", "order": "f", "ld_pad": 0, "layout_class": "col-major-pow2"},
            {"name": "f-pad8", "order": "f", "ld_pad": 8, "layout_class": "col-major-padded"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "B2-bad.yaml"
            p.write_text(yaml.safe_dump(b2_bad), encoding="utf-8")
            with self.assertRaises(probe_grid.ProbeGridError):
                probe_grid.load_probe_grid(p)

    def test_producer_pending_grids_refuse_records(self):
        wired_ids = set()
        pending_ids = set()
        for path in sorted(PROBES_DIR.glob("*.yaml")):
            g = probe_grid.load_probe_grid(path)
            if g["producer"]["status"] == "wired":
                wired_ids.add(g["id"])
            else:
                pending_ids.add(g["id"])
                expected_tracking = {
                    "T4-placement": "tensor4all/colmat-next-rs#79",
                }.get(g["id"], "tensor4all/colmat-benchmark#290")
                self.assertEqual(g["producer"]["tracking_issue"], expected_tracking)
        self.assertEqual(
            wired_ids,
            {
                "T3-width-choice",
                "V-driver-validation",
                "C-contract",
                "M-machine-state",
                "B2-stride-sensitivity",
                "T1-team-sync",
                "T1c-team-contention",
                "T4p-placement-policy",
                "D-driver-constants",
                "K1-register-tile",
                "B1-cache-blocking",
                "F1-call-counts",
                "F2-fixed-cost",
                "S2-kernel-ab",
                "S1-kernel-route",
                "K2-leaf-kernels",
                "F3-scratch-bounds",
                "K3-copy-packing",
            },
        )
        self.assertEqual(len(pending_ids), 3)
        k1 = probe_grid.load_probe_grid(PROBES_DIR / "K1-register-tile.yaml")
        self.assertNotIn(k1["id"], pending_ids)
        self.assertEqual(k1["producer"]["status"], "wired")
        self.assertEqual(k1["producer"]["requires"], ["slurm_job_id"])
        self.assertEqual(k1["producer"]["entrypoint"], "scripts/probe_k1.py")

        # check_record_against_grid must refuse records for any producer-pending grid.
        t2_grid = probe_grid.load_probe_grid(PROBES_DIR / "T2-team-decomposition.yaml")
        errs_t2 = probe_grid.check_record_against_grid(_base_timing_record(), t2_grid)
        self.assertTrue(any("producer-pending" in e for e in errs_t2), errs_t2)

        o_grid = probe_grid.load_probe_grid(PROBES_DIR / "O-overlap-stages.yaml")
        errs_o = probe_grid.check_record_against_grid(_base_counting_record("F1"), o_grid)
        self.assertTrue(any("producer-pending" in e for e in errs_o), errs_o)

    def test_shapes_reserved_for_a_target_carry_their_own_source_stride(self):
        grid = probe_grid.load_probe_grid(PROBES_DIR / "K3-copy-packing.yaml")
        cells = probe_grid.expand_probe_cells(grid)
        staged = [c for c in cells if c["primitive"] == "stage_rhs"]
        self.assertEqual({c["group"] for c in staged}, {"rhs-staging"})
        self.assertEqual({c["group"] for c in cells if c["primitive"] != "stage_rhs"}, {"copy-sizes"})
        # Column-major only, once per shape, with the padding that gives the declared stride.
        self.assertEqual([(c["order"], c["m"] + c["ld_pad"]) for c in staged], [("f", 512)] * 4)
        self.assertEqual({c["layout_class"] for c in staged}, {"col-major-padded"})

        rec = _base_timing_record()
        rec.update(
            {
                "class": "K3", "probe": grid["probe"], "knob": grid["knob"], "knob_value": "default",
                "primitive": "stage_rhs", "driver": None, "m": 32, "n": 32, "k": None,
                "strides": {"a": [1, 512]}, "row_stride": 1, "col_stride": 512,
                "layout_class": "col-major-padded", "flags": {"order": "f", "ld_pad": 480},
            }
        )
        errs = probe_grid.check_record_against_grid(rec, grid)
        self.assertFalse([e for e in errs if "shape" in e or "layout_class" in e or "ld_pad" in e], errs)
        # The staging shape is not a copy shape, and a copy stride is not the staging stride.
        errs = probe_grid.check_record_against_grid(dict(rec, m=128, n=64, primitive="tri_copy"), grid)
        self.assertTrue(any("undeclared shape" in e for e in errs), errs)
        unpadded = dict(rec, strides={"a": [1, 32]}, col_stride=32, layout_class="col-major",
                        flags={"order": "f", "ld_pad": 0})
        errs = probe_grid.check_record_against_grid(unpadded, grid)
        self.assertTrue(any("undeclared layout_class" in e for e in errs), errs)

    def test_duplicate_shape_validation_checks_per_target_overlap(self):
        base = yaml.safe_load((PROBES_DIR / "K3-copy-packing.yaml").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "grid.yaml"

            # Overlapping targets for the same dimensions must be rejected.
            overlap = copy.deepcopy(base)
            overlap["shapes"] = {
                "copy-sizes": [{"m": 32, "n": 32}],
                "rhs-staging": [
                    {"m": 32, "n": 32, "ld": 512, "targets": ["stage_rhs"]},
                    {"m": 32, "n": 32, "ld": 512, "targets": ["stage_rhs", "layout_copy"]},
                ],
            }
            p.write_text(yaml.safe_dump(overlap), encoding="utf-8")
            with self.assertRaisesRegex(probe_grid.ProbeGridError, "duplicate shape"):
                probe_grid.load_probe_grid(p)

            # Same dimensions for disjoint target lists must still be allowed.
            disjoint = copy.deepcopy(base)
            disjoint["shapes"] = {
                "copy-sizes": [{"m": 32, "n": 32}],
                "rhs-staging": [
                    {"m": 32, "n": 32, "ld": 512, "targets": ["stage_rhs"]},
                    {"m": 32, "n": 32, "targets": ["layout_copy"]},
                ],
            }
            p.write_text(yaml.safe_dump(disjoint), encoding="utf-8")
            grid = probe_grid.load_probe_grid(p)
            cells = probe_grid.expand_probe_cells(grid)
            keys = [
                (c["primitive"], c["dtype"], c["m"], c["n"], c["k"], c["order"], c["width_requested"])
                for c in cells
            ]
            self.assertEqual(len(keys), len(set(keys)))
            self.assertEqual(
                sum(1 for c in cells if c["primitive"] == "stage_rhs" and (c["m"], c["n"]) == (32, 32)),
                1,
            )
            self.assertEqual(
                sum(1 for c in cells if c["primitive"] == "layout_copy" and (c["m"], c["n"]) == (32, 32)),
                2,
            )

    def test_fixed_stride_shape_emits_once_with_multiple_col_major_orders(self):
        base = yaml.safe_load((PROBES_DIR / "K3-copy-packing.yaml").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as td:
            p = pathlib.Path(td) / "grid.yaml"

            # Two named column-major orders must still emit each fixed-stride shape only once.
            multi_f = copy.deepcopy(base)
            multi_f["orders"] = [
                {"name": "f", "order": "f", "ld_pad": 0},
                {"name": "f-padded", "order": "f", "ld_pad": 8},
                {"name": "c", "order": "c", "ld_pad": 0},
            ]
            p.write_text(yaml.safe_dump(multi_f), encoding="utf-8")
            grid = probe_grid.load_probe_grid(p)
            cells = probe_grid.expand_probe_cells(grid)
            staged = [c for c in cells if c["primitive"] == "stage_rhs"]
            self.assertEqual(len(staged), 4)
            self.assertEqual([(c["m"], c["n"], c["order"], c["order_name"], c["m"] + c["ld_pad"]) for c in staged], [
                (16, 32, "f", "f", 512),
                (32, 32, "f", "f", 512),
                (64, 64, "f", "f", 512),
                (128, 64, "f", "f", 512),
            ])
            self.assertEqual(probe_grid.expand_probe_cells(grid, orders=["c"], targets=["stage_rhs"]), [])

            # A fixed-stride shape without any column-major order is rejected.
            no_f = copy.deepcopy(base)
            no_f["orders"] = [{"name": "c", "order": "c", "ld_pad": 0}]
            p.write_text(yaml.safe_dump(no_f), encoding="utf-8")
            with self.assertRaisesRegex(probe_grid.ProbeGridError, "column-major"):
                probe_grid.load_probe_grid(p)

    def test_nothing_timed_that_is_not_declared(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        with self.assertRaises(probe_grid.ProbeGridError):
            probe_grid.expand_probe_cells(t3_grid, widths=[16])
        with self.assertRaises(probe_grid.ProbeGridError):
            probe_grid.expand_probe_cells(t3_grid, dtypes=["f32"])
        with self.assertRaises(probe_grid.ProbeGridError):
            probe_grid.expand_probe_cells(t3_grid, candidates=["undeclared-arm"])

        good = _base_t3_record()
        self.assertEqual(probe_grid.check_record_against_grid(good, t3_grid), [])

        undeclared_shape = _base_t3_record(
            m=333, n=333, k=333, col_stride=333, strides={"a": [1, 333], "b": [1, 333], "c": [1, 333]}
        )
        errs_shape = probe_grid.check_record_against_grid(undeclared_shape, t3_grid)
        self.assertTrue(any("undeclared shape" in e for e in errs_shape), errs_shape)

        undeclared_knob = _base_t3_record(knob_value=3)
        errs_knob = probe_grid.check_record_against_grid(undeclared_knob, t3_grid)
        self.assertTrue(any("undeclared knob_value" in e for e in errs_knob), errs_knob)

        undeclared_width = _base_t3_record(width_requested=16, width_effective=1)
        errs_w = probe_grid.check_record_against_grid(undeclared_width, t3_grid)
        self.assertTrue(any("undeclared width_requested" in e for e in errs_w), errs_w)

        # Wired counting grid copy matches a valid F1 record and rejects undeclared driver
        f1_wired = copy.deepcopy(probe_grid.load_probe_grid(PROBES_DIR / "F1-call-counts.yaml"))
        f1_wired["producer"] = {"status": "wired", "entrypoint": "scripts/probe_grid.py"}
        self.assertEqual(probe_grid.check_record_against_grid(_base_counting_record("F1"), f1_wired), [])
        undeclared_drv = _base_counting_record("F1", driver="svd")
        self.assertTrue(any("undeclared driver" in e for e in probe_grid.check_record_against_grid(undeclared_drv, f1_wired)))

    def test_f3_scratch_bounds_gemm_cells_have_positive_k_and_validate(self):
        f3_grid = probe_grid.load_probe_grid(PROBES_DIR / "F3-scratch-bounds.yaml")
        cells = probe_grid.expand_probe_cells(f3_grid)
        gemm_cells = [c for c in cells if c["primitive"] == "gemm"]
        self.assertEqual(len(gemm_cells), 12)
        for c in gemm_cells:
            self.assertIsInstance(c["k"], int)
            self.assertGreater(c["k"], 0)

        # Wired copy of F3 accepts a valid gemm record with real positive k; gemm with k=None is still refused.
        f3_wired = copy.deepcopy(f3_grid)
        f3_wired["producer"] = {"status": "wired", "entrypoint": "scripts/probe_grid.py"}
        rec_f3_gemm = _base_timing_record(
            **{
                "class": "F3",
                "probe": "scratch-bounds",
                "knob": "scratch_policy",
                "knob_value": "default",
                "primitive": "gemm",
                "driver": None,
                "dtype": "f64",
                "m": 64,
                "n": 64,
                "k": 64,
                "row_stride": 1,
                "col_stride": 64,
                "strides": {"a": [1, 64], "b": [1, 64], "c": [1, 64]},
                "candidate": "default",
                "counters": {"scratch_bytes": 65536, "scratch_high_water_bytes": 32768},
                "timing": {
                    "median_ns": 12000.0,
                    "iqr_ns": 200.0,
                    "min_ns": 11800.0,
                    "rep_medians_ns": [11900.0, 12000.0, 12100.0],
                    "sample_count": 33,
                    "order": "fixed",
                },
            }
        )
        self.assertEqual(probe_record.validate_probe_record(rec_f3_gemm), [])
        self.assertEqual(probe_grid.check_record_against_grid(rec_f3_gemm, f3_wired), [])

        rec_f3_null_k = copy.deepcopy(rec_f3_gemm)
        rec_f3_null_k["k"] = None
        self.assertTrue(any("'k'" in e for e in probe_record.validate_probe_record(rec_f3_null_k)))

        # A mixed-target grid declaring primitive 'gemm' alongside 2D (k=None) shapes must be refused at load time.
        f3_bad = yaml.safe_load((PROBES_DIR / "F3-scratch-bounds.yaml").read_text(encoding="utf-8"))
        f3_bad["shapes"] = {"scratch-sizes": [{"m": 64, "n": 64}, {"m": 256, "n": 256}]}
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "F3-bad.yaml"
            p.write_text(yaml.safe_dump(f3_bad), encoding="utf-8")
            with self.assertRaises(probe_grid.ProbeGridError):
                probe_grid.load_probe_grid(p)

    def test_check_record_cross_checks_candidate_kernel_and_placement_policy(self):
        # 1. T3: rec["candidate"] contradicts declared candidate name for knob_value
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        bad_cand = _base_t3_record(knob_value=1, candidate="team-8")
        errs_cand = probe_grid.check_record_against_grid(bad_cand, t3_grid)
        self.assertTrue(any("candidate" in e for e in errs_cand), errs_cand)

        # 2. S2: rec["kernel"] (and rec["candidate"]) contradicts declared candidate kernel
        s2_wired = copy.deepcopy(probe_grid.load_probe_grid(PROBES_DIR / "S2-kernel-ab.yaml"))
        s2_wired["producer"] = {"status": "wired", "entrypoint": "scripts/probe_grid.py"}
        s2_good = _base_timing_record(
            **{
                "class": "S2",
                "probe": "gemm-force-kernel",
                "knob": "kernel",
                "knob_value": "gemm:x86_avx2",
                "candidate": "avx2",
                "kernel": "avx2",
                "timing": {
                    "median_ns": 120000.0,
                    "iqr_ns": 800.0,
                    "min_ns": 119000.0,
                    "rep_medians_ns": [119800.0, 120000.0, 120200.0],
                    "sample_count": 33,
                    "order": "abba",
                },
            }
        )
        self.assertEqual(probe_grid.check_record_against_grid(s2_good, s2_wired), [])
        s2_bad_kernel = copy.deepcopy(s2_good)
        s2_bad_kernel["kernel"] = "avx512"
        errs_s2 = probe_grid.check_record_against_grid(s2_bad_kernel, s2_wired)
        self.assertTrue(any("kernel" in e for e in errs_s2), errs_s2)

        # 3. T4p: rec["placement"]["policy"] contradicts declared candidate placement_policy
        t4p_wired = copy.deepcopy(probe_grid.load_probe_grid(PROBES_DIR / "T4p-placement-policy.yaml"))
        t4p_wired["producer"] = {"status": "wired", "entrypoint": "scripts/probe_grid.py"}
        t4p_good = _base_timing_record(
            **{
                "class": "T4p",
                "probe": "team-placement-policy",
                "knob": "placement_policy",
                "knob_value": "close",
                "candidate": "close",
                "width_requested": 8,
                "width_effective": 8,
                "placement": {"mode": "declared", "cpus": "0-7", "l3_domain": "0", "node": "0", "policy": "close"},
            }
        )
        self.assertEqual(probe_grid.check_record_against_grid(t4p_good, t4p_wired), [])
        t4p_bad_policy = copy.deepcopy(t4p_good)
        t4p_bad_policy["placement"]["policy"] = "spread"
        errs_t4p = probe_grid.check_record_against_grid(t4p_bad_policy, t4p_wired)
        self.assertTrue(any("placement.policy" in e for e in errs_t4p), errs_t4p)

    def test_native_timing_order_single_or_unknown_is_refused(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        for bad_order in ("single", "unknown"):
            with self.subTest(order=bad_order):
                rec = _base_t3_record()
                rec["timing"] = dict(rec["timing"], order=bad_order)
                errs = probe_grid.check_record_against_grid(rec, t3_grid, legacy=False)
                self.assertTrue(any("timing.order" in e for e in errs), (bad_order, errs))
                # Legacy records remain exempt.
                self.assertEqual(probe_grid.check_record_against_grid(rec, t3_grid, legacy=True), [])

    def test_native_timing_grids_refuse_unpinned_or_unknown_placement(self):
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")
        v_grid = probe_grid.load_probe_grid(PROBES_DIR / "V-driver-validation.yaml")

        v_base = _base_timing_record(
            **{
                "class": "V",
                "probe": "driver-bench",
                "knob": "candidate",
                "knob_value": "colmat-next",
                "candidate": "colmat-next",
                "primitive": None,
                "driver": "llt",
                "dtype": "f64",
                "m": 64,
                "n": 64,
                "k": None,
                "row_stride": 1,
                "col_stride": 64,
                "strides": {"a": [1, 64]},
                "width_requested": 1,
                "width_effective": 1,
                "kernel": None,
                "timing": {
                    "median_ns": 20000.0,
                    "iqr_ns": 200.0,
                    "min_ns": 19800.0,
                    "rep_medians_ns": [19900.0, 20100.0],
                    "sample_count": 22,
                    "order": "abba",
                },
            }
        )

        for grid_label, grid, make_rec in (
            ("T3", t3_grid, _base_t3_record),
            ("V", v_grid, lambda **kw: {**copy.deepcopy(v_base), **kw}),
        ):
            for bad_mode in ("unpinned", "unknown"):
                with self.subTest(grid=grid_label, mode=bad_mode):
                    rec = make_rec(placement={"mode": bad_mode, "cpus": None, "l3_domain": None, "node": None})
                    errs = probe_grid.check_record_against_grid(rec, grid, legacy=False)
                    self.assertTrue(any("placement.mode" in e for e in errs), (grid_label, bad_mode, errs))
                    # Legacy imports remain accepted.
                    self.assertEqual(probe_grid.check_record_against_grid(rec, grid, legacy=True), [])

            for good_mode in ("declared", "allocated"):
                with self.subTest(grid=grid_label, mode=good_mode):
                    rec = make_rec(placement={"mode": good_mode, "cpus": "0", "l3_domain": "0", "node": "0"})
                    self.assertEqual(probe_grid.check_record_against_grid(rec, grid, legacy=False), [])

        # Counting grids do not require pinning, so unpinned remains valid on native F1.
        f1_wired = copy.deepcopy(probe_grid.load_probe_grid(PROBES_DIR / "F1-call-counts.yaml"))
        f1_wired["producer"] = {"status": "wired", "entrypoint": "scripts/probe_grid.py"}
        self.assertEqual(probe_grid.check_record_against_grid(_base_counting_record("F1"), f1_wired, legacy=False), [])

    def test_rep_medians_and_sample_count_checked_against_min_sets_and_repetitions(self):
        # T3 grid declares noise_rule.min_sets=2, repetitions={sets: 5, samples: 11, max_samples: 201}.
        t3_grid = probe_grid.load_probe_grid(PROBES_DIR / "T3-width-choice.yaml")

        # Exact review regression case: 1 rep median and sample_count=1 on native T3 must be rejected.
        rec_one = _base_t3_record()
        rec_one["timing"] = dict(rec_one["timing"], rep_medians_ns=[120000.0], sample_count=1)
        errs_one = probe_grid.check_record_against_grid(rec_one, t3_grid, legacy=False)
        self.assertTrue(any("min_sets" in e for e in errs_one), errs_one)
        self.assertTrue(any("sample_count" in e for e in errs_one), errs_one)

        bad_cases = [
            (
                "too_many_sets",
                [120000.0] * 6,
                66,
                "repetitions.sets",
            ),
            (
                "too_few_samples_for_sets",
                [119800.0, 120000.0, 120200.0],
                32,
                "repetitions.samples",
            ),
            (
                "too_many_samples_for_sets",
                [119800.0, 120000.0, 120200.0],
                604,
                "repetitions.max_samples",
            ),
            (
                "sample_count_less_than_rep_medians",
                [119800.0, 120000.0, 120200.0],
                2,
                "rep_medians_ns",
            ),
            (
                "native_null_sample_count",
                [119800.0, 120000.0, 120200.0],
                None,
                "sample_count",
            ),
        ]
        for label, rep_meds, sc, expected_substr in bad_cases:
            with self.subTest(label=label):
                rec = _base_t3_record()
                rec["timing"] = dict(rec["timing"], rep_medians_ns=rep_meds, sample_count=sc)
                errs = probe_grid.check_record_against_grid(rec, t3_grid, legacy=False)
                self.assertTrue(any(expected_substr in e for e in errs), (label, errs))

        # Valid boundary cases on native T3 pass.
        for label, rep_meds, sc in (
            ("at_min_sets_min_samples", [119900.0, 120100.0], 22),
            ("at_max_sets_min_samples", [119800.0, 119900.0, 120000.0, 120100.0, 120200.0], 55),
            ("at_max_sets_max_samples", [119800.0, 119900.0, 120000.0, 120100.0, 120200.0], 1005),
        ):
            with self.subTest(label=label):
                rec = _base_t3_record()
                rec["timing"] = dict(rec["timing"], rep_medians_ns=rep_meds, sample_count=sc)
                self.assertEqual(probe_grid.check_record_against_grid(rec, t3_grid, legacy=False), [])


class TestProbeCLI(unittest.TestCase):
    def test_cli_validate_and_check_records(self):
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS / "probe_record.py"), "validate", str(TUNE_FIXTURE)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("class=T3", proc.stdout)

        # Provenance-free historical driver-bench summary is explicitly refused on CLI.
        proc_refused = subprocess.run(
            [sys.executable, str(SCRIPTS / "probe_record.py"), "validate", str(DRIVER_BENCH_RUN)],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(proc_refused.returncode, 0)
        self.assertIn("refusing to invent", proc_refused.stderr)

        proc_grids = subprocess.run(
            [sys.executable, str(SCRIPTS / "probe_grid.py"), "validate"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc_grids.returncode, 0, proc_grids.stderr)
        self.assertIn("23 probe grid(s)", proc_grids.stdout)

        proc_chk_t3 = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS / "probe_grid.py"),
                "check-records",
                "--grid",
                str(PROBES_DIR / "T3-width-choice.yaml"),
                str(TUNE_FIXTURE),
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc_chk_t3.returncode, 0, proc_chk_t3.stderr)
        self.assertIn("25 record(s)", proc_chk_t3.stdout)

        # Summary dir with explicit manifest provenance validates and passes V-grid CLI check.
        with tempfile.TemporaryDirectory() as tmp:
            v_dir = pathlib.Path(tmp)
            m = json.loads((DRIVER_BENCH_RUN / "manifest.json").read_text(encoding="utf-8"))
            m["provenance"] = {
                "width_requested": 1,
                "width_effective": 1,
                "layout_class": "col-major",
                "order": "abba",
            }
            (v_dir / "manifest.json").write_text(json.dumps(m), encoding="utf-8")
            (v_dir / "summary.md").write_text(
                (DRIVER_BENCH_RUN / "summary.md").read_text(encoding="utf-8"), encoding="utf-8"
            )
            proc_v_val = subprocess.run(
                [sys.executable, str(SCRIPTS / "probe_record.py"), "validate", str(v_dir)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc_v_val.returncode, 0, proc_v_val.stderr)
            self.assertIn("class=V", proc_v_val.stdout)

            proc_chk = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "probe_grid.py"),
                    "check-records",
                    "--grid",
                    str(PROBES_DIR / "V-driver-validation.yaml"),
                    str(v_dir),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc_chk.returncode, 0, proc_chk.stderr)
            self.assertIn("136 record(s)", proc_chk.stdout)


if __name__ == "__main__":
    unittest.main()

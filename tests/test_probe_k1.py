"""Fixed-input tests for the K1 microkernel producer (colmat-benchmark#268).

The cycle-counter samples are fixed stub values, so the FLOP/cycle and timing
reductions are deterministic and require no hardware, network, Matrix or GitHub.
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import probe_grid  # noqa: E402
import probe_k1  # noqa: E402
import probe_record  # noqa: E402

K1_GRID_PATH = ROOT / "benchmarks" / "probes" / "K1-register-tile.yaml"


def _context():
    return {
        "host_class": "x86_64-avx512-amd-zen5",
        "isa": "x86_64+avx512f+avx2+fma",
        "placement": {
            "mode": "declared",
            "cpus": "0",
            "l3_domain": "0-7",
            "node": "0",
        },
        "slurm_job_id": "4242",
        "freq_active_peak_min_khz": 2965000,
        "freq_active_core_ok": True,
        "revisions": {
            "colmat": "7b9ad9af145a9ee61eff22def10fdc9453562398",
            "harness": "a" * 40,
            "colmat_dirty": False,
            "harness_dirty": False,
        },
        "toolchain": {
            "rustc": "rustc 1.96.0 (test)",
            "target_cpu": "default",
            "target_features": "default",
        },
        "binary_sha256": "b" * 64,
        "kernel_crate": {
            "name": "t4a-private-gemm-x86",
            "crate": "private_gemm_x86",
            "version": "0.1.33",
            "source": "registry+https://github.com/rust-lang/crates.io-index",
            "checksum": "0" * 64,
        },
    }


def _raw_set(dtype: str, *, kernel="avx512-f64-512x4-48x4", isa="avx512", mr=48, n=4, ldc=4000):
    # A fixed batch of 11 samples (the grid's repetitions.samples) with stub cycle counts.
    ns = [4000.0, 6000.0, 5000.0, 7000.0, 5000.0, 6000.0, 4000.0, 5000.0, 7000.0, 6000.0, 5000.0]
    flops = 2.0 * mr * n * 56 if dtype != "c64" else 8.0 * mr * n * 56
    if dtype == "f32":
        flops = 2.0 * mr * n * 56
    # Stub cycle counter: 16000 cycles per sample gives flops/16000 FLOP/cycle.
    reps = 4
    fpc = [flops * reps / 16000.0] * len(ns)
    return {
        "status": "ok",
        "dtype": dtype,
        "m": mr,
        "n": n,
        "kc": 56,
        "residency": "l1",
        "isa": isa,
        "table": "512x4" if isa == "avx512" else "256",
        "kernel": kernel,
        "mr": mr,
        "rows": mr,
        "a_panels": 1,
        "c_tiles": 1,
        "ldc": ldc,
        "reps": reps,
        "samples": len(ns),
        "cycles_source": "stub:fixed-cycles",
        "perf_reject": None,
        "ghz_pre": None,
        "ghz_post": None,
        "flops_per_call": flops,
        "ns_samples": ns,
        "fpc_samples": fpc,
        "ns_min": min(ns),
        "ns_q1": 5000.0,
        "ns_median": 5000.0,
        "ns_q3": 6000.0,
        "fpc_q1": fpc[0],
        "fpc_median": fpc[0],
        "fpc_q3": fpc[0],
        "correctness": "ok",
    }


class TestK1Grid(unittest.TestCase):
    def test_wired_k1_grid_declares_all_dtypes_and_residencies(self):
        grid = probe_grid.load_probe_grid(K1_GRID_PATH)
        self.assertEqual(grid["id"], "K1-register-tile")
        self.assertEqual(grid["class"], "K1")
        self.assertEqual(grid["producer"]["status"], "wired")
        self.assertEqual(grid["producer"]["requires"], ["slurm_job_id"])
        self.assertEqual(grid["producer"]["entrypoint"], "scripts/probe_k1.py")
        self.assertEqual(grid["dtypes"], ["f64", "f32", "c64"])
        self.assertEqual(
            [c["knob_value"] for c in grid["candidates"]],
            ["l1", "l2", "cstream", "ccold"],
        )
        # Production tiles of all three dtypes are declared, including the AVX2 tile.
        shapes = {(s["m"], s["n"], s["k"]) for s in grid["shapes"]}
        self.assertIn((48, 4, 512), shapes)
        self.assertIn((24, 8, 512), shapes)
        self.assertIn((12, 4, 512), shapes)
        self.assertIn((96, 4, 512), shapes)
        self.assertIn((24, 4, 512), shapes)
        self.assertIn((6, 4, 512), shapes)
        self.assertTrue((ROOT / grid["producer"]["entrypoint"]).is_file())
        # No target-cpu=native build declaration anywhere in the grid.
        self.assertNotIn("target-cpu=native", json.dumps(grid))


class TestObserverCpus(unittest.TestCase):
    def test_parse_observer_cpus(self):
        self.assertEqual(probe_k1._parse_observer_cpus("8-15,24-31"),
                         list(range(8, 16)) + list(range(24, 32)))
        self.assertEqual(probe_k1._parse_observer_cpus("12"), [12])
        self.assertEqual(probe_k1._parse_observer_cpus([8, 9]), [8, 9])
        for bad in ("8-15,bad", "8,15-12", "8,", "8-", None, 8, [8, True], [8, "9"]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                probe_k1._parse_observer_cpus(bad)


class TestK1RecordBuilder(unittest.TestCase):
    def setUp(self):
        self.grid = probe_grid.load_probe_grid(K1_GRID_PATH)
        # Exercise structural grid checks separately from the pending producer gate.
        self.grid["producer"]["status"] = "wired"
        self.cell = {
            "class": "K1",
            "probe": self.grid["probe"],
            "knob": self.grid["knob"],
            "primitive": "microkernel_gemm",
            "driver": None,
            "dtype": "f64",
            "m": 48,
            "n": 4,
            "k": 56,
            "group": "production-tiles",
            "order": "packed",
            "order_name": "packed",
            "ld_pad": 0,
            "layout_class": "packed",
            "width_requested": 1,
            "candidates": self.grid["candidates"],
        }
        self.cand = self.grid["candidates"][0]  # l1-resident

    def test_record_validates_and_matches_declared_grid(self):
        raw_sets = {rep: _raw_set("f64") for rep in range(self.grid["repetitions"]["sets"])}
        rec = probe_k1.build_probe_record(
            grid=self.grid,
            cell=self.cell,
            candidate=self.cand,
            raw_sets=raw_sets,
            context=_context(),
        )
        self.assertEqual(probe_record.validate_probe_record(rec, strict_binary_sha256=True), [])
        self.assertEqual(probe_grid.check_record_against_grid(rec, self.grid), [])
        self.assertEqual(rec["knob_value"], "l1")
        self.assertEqual(rec["kernel"], "avx512-f64-512x4-48x4")
        self.assertEqual(rec["cycles_source"], "stub:fixed-cycles")
        self.assertEqual(rec["timing"]["order"], "abba")
        self.assertEqual(rec["timing"]["sample_count"], 5 * 11)
        self.assertEqual(len(rec["timing"]["rep_medians_ns"]), 5)
        # Logical B is k x n; packed B stores depth-major n-contiguous, so (row, col)=(n, 1).
        self.assertEqual(rec["strides"]["a"], [1, 48])
        self.assertEqual(rec["strides"]["b"], [4, 1])
        self.assertEqual(rec["strides"]["c"], [1, 4000])
        # Deterministic stub FLOP/cycle: flops_per_call * reps / 16000.
        expected_fpc = 2.0 * 48 * 4 * 56 * 4 / 16000.0
        self.assertAlmostEqual(rec["flop_per_cycle"]["median"], expected_fpc)
        self.assertAlmostEqual(rec["flop_per_cycle"]["q1"], expected_fpc)
        self.assertAlmostEqual(rec["timing"]["median_ns"], 5000.0)

    def test_cycle_source_must_match_and_calibration_is_kept_per_set(self):
        raw_sets = {
            rep: dict(_raw_set("f64"), cycles_source="add-chain", ghz_pre=ghz, ghz_post=ghz)
            for rep, ghz in enumerate((2.0, 2.1, 2.0, 2.0, 2.0))
        }
        kwargs = dict(grid=self.grid, cell=self.cell, candidate=self.cand,
                      raw_sets=raw_sets, context=_context())
        record = probe_k1.build_probe_record(**kwargs)
        self.assertIsNotNone(record["flop_per_cycle"])
        self.assertEqual(record["cycle_measurements_by_set"], [
            {"set": rep, "cycles_source": "add-chain",
             "clock_ghz_pre": raw["ghz_pre"], "clock_ghz_post": raw["ghz_post"]}
            for rep, raw in raw_sets.items()
        ])
        raw_sets[1]["cycles_source"] = "perf_event_open"
        with self.assertRaisesRegex(ValueError, "raw sets disagree on cycles_source"):
            probe_k1.build_probe_record(**kwargs)

    def test_f32_and_c64_cover_avx2_and_avx512_records(self):
        cases = [
            ("f32", 24, 4, 216, "avx2-f32-256-24x4", "avx2", 24),
            ("f32", 96, 4, 60, "avx512-f32-512x4-96x4", "avx512", 96),
            ("c64", 6, 4, 152, "avx2-c64-256-6x4", "avx2", 6),
            ("c64", 24, 4, 52, "avx512-c64-512x4-24x4", "avx512", 24),
        ]
        for dtype, m, n, k, kernel, isa, mr in cases:
            with self.subTest(dtype=dtype, kernel=kernel):
                cell = dict(self.cell, dtype=dtype, m=m, n=n, k=k)
                raw = _raw_set(
                    dtype,
                    kernel=kernel,
                    isa=isa,
                    mr=mr,
                    n=n,
                )
                raw["kc"] = k
                # keep flops consistent with k for this shape
                if dtype == "c64":
                    raw["flops_per_call"] = 8.0 * mr * n * k
                else:
                    raw["flops_per_call"] = 2.0 * mr * n * k
                raw["fpc_samples"] = [raw["flops_per_call"] * 4 / 16000.0] * 11
                raw_sets = {rep: dict(raw) for rep in range(self.grid["repetitions"]["sets"])}
                rec = probe_k1.build_probe_record(
                    grid=self.grid,
                    cell=cell,
                    candidate=self.cand,
                    raw_sets=raw_sets,
                    context=_context(),
                )
                self.assertEqual(probe_record.validate_probe_record(rec, strict_binary_sha256=True), [])
                self.assertEqual(probe_grid.check_record_against_grid(rec, self.grid), [])
                self.assertEqual(rec["kernel_isa"], isa)

    def test_withheld_fpc_is_kept_as_null(self):
        raw = _raw_set("f64")
        raw["fpc_samples"] = None
        raw["perf_reject"] = "perf_reject:4/4:x2.000"
        raw_sets = {rep: dict(raw) for rep in range(self.grid["repetitions"]["sets"])}
        rec = probe_k1.build_probe_record(
            grid=self.grid,
            cell=self.cell,
            candidate=self.cand,
            raw_sets=raw_sets,
            context=_context(),
        )
        self.assertIsNone(rec["flop_per_cycle"])
        self.assertEqual(probe_record.validate_probe_record(rec, strict_binary_sha256=True), [])
        self.assertEqual(probe_grid.check_record_against_grid(rec, self.grid), [])

    def test_residency_depth_filter_skips_mismatched_shape_depth(self):
        l1d = 48 << 10
        cell_l1 = dict(self.cell, m=48, n=4, k=56)
        cell_l2 = dict(self.cell, m=48, n=4, k=512)
        l1 = self.cand
        l2 = self.grid["candidates"][1]
        self.assertIsNone(probe_k1._residency_skip_reason(cell_l1, l1, l1d))
        self.assertIsNone(probe_k1._residency_skip_reason(cell_l2, l2, l1d))
        self.assertIn("l1 depth", probe_k1._residency_skip_reason(cell_l2, l1, l1d))
        self.assertIn("kc=512", probe_k1._residency_skip_reason(cell_l1, l2, l1d))

    def test_contradicting_ambient_placement_is_refused_before_the_build(self):
        # The K1 grid's profile declares `allocated`.
        with tempfile.TemporaryDirectory() as td, \
                mock.patch.dict(os.environ, {"PINNED_PLACEMENT": "declared", "SLURM_JOB_ID": "4242"}), \
                mock.patch.object(probe_k1, "build_binary") as build:
            with self.assertRaisesRegex(SystemExit, "PINNED_PLACEMENT=declared is refused"):
                probe_k1.main(["--out", td])
            build.assert_not_called()

    def test_build_refuses_native_target_flags_before_calling_cargo(self):
        with mock.patch.dict("os.environ", {"RUSTFLAGS": "-C target-cpu=native"}, clear=False):
            with self.assertRaises(SystemExit) as cm:
                probe_k1.build_binary(ROOT)
            self.assertIn("target-cpu=native", str(cm.exception))

    def test_build_overrides_lower_priority_cargo_rustflags(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            binary = root / "target" / "release" / "probe_k1"
            binary.parent.mkdir(parents=True)
            binary.touch()
            with (
                mock.patch.dict("os.environ", {
                    "PATH": "/usr/bin",
                    "RUSTFLAGS": "-C target-feature=+avx2",
                    "CARGO_TARGET_X86_64_UNKNOWN_LINUX_GNU_RUSTFLAGS": "-C target-cpu=native",
                    "CARGO_BUILD_RUSTFLAGS": "-C target-cpu=native",
                }, clear=True),
                mock.patch.object(probe_k1, "_cargo_exe", return_value="/usr/bin/cargo"),
                mock.patch.object(probe_k1.subprocess, "run") as run,
            ):
                self.assertEqual(probe_k1.build_binary(root), binary)
            env = run.call_args.kwargs["env"]
            self.assertEqual(env["CARGO_ENCODED_RUSTFLAGS"], "")
            self.assertNotIn("RUSTFLAGS", env)

    def test_wired_grid_validates_records_through_cli_validator(self):
        raw_sets = {rep: _raw_set("f64") for rep in range(self.grid["repetitions"]["sets"])}
        rec = probe_k1.build_probe_record(
            grid=self.grid,
            cell=self.cell,
            candidate=self.cand,
            raw_sets=raw_sets,
            context=_context(),
        )
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            (run_dir / "records.jsonl").write_text(json.dumps(rec) + "\n", encoding="utf-8")
            self.assertEqual(probe_k1.main(["--validate", str(run_dir)]), 0)


if __name__ == "__main__":
    unittest.main()

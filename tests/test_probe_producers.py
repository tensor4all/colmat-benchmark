"""Deterministic unit and binary-smoke tests for the wired probe producers (#281)."""
from __future__ import annotations

import fcntl
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
PROBES_DIR = ROOT / "benchmarks" / "probes"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_grid  # noqa: E402
import probe_record  # noqa: E402
import probe_runner  # noqa: E402

WIRED_PRODUCERS = (
    ("C-contract.yaml", "probe_c.py", "probe_c", "counting"),
    ("M-machine-state.yaml", "probe_m.py", "probe_m", "timing"),
    ("B2-stride-sensitivity.yaml", "probe_b2.py", "probe_b2", "timing"),
    ("T1-team-sync.yaml", "probe_t1.py", "probe_t1", "timing"),
    ("T1c-team-contention.yaml", "probe_t1c.py", "probe_t1c", "timing"),
    ("T4p-placement-policy.yaml", "probe_t4p.py", "probe_t4p", "timing"),
    ("D-driver-constants.yaml", "probe_d.py", "probe_d", "timing"),
    ("F1-call-counts.yaml", "probe_f1.py", "probe_f1", "counting"),
    ("S1-kernel-route.yaml", "probe_s1.py", "probe_s1", "counting"),
    ("F2-fixed-cost.yaml", "probe_f2.py", "probe_f2", "timing"),
    ("S2-kernel-ab.yaml", "probe_s2.py", "probe_s2", "timing"),
    ("B1-cache-blocking.yaml", "probe_b1.py", "probe_b1", "timing"),
)

FIXED_HARNESS_REV = "1" * 40
FIXED_COLMAT_REV = "2" * 40
FIXED_BIN_SHA = "a" * 64
FIXED_TOOLCHAIN = {"rustc": "rustc 1.100.0 (test)", "target_cpu": "default"}
FIXED_HOST_CLASS = "x86_64-avx2-test-host"


def _find_built_bin(bin_name: str) -> pathlib.Path | None:
    target_dir = pathlib.Path(os.environ.get("CARGO_TARGET_DIR") or (ROOT / "target"))
    for profile in ("release", "debug"):
        cand = target_dir / profile / bin_name
        if cand.is_file():
            return cand
    return None


class TestWiredProbeProducers(unittest.TestCase):
    def test_all_new_producers_dry_run_cleanly(self):
        for grid_file, script_name, _bin_name, expected_mode in WIRED_PRODUCERS:
            with self.subTest(script=script_name):
                proc = subprocess.run(
                    [sys.executable, str(SCRIPTS_DIR / script_name), "--dry-run"],
                    cwd=str(ROOT),
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertIn(f"mode={expected_mode}", proc.stdout)
                self.assertIn(grid_file.replace(".yaml", ""), proc.stdout)

    def test_timing_producers_refuse_missing_slurm_job_id(self):
        env = dict(os.environ)
        env.pop("SLURM_JOB_ID", None)
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "probe_t1.py"), "--widths", "1"],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("SLURM_JOB_ID", proc.stderr)

    def test_producers_refuse_native_target_cpu(self):
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "probe_c.py"), "--dry-run", "--target-cpu", "native"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("native", proc.stderr.lower())

    def test_campaign_lock_refuses_concurrent_holder(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = pathlib.Path(tmp)
            lock_path = tmp_root / "target" / "campaign.lock"
            lock_path.parent.mkdir(parents=True, exist_ok=True)
            with open(lock_path, "a+", encoding="utf-8") as fh:
                fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                try:
                    with self.assertRaises(probe_runner.ProbeRunnerError):
                        with probe_runner.campaign_lock(tmp_root):
                            pass
                finally:
                    fcntl.flock(fh.fileno(), fcntl.LOCK_UN)

    def test_build_c_records_validates_against_wired_grid(self):
        grid = probe_grid.load_probe_grid(PROBES_DIR / "C-contract.yaml")
        raw_rows = [
            {
                "kind": "primitive",
                "target": "gemm",
                "dtype": "f64",
                "m": 16,
                "n": 16,
                "k": 16,
                "width_requested": 1,
                "width_effective": 1,
                "isa": "x86_64+avx2+fma",
                "strides": {"a": [1, 16], "b": [1, 16], "c": [1, 16]},
                "allocations": 0,
                "scratch_bytes": 0,
                "scratch_high_water_bytes": 0,
                "bitwise_repeatable": True,
                "cross_width_ok": True,
                "high_water_within_bound": True,
                "upper_vector_clean": True,
                "xinuse": 3,
                "residual": 1.0e-15,
                "passed": True,
                "error": None,
            },
            {
                "kind": "driver",
                "target": "llt",
                "dtype": "c64",
                "m": 64,
                "n": 64,
                "k": 64,
                "width_requested": 4,
                "width_effective": 4,
                "isa": "x86_64+avx2+fma",
                "strides": {"a": [1, 64]},
                "allocations": 0,
                "scratch_bytes": 1024,
                "scratch_high_water_bytes": 1024,
                "bitwise_repeatable": True,
                "cross_width_ok": True,
                "high_water_within_bound": True,
                "upper_vector_clean": True,
                "xinuse": 3,
                "residual": 2.0e-15,
                "passed": True,
                "error": None,
            },
        ]
        records = probe_runner.build_c_records(
            grid,
            raw_rows,
            harness_rev=FIXED_HARNESS_REV,
            colmat_rev=FIXED_COLMAT_REV,
            toolchain=FIXED_TOOLCHAIN,
            binary_sha256=FIXED_BIN_SHA,
            host_class=FIXED_HOST_CLASS,
        )
        self.assertEqual(probe_runner.validate_records_strict(records, grid), [])

    def test_build_timing_records_validates_all_six_wired_timing_grids(self):
        freq_ok = {"freq_active_peak_min_khz": 3_000_000, "freq_active_core_ok": True}
        cases = [
            (
                "M-machine-state.yaml",
                [
                    {
                        "primitive": "scalar_after_gemm",
                        "dtype": "f64",
                        "candidate": "baseline-clean",
                        "knob_value": "clean",
                        "width_requested": 1,
                        "width_effective": 1,
                        "isa": "x86_64+avx2+fma",
                        "rep": r,
                        "passed": True,
                        "residual": 0.0,
                        "xinuse": 3,
                        "upper_vector_dirty": False,
                        "samples_ns": [1000 + i for i in range(11)],
                    }
                    for r in range(2)
                ],
                {"1": {"measured": "0"}},
                {"1": freq_ok},
            ),
            (
                "B2-stride-sensitivity.yaml",
                [
                    {
                        "primitive": "trsm",
                        "dtype": "f64",
                        "m": 512,
                        "n": 16,
                        "k": 512,
                        "order": "f",
                        "group": "aliasing-cliffs",
                        "candidate": "pad-0",
                        "knob_value": 0,
                        "layout_class": "col-major-pow2",
                        "width_requested": 1,
                        "width_effective": 1,
                        "isa": "x86_64+avx2+fma",
                        "strides": {"l": [1, 512], "c": [1, 512]},
                        "row_stride": 1,
                        "col_stride": 512,
                        "rep": r,
                        "passed": True,
                        "residual": 1.0e-15,
                        "samples_ns": [5000 + i for i in range(11)],
                    }
                    for r in range(2)
                ]
                + [
                    {
                        "primitive": "trsm",
                        "dtype": "f64",
                        "m": 512,
                        "n": 16,
                        "k": 512,
                        "order": "f",
                        "group": "aliasing-cliffs",
                        "candidate": "pad-8",
                        "knob_value": 8,
                        "layout_class": "col-major-padded",
                        "width_requested": 1,
                        "width_effective": 1,
                        "isa": "x86_64+avx2+fma",
                        "strides": {"l": [1, 520], "c": [1, 520]},
                        "row_stride": 1,
                        "col_stride": 520,
                        "rep": r,
                        "passed": True,
                        "residual": 1.0e-15,
                        "samples_ns": [4000 + i for i in range(11)],
                    }
                    for r in range(2)
                ],
                {"1": {"measured": "0"}},
                {"1": freq_ok},
            ),
            (
                "T1-team-sync.yaml",
                [
                    {
                        "primitive": "team_sync",
                        "candidate": "empty-dispatch",
                        "knob_value": "empty_dispatch",
                        "width_requested": 4,
                        "width_effective": 4,
                        "isa": "x86_64+avx2+fma",
                        "rep": r,
                        "passed": True,
                        "samples_ns": [2000 + i for i in range(21)],
                    }
                    for r in range(2)
                ],
                {"4": {"measured": "0-3"}},
                {"4": freq_ok},
            ),
            (
                "T1c-team-contention.yaml",
                [
                    {
                        "primitive": "team_sync",
                        "candidate": "shared-1x",
                        "knob_value": "shared_1x",
                        "width_requested": 2,
                        "width_effective": 2,
                        "spinners": 2,
                        "isa": "x86_64+avx2+fma",
                        "rep": r,
                        "passed": True,
                        "samples_ns": [3000 + i for i in range(11)],
                    }
                    for r in range(2)
                ],
                {"2": {"measured": "0-1"}},
                {"2": freq_ok},
            ),
            (
                "T4p-placement-policy.yaml",
                [
                    {
                        "primitive": "gemm",
                        "dtype": "f64",
                        "m": 128,
                        "n": 128,
                        "k": 128,
                        "order": "f",
                        "group": "working-sets",
                        "candidate": "close",
                        "knob_value": "close",
                        "placement_policy": "close",
                        "actual_pin_strategy": "Pack",
                        "width_requested": 2,
                        "width_effective": 2,
                        "isa": "x86_64+avx2+fma",
                        "strides": {"a": [1, 128], "b": [1, 128], "c": [1, 128]},
                        "row_stride": 1,
                        "col_stride": 128,
                        "rep": r,
                        "passed": True,
                        "residual": 1.0e-15,
                        "samples_ns": [8000 + i for i in range(11)],
                    }
                    for r in range(2)
                ],
                {"2": {"measured": "0-1"}},
                {"2": freq_ok},
            ),
            (
                "D-driver-constants.yaml",
                [
                    {
                        "driver": "llt",
                        "dtype": "f64",
                        "m": 64,
                        "n": 64,
                        "k": None,
                        "group": "driver-sizes",
                        "candidate": "block-32",
                        "knob_value": 32,
                        "layout_class": "col-major",
                        "width_requested": 1,
                        "width_effective": 1,
                        "isa": "x86_64+avx2+fma",
                        "strides": {"a": [1, 64]},
                        "row_stride": 1,
                        "col_stride": 64,
                        "scratch_bytes": 512,
                        "rep": r,
                        "passed": True,
                        "residual": 1.5,
                        "samples_ns": [9000 + i for i in range(11)],
                    }
                    for r in range(2)
                ],
                {"1": {"measured": "0"}},
                {"1": freq_ok},
            ),
        ]

        for grid_file, raw_rows, cpu_sets_map, freq_map in cases:
            with self.subTest(grid=grid_file):
                grid = probe_grid.load_probe_grid(PROBES_DIR / grid_file)
                records = probe_runner.build_timing_records(
                    grid,
                    raw_rows,
                    harness_rev=FIXED_HARNESS_REV,
                    colmat_rev=FIXED_COLMAT_REV,
                    toolchain=FIXED_TOOLCHAIN,
                    binary_sha256=FIXED_BIN_SHA,
                    host_class=FIXED_HOST_CLASS,
                    placement_mode="declared",
                    observed_affinity={
                        w: {"placement": "declared", "Cpus_allowed_list": v["measured"]}
                        for w, v in cpu_sets_map.items()
                    },
                    resolved_cpu_sets=cpu_sets_map,
                    freq_by_width=freq_map,
                    slurm_job_id="4242",
                )
                self.assertEqual(probe_runner.validate_records_strict(records, grid), [])

    def test_compiled_probe_c_binary_produces_valid_records_if_built(self):
        bin_path = _find_built_bin("probe_c")
        if bin_path is None:
            self.skipTest("probe_c binary not built in target/")
        grid = probe_grid.load_probe_grid(PROBES_DIR / "C-contract.yaml")
        with tempfile.TemporaryDirectory() as tmp:
            cells_tsv = pathlib.Path(tmp) / "cells.tsv"
            raw_jsonl = pathlib.Path(tmp) / "raw.jsonl"
            cells_tsv.write_text(
                "primitive\tgemm\tf64\t16\t16\t16\t1\t1e-10\n"
                "primitive\ttrsm\tf64\t16\t16\t16\t1\t1e-10\n"
                "driver\tllt\tf64\t16\t16\t16\t1\t1e-10\n"
                "driver\tlu\tc64\t16\t16\t16\t4\t1e-10\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [str(bin_path), "--cells-file", str(cells_tsv), "--out", str(raw_jsonl)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            raw_rows = [
                json.loads(line)
                for line in raw_jsonl.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            self.assertEqual(len(raw_rows), 4)
            records = probe_runner.build_c_records(
                grid,
                raw_rows,
                harness_rev=FIXED_HARNESS_REV,
                colmat_rev=FIXED_COLMAT_REV,
                toolchain=FIXED_TOOLCHAIN,
                binary_sha256=FIXED_BIN_SHA,
                host_class=FIXED_HOST_CLASS,
            )
            self.assertEqual(probe_runner.validate_records_strict(records, grid), [])

    def test_compiled_timing_binaries_produce_valid_records_if_built(self):
        freq_ok = {"freq_active_peak_min_khz": 3_000_000, "freq_active_core_ok": True}
        specs = [
            (
                "M-machine-state.yaml",
                "probe_m",
                "1",
                "scalar_after_gemm\t1\nfirst_call_gemm\t1\n",
                ["--candidates", "baseline-clean:clean,after-leader-gemm:after_leader_gemm,first-call:first_call"],
                11,
            ),
            (
                "B2-stride-sensitivity.yaml",
                "probe_b2",
                "1",
                "trsm\t512\t16\t512\tf\taliasing-cliffs\n",
                ["--candidates", "pad-0:0:col-major-pow2,pad-8:8:col-major-padded", "--tol", "1e-10"],
                11,
            ),
            (
                "T1-team-sync.yaml",
                "probe_t1",
                "2",
                None,
                ["--width-requested", "2", "--candidates", "empty-dispatch:empty_dispatch,barrier:barrier"],
                21,
            ),
            (
                "T1c-team-contention.yaml",
                "probe_t1c",
                "2",
                None,
                ["--width-requested", "2", "--candidates", "shared-1x:shared_1x,oversub-2x:oversub_2x"],
                11,
            ),
            (
                "T4p-placement-policy.yaml",
                "probe_t4p",
                "2",
                "128\t128\t128\tf\tworking-sets\n",
                ["--width-requested", "2", "--candidates", "close:close,spread:spread,auto:auto", "--tol", "1e-10"],
                11,
            ),
            (
                "D-driver-constants.yaml",
                "probe_d",
                "1",
                "llt\t64\t64\tdriver-sizes\nlu\t64\t64\tdriver-sizes\n",
                ["--candidates", "block-16:16,block-32:32", "--tol", "100.0"],
                11,
            ),
        ]
        for grid_file, bin_name, width_str, tsv_content, extra_args, min_samples in specs:
            bin_path = _find_built_bin(bin_name)
            if bin_path is None:
                self.skipTest(f"{bin_name} binary not built in target/")
            with self.subTest(binary=bin_name):
                grid = probe_grid.load_probe_grid(PROBES_DIR / grid_file)
                with tempfile.TemporaryDirectory() as tmp:
                    tmp_dir = pathlib.Path(tmp)
                    raw_rows = []
                    for rep in range(2):
                        raw_jsonl = tmp_dir / f"rep{rep}.jsonl"
                        aff_file = tmp_dir / f"aff{rep}.txt"
                        cmd = [str(bin_path)]
                        if tsv_content is not None:
                            cells_tsv = tmp_dir / "cells.tsv"
                            cells_tsv.write_text(tsv_content, encoding="utf-8")
                            cmd += ["--cells-file", str(cells_tsv)]
                        cmd += [
                            *extra_args,
                            "--rep",
                            str(rep),
                            "--prime-ms",
                            "0",
                            "--samples",
                            str(min_samples),
                            "--min-sample-ms",
                            "0",
                            "--max-samples",
                            str(min_samples + 2),
                            "--out",
                            str(raw_jsonl),
                            "--affinity-out",
                            str(aff_file),
                        ]
                        proc = subprocess.run(cmd, capture_output=True, text=True)
                        self.assertEqual(proc.returncode, 0, proc.stderr)
                        self.assertTrue(aff_file.is_file())
                        raw_rows.extend(
                            json.loads(line)
                            for line in raw_jsonl.read_text(encoding="utf-8").splitlines()
                            if line.strip()
                        )
                    self.assertGreater(len(raw_rows), 0)
                    cpus_str = "0" if width_str == "1" else f"0-{int(width_str) - 1}"
                    records = probe_runner.build_timing_records(
                        grid,
                        raw_rows,
                        harness_rev=FIXED_HARNESS_REV,
                        colmat_rev=FIXED_COLMAT_REV,
                        toolchain=FIXED_TOOLCHAIN,
                        binary_sha256=FIXED_BIN_SHA,
                        host_class=FIXED_HOST_CLASS,
                        placement_mode="declared",
                        observed_affinity={
                            width_str: {"placement": "declared", "Cpus_allowed_list": cpus_str}
                        },
                        resolved_cpu_sets={width_str: {"measured": cpus_str}},
                        freq_by_width={width_str: freq_ok},
                        slurm_job_id="4242",
                    )
                    self.assertGreater(len(records), 0)
                    self.assertEqual(probe_runner.validate_records_strict(records, grid), [])

    def test_new_producer_record_builders_validate_against_wired_grids(self):
        freq_ok = {"freq_active_peak_min_khz": 3_000_000, "freq_active_core_ok": True}
        revs = {"base": "2" * 40, "candidate": "3" * 40}
        timing_cases = [
            (
                "F2-fixed-cost.yaml",
                {
                    "primitive": "gemm", "dtype": "f64", "m": 1, "n": 1, "k": 1,
                    "order": "f", "group": "tiny", "candidate": "plan-only",
                    "knob_value": "plan", "layout_class": "col-major",
                    "strides": {"a": [1, 1], "b": [1, 1], "c": [1, 1]},
                    "row_stride": 1, "col_stride": 1, "width_requested": 1,
                    "width_effective": 1, "isa": "x86_64+avx2+fma", "rep": 0,
                    "passed": True, "residual": 0.0,
                    "samples_ns": [100 + i for i in range(11)],
                },
            ),
            (
                "S2-kernel-ab.yaml",
                {
                    "primitive": "gemm", "dtype": "f64", "m": 16, "n": 16, "k": 16,
                    "order": "f", "group": "size-buckets", "candidate": "avx2",
                    "knob_value": "gemm:x86_avx2", "kernel": "avx2",
                    "layout_class": "col-major",
                    "strides": {"a": [1, 16], "b": [1, 16], "c": [1, 16]},
                    "row_stride": 1, "col_stride": 16, "width_requested": 1,
                    "width_effective": 1, "isa": "x86_64+avx2+fma", "rep": 0,
                    "passed": True, "residual": 1.0e-16,
                    "samples_ns": [1000 + i for i in range(11)],
                },
            ),
            (
                "B1-cache-blocking.yaml",
                {
                    "primitive": "gemm", "dtype": "f64", "m": 512, "n": 512, "k": 512,
                    "order": "f", "group": "cliff-neighborhood", "candidate": "pack-auto",
                    "knob_value": "auto", "kernel": "x86_avx2",
                    "layout_class": "col-major",
                    "strides": {"a": [1, 512], "b": [1, 512], "c": [1, 512]},
                    "row_stride": 1, "col_stride": 512, "width_requested": 1,
                    "width_effective": 1, "isa": "x86_64+avx2+fma", "rep": 0,
                    "passed": True, "residual": 1.0e-16,
                    "samples_ns": [5000 + i for i in range(11)],
                },
            ),
        ]
        for grid_file, row in timing_cases:
            with self.subTest(grid=grid_file):
                grid = probe_grid.load_probe_grid(PROBES_DIR / grid_file)
                n_samples = max(21, grid["repetitions"]["samples"])
                rows = []
                for r in (0, 1):
                    rr = dict(row)
                    rr["rep"] = r
                    rr["samples_ns"] = [100 + i for i in range(n_samples)]
                    rows.append(rr)
                records = probe_runner.build_timing_records(
                    grid,
                    rows,
                    harness_rev=FIXED_HARNESS_REV,
                    revisions=revs,
                    toolchain=FIXED_TOOLCHAIN,
                    binary_sha256=FIXED_BIN_SHA,
                    host_class=FIXED_HOST_CLASS,
                    placement_mode="declared",
                    observed_affinity={"1": {"placement": "declared", "Cpus_allowed_list": "0"}},
                    resolved_cpu_sets={"1": {"measured": "0"}},
                    freq_by_width={"1": freq_ok},
                    slurm_job_id="4242",
                )
                self.assertEqual(probe_runner.validate_records_strict(records, grid), [])

        f1_grid = probe_grid.load_probe_grid(PROBES_DIR / "F1-call-counts.yaml")
        f1_records = probe_runner.build_f1_records(
            f1_grid,
            [
                {
                    "driver": "llt", "dtype": "f64", "m": 16, "n": 16, "k": None,
                    "width_requested": 1, "width_effective": 1, "order": "f",
                    "isa": "x86_64+avx2+fma", "strides": {"a": [1, 16]},
                    "row_stride": 1, "col_stride": 16, "layout_class": "col-major",
                    "counters": {
                        "calls": 5, "plan_builds": 5, "scratch_queries": 5,
                        "validations": 5, "dispatches": 0,
                    },
                    "residual": 1.0, "passed": True,
                }
            ],
            harness_rev=FIXED_HARNESS_REV,
            revisions=revs,
            toolchain=FIXED_TOOLCHAIN,
            binary_sha256=FIXED_BIN_SHA,
            host_class=FIXED_HOST_CLASS,
        )
        self.assertEqual(probe_runner.validate_records_strict(f1_records, f1_grid), [])

        s1_grid = probe_grid.load_probe_grid(PROBES_DIR / "S1-kernel-route.yaml")
        s1_records = probe_runner.build_s1_records(
            s1_grid,
            [
                {
                    "primitive": "gemm", "dtype": "f64", "m": 64, "n": 64, "k": 64,
                    "order": "f", "width_requested": 1, "width_effective": 1,
                    "layout_class": "col-major",
                    "strides": {"a": [1, 64], "b": [1, 64], "c": [1, 64]},
                    "row_stride": 1, "col_stride": 64, "isa": "x86_64+avx2+fma",
                    "kernel": "x86_avx2",
                    "counters": {"calls": 1, "dispatches": 0, "routes": {"x86_avx2": 1}},
                    "passed": True,
                }
            ],
            harness_rev=FIXED_HARNESS_REV,
            revisions=revs,
            toolchain=FIXED_TOOLCHAIN,
            binary_sha256=FIXED_BIN_SHA,
            host_class=FIXED_HOST_CLASS,
        )
        self.assertEqual(probe_runner.validate_records_strict(s1_records, s1_grid), [])


if __name__ == "__main__":
    unittest.main()

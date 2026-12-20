"""Offline unit tests for scripts/aggregate_b2_probe.py."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import aggregate_b2_probe  # noqa: E402
import probe_b2_stride  # noqa: E402
import probe_grid  # noqa: E402
import probe_record  # noqa: E402

B2_UPANEL_YAML = ROOT / "benchmarks" / "probes" / "b2-stride" / "B2-trsm-upanel-234.yaml"


def _make_cell_dir(base: pathlib.Path, order: str, job_id: str) -> pathlib.Path:
    grid = probe_grid.load_probe_grid(B2_UPANEL_YAML)
    cdir = base / f"trsm_unit_lower-{order}-16x16x16"
    cdir.mkdir(parents=True, exist_ok=True)
    raw_rows = []
    for rep in range(5):
        for cand in grid["candidates"]:
            ld = 16 + int(cand["knob_value"])
            lc = probe_record.classify_layout(order, int(cand["knob_value"]))
            strides = (
                {"a": [ld, 1], "b": [ld, 1]}
                if order == "c"
                else {"a": [1, ld], "b": [1, ld]}
            )
            raw_rows.append(
                {
                    "primitive": "trsm_unit_lower",
                    "dtype": "f64",
                    "m": 16,
                    "n": 16,
                    "k": 16,
                    "order": order,
                    "shape_group": "upanel-b16",
                    "candidate": cand["name"],
                    "knob_value": int(cand["knob_value"]),
                    "ld": ld,
                    "layout_class": lc,
                    "strides": strides,
                    "row_stride": strides["b"][0],
                    "col_stride": strides["b"][1],
                    "rep": rep,
                    "isa": "avx512f",
                    "passed": True,
                    "residual": 1.0e-15,
                    "samples_ns": [700 if ld in (512, 1024) else 340] * 11,
                }
            )
    freq = probe_b2_stride.summarize_freq_reps(
        [
            [
                {"freq_khz": {"0": 2000000}, "temp_max_c": 40.0},
                {"freq_khz": {"0": 2985000}, "temp_max_c": 42.0},
            ]
            for _ in range(5)
        ],
        rep_cpus=[[0] for _ in range(5)],
        idle_min_freq_khz=2000000,
    )
    records = probe_b2_stride.build_records(
        grid,
        raw_rows,
        harness_rev="a" * 40,
        colmat_rev="b" * 40,
        harness_dirty=False,
        colmat_dirty=False,
        toolchain={"rustc": "rustc 1.100.0", "target_cpu": "default"},
        binary_sha256="d" * 64,
        host_class="evo2-zen5-16c-smt-off",
        placement_mode="allocated",
        observed_affinity={"Cpus_allowed_list": "0", "placement": "allocated"},
        cpu_set_info={"measured": "8", "l3_domain": "0-7", "node": 0},
        freq_summary=freq,
        slurm_job_id=job_id,
    )
    (cdir / "records.jsonl").write_text(
        "\n".join(json.dumps(r, sort_keys=True) for r in records) + "\n", encoding="utf-8"
    )
    manifest = {
        "schema": "colmat-probe-run/1",
        "grid_id": grid["id"],
        "status": "ok",
        "failed_cells": [],
        "host": {"hostname": "EVO-X2", "logical_cpus": 16},
        "frequency": freq,
    }
    (cdir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return cdir


class TestAggregateB2Probe(unittest.TestCase):
    def test_aggregate_complete_grid_and_render_report(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            raw_root = root / "raw"
            gdir = raw_root / "B2-trsm-upanel-234"
            _make_cell_dir(gdir, "f", "601")
            _make_cell_dir(gdir, "c", "602")
            out_dir = root / "out"
            rc = aggregate_b2_probe.main(
                [
                    "--raw-root", str(raw_root),
                    "--out-dir", str(out_dir),
                    "--grid", str(B2_UPANEL_YAML),
                    "--build-job-id", "600",
                ]
            )
            self.assertEqual(rc, 0)
            report = (out_dir / "REPORT.md").read_text(encoding="utf-8")
            self.assertIn("b" * 40, report)
            self.assertIn("EVO-X2", report)
            self.assertIn("2985.00", report)
            self.assertIn("2,000,000 kHz", report)
            self.assertIn("`host`: `EVO-X2` (12/12 rows)", report)
            self.assertIn("`governor`: not recorded (0/12 rows)", report)
            csv_text = (out_dir / "cells.csv").read_text(encoding="utf-8")
            self.assertEqual(len(csv_text.strip().splitlines()), 13)  # header + 12 records
            recs_path = out_dir / "records" / "B2-trsm-upanel-234.jsonl"
            self.assertEqual(len(recs_path.read_text(encoding="utf-8").strip().splitlines()), 12)

    def test_aggregate_refuses_missing_cell(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            gdir = root / "raw" / "B2-trsm-upanel-234"
            c1 = _make_cell_dir(gdir, "f", "601")
            with self.assertRaises(RuntimeError) as ctx:
                aggregate_b2_probe.aggregate_grid(B2_UPANEL_YAML, [c1])
            self.assertIn("missing 6 expected record(s)", str(ctx.exception))

    def test_render_report_includes_pad0_vs_pad8_aliasing_summary(self):
        grid = {"id": "B2-stride-sensitivity"}
        rows = [
            {
                "rev": "b" * 40,
                "harness_rev": "a" * 40,
                "grid_id": "B2-stride-sensitivity",
                "job_id": "701",
                "host": "EVO-X2",
                "nproc": "16",
                "smt": "not recorded",
                "governor": "not recorded",
                "boost": "not recorded",
                "scaling_max_freq_khz": "not recorded",
                "host_class": "evo2-zen5-16c-smt-off",
                "observed_cpus": "0",
                "placement_mode": "allocated",
                "frequency_block": "yes",
                "freq_active_peak_min_mhz": "2982.00",
                "freq_active_peak_mean_mhz": "2983.10",
                "raw_min_khz": 2000000,
                "raw_max_khz": 2984000,
                "idle_min_freq_khz": 2000000,
                "idle_min_freq_readings": 10,
                "primitive": "trsm",
                "order": "f",
                "shape": "512x512x512",
                "candidate": "pad-0",
                "ld_pad": 0,
                "ld": 512,
                "layout_class": "col-major-pow2",
                "median_ns": "3400000.0",
                "gflops": "39.44",
                "iqr_ns": "50000.0",
                "samples": 79,
                "binary_sha256": "d" * 64,
                "status": "ok",
            },
            {
                "rev": "b" * 40,
                "harness_rev": "a" * 40,
                "grid_id": "B2-stride-sensitivity",
                "job_id": "701",
                "host": "EVO-X2",
                "nproc": "16",
                "smt": "not recorded",
                "governor": "not recorded",
                "boost": "not recorded",
                "scaling_max_freq_khz": "not recorded",
                "host_class": "evo2-zen5-16c-smt-off",
                "observed_cpus": "0",
                "placement_mode": "allocated",
                "frequency_block": "yes",
                "freq_active_peak_min_mhz": "2982.00",
                "freq_active_peak_mean_mhz": "2983.10",
                "raw_min_khz": 2000000,
                "raw_max_khz": 2984000,
                "idle_min_freq_khz": 2000000,
                "idle_min_freq_readings": 10,
                "primitive": "trsm",
                "order": "f",
                "shape": "512x512x512",
                "candidate": "pad-8",
                "ld_pad": 8,
                "ld": 520,
                "layout_class": "col-major-padded",
                "median_ns": "1850000.0",
                "gflops": "72.38",
                "iqr_ns": "5000.0",
                "samples": 135,
                "binary_sha256": "d" * 64,
                "status": "ok",
            },
        ]
        report = aggregate_b2_probe._render_report([(grid, [], rows)], raw_source="~/work/raw")
        self.assertIn("aliasing summary (`pad-0` vs `pad-8`, 1 cells)", report)
        self.assertIn("**1.838x**", report)
        # Both rows belong to job 701: its job-level idle count is taken once, not summed per record.
        self.assertIn("`10` sampled readings", report)

    def _tracked_records_without_frequency(self, root: pathlib.Path) -> pathlib.Path:
        """Write a tracked-style records/<grid>.jsonl where job 601 lacks the `frequency` block."""
        gdir = root / "raw" / "B2-trsm-upanel-234"
        recs = []
        for order, job in (("f", "601"), ("c", "602")):
            cdir = _make_cell_dir(gdir, order, job)
            for line in (cdir / "records.jsonl").read_text(encoding="utf-8").splitlines():
                rec = json.loads(line)
                if job == "601":
                    del rec["frequency"]
                recs.append(rec)
        rec_dir = root / "tracked"
        rec_dir.mkdir()
        (rec_dir / "B2-trsm-upanel-234.jsonl").write_text(
            "\n".join(json.dumps(r, sort_keys=True) for r in recs) + "\n", encoding="utf-8"
        )
        return rec_dir

    def test_record_without_frequency_gives_blank_mean_not_min(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            rec_dir = self._tracked_records_without_frequency(root)
            _, _, rows = aggregate_b2_probe.aggregate_tracked_records(
                B2_UPANEL_YAML, rec_dir / "B2-trsm-upanel-234.jsonl"
            )
            no_freq = [r for r in rows if r["job_id"] == "601"]
            with_freq = [r for r in rows if r["job_id"] == "602"]
            self.assertEqual(len(no_freq), 6)
            for r in no_freq:
                self.assertEqual(r["frequency_block"], "no")
                self.assertEqual(r["freq_active_peak_min_mhz"], "2985.00")
                self.assertEqual(r["freq_active_peak_mean_mhz"], "")
                self.assertEqual(r["raw_min_khz"], "")
                self.assertEqual(r["raw_max_khz"], "")
                self.assertEqual(r["idle_min_freq_readings"], "")
            for r in with_freq:
                self.assertEqual(r["frequency_block"], "yes")
                self.assertEqual(r["freq_active_peak_mean_mhz"], "2985.00")
                self.assertEqual(r["idle_min_freq_readings"], 5)
            report = aggregate_b2_probe._render_report(
                [(probe_grid.load_probe_grid(B2_UPANEL_YAML), [], rows)], raw_source="x"
            )
            # Job 602's 5 idle readings counted once (not x6 records); job 601 named as excluded.
            self.assertIn("`5` sampled readings", report)
            self.assertIn("(1: `601`)", report)
            self.assertIn("(6/12 records)", report)

    def test_record_without_host_fields_does_not_fabricate_guard_line(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            rec_dir = self._tracked_records_without_frequency(root)
            out_dir = root / "out"
            rc = aggregate_b2_probe.main(
                ["--records-dir", str(rec_dir), "--out-dir", str(out_dir), "--grid", str(B2_UPANEL_YAML)]
            )
            self.assertEqual(rc, 0)
            report = (out_dir / "REPORT.md").read_text(encoding="utf-8")
            for field in aggregate_b2_probe.GUARD_FIELDS:
                self.assertIn(f"`{field}`: not recorded (0/12 rows)", report)
            for claim in ("performance", "boost=0", "3000000", "SMT off", "EVO-X2", "nproc=16"):
                self.assertNotIn(claim, report)
            # --records-dir never rewrites the tracked records.
            self.assertFalse((out_dir / "records").exists())
            import csv as _csv

            with (out_dir / "cells.csv").open(encoding="utf-8") as fh:
                rows = list(_csv.DictReader(fh))
            self.assertEqual({r["governor"] for r in rows}, {"not recorded"})
            self.assertEqual({r["host"] for r in rows}, {"not recorded"})

            # A guard the caller requires but the data lacks fails closed, writing nothing.
            out2 = root / "out2"
            rc = aggregate_b2_probe.main(
                [
                    "--records-dir", str(rec_dir), "--out-dir", str(out2),
                    "--grid", str(B2_UPANEL_YAML), "--require-guard", "governor",
                ]
            )
            self.assertEqual(rc, 1)
            self.assertFalse(out2.exists())

    def test_manifest_guard_fields_are_reported_when_present(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            gdir = root / "raw" / "B2-trsm-upanel-234"
            for order, job in (("f", "601"), ("c", "602")):
                cdir = _make_cell_dir(gdir, order, job)
                mpath = cdir / "manifest.json"
                m = json.loads(mpath.read_text(encoding="utf-8"))
                m["host"]["power"] = {"governor": "performance", "scaling_max_freq_khz": 3000000, "cpufreq_boost": "0"}
                mpath.write_text(json.dumps(m), encoding="utf-8")
            out_dir = root / "out"
            rc = aggregate_b2_probe.main(
                [
                    "--raw-root", str(root / "raw"), "--out-dir", str(out_dir),
                    "--grid", str(B2_UPANEL_YAML),
                    "--require-guard", "host,nproc,governor,boost,scaling_max_freq_khz",
                ]
            )
            self.assertEqual(rc, 0)
            report = (out_dir / "REPORT.md").read_text(encoding="utf-8")
            self.assertIn("`governor`: `performance` (12/12 rows)", report)
            self.assertIn("`smt`: not recorded (0/12 rows)", report)
            rc = aggregate_b2_probe.main(
                [
                    "--raw-root", str(root / "raw"), "--out-dir", str(root / "out3"),
                    "--grid", str(B2_UPANEL_YAML), "--require-guard", "all",
                ]
            )
            self.assertEqual(rc, 1)

    def test_committed_2026_12_20_b2_records_validate_fail_closed(self):
        rec_dir = ROOT / "data" / "probes" / "b2-stride-2026-12-20" / "records"
        grid_map = {
            "B2-trsm-upanel-234.jsonl": (
                ROOT / "benchmarks" / "probes" / "b2-stride" / "B2-trsm-upanel-234.yaml",
                12,
            ),
            "B2-stride-sensitivity.jsonl": (
                ROOT / "benchmarks" / "probes" / "B2-stride-sensitivity.yaml",
                16,
            ),
            "B2-stride-270.jsonl": (
                ROOT / "benchmarks" / "probes" / "b2-stride" / "B2-stride-270.yaml",
                64,
            ),
        }
        for fname, (gpath, expected_count) in grid_map.items():
            rpath = rec_dir / fname
            self.assertTrue(rpath.is_file(), f"missing {rpath}")
            grid = probe_grid.load_probe_grid(gpath)
            rows = [
                json.loads(line)
                for line in rpath.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            self.assertEqual(len(rows), expected_count, fname)
            for idx, rec in enumerate(rows, 1):
                errs = probe_record.validate_probe_record(
                    rec, strict_binary_sha256=True, legacy=False
                )
                errs.extend(probe_grid.check_record_against_grid(rec, grid, legacy=False))
                self.assertEqual(errs, [], f"{fname}[{idx}]: {errs}")


if __name__ == "__main__":
    unittest.main()

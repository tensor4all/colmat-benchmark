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


if __name__ == "__main__":
    unittest.main()

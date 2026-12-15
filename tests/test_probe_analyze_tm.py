"""Fixed-input tests for scripts/probe_analyze_tm.py (#269, #271)."""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import probe_analyze_tm  # noqa: E402

TUNE_FIXTURE = ROOT / "tests" / "fixtures" / "tuning_gemm_f64_fixture.jsonl"


def _make_record(
    *,
    probe_class: str,
    probe: str,
    knob: str,
    knob_value,
    primitive: str,
    width_requested: int,
    width_effective: int | None = None,
    rep_medians_ns: list[float],
    m: int | None = 512,
    n: int | None = 512,
    k: int | None = 512,
    order: str | None = "f",
    dtype: str | None = "f64",
    slurm_job_id: str = "4242",
    candidate: str | None = None,
    meta: dict | None = None,
    extra_flags: dict | None = None,
    l3_domain: str = "0",
) -> dict:
    w_eff = width_requested if width_effective is None else width_effective
    if m is not None and n is not None and k is not None and order is not None:
        if order == "f":
            strides = {"a": [1, m], "b": [1, k], "c": [1, m]}
            row_stride, col_stride = 1, m
            layout_class = "col-major-pow2" if (m & (m - 1) == 0 and m >= 256) else "col-major"
        else:
            strides = {"a": [k, 1], "b": [n, 1], "c": [n, 1]}
            row_stride, col_stride = n, 1
            layout_class = "row-major-pow2" if (n & (n - 1) == 0 and n >= 256) else "row-major"
        flags = {"order": order, "ld_pad": 0}
    else:
        strides = {}
        row_stride, col_stride = None, None
        layout_class = "none"
        flags = {}

    sorted_reps = sorted(rep_medians_ns)
    med = sorted_reps[len(sorted_reps) // 2]
    rec = {
        "schema": "colmat-probe/1",
        "class": probe_class,
        "probe": probe,
        "knob": knob,
        "knob_value": knob_value,
        "held_fixed": {"width_requested": width_requested},
        "primitive": primitive,
        "driver": None,
        "dtype": dtype,
        "m": m,
        "n": n,
        "k": k,
        "row_stride": row_stride,
        "col_stride": col_stride,
        "strides": strides,
        "layout_class": layout_class,
        "width_requested": width_requested,
        "width_effective": w_eff,
        "placement": {
            "mode": "allocated",
            "cpus": f"0-{width_requested - 1}" if width_requested > 1 else "0",
            "l3_domain": l3_domain,
            "node": "0",
            **({"policy": str(knob_value)} if probe_class == "T4p" else {}),
        },
        "host_class": "x86_64-avx512-amd-zen5",
        "isa": "x86_64+avx512f+avx2+fma",
        "kernel": None,
        "slurm_job_id": slurm_job_id,
        "freq_active_peak_min_khz": 2980000,
        "freq_active_core_ok": True,
        "status": "ok",
        "failed_cells": [],
        "revisions": {"colmat": "7b9ad9af145a" + "0" * 28, "harness": "a" * 40},
        "toolchain": "rustc 1.90.0 (1159e78c4 2025-09-14)",
        "binary_sha256": "b" * 64,
        "timing": {
            "median_ns": float(med),
            "iqr_ns": float(max(sorted_reps) - min(sorted_reps)),
            "min_ns": float(min(sorted_reps)),
            "rep_medians_ns": [float(x) for x in rep_medians_ns],
            "sample_count": len(rep_medians_ns) * 11,
            "order": "rotate",
        },
        "counters": None,
    }
    if candidate is not None:
        rec["candidate"] = candidate
    if extra_flags:
        flags.update(extra_flags)
    if flags:
        rec["flags"] = flags
    if meta is not None:
        rec["meta"] = meta
    return rec


def _write_jsonl(path: pathlib.Path, records: list[dict]) -> pathlib.Path:
    path.write_text(
        "\n".join(json.dumps(r) for r in records) + "\n",
        encoding="utf-8",
    )
    return path


class TestProbeAnalyzeTM(unittest.TestCase):
    def test_t3_regret_on_legacy_tune_fixture_and_cost_model_map(self) -> None:
        recs = probe_analyze_tm.load_validated_records(
            TUNE_FIXTURE,
            expected_class="T3",
            grid_path=ROOT / "benchmarks" / "probes" / "T3-width-choice.yaml",
            probe_class_override="T3",
        )
        res = probe_analyze_tm.analyze_t3_regret(recs)
        self.assertEqual(res["analysis"], "T3-width-choice-regret")
        self.assertGreater(res["summary"]["cells"], 0)
        self.assertGreaterEqual(res["summary"]["max_regret_ratio"], 1.0)

        # Synthetic T3 records where width 8 is 2x slower than width 1 at 64^3,
        # and width 8 is fastest at 512^3.
        with tempfile.TemporaryDirectory() as td:
            p = _write_jsonl(
                pathlib.Path(td) / "t3.jsonl",
                [
                    _make_record(
                        probe_class="T3", probe="gemm-f64", knob="width_effective", knob_value=1,
                        primitive="gemm", width_requested=8, width_effective=1, candidate="team-1",
                        m=64, n=64, k=64, rep_medians_ns=[10_000, 10_100, 10_050],
                    ),
                    _make_record(
                        probe_class="T3", probe="gemm-f64", knob="width_effective", knob_value=8,
                        primitive="gemm", width_requested=8, width_effective=8, candidate="team-8",
                        m=64, n=64, k=64, rep_medians_ns=[20_000, 20_200, 20_100],
                    ),
                    _make_record(
                        probe_class="T3", probe="gemm-f64", knob="width_effective", knob_value=1,
                        primitive="gemm", width_requested=8, width_effective=1, candidate="team-1",
                        m=512, n=512, k=512, rep_medians_ns=[8_000_000, 8_050_000, 8_020_000],
                    ),
                    _make_record(
                        probe_class="T3", probe="gemm-f64", knob="width_effective", knob_value=8,
                        primitive="gemm", width_requested=8, width_effective=8, candidate="team-8",
                        m=512, n=512, k=512, rep_medians_ns=[1_200_000, 1_210_000, 1_205_000],
                    ),
                ],
            )
            loaded = probe_analyze_tm.load_validated_records(p, expected_class="T3")
            # Default chosen = width_requested (8T): 64^3 has 2.0x decisive regret, 512^3 is optimal.
            out = probe_analyze_tm.analyze_t3_regret(loaded)
            self.assertEqual(out["summary"]["decisive_regret_cells"], 1)
            self.assertAlmostEqual(out["summary"]["max_regret_ratio"], 2.0, places=2)

            # With cost-model map choosing 1T for 64^3 and 8T for 512^3: 0 regret!
            out_cm = probe_analyze_tm.analyze_t3_regret(
                loaded,
                cost_model_choices={"64x64x64:8": 1, "512x512x512:8": 8},
            )
            self.assertEqual(out_cm["summary"]["decisive_regret_cells"], 0)
            self.assertAlmostEqual(out_cm["summary"]["max_regret_ratio"], 1.0, places=6)

    def test_t2_crossover_finds_crossover_and_480_512_ceiling(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            recs = [
                # 64^3: tile_grid wins (colmat-rs#262 small-GEMM regime)
                _make_record(
                    probe_class="T2", probe="gemm-decomposition", knob="schedule", knob_value="tile_grid",
                    primitive="gemm", width_requested=8, m=64, n=64, k=64, order="f",
                    rep_medians_ns=[12_000, 12_100, 12_050],
                ),
                _make_record(
                    probe_class="T2", probe="gemm-decomposition", knob="schedule", knob_value="job_grid",
                    primitive="gemm", width_requested=8, m=64, n=64, k=64, order="f",
                    rep_medians_ns=[25_000, 25_200, 25_100],
                ),
                # 480^3: tile_grid still slightly ahead before TILED_CEILING
                _make_record(
                    probe_class="T2", probe="gemm-decomposition", knob="schedule", knob_value="tile_grid",
                    primitive="gemm", width_requested=8, m=480, n=480, k=480, order="f",
                    rep_medians_ns=[1_000_000, 1_005_000, 1_002_000],
                ),
                _make_record(
                    probe_class="T2", probe="gemm-decomposition", knob="schedule", knob_value="job_grid",
                    primitive="gemm", width_requested=8, m=480, n=480, k=480, order="f",
                    rep_medians_ns=[1_050_000, 1_055_000, 1_052_000],
                ),
                # 512^3: job_grid wins above TILED_CEILING (17% faster in F order)
                _make_record(
                    probe_class="T2", probe="gemm-decomposition", knob="schedule", knob_value="tile_grid",
                    primitive="gemm", width_requested=8, m=512, n=512, k=512, order="f",
                    rep_medians_ns=[1_400_000, 1_410_000, 1_405_000],
                ),
                _make_record(
                    probe_class="T2", probe="gemm-decomposition", knob="schedule", knob_value="job_grid",
                    primitive="gemm", width_requested=8, m=512, n=512, k=512, order="f",
                    rep_medians_ns=[1_180_000, 1_190_000, 1_185_000],
                ),
            ]
            # Note: 512^3 naturally classifies as col-major-pow2 while 64^3/480^3 are col-major;
            # analyze_t2_crossover must keep them in the same F-order sweep to find the 480->512 cliff.
            p = _write_jsonl(pathlib.Path(td) / "t2.jsonl", recs)
            loaded = probe_analyze_tm.load_validated_records(p, expected_class="T2")
            res = probe_analyze_tm.analyze_t2_crossover(loaded)
            self.assertEqual(res["summary"]["crossovers_found"], 1)
            xo = res["crossovers"][0]
            self.assertEqual(xo["from_schedule"], "tile_grid")
            self.assertEqual(xo["to_schedule"], "job_grid")
            self.assertEqual(xo["from_n"], 480)
            self.assertEqual(xo["to_n"], 512)
            self.assertEqual(res["summary"]["ceiling_boundary_cells"], 2)

    def test_t1c_paired_detects_threadteam_114_improvement(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            b_rec = _make_record(
                probe_class="T1c", probe="team-sync-contention", knob="contention_mode",
                knob_value="shared_1x", primitive="team_sync", width_requested=8,
                m=None, n=None, k=None, order=None, dtype=None,
                rep_medians_ns=[9_000_000, 9_100_000, 9_050_000],
            )
            b_rec["timing"]["stages_ns"] = {"spin": 8_950_000.0, "yield": 50_000.0, "sleep": 0.0}
            base = _write_jsonl(pathlib.Path(td) / "base.jsonl", [b_rec])
            c_rec = _make_record(
                probe_class="T1c", probe="team-sync-contention", knob="contention_mode",
                knob_value="shared_1x", primitive="team_sync", width_requested=8,
                m=None, n=None, k=None, order=None, dtype=None,
                rep_medians_ns=[45_000, 46_000, 45_500],
            )
            c_rec["timing"]["stages_ns"] = {"spin": 15_000.0, "yield": 20_000.0, "sleep": 10_500.0}
            cand = _write_jsonl(pathlib.Path(td) / "cand.jsonl", [c_rec])
            b_recs = probe_analyze_tm.load_validated_records(base, expected_class="T1c")
            c_recs = probe_analyze_tm.load_validated_records(cand, expected_class="T1c")
            res = probe_analyze_tm.analyze_t1c_paired(b_recs, c_recs)
            self.assertEqual(res["summary"]["improved"], 1)
            self.assertGreater(res["pairs"][0]["speedup"], 100.0)
            self.assertEqual(res["pairs"][0]["base_stages_ns"]["spin"], 8_950_000.0)
            self.assertEqual(res["pairs"][0]["candidate_stages_ns"]["sleep"], 10_500.0)
            report = probe_analyze_tm.format_report(res)
            self.assertIn("stages(", report)

    def test_t4p_policy_finds_close_to_spread_width_boundary(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            recs = [
                # At 4T: Close wins
                _make_record(
                    probe_class="T4p", probe="team-placement-policy", knob="placement_policy",
                    knob_value="close", primitive="gemm", width_requested=4, m=1024, n=1024, k=1024,
                    rep_medians_ns=[5_000_000, 5_050_000, 5_020_000],
                ),
                _make_record(
                    probe_class="T4p", probe="team-placement-policy", knob="placement_policy",
                    knob_value="spread", primitive="gemm", width_requested=4, m=1024, n=1024, k=1024,
                    rep_medians_ns=[6_000_000, 6_050_000, 6_020_000],
                ),
                _make_record(
                    probe_class="T4p", probe="team-placement-policy", knob="placement_policy",
                    knob_value="auto", primitive="gemm", width_requested=4, m=1024, n=1024, k=1024,
                    rep_medians_ns=[5_010_000, 5_040_000, 5_030_000],
                ),
                # At 16T: Spread wins (bandwidth-bound multi-socket)
                _make_record(
                    probe_class="T4p", probe="team-placement-policy", knob="placement_policy",
                    knob_value="close", primitive="gemm", width_requested=16, m=1024, n=1024, k=1024,
                    rep_medians_ns=[2_400_000, 2_420_000, 2_410_000],
                ),
                _make_record(
                    probe_class="T4p", probe="team-placement-policy", knob="placement_policy",
                    knob_value="spread", primitive="gemm", width_requested=16, m=1024, n=1024, k=1024,
                    rep_medians_ns=[1_600_000, 1_620_000, 1_610_000],
                ),
            ]
            p = _write_jsonl(pathlib.Path(td) / "t4p.jsonl", recs)
            loaded = probe_analyze_tm.load_validated_records(p, expected_class="T4p")
            res = probe_analyze_tm.analyze_t4p_policy(loaded)
            self.assertEqual(res["summary"]["close_wins"], 1)
            self.assertEqual(res["summary"]["spread_wins"], 1)
            self.assertEqual(res["summary"]["width_boundaries"], 1)
            b = res["boundaries"][0]
            self.assertEqual(b["from_policy"], "close")
            self.assertEqual(b["to_policy"], "spread")
            self.assertEqual(b["from_width"], 4)
            self.assertEqual(b["to_width"], 16)

    def test_m_state_member_penalty_paired_fix_first_call_and_process_spread(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            # Base (pre-private-gemm-x86#31): member is 3.75x slower (60 us vs 16 us) + XINUSE dirty.
            base_p = _write_jsonl(
                pathlib.Path(td) / "m_base.jsonl",
                [
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="clean",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[16_000, 16_100, 16_050],
                    ),
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="after_leader_gemm",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[16_200, 16_300, 16_250],
                    ),
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="after_member_gemm",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[60_000, 60_500, 60_200],
                        meta={"xinuse_upper_dirty": True},
                    ),
                ],
            )
            # Candidate (post-fix): no penalty on members; plus first_call overhead.
            cand_p = _write_jsonl(
                pathlib.Path(td) / "m_cand.jsonl",
                [
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="clean",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[16_000, 16_100, 16_050],
                    ),
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="after_leader_gemm",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[16_050, 16_120, 16_080],
                    ),
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="after_member_gemm",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[16_020, 16_110, 16_070],
                        meta={"xinuse_upper_dirty": False},
                    ),
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="clean",
                        primitive="first_call_gemm", width_requested=1, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[50_000, 50_200, 50_100],
                    ),
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="first_call",
                        primitive="first_call_gemm", width_requested=1, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[25_000_000, 26_000_000, 25_500_000],
                    ),
                ],
            )
            # Three separate process runs where proc3 exhibits a 2.5x outlier spike (colmat-rs#50/#363).
            p1 = _write_jsonl(
                pathlib.Path(td) / "proc1.jsonl",
                [
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="clean",
                        primitive="first_call_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[100_000, 101_000, 100_500], slurm_job_id="1001",
                    ),
                ],
            )
            p2 = _write_jsonl(
                pathlib.Path(td) / "proc2.jsonl",
                [
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="clean",
                        primitive="first_call_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[102_000, 103_000, 102_500], slurm_job_id="1002",
                    ),
                ],
            )
            p3 = _write_jsonl(
                pathlib.Path(td) / "proc3.jsonl",
                [
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="clean",
                        primitive="first_call_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[260_000, 262_000, 261_000], slurm_job_id="1003",
                    ),
                ],
            )

            base_recs = probe_analyze_tm.load_validated_records(base_p, expected_class="M")
            cand_recs = probe_analyze_tm.load_validated_records(cand_p, expected_class="M")
            proc_runs = [
                ("proc1", probe_analyze_tm.load_validated_records(p1, expected_class="M")),
                ("proc2", probe_analyze_tm.load_validated_records(p2, expected_class="M")),
                ("proc3", probe_analyze_tm.load_validated_records(p3, expected_class="M")),
            ]
            res = probe_analyze_tm.analyze_m_state(
                cand_recs, base_records=base_recs, process_runs=proc_runs
            )
            self.assertTrue(res["summary"]["paired_fix_verified"])
            self.assertEqual(res["summary"]["member_penalties_detected"], 0)
            self.assertEqual(res["summary"]["first_call_cells"], 1)
            self.assertGreater(res["first_call"][0]["overhead_ms"], 20.0)
            self.assertEqual(res["summary"]["process_spread_cells"], 1)
            self.assertEqual(len(res["process_spread"][0]["outliers"]), 1)
            self.assertEqual(res["process_spread"][0]["outliers"][0]["process"], "proc3")

    def test_t1_sync_per_width_domain_jump_and_paired(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            # Base: 1T..8T on one L3 domain ("0"), 16T spans two L3 domains ("0,1") with a jump.
            base_p = _write_jsonl(
                pathlib.Path(td) / "t1_base.jsonl",
                [
                    _make_record(
                        probe_class="T1", probe="team-sync-overhead", knob="sync_op",
                        knob_value="empty_dispatch", primitive="team_sync", width_requested=4,
                        m=None, n=None, k=None, order=None, dtype=None, l3_domain="0",
                        rep_medians_ns=[18_000, 18_200, 18_100],
                    ),
                    _make_record(
                        probe_class="T1", probe="team-sync-overhead", knob="sync_op",
                        knob_value="empty_dispatch", primitive="team_sync", width_requested=8,
                        m=None, n=None, k=None, order=None, dtype=None, l3_domain="0",
                        rep_medians_ns=[22_000, 22_200, 22_100],
                    ),
                    _make_record(
                        probe_class="T1", probe="team-sync-overhead", knob="sync_op",
                        knob_value="empty_dispatch", primitive="team_sync", width_requested=16,
                        m=None, n=None, k=None, order=None, dtype=None, l3_domain="0,1",
                        rep_medians_ns=[48_000, 48_500, 48_200],
                    ),
                ],
            )
            cand_p = _write_jsonl(
                pathlib.Path(td) / "t1_cand.jsonl",
                [
                    _make_record(
                        probe_class="T1", probe="team-sync-overhead", knob="sync_op",
                        knob_value="empty_dispatch", primitive="team_sync", width_requested=4,
                        m=None, n=None, k=None, order=None, dtype=None, l3_domain="0",
                        rep_medians_ns=[12_000, 12_200, 12_100],
                    ),
                    _make_record(
                        probe_class="T1", probe="team-sync-overhead", knob="sync_op",
                        knob_value="empty_dispatch", primitive="team_sync", width_requested=8,
                        m=None, n=None, k=None, order=None, dtype=None, l3_domain="0",
                        rep_medians_ns=[15_000, 15_200, 15_100],
                    ),
                    _make_record(
                        probe_class="T1", probe="team-sync-overhead", knob="sync_op",
                        knob_value="empty_dispatch", primitive="team_sync", width_requested=16,
                        m=None, n=None, k=None, order=None, dtype=None, l3_domain="0,1",
                        rep_medians_ns=[34_000, 34_400, 34_200],
                    ),
                ],
            )
            b_recs = probe_analyze_tm.load_validated_records(base_p, expected_class="T1")
            c_recs = probe_analyze_tm.load_validated_records(cand_p, expected_class="T1")
            res = probe_analyze_tm.analyze_t1_sync(c_recs, base_records=b_recs)
            self.assertEqual(res["summary"]["cells"], 3)
            self.assertEqual(res["summary"]["domain_jumps"], 1)
            self.assertEqual(res["domain_jumps"][0]["from_width"], 8)
            self.assertEqual(res["domain_jumps"][0]["to_width"], 16)
            self.assertEqual(res["summary"]["paired_improved"], 3)
            report = probe_analyze_tm.format_report(res)
            self.assertIn("T1-team-sync", report)
            self.assertIn("domain_jump", report)

    def test_m_state_reads_pr284_flags_upper_vector_dirty_and_xinuse_bitmask(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            # PR #284 probe_m.py stores `xinuse` and `upper_vector_dirty` inside `flags` (not `meta`).
            p_flags = _write_jsonl(
                pathlib.Path(td) / "m_flags.jsonl",
                [
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="clean",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[16_000, 16_100, 16_050],
                        extra_flags={"xinuse": 0x3, "upper_vector_dirty": False},
                    ),
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="after_leader_gemm",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[16_050, 16_150, 16_100],
                        extra_flags={"xinuse": 0x3, "upper_vector_dirty": False},
                    ),
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="after_member_gemm",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        # Even if timings were flat, dirty upper vector state via flags must trigger penalty.
                        rep_medians_ns=[16_080, 16_120, 16_100],
                        extra_flags={"xinuse": 0x47, "upper_vector_dirty": True},
                    ),
                ],
            )
            recs = probe_analyze_tm.load_validated_records(p_flags, expected_class="M")
            res = probe_analyze_tm.analyze_m_state(recs)
            self.assertEqual(res["summary"]["member_penalties_detected"], 1)
            row = res["member_state"][0]
            self.assertEqual(row["xinuse"], 0x47)
            self.assertTrue(row["xinuse_upper_dirty"])
            self.assertFalse(row["leader_xinuse_upper_dirty"])
            self.assertTrue(row["penalty_detected"])

            # Also verify bitmask derivation when only flags.xinuse is present (bit 2 = YMM_Hi128).
            p_mask = _write_jsonl(
                pathlib.Path(td) / "m_mask.jsonl",
                [
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="clean",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[16_000, 16_100, 16_050],
                    ),
                    _make_record(
                        probe_class="M", probe="machine-state", knob="state_phase", knob_value="after_member_gemm",
                        primitive="scalar_after_gemm", width_requested=8, m=None, n=None, k=None, order=None,
                        rep_medians_ns=[16_010, 16_110, 16_060],
                        extra_flags={"xinuse": 0x07},
                    ),
                ],
            )
            res_mask = probe_analyze_tm.analyze_m_state(
                probe_analyze_tm.load_validated_records(p_mask, expected_class="M")
            )
            self.assertTrue(res_mask["member_state"][0]["xinuse_upper_dirty"])
            self.assertTrue(res_mask["member_state"][0]["penalty_detected"])

    def test_cli_refuses_invalid_record_without_slurm_job_id(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad = _make_record(
                probe_class="T2", probe="gemm-decomposition", knob="schedule", knob_value="tile_grid",
                primitive="gemm", width_requested=4, m=64, n=64, k=64, rep_medians_ns=[10_000, 10_100],
            )
            bad["slurm_job_id"] = None
            p = _write_jsonl(pathlib.Path(td) / "bad.jsonl", [bad])
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS / "probe_analyze_tm.py"), "t2-crossover", str(p)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 1)
            self.assertIn("validation failed", proc.stderr)


if __name__ == "__main__":
    unittest.main()

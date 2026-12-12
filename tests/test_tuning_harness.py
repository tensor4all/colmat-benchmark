"""Tests for the stage 1 tuning harness (colmat-benchmark#152):
grid parsing, record/manifest schema, pairing rule, analysis on a fixture JSONL,
and runner integration with correctness-drop handling.
"""
from __future__ import annotations

import json
import os
import pathlib
import stat
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import tune_analyze  # noqa: E402
import tune_sweep  # noqa: E402

GRID_PATH = ROOT / "benchmarks" / "tuning" / "gemm-f64.yaml"
FIXTURE_JSONL = ROOT / "tests" / "fixtures" / "tuning_gemm_f64_fixture.jsonl"


class TestGridParsing(unittest.TestCase):
    def test_declared_gemm_f64_grid_parses_and_expands(self):
        grid = tune_sweep.load_grid(GRID_PATH)
        self.assertEqual(grid["schema_version"], 1)
        self.assertEqual(grid["id"], "gemm-f64")
        self.assertEqual(grid["primitive"], "gemm")
        self.assertEqual(grid["dtype"], "f64")
        self.assertEqual(grid["team_widths"], [1, 2, 4, 8])
        self.assertEqual([o["order"] for o in grid["orders"]], ["f", "c"])
        self.assertEqual([c["name"] for c in grid["candidates"]], ["team-1", "team-2", "team-4", "team-8"])
        groups = {s["group"] for s in grid["shapes"]}
        self.assertEqual(groups, {"square-small", "square-cliff", "skinny-m", "skinny-n"})

        cells = tune_sweep.expand_cells(grid)
        # 22 shapes x 2 orders x 4 widths = 176 cells
        self.assertEqual(len(cells), len(grid["shapes"]) * 2 * 4)
        by_w = {w: [c for c in cells if c["width_requested"] == w] for w in (1, 2, 4, 8)}
        self.assertEqual([c["name"] for c in by_w[1][0]["candidates"]], ["team-1"])
        self.assertEqual([c["name"] for c in by_w[2][0]["candidates"]], ["team-1", "team-2"])
        self.assertEqual([c["name"] for c in by_w[4][0]["candidates"]], ["team-1", "team-2", "team-4"])
        self.assertEqual(
            [c["name"] for c in by_w[8][0]["candidates"]], ["team-1", "team-2", "team-4", "team-8"]
        )
        # Never oversubscribes
        for cell in cells:
            for cand in cell["candidates"]:
                self.assertLessEqual(cand["width_effective"], cell["width_requested"])

    def test_undeclared_filters_are_refused(self):
        grid = tune_sweep.load_grid(GRID_PATH)
        with self.assertRaises(tune_sweep.GridError):
            tune_sweep.expand_cells(grid, widths=[16])
        with self.assertRaises(tune_sweep.GridError):
            tune_sweep.expand_cells(grid, groups=["nonexistent"])
        with self.assertRaises(tune_sweep.GridError):
            tune_sweep.expand_cells(grid, orders=["k"])

    def test_malformed_grids_are_rejected(self):
        base = yaml.safe_load(GRID_PATH.read_text(encoding="utf-8"))
        bad_cases = [
            ("missing_key", lambda d: d.pop("noise_rule")),
            ("bad_schema", lambda d: d.__setitem__("schema_version", 99)),
            ("bad_primitive", lambda d: d.__setitem__("primitive", "lu")),
            ("bad_order", lambda d: d.__setitem__("orders", ["x"])),
            ("neg_pad", lambda d: d.__setitem__("orders", [{"name": "f", "order": "f", "ld_pad": -1}])),
            ("dup_width", lambda d: d.__setitem__("team_widths", [1, 4, 4])),
            ("zero_sets", lambda d: d["repetitions"].__setitem__("sets", 0)),
            ("zero_tol", lambda d: d["correctness"].__setitem__("tol", 0.0)),
            ("dup_cand", lambda d: d["candidates"].append(dict(d["candidates"][0]))),
            ("dup_shape", lambda d: d["shapes"]["square-small"].append({"m": 32, "n": 32, "k": 32})),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for label, mutate in bad_cases:
                data = yaml.safe_load(yaml.safe_dump(base))
                mutate(data)
                p = pathlib.Path(tmp) / f"{label}.yaml"
                p.write_text(yaml.safe_dump(data), encoding="utf-8")
                with self.subTest(label=label):
                    with self.assertRaises(tune_sweep.GridError):
                        tune_sweep.load_grid(p)

    def test_cpu_sets_resolve_for_declared_profiles(self):
        grid = tune_sweep.load_grid(GRID_PATH)
        sets_evo2, placement_evo2, _ = tune_sweep.resolve_profile_cpu_sets(
            "evo2-zen5-16c", [1, 2, 4, 8], grid=grid, root=ROOT
        )
        self.assertEqual(placement_evo2, "declared")
        self.assertEqual(sets_evo2["1"]["measured"], "0")
        self.assertEqual(sets_evo2["2"]["measured"], "0-1")
        self.assertEqual(sets_evo2["4"]["measured"], "0-3")
        self.assertEqual(sets_evo2["8"]["measured"], "0-7")

        sets_mini, placement_mini, _ = tune_sweep.resolve_profile_cpu_sets(
            "minisforum-p-core", [1, 2, 4, 8], grid=grid, root=ROOT
        )
        self.assertEqual(placement_mini, "declared")
        self.assertEqual(sets_mini["2"]["measured"], "0-1")
        self.assertEqual(sets_mini["4"]["measured"], "0-3")
        self.assertEqual(sets_mini["8"]["measured"], "0-7")
        self.assertEqual(sets_mini["8"]["observer"], "8-23")

    def test_candidate_interleaving_modes(self):
        cands = [{"name": "a"}, {"name": "b"}, {"name": "c"}]
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 0, "rotate")], ["a", "b", "c"])
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 1, "rotate")], ["b", "c", "a"])
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 2, "rotate")], ["c", "a", "b"])
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 1, "abba")], ["c", "b", "a"])
        self.assertEqual([c["name"] for c in tune_sweep.candidate_order_for_rep(cands, 1, "fixed")], ["a", "b", "c"])


class TestRecordSchema(unittest.TestCase):
    def test_fixture_records_satisfy_schema(self):
        lines = [ln for ln in FIXTURE_JSONL.read_text(encoding="utf-8").splitlines() if ln.strip()]
        self.assertGreater(len(lines), 10)
        for i, line in enumerate(lines, 1):
            rec = json.loads(line)
            errs = tune_sweep.validate_sample_record(rec)
            self.assertEqual(errs, [], f"line {i} invalid: {errs}")

    def test_invalid_records_are_flagged(self):
        valid = json.loads(FIXTURE_JSONL.read_text(encoding="utf-8").splitlines()[0])
        self.assertEqual(tune_sweep.validate_sample_record(valid), [])

        bad_oversub = dict(valid, width_requested=2, width_effective=4)
        self.assertTrue(any("width_effective" in e for e in tune_sweep.validate_sample_record(bad_oversub)))

        bad_rev = dict(valid, revisions={"colmat": "abc"})
        self.assertTrue(any("revisions" in e for e in tune_sweep.validate_sample_record(bad_rev)))

        bad_strides = dict(valid, strides={"a": [1, 32], "b": [1, 32]})
        self.assertTrue(any("strides" in e for e in tune_sweep.validate_sample_record(bad_strides)))

        bad_scratch = dict(valid, scratch_bytes=-1)
        self.assertTrue(any("scratch_bytes" in e for e in tune_sweep.validate_sample_record(bad_scratch)))

        good_scratch = dict(valid, scratch_bytes=4096)
        self.assertEqual(tune_sweep.validate_sample_record(good_scratch), [])


class TestPairingRule(unittest.TestCase):
    def test_decisive_win_clears_both_spreads_and_non_overlapping(self):
        # A median=100 spread=0.04 [98,102]; B median=120 spread=0.05 [117,123]
        # ratio(B/A) = 1.20 -> gain 0.20 > max(0.04, 0.05) and 102 < 117
        res = tune_analyze.compare_pair([98.0, 100.0, 102.0], [117.0, 120.0, 123.0])
        self.assertEqual(res["verdict"], "a_wins")
        self.assertEqual(res["winner"], "a")
        self.assertFalse(res["ranges_overlap"])

        rev = tune_analyze.compare_pair([117.0, 120.0, 123.0], [98.0, 100.0, 102.0])
        self.assertEqual(rev["verdict"], "b_wins")
        self.assertEqual(rev["winner"], "b")

    def test_overlapping_ranges_are_flat(self):
        # Touching endpoints [90, 100] and [100, 120] overlap -> flat
        touch = tune_analyze.compare_pair([90.0, 95.0, 100.0], [100.0, 115.0, 120.0])
        self.assertTrue(touch["ranges_overlap"])
        self.assertEqual(touch["verdict"], "flat")
        self.assertIsNone(touch["winner"])

        # Clear overlap even with distinct medians -> flat
        overlap = tune_analyze.compare_pair([80.0, 90.0, 110.0], [105.0, 130.0, 140.0])
        self.assertTrue(overlap["ranges_overlap"])
        self.assertEqual(overlap["verdict"], "flat")

    def test_non_overlapping_but_within_spread_is_flat(self):
        # A: [100, 110, 120] -> median=110, spread = 20/110 = 0.1818
        # B: [121, 125, 129] -> median=125, spread = 8/125 = 0.064
        # Non-overlapping (120 < 121), but ratio = 125/110 = 1.136 -> gain 0.136 <= 0.1818 -> flat!
        res = tune_analyze.compare_pair([100.0, 110.0, 120.0], [121.0, 125.0, 129.0])
        self.assertFalse(res["ranges_overlap"])
        self.assertEqual(res["verdict"], "flat")
        self.assertIsNone(res["winner"])

    def test_insufficient_sets_reported(self):
        res = tune_analyze.compare_pair([100.0], [200.0, 205.0], min_sets=2)
        self.assertEqual(res["verdict"], "insufficient")
        self.assertIsNone(res["winner"])

    def test_judge_cell_excludes_dropped_and_detects_ties(self):
        meta = {
            "primitive": "gemm",
            "dtype": "f64",
            "m": 64,
            "n": 64,
            "k": 64,
            "order": "f",
            "ld_pad": 0,
            "width_requested": 8,
            "shape_group": "square-small",
        }
        # Fastest ("bad") is dropped -> "team-4" must win cleanly over "team-8".
        by_cand = {
            "bad": {0: [10.0], 1: [10.0], 2: [10.0]},
            "team-4": {0: [100.0], 1: [101.0], 2: [102.0]},
            "team-8": {0: [150.0], 1: [152.0], 2: [151.0]},
        }
        out = tune_analyze.judge_cell(
            meta, by_cand, {"bad": 2, "team-4": 4, "team-8": 8}, dropped_candidates=["bad"]
        )
        self.assertEqual(out["status"], "win")
        self.assertEqual(out["winner"], "team-4")
        self.assertEqual(out["dropped_candidates"], ["bad"])
        self.assertNotIn("bad", out["candidates"])

        # Top two tie -> cell is flat even though third is slower.
        by_cand_tie = {
            "team-1": {0: [100.0], 1: [105.0], 2: [102.0]},
            "team-2": {0: [104.0], 1: [106.0], 2: [103.0]},
            "team-8": {0: [200.0], 1: [202.0], 2: [201.0]},
        }
        out_tie = tune_analyze.judge_cell(meta, by_cand_tie, {"team-1": 1, "team-2": 2, "team-8": 8})
        self.assertEqual(out_tie["status"], "flat")
        self.assertIsNone(out_tie["winner"])
        self.assertEqual(out_tie["contenders"], ["team-1", "team-2"])


class TestAnalysisFixture(unittest.TestCase):
    def test_fixture_finds_expected_winners_and_crossovers_per_axis(self):
        manifest, samples, dropped = tune_analyze.load_run_data(FIXTURE_JSONL)
        self.assertIsNone(manifest)
        self.assertEqual(dropped, [])
        analysis = tune_analyze.analyze_records(samples)

        winners = {
            (c["m"], c["n"], c["k"], c["order"], c["width_requested"]): (c["status"], c["winner"])
            for c in analysis["cells"]
        }
        self.assertEqual(winners[(32, 32, 32, "f", 8)], ("win", "team-1"))
        self.assertEqual(winners[(64, 64, 64, "f", 8)], ("flat", None))
        self.assertEqual(winners[(96, 96, 96, "f", 8)], ("win", "team-4"))
        self.assertEqual(winners[(96, 96, 96, "c", 8)], ("win", "team-8"))
        self.assertEqual(winners[(128, 128, 128, "f", 4)], ("win", "team-4"))
        self.assertEqual(winners[(128, 128, 128, "f", 8)], ("win", "team-8"))
        self.assertEqual(winners[(480, 480, 480, "f", 8)], ("win", "team-8"))
        self.assertEqual(winners[(512, 512, 512, "f", 8)], ("win", "team-4"))
        self.assertEqual(winners[(544, 544, 544, "f", 8)], ("win", "team-8"))
        self.assertEqual(winners[(4, 512, 512, "f", 8)], ("win", "team-1"))
        self.assertEqual(winners[(16, 512, 512, "f", 8)], ("win", "team-8"))

        xos = analysis["crossovers"]
        sq_xos = [x for x in xos if x["axis"] == "square_n"]
        self.assertEqual(
            [(x["from_candidate"], x["to_candidate"], x["from_value"], x["to_value"]) for x in sq_xos],
            [
                ("team-1", "team-4", 32, 96),
                ("team-4", "team-8", 96, 128),
                ("team-8", "team-4", 480, 512),
                ("team-4", "team-8", 512, 544),
            ],
        )
        # First square crossover records the intervening flat 64x64x64 cell and both deciding cells.
        self.assertEqual([g["m"] for g in sq_xos[0]["intervening_cells"]], [64])
        self.assertEqual([d["m"] for d in sq_xos[0]["deciding_cells"]], [32, 96])

        m_xos = [x for x in xos if x["axis"] == "m"]
        self.assertEqual(
            [(x["from_candidate"], x["to_candidate"], x["from_value"], x["to_value"]) for x in m_xos],
            [
                ("team-1", "team-8", 4, 16),
                ("team-8", "team-4", 16, 512),
            ],
        )

        w_xos = [x for x in xos if x["axis"] == "width_requested"]
        self.assertEqual(len(w_xos), 1)
        self.assertEqual((w_xos[0]["from_candidate"], w_xos[0]["to_candidate"]), ("team-4", "team-8"))

        o_xos = [x for x in xos if x["axis"] == "order"]
        self.assertEqual(len(o_xos), 1)
        self.assertEqual((o_xos[0]["from_candidate"], o_xos[0]["to_candidate"]), ("team-4", "team-8"))

    def test_analyze_cli_reproduces_from_saved_data_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            json_out = pathlib.Path(tmp) / "analysis.json"
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS / "tune_analyze.py"), str(FIXTURE_JSONL), "--json", str(json_out)],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("Axis: square_n", proc.stdout)
            self.assertIn("team-1 -> team-4 between square_n=32 and square_n=96", proc.stdout)
            self.assertIn("deciding before:", proc.stdout)
            self.assertIn("deciding after:", proc.stdout)
            data = json.loads(json_out.read_text(encoding="utf-8"))
            self.assertEqual(data["summary"]["crossovers"], 8)


class TestRunnerCorrectnessDropAndManifest(unittest.TestCase):
    def test_runner_records_manifest_binary_hash_and_dropped_candidate(self):
        stub_code = f"""#!{sys.executable}
import json, pathlib, sys
args = sys.argv[1:]
assert args[0] == "sweep"
opts = {{}}
truncate = False
i = 1
while i < len(args):
    if args[i] == "--truncate":
        truncate = True
        i += 1
        continue
    opts[args[i]] = args[i + 1]
    i += 2
cells = []
for line in pathlib.Path(opts["--cells-file"]).read_text().splitlines():
    if line.strip():
        m, n, k, order, ld_pad, group = line.split("\\t")
        cells.append((int(m), int(n), int(k), order, int(ld_pad), group))
cands = [(item.split(":")[0], int(item.split(":")[1])) for item in opts["--candidates"].split(",")]
width_req = int(opts["--width-requested"])
rep = int(opts["--rep"])
pathlib.Path(opts["--affinity-out"]).write_text(
    f"observed_cpus: 0-3\\nwidth_requested: {{width_req}}\\nplacement: unpinned\\n"
)
mode = "w" if truncate else "a"
with open(opts["--out"], mode) as fout, open(opts["--dropped-out"], mode) as fdrop:
    for m, n, k, order, ld_pad, group in cells:
        strides = {{"a": [1, m + ld_pad], "b": [1, k + ld_pad], "c": [1, m + ld_pad]}} if order == "f" else {{"a": [k + ld_pad, 1], "b": [n + ld_pad, 1], "c": [n + ld_pad, 1]}}
        for cname, weff in cands:
            if cname == "team-2" and m == 32:
                fdrop.write(json.dumps({{
                    "schema": "colmat-tune-drop/1",
                    "primitive": "gemm", "dtype": "f64", "m": m, "n": n, "k": k, "shape_group": group,
                    "strides": strides,
                    "flags": {{"order": order, "accum": "replace", "conj_lhs": "no", "conj_rhs": "no", "alpha": 1.0, "ld_pad": ld_pad}},
                    "candidate": cname, "width_requested": width_req, "width_effective": weff,
                    "rep": rep, "residual": 0.5, "tolerance": 3.2e-9, "non_finite": False,
                    "reason": "synthetic correctness failure",
                }}) + "\\n")
                continue
            base_ns = 1000 if cname == "team-1" else 2000
            for s in range(int(opts["--samples"])):
                fout.write(json.dumps({{
                    "schema": "colmat-tune/1",
                    "primitive": "gemm", "dtype": "f64", "m": m, "n": n, "k": k, "shape_group": group,
                    "row_stride": strides["c"][0], "col_stride": strides["c"][1], "strides": strides,
                    "flags": {{"order": order, "accum": "replace", "conj_lhs": "no", "conj_rhs": "no", "alpha": 1.0, "ld_pad": ld_pad}},
                    "candidate": cname, "width_requested": width_req, "width_effective": weff,
                    "isa": "x86_64+avx2+fma", "toolchain": opts["--toolchain"],
                    "revisions": {{
                        "colmat": opts["--colmat-rev"], "colmat_dirty": False,
                        "harness": opts["--harness-rev"], "harness_dirty": False,
                    }},
                    "scratch_bytes": None, "residual": 1e-15, "rep": rep, "sample": s,
                    "ns": base_ns + rep * 10 + s,
                }}) + "\\n")
"""
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            stub = tmp_path / "stub_tune_gemm.py"
            stub.write_text(stub_code, encoding="utf-8")
            stub.chmod(stub.stat().st_mode | stat.S_IXUSR)
            run_dir = tmp_path / "run"

            rc = tune_sweep.main(
                [
                    "--grid",
                    str(GRID_PATH),
                    "--profile",
                    "evo2-zen5-16c",
                    "--binary",
                    str(stub),
                    "--widths",
                    "4",
                    "--groups",
                    "square-small",
                    "--orders",
                    "f",
                    "--sets",
                    "2",
                    "--samples",
                    "3",
                    "--prime-ms",
                    "0",
                    "--unpinned",
                    "--allow-host-mismatch",
                    "--allow-boost",
                    "--out",
                    str(run_dir),
                ]
            )
            self.assertEqual(rc, 0)
            self.assertEqual(tune_sweep.validate_run_dir(run_dir, check_git=False, root=ROOT), [])

            manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["binaries"]["pinned"]["sha256"], tune_sweep.sha256_file(stub))
            self.assertIn("host", manifest)
            self.assertEqual(manifest["counts"]["dropped_events"], 2)
            # Prebuilt --binary without --checkout/--colmat-rev must not claim to match pins/colmat.rev.
            self.assertEqual(manifest["revisions"]["colmat"]["commit"], "unknown")
            self.assertFalse(manifest["revisions"]["colmat"]["matches_pin"])
            # Staging files are removed after merging into samples.jsonl / dropped.jsonl.
            self.assertEqual(list(run_dir.glob("part-*")), [])
            # Observed affinity records every rep and tracks consistency.
            self.assertEqual(sorted(manifest["observed_affinity"]["4"]["reps"].keys()), ["0", "1"])
            self.assertTrue(manifest["observed_affinity"]["4"]["consistent"])

            samples = [
                json.loads(line)
                for line in (run_dir / "samples.jsonl").read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            # team-2 was dropped on 32x32x32 -> zero timed samples for it on that cell!
            self.assertFalse(any(r["m"] == 32 and r["candidate"] == "team-2" for r in samples))
            self.assertTrue(any(r["m"] == 48 and r["candidate"] == "team-2" for r in samples))

            # Analyze the saved run dir directly
            m_loaded, s_loaded, d_loaded = tune_analyze.load_run_data(run_dir)
            analysis = tune_analyze.analyze_records(s_loaded, dropped=d_loaded, manifest=m_loaded)
            cell32 = next(c for c in analysis["cells"] if c["m"] == 32)
            self.assertEqual(cell32["dropped_candidates"], ["team-2"])
            self.assertEqual(cell32["status"], "win")
            self.assertEqual(cell32["winner"], "team-1")

    def test_truncate_and_staging_prevent_retry_pollution(self):
        # Simulate a wrapper (like pinned.sh retrying after a busy post-check) that runs
        # the inner command twice against the same staging file: attempt 1 writes spoiled
        # high-latency samples, attempt 2 truncates and writes clean samples.
        stub_code = f"""#!{sys.executable}
import json, pathlib, sys
args = sys.argv[1:]
assert args[0] == "sweep"
opts = {{}}
truncate = False
i = 1
while i < len(args):
    if args[i] == "--truncate":
        truncate = True
        i += 1
        continue
    opts[args[i]] = args[i + 1]
    i += 2
assert truncate, "runner must pass --truncate so pinned.sh retries overwrite stale staging files"
out_path = pathlib.Path(opts["--out"])
# First write spoiled data simulating an earlier rejected pinned.sh attempt on the same path.
out_path.write_text("SPOILED\\n", encoding="utf-8")
pathlib.Path(opts["--affinity-out"]).write_text("observed_cpus: 0\\nwidth_requested: 1\\nplacement: unpinned\\n")
# Then overwrite in truncate mode with the accepted sample.
with open(out_path, "w", encoding="utf-8") as fout, open(opts["--dropped-out"], "w", encoding="utf-8"):
    fout.write(json.dumps({{
        "schema": "colmat-tune/1",
        "primitive": "gemm", "dtype": "f64", "m": 32, "n": 32, "k": 32, "shape_group": "square-small",
        "row_stride": 1, "col_stride": 32,
        "strides": {{"a": [1, 32], "b": [1, 32], "c": [1, 32]}},
        "flags": {{"order": "f", "accum": "replace", "conj_lhs": "no", "conj_rhs": "no", "alpha": 1.0, "ld_pad": 0}},
        "candidate": "team-1", "width_requested": 1, "width_effective": 1,
        "isa": "x86_64+avx2+fma", "toolchain": opts["--toolchain"],
        "revisions": {{
            "colmat": opts["--colmat-rev"], "colmat_dirty": False,
            "harness": opts["--harness-rev"], "harness_dirty": False,
        }},
        "scratch_bytes": None, "residual": 1e-15, "rep": int(opts["--rep"]), "sample": 0, "ns": 500,
    }}) + "\\n")
"""
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = pathlib.Path(tmp)
            stub = tmp_path / "stub_retry.py"
            stub.write_text(stub_code, encoding="utf-8")
            stub.chmod(stub.stat().st_mode | stat.S_IXUSR)
            run_dir = tmp_path / "run"

            rc = tune_sweep.main(
                [
                    "--grid",
                    str(GRID_PATH),
                    "--profile",
                    "evo2-zen5-16c",
                    "--binary",
                    str(stub),
                    "--colmat-rev",
                    "deadbeef0000",
                    "--widths",
                    "1",
                    "--groups",
                    "square-small",
                    "--orders",
                    "f",
                    "--sets",
                    "2",
                    "--samples",
                    "1",
                    "--prime-ms",
                    "0",
                    "--unpinned",
                    "--allow-host-mismatch",
                    "--allow-boost",
                    "--out",
                    str(run_dir),
                ]
            )
            self.assertEqual(rc, 0)
            self.assertEqual(tune_sweep.validate_run_dir(run_dir, check_git=False, root=ROOT), [])
            raw_lines = [
                ln for ln in (run_dir / "samples.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()
            ]
            self.assertEqual(len(raw_lines), 2)
            self.assertFalse(any("SPOILED" in ln for ln in raw_lines))
            manifest = json.loads((run_dir / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["revisions"]["colmat"]["commit"], "deadbeef0000")
            self.assertFalse(manifest["revisions"]["colmat"]["matches_pin"])


if __name__ == "__main__":
    unittest.main()

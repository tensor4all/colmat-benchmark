#!/usr/bin/env python3
"""Tests for the stage 1 tuning harness (colmat-benchmark#152)."""
from __future__ import annotations

import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import textwrap
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import tune_analyze
import tune_grid
import tune_run

STAGE1_GRID = ROOT / "benchmarks" / "tuning" / "colmat-gemm-f64.yaml"


def _make_sample(
    *,
    aa: int,
    rep: int,
    m: int,
    k: int,
    n: int,
    order: str,
    stride_name: str,
    ld_pad: int,
    threads: int,
    candidate: str,
    time_ms: float | None,
    group: str = "small_square",
    status: str = "ok",
    verified: bool = True,
    note: str = "",
) -> dict:
    return {
        "schema_version": 1,
        "run_id": "synthetic",
        "aa_index": aa,
        "rep_index": rep if status == "ok" else None,
        "primitive": "gemm",
        "dtype": "f64",
        "group": group,
        "axis": "square_n" if m == k == n else "skinny",
        "m": m,
        "k": k,
        "n": n,
        "order": order,
        "stride_name": stride_name,
        "ld_pad": ld_pad,
        "strides": {"a": [1, m + ld_pad], "b": [1, k + ld_pad], "c": [1, m + ld_pad]},
        "flags": {"accum": "replace", "trans_a": False, "trans_b": False},
        "candidate": candidate,
        "requested_width": threads,
        "effective_width": threads,
        "observed_cpus": f"0-{threads - 1}" if threads > 1 else "0",
        "placement": "declared",
        "isa": "avx512f",
        "toolchain": {"rustc": "rustc 1.100.0", "python": "3.12.0"},
        "source_revisions": {"colmat": "deadbeef", "harness": "cafebabe"},
        "scratch_bytes": None,
        "time_ms": time_ms,
        "gflops": (2.0 * m * k * n / (time_ms * 1e6)) if (time_ms and time_ms > 0) else None,
        "status": status,
        "verified": verified,
        "note": note,
    }


class GridValidationTest(unittest.TestCase):
    def test_stage1_grid_loads_and_expands_expected_cells(self):
        grid = tune_grid.load_grid(STAGE1_GRID)
        self.assertEqual(grid.id, "colmat-gemm-f64-stage1")
        self.assertEqual(grid.primitive, "gemm")
        self.assertEqual(grid.dtype, "f64")
        self.assertEqual(grid.host_profile, "evo2-zen5-16c")
        self.assertEqual(grid.orders, ("f", "c"))
        self.assertEqual(grid.threads, (1, 2, 4, 8))
        self.assertEqual([s.name for s in grid.strides], ["contiguous", "padded8"])
        self.assertEqual([s.ld_pad for s in grid.strides], [0, 8])
        self.assertEqual(grid.baseline_candidate, "colmat-pin")
        self.assertEqual([c.name for c in grid.candidates], ["colmat-pin", "colmat-no-tile-split"])

        cells = grid.expand_cells()
        # 4 widths * 2 orders * 2 strides * (11 small + 5 cliff + 6 skinny = 22 shapes)
        self.assertEqual(len(cells), 4 * 2 * 2 * 22)
        small_ns = sorted({c.n for c in cells if c.group == "small_square"})
        self.assertEqual(small_ns, list(range(32, 193, 16)))
        cliff_ns = sorted({c.n for c in cells if c.group == "cliff_square"})
        self.assertEqual(cliff_ns, [448, 480, 512, 544, 576])

    def test_malformed_grids_are_refused(self):
        base = yaml.safe_load(STAGE1_GRID.read_text())
        bad_cases = [
            ("primitive", "lu"),
            ("dtype", "bf16"),
            ("threads", [0, 4]),
            ("strides", [{"name": "neg", "ld_pad": -1}]),
            ("candidates", [base["candidates"][0], base["candidates"][0]]),
        ]
        with tempfile.TemporaryDirectory() as td:
            for field, val in bad_cases:
                doc = yaml.safe_load(yaml.safe_dump(base))
                doc[field] = val
                p = Path(td) / f"bad-{field}.yaml"
                p.write_text(yaml.safe_dump(doc))
                with self.assertRaises(ValueError, msg=f"expected refusal for {field}={val!r}"):
                    tune_grid.load_grid(p)

    def test_undeclared_filters_are_refused(self):
        grid = tune_grid.load_grid(STAGE1_GRID)
        with self.assertRaises(ValueError):
            grid.expand_cells(only_groups={"undeclared"})
        with self.assertRaises(ValueError):
            grid.expand_cells(only_threads={16})
        with self.assertRaises(ValueError):
            grid.expand_cells(only_orders={"x"})
        with self.assertRaises(ValueError):
            grid.expand_cells(only_strides={"padded99"})

    def test_resolve_profile_cpu_sets_derives_intermediate_width_from_declared_row(self):
        # zen2-64-smt-off declares 1T ("0"), 4T ("0-3"), 8T ("0-7"); 2T slices the 4T L3-local row.
        resolved = tune_grid.resolve_profile_cpu_sets("zen2-64-smt-off", [1, 2, 4, 8])
        self.assertEqual(resolved, {1: "0", 2: "0-1", 4: "0-3", 8: "0-7"})
        override = tune_grid.resolve_profile_cpu_sets(
            "zen2-64-smt-off", [1, 2], grid_cpu_sets={2: "4-5"}
        )
        self.assertEqual(override, {1: "0", 2: "4-5"})


class AnalysisTest(unittest.TestCase):
    def test_pairing_rule_requires_clearing_both_spreads_and_no_overlap(self):
        # Clear win: b faster, disjoint ranges, ratio 1.25 > max spread (~0.02).
        win = tune_analyze.pair_compare([1.00, 1.01, 1.02], [0.80, 0.81, 0.82])
        self.assertEqual(win["verdict"], "b_wins")
        self.assertFalse(win["overlap"])

        # Overlapping ranges => flat even if medians differ.
        overlap = tune_analyze.pair_compare([0.90, 1.00, 1.10], [0.80, 0.85, 0.95])
        self.assertEqual(overlap["verdict"], "flat")
        self.assertTrue(overlap["overlap"])

        # Disjoint ranges, but ratio does not clear the larger arm's spread => flat.
        noisy = tune_analyze.pair_compare([1.00, 1.01, 1.40], [0.85, 0.86, 0.87])
        self.assertEqual(noisy["verdict"], "flat")
        self.assertFalse(noisy["overlap"])

        # min_ratio floor suppresses a small real separation.
        floored = tune_analyze.pair_compare([1.00, 1.005, 1.01], [0.97, 0.975, 0.98], min_ratio=1.05)
        self.assertEqual(floored["verdict"], "flat")

    def test_detects_tile_split_crossover_width_crossover_and_512_cliff(self):
        records: list[dict] = []
        # 1. Small-product team crossover at 4T: pin (tiled) wins <=112, flat at 128, no-tile wins >=144.
        #    Also include 1T to test forced-width crossover (1T wins at 32..48, 4T wins >= 80).
        small_times_4t = {
            32: (0.010, 0.020),
            48: (0.022, 0.040),
            64: (0.040, 0.065),
            96: (0.095, 0.130),
            112: (0.140, 0.175),
            128: (0.210, 0.212),  # flat / inconclusive band
            144: (0.310, 0.240),
            160: (0.430, 0.320),
            192: (0.720, 0.520),
        }
        small_times_1t_pin = {
            32: 0.005,   # 1T faster than 4T (0.010)
            48: 0.015,   # 1T faster than 4T (0.022)
            64: 0.0402,  # flat with 4T (0.040, ranges overlap)
            96: 0.150,   # 4T faster
            112: 0.240,  # 4T faster
            128: 0.380,
            144: 0.550,
            160: 0.780,
            192: 1.350,
        }
        for aa, jitter in enumerate((0.99, 1.00, 1.01)):
            for n, (t_pin, t_notile) in small_times_4t.items():
                for rep in range(3):
                    records.append(
                        _make_sample(
                            aa=aa, rep=rep, m=n, k=n, n=n, order="f",
                            stride_name="contiguous", ld_pad=0, threads=4,
                            candidate="colmat-pin", time_ms=t_pin * jitter,
                        )
                    )
                    records.append(
                        _make_sample(
                            aa=aa, rep=rep, m=n, k=n, n=n, order="f",
                            stride_name="contiguous", ld_pad=0, threads=4,
                            candidate="colmat-no-tile-split", time_ms=t_notile * jitter,
                        )
                    )
                    records.append(
                        _make_sample(
                            aa=aa, rep=rep, m=n, k=n, n=n, order="f",
                            stride_name="contiguous", ld_pad=0, threads=1,
                            candidate="colmat-pin", time_ms=small_times_1t_pin[n] * jitter,
                        )
                    )

        # 2. Cache-aliasing cliff around 512^3 on contiguous stride (resolved by padded8).
        cliff_gflops_contig = {448: 120.0, 480: 125.0, 512: 70.0, 544: 124.0, 576: 126.0}
        cliff_gflops_padded = {448: 120.5, 480: 125.2, 512: 123.0, 544: 124.1, 576: 125.8}
        for aa, jitter in enumerate((0.99, 1.00, 1.01)):
            for n in (448, 480, 512, 544, 576):
                t_c = (2.0 * n**3) / (cliff_gflops_contig[n] * 1e6) * jitter
                t_p = (2.0 * n**3) / (cliff_gflops_padded[n] * 1e6) * jitter
                for rep in range(3):
                    records.append(
                        _make_sample(
                            aa=aa, rep=rep, m=n, k=n, n=n, order="f",
                            stride_name="contiguous", ld_pad=0, threads=4,
                            candidate="colmat-pin", time_ms=t_c, group="cliff_square",
                        )
                    )
                    records.append(
                        _make_sample(
                            aa=aa, rep=rep, m=n, k=n, n=n, order="f",
                            stride_name="padded8", ld_pad=8, threads=4,
                            candidate="colmat-pin", time_ms=t_p, group="cliff_square",
                        )
                    )

        manifest = {
            "run_id": "run1",
            "profile": "evo2-zen5-16c",
            "grid": {
                "id": "colmat-gemm-f64-stage1",
                "candidates": [{"name": "colmat-pin", "baseline": True}, {"name": "colmat-no-tile-split"}],
                "noise_rule": {"method": "pair_feature_arms", "min_ratio": 1.0, "cliff_drop_ratio": 1.15},
            },
        }
        report = tune_analyze.analyze_run(manifest, records)

        # Tile-split crossover detected with exact deciding cells 112, 128, 144.
        sq_xovers = report["crossovers"]["square_n"]
        self.assertEqual(len(sq_xovers), 1)
        x = sq_xovers[0]
        self.assertEqual(x["from_winner"], "colmat-pin")
        self.assertEqual(x["to_winner"], "colmat-no-tile-split")
        self.assertEqual((x["from_value"], x["to_value"]), (112, 144))
        self.assertEqual([dc["n"] for dc in x["deciding_cells"]], [112, 128, 144])

        # Forced-width crossover (1T -> 4T) detected between 48 and 96.
        w_xovers = report["crossovers"]["forced_width"]
        self.assertEqual(len(w_xovers), 1)
        wx = w_xovers[0]
        self.assertEqual((wx["from_winner"], wx["to_winner"]), ("1T", "4T"))
        self.assertEqual((wx["from_value"], wx["to_value"]), (48, 96))

        # 512^3 cliff detected on contiguous stride, not on padded8.
        cliffs = report["throughput_cliffs"]
        self.assertEqual(len(cliffs), 1)
        self.assertEqual(cliffs[0]["cliff_n"], 512)
        self.assertEqual(cliffs[0]["stride_name"], "contiguous")
        self.assertEqual([dc["n"] for dc in cliffs[0]["deciding_cells"]], [480, 512, 544])

        # Stride sensitivity flags padded8 winning at 512^3.
        padded_wins = [se for se in report["stride_effects"] if se["n"] == 512 and se["winner"] == "padded8"]
        self.assertEqual(len(padded_wins), 1)
        self.assertGreater(padded_wins[0]["ratio_contig_over_padded"], 1.5)

        # Reproducibility comparison: identical second run reproduces all crossovers; shifted fails.
        cmp_ok = tune_analyze.compare_reproducibility(report, report)
        self.assertTrue(cmp_ok["all_reproduced"])

        shifted = json.loads(json.dumps(report))
        shifted["crossovers"]["square_n"][0]["from_value"] = 176
        shifted["crossovers"]["square_n"][0]["to_value"] = 192
        cmp_bad = tune_analyze.compare_reproducibility(report, shifted)
        self.assertFalse(cmp_bad["all_reproduced"])

    def test_offline_cli_reproduces_byte_identical_output(self):
        with tempfile.TemporaryDirectory() as td:
            run_dir = Path(td) / "saved-run"
            run_dir.mkdir()
            (run_dir / "manifest.yaml").write_text(
                yaml.safe_dump({"run_id": "r1", "profile": "p1", "grid": {"id": "g1"}})
            )
            recs = [
                _make_sample(aa=0, rep=0, m=64, k=64, n=64, order="f", stride_name="contiguous", ld_pad=0, threads=4, candidate="a", time_ms=0.10),
                _make_sample(aa=1, rep=0, m=64, k=64, n=64, order="f", stride_name="contiguous", ld_pad=0, threads=4, candidate="a", time_ms=0.101),
                _make_sample(aa=0, rep=0, m=64, k=64, n=64, order="f", stride_name="contiguous", ld_pad=0, threads=4, candidate="b", time_ms=0.20),
                _make_sample(aa=1, rep=0, m=64, k=64, n=64, order="f", stride_name="contiguous", ld_pad=0, threads=4, candidate="b", time_ms=0.202),
            ]
            (run_dir / "samples.jsonl").write_text("\n".join(json.dumps(r) for r in recs) + "\n")
            j1, j2 = Path(td) / "out1.json", Path(td) / "out2.json"
            p1 = subprocess.run(
                [sys.executable, str(SCRIPTS / "tune_analyze.py"), str(run_dir), "--json", str(j1)],
                capture_output=True, text=True, check=True,
            )
            p2 = subprocess.run(
                [sys.executable, str(SCRIPTS / "tune_analyze.py"), str(run_dir), "--json", str(j2)],
                capture_output=True, text=True, check=True,
            )
            self.assertEqual(p1.stdout, p2.stdout)
            self.assertEqual(j1.read_text(), j2.read_text())


class RunnerEndToEndTest(unittest.TestCase):
    def _write_executable(self, path: Path, content: str) -> Path:
        path.write_text(content, encoding="utf-8")
        path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        return path

    def test_runner_correctness_gate_pinned_wrapper_and_jsonl_schema(self):
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            invocations = tmp / "invocations.log"

            # Fake fbench script: cand_b fails verify on 64x64x64; otherwise emits valid CSV + affinity.
            def make_fake_fbench(name: str, scale: float, fail_verify_shape: str = "") -> Path:
                script = textwrap.dedent(f"""\
                    #!/usr/bin/env python3
                    import os, pathlib, sys
                    args = sys.argv[1:]
                    with open({str(invocations)!r}, "a") as log:
                        log.write(f"{name}|{{' '.join(args)}}|OMP={{os.environ.get('OMP_NUM_THREADS', '')}}|ORD={{os.environ.get('FBENCH_ORDER', '')}}\\n")
                    cmd = args[0]
                    if cmd == "info":
                        print("vendor.name=none")
                        print("harness.name=fbench")
                        print("host.logical_cpus=8")
                        print("host.isa=avx512f")
                        sys.exit(0)
                    def flag(k, default=""):
                        return args[args.index(k) + 1] if k in args else default
                    shape = flag("--n")
                    threads = int(flag("--threads", "1"))
                    reps = int(flag("--reps", "3"))
                    order = os.environ.get("FBENCH_ORDER", "f")
                    if cmd == "verify":
                        if shape == {fail_verify_shape!r}:
                            print("FAIL gemm residual 1.2e-1 exceeds 1e-8")
                            sys.exit(1)
                        print("all comparisons within tolerance")
                        sys.exit(0)
                    if cmd == "run":
                        csv_path = pathlib.Path(flag("--csv"))
                        m, k, n = (int(x) for x in shape.split("x"))
                        base = {scale} * (m / 32.0)
                        samples = [round(base * (1.0 + 0.005 * i), 6) for i in range(reps)]
                        header = "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,per_item_us,status,note,samples_ms,rayon_threads,vendor_threads,profile"
                        row = f'unspecified,gemm,f64,{{order}},{{m}},{{n}},{{k}},1,colmat,{{threads}},{{min(samples):.6f}},{{min(samples)*1000:.6f}},ok,,\"{{samples}}\",{{threads}},,{{os.environ.get("FBENCH_PROFILE","")}}'
                        csv_path.write_text(header + "\\n" + row + "\\n")
                        cpus = os.environ.get("FAKE_CPUS", "0")
                        pathlib.Path(str(csv_path) + ".affinity").write_text(
                            f"observed_cpus: {{cpus}}\\ncpu_count: {{threads}}\\nthreads: {{threads}}\\nplacement: declared\\n"
                        )
                        sys.exit(0)
                    sys.exit(2)
                """)
                return self._write_executable(tmp / f"fake-{name}.py", script)

            bin_a = make_fake_fbench("cand-a", scale=0.10)
            bin_b = make_fake_fbench("cand-b", scale=0.20, fail_verify_shape="64x64x64")

            # Fake pinned.sh that checks PINNED_CSV is set and passes FAKE_CPUS through.
            fake_pinned = self._write_executable(
                tmp / "fake-pinned.sh",
                textwrap.dedent("""\
                    #!/usr/bin/env bash
                    set -euo pipefail
                    cpus=$1; shift
                    [[ ${1:-} == -- ]] && shift
                    [[ -n ${PINNED_CSV:-} ]] || { echo "PINNED_CSV unset" >&2; exit 2; }
                    export FAKE_CPUS="$cpus"
                    exec "$@"
                """),
            )

            grid_path = tmp / "mini-grid.yaml"
            grid_path.write_text(
                yaml.safe_dump(
                    {
                        "schema_version": 1,
                        "id": "mini-gemm-f64",
                        "primitive": "gemm",
                        "dtype": "f64",
                        "host_profile": "zen2-64-smt-off",
                        "orders": ["f"],
                        "strides": [{"name": "contiguous", "ld_pad": 0}, {"name": "padded8", "ld_pad": 8}],
                        "threads": [1, 2],
                        "shapes": {
                            "tiny": {"axis": "square_n", "cases": ["32x32x32", "64x64x64"]},
                        },
                        "candidates": [
                            {"name": "cand-a", "kind": "colmat", "source": "binary", "baseline": True},
                            {"name": "cand-b", "kind": "colmat", "source": "binary"},
                        ],
                        "timing": {"reps": 3, "aa": 2, "prime_ms": 0, "cell_timeout_s": 30, "rotate_candidates": True},
                        "noise_rule": {"method": "pair_feature_arms", "min_ratio": 1.0, "cliff_drop_ratio": 1.15},
                        "correctness": {"reference": "fbench-shared-mul", "drop_failing_candidate": True},
                    }
                )
            )

            out_dir = tmp / "run-out"
            env = dict(os.environ)
            env["OMP_NUM_THREADS"] = "99"  # must be scrubbed before reaching fbench
            proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "tune_run.py"),
                    str(grid_path),
                    "--out-dir", str(out_dir),
                    "--bin", f"cand-a={bin_a}",
                    "--bin", f"cand-b={bin_b}",
                    "--pinned-script", str(fake_pinned),
                ],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)

            manifest = yaml.safe_load((out_dir / "manifest.yaml").read_text())
            self.assertTrue(manifest["pinned"])
            self.assertEqual(manifest["cpu_sets"], {"1": "0", "2": "0-1"})
            self.assertEqual(manifest["candidates"]["cand-a"]["isa"], "avx512f")
            self.assertEqual(len(manifest["candidates"]["cand-a"]["binary_sha256"]), 64)
            # cand-b failed verify on 64x64x64 for 2 strides * 2 thread widths = 4 cells.
            self.assertEqual(len(manifest["dropped_cells"]), 4)
            self.assertTrue(all(d["candidate"] == "cand-b" and d["shape"] == "64x64x64" for d in manifest["dropped_cells"]))

            # Verify cand-b was NEVER timed on 64x64x64 and OMP_NUM_THREADS was scrubbed.
            log_lines = invocations.read_text().splitlines()
            self.assertTrue(all("|OMP=|" in line for line in log_lines))
            cand_b_runs_64 = [
                line for line in log_lines if line.startswith("cand-b|run ") and "--n 64x64x64" in line
            ]
            self.assertEqual(cand_b_runs_64, [])

            # Inspect JSONL records.
            records = [json.loads(line) for line in (out_dir / "samples.jsonl").read_text().splitlines() if line]
            ok_recs = [r for r in records if r["status"] == "ok"]
            bad_recs = [r for r in records if r["status"] == "failed_verify"]
            # cand-a: 8 cells * 2 aa * 3 reps = 48; cand-b: 4 passing cells * 2 aa * 3 reps = 24
            self.assertEqual(len(ok_recs), 72)
            self.assertEqual(len(bad_recs), 8)  # 4 failed cells * 2 aa passes
            required_keys = {
                "primitive", "dtype", "m", "k", "n", "order", "stride_name", "ld_pad",
                "strides", "flags", "candidate", "requested_width", "effective_width",
                "observed_cpus", "placement", "isa", "toolchain", "source_revisions",
                "scratch_bytes", "time_ms", "status", "verified",
            }
            for rec in ok_recs:
                self.assertTrue(required_keys <= set(rec))
                self.assertTrue(rec["verified"])
                self.assertEqual(rec["placement"], "declared")
                self.assertEqual(rec["observed_cpus"], "0" if rec["requested_width"] == 1 else "0-1")

            # Offline analysis drops cand-b on 64x64x64 and picks cand-a on 32x32x32.
            report = tune_analyze.analyze_run(manifest, records)
            for cell in report["cells"]:
                if cell["shape"] == "64x64x64":
                    self.assertIn("cand-b", cell["dropped"])
                    self.assertNotIn("cand-b", cell["candidates"])
                else:
                    self.assertEqual(cell["winner"], "cand-a")

    def test_runner_refuses_undeclared_candidate_on_cli(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(SCRIPTS / "tune_run.py"),
                str(STAGE1_GRID),
                "--only-candidates",
                "nonexistent",
                "--dry-run",
            ],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("undeclared candidate", proc.stderr)


if __name__ == "__main__":
    unittest.main()

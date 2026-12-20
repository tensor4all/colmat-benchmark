"""Regression tests for the PR #284 review findings on `scripts/probe_runner.py` (#281, #290).

1. retry contamination: a rejected `pinned.sh` attempt never reaches the records;
2. failed correctness cells are reported (cell id + reason) and `correctness.on_failure` applies;
3. T4p close / spread / auto run on distinct, L3-derived masks;
4. frequency sampling goes through `campaign_toolkit.frequency.Sampler` + `run_pinned`, pinned to the
   observer CPUs, with pre/post-check samples and rejected windows kept out of the floor;
5. `--out` is never defaulted into the checkout;
6. fail-closed preflights (`--binary` identity, native target before `--dry-run`, `--allow-dirty`).
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
PROBES_DIR = ROOT / "benchmarks" / "probes"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_grid  # noqa: E402
import probe_runner  # noqa: E402

try:
    from campaign_toolkit import frequency as real_frequency  # noqa: E402

    HAVE_RUN_PINNED = hasattr(real_frequency, "run_pinned")
except ImportError:  # pragma: no cover - CI installs requirements.txt
    real_frequency = None
    HAVE_RUN_PINNED = False

FIXED = dict(
    harness_rev="1" * 40,
    colmat_rev="2" * 40,
    toolchain={"rustc": "rustc 1.100.0 (test)", "target_cpu": "default"},
    binary_sha256="a" * 64,
    host_class="x86_64-avx2-test-host",
    placement_mode="declared",
    slurm_job_id="4242",
)


def _b2_row(cand: str, pad: int, rep: int, *, passed: bool = True, samples: bool = True) -> dict:
    ld = 512 + pad
    return {
        "primitive": "trsm", "dtype": "f64", "m": 512, "n": 16, "k": 512, "order": "f",
        "group": "aliasing-cliffs", "candidate": cand, "knob_value": pad,
        "layout_class": "col-major-pow2" if pad == 0 else "col-major-padded",
        "width_requested": 1, "width_effective": 1, "isa": "x86_64+avx2+fma",
        "strides": {"l": [1, ld], "c": [1, ld]}, "row_stride": 1, "col_stride": ld,
        "rep": rep, "passed": passed, "residual": 1e-15 if passed else 3.0,
        "samples_ns": [5000 + i for i in range(11)] if (passed and samples) else [],
    }


def _b2_cell() -> dict:
    grid = probe_grid.load_probe_grid(PROBES_DIR / "B2-stride-sensitivity.yaml")
    cells = probe_grid.expand_probe_cells(grid, targets=["trsm"])
    return grid, [c for c in cells if c["m"] == 512 and c["n"] == 16][:1]


# A stand-in for benchmarks/scripts/pinned.sh that speaks boundary protocol b1: attempt 1 is
# rejected (busy after the run) and archived beside $PINNED_CSV, attempt 2 is accepted.
FAKE_PINNED = textwrap.dedent(
    """\
    #!/usr/bin/env bash
    # boundary-protocol: b1
    set -euo pipefail
    cpus=$1; shift; [[ ${1:-} == -- ]] && shift
    b() { printf '%s\\n' "$1" >&"$PINNED_BOUNDARY_FD"; IFS= read -r -t 30 -u "$PINNED_BOUNDARY_FD" reply; [[ $reply == ok ]]; }
    echo "pinned.sh: cpus $cpus busy before run (attempt 1); waiting" >&2
    for attempt in 1 2; do
        b start
        ( exec {PINNED_BOUNDARY_FD}>&-; exec "$@" )
        b stop
        if [[ $attempt == 1 ]]; then
            b discard
            archive=$(mktemp -d "$PINNED_CSV.rejected.XXXXXX")
            cp -- "$PINNED_CSV" "$archive/result.csv"
            echo "pinned.sh: cpus $cpus busy after run (attempt 1); rejecting it" >&2
            echo "pinned.sh: rejected attempt 1 archived at $archive" >&2
            continue
        fi
        b accept
        echo "pinned.sh: cpus $cpus idle before and after (attempt $attempt)" >&2
        exit 0
    done
    exit 75
    """
)

# A stand-in probe binary: counts its executions in COUNTER, writes one B2 row per candidate to
# --out, truncating (the fixed binaries) or appending (the reviewed bug).
FAKE_BIN = textwrap.dedent(
    """\
    import json, sys, time
    out, mode, counter = sys.argv[1], sys.argv[2], sys.argv[3]
    with open(counter, "a") as fh:
        fh.write("x\\n")
    n = sum(1 for _ in open(counter))
    time.sleep(0.4)
    rows = []
    for cand, pad in (("pad-0", 0), ("pad-8", 8)):
        ld = 512 + pad
        rows.append({"primitive": "trsm", "dtype": "f64", "m": 512, "n": 16, "k": 512, "order": "f",
                     "group": "aliasing-cliffs", "candidate": cand, "knob_value": pad,
                     "layout_class": "col-major-pow2" if pad == 0 else "col-major-padded",
                     "width_requested": 1, "width_effective": 1, "isa": "x86_64+avx2+fma",
                     "strides": {"l": [1, ld], "c": [1, ld]}, "rep": 0, "passed": True,
                     "residual": 1e-15, "execution": n, "samples_ns": [5000 + n] * 11})
    with open(out, "w" if mode == "truncate" else "a") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\\n")
    """
)


class _FreqShim:
    """`campaign_toolkit.frequency` with a deterministic sample source and a call log."""

    LOW, HIGH = 1_000_000, 3_000_000

    def __init__(self, counter: pathlib.Path) -> None:
        self.counter = counter
        self.sampler_kwargs: list[dict] = []
        self.run_pinned_calls = 0
        self.sample_once_calls = 0

    def _sample(self, root, cpus, now):
        n = self.counter.read_text().count("\n") if self.counter.exists() else 0
        val = self.LOW if n <= 1 else self.HIGH  # execution 1 (rejected) is "slow"
        return {"timestamp": now, "freq_khz": {str(c): val for c in cpus}, "temp_max_c": None}

    def Sampler(self, cpus, observer=None, interval=None):  # noqa: N802 - mirrors the toolkit name
        self.sampler_kwargs.append({"cpus": list(cpus), "observer": list(observer or ()), "interval": interval})
        return real_frequency.Sampler(cpus, observer=observer, interval=interval, sample=self._sample)

    def run_pinned(self, *a, **kw):
        self.run_pinned_calls += 1
        return real_frequency.run_pinned(*a, **kw)

    def sample_once(self, cpus=()):
        self.sample_once_calls += 1
        return {"timestamp": 0.0, "freq_khz": {str(c): 42 for c in cpus}, "temp_max_c": None}


@unittest.skipUnless(HAVE_RUN_PINNED, "campaign_toolkit.frequency.run_pinned unavailable")
class TestRetryIsolationAndSampler(unittest.TestCase):
    def _run(self, mode: str):
        tmp = pathlib.Path(self.enterContext(tempfile.TemporaryDirectory()))
        pinned = tmp / "pinned.sh"
        pinned.write_text(FAKE_PINNED, encoding="utf-8")
        fake_bin = tmp / "fake_bin.py"
        fake_bin.write_text(FAKE_BIN, encoding="utf-8")
        counter = tmp / "executions"
        attempt = tmp / "attempt-1T-rep0.jsonl"
        shim = _FreqShim(counter)
        env = {**os.environ, "PINNED_CSV": str(attempt)}
        cmd = ["bash", str(pinned), "0", "--", sys.executable, str(fake_bin), str(attempt), mode, str(counter)]
        proc, report, accepted = probe_runner.run_measured_attempt(
            cmd, env=env, measured_cpus=[0], observer_cpus=[0], use_idle_gate=True,
            interval_s=0.05, frequency_module=shim,
        )
        return tmp, attempt, proc, report, accepted, shim

    def test_rejected_attempt_is_archived_not_merged(self):
        tmp, attempt, proc, report, accepted, _ = self._run("truncate")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        rows = [json.loads(x) for x in attempt.read_text().splitlines() if x.strip()]
        self.assertEqual({r["execution"] for r in rows}, {2}, "accepted file must hold only attempt 2")
        self.assertEqual(report["rejected_attempts"], 1)
        self.assertEqual(report["accepted_attempt"], 2)
        archived = list(tmp.glob("attempt-1T-rep0.jsonl.rejected.*/result.csv"))
        self.assertEqual(len(archived), 1)
        self.assertIn('"execution": 1', archived[0].read_text())
        grid, cells = _b2_cell()
        good, bad = probe_runner.reconcile_attempt_rows(cells, ["pad-0", "pad-8"], 0, rows, attempt="1T-rep0")
        self.assertEqual(bad, [])
        self.assertTrue(all(r["attempt_status"] == "accepted" for r in good))

    def test_append_mode_contamination_is_refused(self):
        _, attempt, proc, _, _, _ = self._run("append")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        rows = [json.loads(x) for x in attempt.read_text().splitlines() if x.strip()]
        self.assertEqual(len(rows), 4)  # what the reviewed binaries produced
        _, cells = _b2_cell()
        with self.assertRaisesRegex(probe_runner.ProbeRunnerError, "duplicate row"):
            probe_runner.reconcile_attempt_rows(cells, ["pad-0", "pad-8"], 0, rows, attempt="1T-rep0")

    def test_sampler_is_toolkit_pinned_and_discards_rejected_window(self):
        _, _, proc, report, accepted, shim = self._run("truncate")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(shim.run_pinned_calls, 1)
        self.assertEqual(shim.sampler_kwargs, [{"cpus": [0], "observer": [0], "interval": 0.05}])
        self.assertGreater(len(accepted), 0)
        self.assertEqual(report["accepted_window_samples"], len(accepted))
        # Only the accepted window: no LOW sample from the rejected attempt, no pre/post sample.
        vals = {v for s in accepted for v in s["freq_khz"].values()}
        self.assertEqual(vals, {_FreqShim.HIGH})
        self.assertEqual(shim.sample_once_calls, 2)
        self.assertEqual(report["pre_check"]["freq_khz"], {"0": 42})
        self.assertEqual(report["post_check"]["freq_khz"], {"0": 42})
        self.assertEqual(report["precheck_busy_retries"], 1)
        self.assertEqual(report["observer_cpus"], "0")
        summary = probe_runner.summarize_frequency(accepted, [0], 2_850_000)
        self.assertTrue(summary["freq_active_core_ok"])

    def test_unpinned_gate_uses_toolkit_sampler_without_run_pinned(self):
        tmp = pathlib.Path(self.enterContext(tempfile.TemporaryDirectory()))
        counter = tmp / "executions"
        counter.write_text("x\nx\n")
        shim = _FreqShim(counter)
        proc, report, accepted = probe_runner.run_measured_attempt(
            [sys.executable, "-c", "import time; time.sleep(0.3)"], env=dict(os.environ),
            measured_cpus=[0], observer_cpus=[0], use_idle_gate=False, interval_s=0.05, frequency_module=shim,
        )
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(shim.run_pinned_calls, 0)
        self.assertEqual(len(shim.sampler_kwargs), 1)
        self.assertGreater(len(accepted), 0)
        self.assertEqual(report["rejected_attempts"], 0)


class TestBuildTimingRecordsRefusesRejectedRows(unittest.TestCase):
    def setUp(self):
        self.grid = probe_grid.load_probe_grid(PROBES_DIR / "B2-stride-sensitivity.yaml")
        self.kw = dict(
            FIXED,
            observed_affinity={"1": {"placement": "declared", "Cpus_allowed_list": "0"}},
            resolved_cpu_sets={"1": {"measured": "0"}},
            freq_by_width={"1": {"freq_active_peak_min_khz": 3_000_000, "freq_active_core_ok": True}},
        )

    def test_rejected_attempt_rows_refused(self):
        rows = [_b2_row("pad-0", 0, 0), dict(_b2_row("pad-0", 0, 1), attempt_status="rejected")]
        with self.assertRaisesRegex(probe_runner.ProbeRunnerError, "rejected"):
            probe_runner.build_timing_records(self.grid, rows, **self.kw)

    def test_duplicate_rep_rows_refused(self):
        rows = [_b2_row("pad-0", 0, 0), _b2_row("pad-0", 0, 0)]
        with self.assertRaisesRegex(probe_runner.ProbeRunnerError, "duplicate"):
            probe_runner.build_timing_records(self.grid, rows, **self.kw)

    def test_failed_rows_are_not_silently_skipped(self):
        rows = [_b2_row("pad-0", 0, 0), _b2_row("pad-8", 8, 0, passed=False)]
        with self.assertRaisesRegex(probe_runner.ProbeRunnerError, "failed_cells"):
            probe_runner.build_timing_records(self.grid, rows, **self.kw)

    def test_strides_follow_the_output_operand(self):
        rows = [_b2_row("pad-8", 8, r) for r in range(2)]
        for r in rows:
            r["strides"] = {"l": [520, 1], "c": [520, 1]}
            r["order"] = "c"
        recs = probe_runner.build_timing_records(self.grid, rows, **self.kw)
        self.assertEqual((recs[0]["row_stride"], recs[0]["col_stride"]), (520, 1))


class TestFailedCellsReported(unittest.TestCase):
    def test_failed_and_missing_cells_carry_id_and_reason(self):
        grid, cells = _b2_cell()
        rows = [_b2_row("pad-0", 0, 0, passed=False)]
        good, bad = probe_runner.reconcile_attempt_rows(cells, ["pad-0", "pad-8"], 0, rows, attempt="1T-rep0")
        self.assertEqual(good, [])
        reasons = {(f["candidate"], f["reason"].split(" (")[0]) for f in bad}
        self.assertEqual(reasons, {("pad-0", "correctness check failed"), ("pad-8", "no row emitted")})
        self.assertTrue(all(f["cell_id"] == "trsm/f64/m512n16k512/order=f/1T" for f in bad))

    def test_drop_candidate_drops_every_rep_and_reports(self):
        grid, cells = _b2_cell()
        self.assertEqual(grid["correctness"]["on_failure"], "drop_candidate_from_cell")
        good0, bad0 = probe_runner.reconcile_attempt_rows(
            cells, ["pad-0", "pad-8"], 0, [_b2_row("pad-0", 0, 0), _b2_row("pad-8", 8, 0)], attempt="r0")
        good1, bad1 = probe_runner.reconcile_attempt_rows(
            cells, ["pad-0", "pad-8"], 1, [_b2_row("pad-0", 0, 1), _b2_row("pad-8", 8, 1, passed=False)], attempt="r1")
        kept, status, failed = probe_runner.apply_on_failure(grid, good0 + good1, bad0 + bad1)
        self.assertEqual(status, "partial")
        self.assertEqual({r["candidate"] for r in kept}, {"pad-0"}, "pad-8's passing rep 0 must not survive")
        self.assertEqual(len(failed), 1)
        self.assertEqual(failed[0]["action"], "dropped_candidate_from_cell")
        self.assertEqual(failed[0]["rep"], 1)
        json.dumps(failed)  # manifest-serialisable

    def test_fail_run_keeps_nothing(self):
        grid = probe_grid.load_probe_grid(PROBES_DIR / "M-machine-state.yaml")
        self.assertEqual(grid["correctness"]["on_failure"], "fail_run")
        cells = probe_grid.expand_probe_cells(grid)[:1]
        _, bad = probe_runner.reconcile_attempt_rows(cells, ["baseline-clean"], 0, [], attempt="r0")
        kept, status, failed = probe_runner.apply_on_failure(grid, [], bad)
        self.assertEqual((kept, status), ([], "failed"))
        self.assertEqual(failed[0]["action"], "run_failed")

    def test_no_failures_is_ok(self):
        grid, _ = _b2_cell()
        self.assertEqual(probe_runner.apply_on_failure(grid, [1], []), ([1], "ok", []))


class TestT4pPolicyMasks(unittest.TestCase):
    EVO2 = [list(range(0, 8)), list(range(8, 16))]

    def test_masks_are_distinct_below_full_width(self):
        for w in (2, 4, 8):
            with self.subTest(width=w):
                out = probe_runner.t4p_policy_cpu_sets(w, list(range(w)), self.EVO2)
                pol = out["policies"]
                self.assertTrue(out["close_spread_distinct"])
                self.assertNotEqual(pol["close"]["measured"], pol["spread"]["measured"])
                self.assertEqual(pol["close"]["l3_domains_spanned"], 1)
                self.assertEqual(pol["spread"]["l3_domains_spanned"], 2)
                self.assertEqual(pol["auto"]["measured"], f"0-{w - 1}")
                self.assertEqual(pol["close"]["observer"], "8-15")
                self.assertTrue(pol["close"]["observer_l3_disjoint"])
        out = probe_runner.t4p_policy_cpu_sets(2, [0, 1], self.EVO2)
        self.assertEqual(out["policies"]["spread"]["measured"], "0,8")
        self.assertFalse(out["policies"]["spread"]["observer_l3_disjoint"])
        self.assertEqual(out["policies"]["spread"]["observer"], "1-7,9-15")

    def test_full_width_is_recorded_as_not_distinct(self):
        out = probe_runner.t4p_policy_cpu_sets(16, list(range(16)), self.EVO2)
        self.assertFalse(out["close_spread_distinct"])
        self.assertIn("note", out)

    def test_single_l3_host_refused(self):
        with self.assertRaises(probe_runner.ProbeRunnerError):
            probe_runner.t4p_policy_cpu_sets(2, [0, 1], [list(range(8))])

    def test_affinity_mismatch_refused(self):
        with self.assertRaises(probe_runner.ProbeRunnerError):
            probe_runner._check_affinity({"Cpus_allowed_list": "0-1"}, "0,8", "declared", "2T-rep0-spread")
        probe_runner._check_affinity({"Cpus_allowed_list": "0,8"}, "0,8", "declared", "2T-rep0-spread")
        with self.assertRaises(probe_runner.ProbeRunnerError):
            probe_runner._check_affinity({}, "0", "declared", "x")

    def test_t4p_records_use_per_policy_masks(self):
        grid = probe_grid.load_probe_grid(PROBES_DIR / "T4p-placement-policy.yaml")
        rows = []
        for pol in ("close", "spread"):
            for r in range(2):
                rows.append({
                    "primitive": "gemm", "dtype": "f64", "m": 128, "n": 128, "k": 128, "order": "f",
                    "group": "working-sets", "candidate": pol, "knob_value": pol, "placement_policy": pol,
                    "actual_pin_strategy": "Pack", "layout_class": "col-major", "width_requested": 2,
                    "width_effective": 2, "isa": "x86_64+avx2+fma",
                    "strides": {"a": [1, 128], "b": [1, 128], "c": [1, 128]}, "rep": r, "passed": True,
                    "residual": 1e-15, "samples_ns": [1000 + i for i in range(11)],
                })
        ok = {"freq_active_peak_min_khz": 3_000_000, "freq_active_core_ok": True}
        recs = probe_runner.build_timing_records(
            grid, rows, **dict(
                FIXED,
                observed_affinity={"2:close": {"placement": "declared", "Cpus_allowed_list": "0-1"},
                                   "2:spread": {"placement": "declared", "Cpus_allowed_list": "0,8"}},
                resolved_cpu_sets={"2:close": {"measured": "0-1"}, "2:spread": {"measured": "0,8"}},
                freq_by_width={"2:close": ok, "2:spread": ok},
            ))
        by = {r["candidate"]: r["placement"]["cpus"] for r in recs}
        self.assertEqual(by, {"close": "0-1", "spread": "0,8"})


class TestOutDirAndPreflight(unittest.TestCase):
    def test_out_required_without_results_base(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("PROBE_RESULTS_BASE", None)
            with self.assertRaisesRegex(probe_runner.ProbeRunnerError, "--out is required"):
                probe_runner.resolve_out_dir(None, "C-contract", "20260101T000000Z", root=ROOT)

    def test_out_inside_checkout_refused(self):
        for bad in (ROOT / "target" / "probes" / "x", ROOT):
            with self.assertRaisesRegex(probe_runner.ProbeRunnerError, "inside the harness checkout"):
                probe_runner.resolve_out_dir(str(bad), "C-contract", "s", root=ROOT)
        with mock.patch.dict(os.environ, {"PROBE_RESULTS_BASE": str(ROOT / "target")}):
            with self.assertRaises(probe_runner.ProbeRunnerError):
                probe_runner.resolve_out_dir(None, "C-contract", "s", root=ROOT)

    def test_out_outside_checkout_and_results_base(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(probe_runner.resolve_out_dir(tmp, "g", "s", root=ROOT), pathlib.Path(tmp).resolve())
            with mock.patch.dict(os.environ, {"PROBE_RESULTS_BASE": tmp}):
                self.assertEqual(
                    probe_runner.resolve_out_dir(None, "g", "s", root=ROOT), (pathlib.Path(tmp) / "g" / "s").resolve()
                )

    def test_probe_c_without_out_is_refused_before_running(self):
        env = {k: v for k, v in os.environ.items() if k != "PROBE_RESULTS_BASE"}
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "probe_c.py"), "--binary", sys.executable, "--colmat-rev", "2" * 40],
            cwd=str(ROOT), env=env, capture_output=True, text=True,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("--out is required", proc.stderr)

    def test_binary_without_colmat_rev_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "probe_c.py"), "--binary", sys.executable, "--out", tmp],
                cwd=str(ROOT), capture_output=True, text=True,
            )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("--colmat-rev", proc.stderr)

    def test_dry_run_still_refuses_native_rustflags(self):
        env = dict(os.environ, RUSTFLAGS="-C target-cpu=native")
        for script in ("probe_c.py", "probe_t1.py"):
            with self.subTest(script=script):
                proc = subprocess.run(
                    [sys.executable, str(SCRIPTS_DIR / script), "--dry-run"],
                    cwd=str(ROOT), env=env, capture_output=True, text=True,
                )
                self.assertNotEqual(proc.returncode, 0)
                self.assertIn("native", proc.stderr)

    def test_allow_dirty_waives_only_the_dirty_refusal(self):
        grid = probe_grid.load_probe_grid(PROBES_DIR / "C-contract.yaml")
        self.assertTrue(probe_runner._validate_for_promotion([], grid, allow_dirty=True))
        bad = {"schema": "colmat-probe/1", "class": "C", "revisions": {"harness": "1" * 40, "harness_dirty": True}}
        errs = probe_runner._validate_for_promotion([bad], grid, allow_dirty=True)
        self.assertTrue(errs)
        self.assertFalse(any("_dirty=true is refused" in e for e in errs))


def _find_built_bin(bin_name: str) -> pathlib.Path | None:
    target_dir = pathlib.Path(os.environ.get("CARGO_TARGET_DIR") or (ROOT / "target"))
    for profile in ("release", "debug"):
        cand = target_dir / profile / bin_name
        if cand.is_file():
            return cand
    return None


class TestCompiledBinaryTruncatesOut(unittest.TestCase):
    def test_second_execution_replaces_the_first(self):
        bin_path = _find_built_bin("probe_b2")
        if bin_path is None:
            self.skipTest("probe_b2 binary not built in target/")
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = pathlib.Path(tmp)
            cells = tmp_dir / "cells.tsv"
            cells.write_text("trsm\t32\t8\t32\tf\taliasing-cliffs\n", encoding="utf-8")
            out = tmp_dir / "attempt.jsonl"
            cmd = [str(bin_path), "--cells-file", str(cells), "--candidates", "pad-0:0:col-major-pow2",
                   "--rep", "0", "--prime-ms", "0", "--samples", "3", "--min-sample-ms", "0",
                   "--max-samples", "4", "--out", str(out)]
            for _ in range(2):
                proc = subprocess.run(cmd, capture_output=True, text=True)
                self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(len([x for x in out.read_text().splitlines() if x.strip()]), 1)


if __name__ == "__main__":
    unittest.main()


# ---------------------------------------------------------------------------------------------
# Second review (#284 at e6335d38): M end to end, probe_c failure path, order, sampler, T4p keys.
# ---------------------------------------------------------------------------------------------

# A stand-in for `probe_m` with the same (primitive, candidate) applicability as
# `fbench/src/bin/probe_m.rs` (after_member_gemm only from width 2 on).
FAKE_PROBE_M = textwrap.dedent(
    """\
    import json, sys
    args = dict(zip(sys.argv[1::2], sys.argv[2::2]))
    cands = [c.split(":") for c in args["--candidates"].split(",") if c]
    rep = int(args["--rep"])
    with open(args["--affinity-out"], "w") as fh:
        cpus = [l.split(":", 1)[1].strip() for l in open("/proc/self/status") if l.startswith("Cpus_allowed_list")][0]
        fh.write("placement: declared\\nCpus_allowed_list: %s\\n" % cpus)
    ok = {("scalar_after_gemm", "clean"), ("scalar_after_gemm", "after_leader_gemm"),
          ("first_call_gemm", "clean"), ("first_call_gemm", "first_call")}
    with open(args["--out"], "w") as out:
        for line in open(args["--cells-file"]):
            prim, width = line.split()
            width = int(width)
            for name, kv in cands:
                if (prim, kv) not in ok and not (prim == "scalar_after_gemm" and kv == "after_member_gemm" and width >= 2):
                    continue
                out.write(json.dumps({"primitive": prim, "dtype": "f64", "candidate": name, "knob_value": kv,
                                      "width_requested": width, "width_effective": width,
                                      "isa": "x86_64+avx2+fma", "rep": rep, "passed": True, "residual": 0.0,
                                      "xinuse": 0, "upper_vector_dirty": False,
                                      "samples_ns": [1000 + i for i in range(11)]}) + "\\n")
    """
)


def _fake_measured_attempt(cmd, *, env, measured_cpus, observer_cpus, use_idle_gate, frequency_module=None,
                           interval_s=None):
    """Run the inner command of `pinned.sh CPUS -- CMD`; report a clean accepted window.

    Placement is mocked: use `taskset` when the test host has the declared CPUs, otherwise run
    with the host affinity and write the declared CPU set into the probe's affinity sidecar.
    The M pairing test must not require evo2 CPU 8 to exist on a small CI runner.
    """
    declared = None
    if use_idle_gate:
        cpus = cmd[2]
        declared = cpus
        inner = cmd[cmd.index("--") + 1:]
        try:
            available = set(os.sched_getaffinity(0))
        except AttributeError:
            available = set()
        if all(c in available for c in probe_runner.cpu_sets.parse_cpu_list(cpus)):
            cmd = ["taskset", "-c", cpus, *inner]
        else:
            cmd = inner
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if declared is not None and "--affinity-out" in cmd:
        affinity = pathlib.Path(cmd[cmd.index("--affinity-out") + 1])
        if affinity.exists():
            lines = affinity.read_text().splitlines()
            affinity.write_text("\n".join(
                f"Cpus_allowed_list: {declared}" if line.startswith("Cpus_allowed_list:") else line
                for line in lines) + "\n")
    report = {"pre_check": None, "post_check": None, "accepted_window_samples": 1,
              **probe_runner.parse_pinned_guard("")}
    # The sidecar claims the probe ran on the declared CPUs, so the fake sampler must have seen them
    # too: under `allocated` placement `run_timing_probe` samples the host's online CPUs but judges
    # the frequency on the observed `Cpus_allowed_list` (and fails closed if none of it was sampled).
    sampled = {str(c) for c in measured_cpus}
    if declared is not None:
        sampled |= {str(c) for c in probe_runner.cpu_sets.parse_cpu_list(declared)}
    samples = [{"timestamp": 0.0, "freq_khz": {c: 3_000_000 for c in sorted(sampled)}, "temp_max_c": None}]
    return proc, report, samples


class TestMachineStateEndToEnd(unittest.TestCase):
    """`M-machine-state` through `run_timing_probe` -> `reconcile_attempt_rows` -> records."""

    def _run_m(self, binary: str, widths: str = "1") -> tuple[int, dict, list[dict]]:
        tmp = pathlib.Path(self.enterContext(tempfile.TemporaryDirectory()))
        out = tmp / "run"
        with mock.patch.object(probe_runner, "run_measured_attempt", _fake_measured_attempt), \
                mock.patch.object(probe_runner.tune_sweep, "_git_rev_and_dirty", return_value=("1" * 40, False)), \
                mock.patch.object(probe_runner.tune_sweep, "_collect_host_record",
                                  return_value={"host_class": "x86_64-avx2-test-host", "power": {}}), \
                mock.patch.object(probe_runner, "campaign_lock") as lock:
            lock.return_value.__enter__.return_value = tmp / "lock"
            rc = probe_runner.run_timing_probe(
                "M", "probe_m", "M-machine-state.yaml",
                ["--binary", binary, "--colmat-rev", "2" * 40, "--out", str(out), "--widths", widths,
                 "--slurm-job-id", "4242", "--allow-host-mismatch", "--allow-boost", "--sets", "2",
                 "--samples", "11", "--min-sample-ms", "0", "--max-samples", "13"],
            )
        manifest = json.loads((out / "manifest.json").read_text())
        records = [json.loads(x) for x in (out / "records.jsonl").read_text().splitlines() if x.strip()]
        return rc, manifest, records

    def test_declared_grid_passes_with_probe_m_pairing(self):
        tmp = pathlib.Path(self.enterContext(tempfile.TemporaryDirectory()))
        fake = tmp / "probe_m"
        fake.write_text("#!" + sys.executable + "\n" + FAKE_PROBE_M, encoding="utf-8")
        fake.chmod(0o755)
        rc, manifest, records = self._run_m(str(fake))
        self.assertEqual(rc, 0)
        self.assertEqual((manifest["status"], manifest["failed_cells"]), ("ok", []))
        pairs = {(r["primitive"], r["candidate"]) for r in records}
        self.assertEqual(pairs, {
            ("scalar_after_gemm", "baseline-clean"), ("scalar_after_gemm", "after-leader-gemm"),
            ("first_call_gemm", "baseline-clean"), ("first_call_gemm", "first-call"),
        })

    def test_real_probe_m_binary_if_built(self):
        bin_path = _find_built_bin("probe_m")
        if bin_path is None:
            self.skipTest("probe_m binary not built in target/")
        rc, manifest, records = self._run_m(str(bin_path))
        self.assertEqual(rc, 0, manifest.get("failed_cells"))
        self.assertEqual(manifest["failed_cells"], [])
        self.assertEqual(len(records), 4)

    def test_grid_declares_exactly_probe_m_pairs(self):
        grid = probe_grid.load_probe_grid(PROBES_DIR / "M-machine-state.yaml")
        got = {(c["primitive"], c["width_requested"], x["knob_value"])
               for c in probe_grid.expand_probe_cells(grid) for x in c["candidates"]}
        want = set()
        for w in (1, 8):
            want |= {("scalar_after_gemm", w, "clean"), ("scalar_after_gemm", w, "after_leader_gemm"),
                     ("first_call_gemm", w, "clean"), ("first_call_gemm", w, "first_call")}
        want.add(("scalar_after_gemm", 8, "after_member_gemm"))
        self.assertEqual(got, want)

    def test_candidate_targets_must_be_declared(self):
        import yaml

        raw = yaml.safe_load((PROBES_DIR / "M-machine-state.yaml").read_text())
        raw["candidates"][1]["targets"] = ["no_such_target"]
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "M.yaml"
            p.write_text(yaml.safe_dump(raw), encoding="utf-8")
            with self.assertRaises(probe_grid.ProbeGridError):
                probe_grid.load_probe_grid(p)


FAKE_PROBE_C = textwrap.dedent(
    """\
    import json, sys
    args = dict(zip(sys.argv[1::2], sys.argv[2::2]))
    mode = %r
    with open(args["--out"], "w") as out:
        if mode != "empty":
            for i, line in enumerate(open(args["--cells-file"])):
                kind, target, dtype, m, n, k, w, tol = line.rstrip("\\n").split("\\t")
                out.write(json.dumps({"kind": kind, "target": target, "dtype": dtype, "m": int(m), "n": int(n),
                                      "k": None if k == "null" else int(k), "width_requested": int(w),
                                      "isa": "x86_64+avx2+fma", "passed": i != 0, "residual": 0.5 if i == 0 else 0.0}) + "\\n")
    sys.exit(1)
    """
)


class TestProbeCFailurePath(unittest.TestCase):
    def _run(self, mode: str):
        tmp = pathlib.Path(self.enterContext(tempfile.TemporaryDirectory()))
        fake = tmp / "probe_c"
        fake.write_text("#!" + sys.executable + "\n" + FAKE_PROBE_C % mode, encoding="utf-8")
        fake.chmod(0o755)
        out = tmp / "run"
        with mock.patch.object(probe_runner.tune_sweep, "_git_rev_and_dirty", return_value=("1" * 40, False)):
            with self.assertRaises(probe_runner.ProbeRunnerError):
                probe_runner.run_counting_probe_c(
                    ["--binary", str(fake), "--colmat-rev", "2" * 40, "--out", str(out)])
        return json.loads((out / "manifest.json").read_text())

    def test_failed_conformance_row_is_reported_not_lost(self):
        manifest = self._run("rows")
        self.assertEqual(manifest["status"], "failed")
        self.assertEqual(manifest["binary_exit"], 1)
        self.assertEqual(len(manifest["failed_cells"]), 1)
        f = manifest["failed_cells"][0]
        self.assertIn("conformance check failed", f["reason"])
        self.assertEqual(f["candidate"], "conformance")
        self.assertEqual(f["action"], "run_failed")

    def test_exit_with_no_rows_still_writes_a_manifest(self):
        manifest = self._run("empty")
        self.assertEqual((manifest["status"], manifest["records_count"]), ("failed", 0))

    def test_drop_policy_matches_c_rows_by_candidate(self):
        grid = dict(probe_grid.load_probe_grid(PROBES_DIR / "C-contract.yaml"))
        grid["correctness"] = dict(grid["correctness"], on_failure="drop_candidate_from_cell")
        cells = probe_grid.expand_probe_cells(grid)[:2]
        rows = [dict(target=c["primitive"] or c["driver"], dtype=c["dtype"], m=c["m"], n=c["n"], k=c["k"],
                     order="f", width_requested=c["width_requested"], candidate="conformance") for c in cells]
        failure = probe_runner._failure(probe_runner.cell_key(rows[0]), "conformance", None, "x")
        kept, status, _ = probe_runner.apply_on_failure(grid, rows, [failure])
        self.assertEqual((status, kept), ("partial", rows[1:]))


class TestCellKeyOrderAndHelpers(unittest.TestCase):
    def test_order_distinguishes_cells(self):
        a = {"primitive": "gemm", "dtype": "f64", "m": 8, "n": 8, "k": 8, "order": "f", "width_requested": 1}
        self.assertNotEqual(probe_runner.cell_key(a), probe_runner.cell_key(dict(a, order="c")))

    def test_rows_without_order_need_a_single_order(self):
        rows = [{"driver": "llt"}]
        probe_runner.fill_row_order(rows, [{"order": "f"}])
        self.assertEqual(rows[0]["order"], "f")
        with self.assertRaises(probe_runner.ProbeRunnerError):
            probe_runner.fill_row_order([{"driver": "llt"}], [{"order": "f"}, {"order": "c"}])

    def test_t4p_cpu_sets_keyed_by_candidate_name(self):
        grid = probe_grid.load_probe_grid(PROBES_DIR / "T4p-placement-policy.yaml")
        grid = dict(grid, candidates=[dict(c, name=f"arm-{c['name']}") for c in grid["candidates"]])
        sets = probe_runner.t4p_policy_cpu_sets(2, [0, 1], [list(range(8)), list(range(8, 16))])
        out = probe_runner.t4p_candidate_cpu_sets(grid, 2, sets)
        self.assertEqual(out["2:arm-spread"]["measured"], "0,8")
        self.assertEqual(out["2:arm-close"]["measured"], "0-1")
        self.assertNotIn("2:spread", out)


class _PublicOnlySampler:
    """Only the public surface of `campaign_toolkit.frequency.Sampler`; private access fails."""

    __slots__ = ("observer", "interval", "samples", "pin_error", "stopped", "resets")

    def __init__(self):
        self.observer, self.interval, self.samples = (0,), 0.05, []
        self.pin_error, self.stopped, self.resets = None, False, 0

    def reset_window(self):
        self.resets += 1
        self.samples.clear()

    def take(self):
        self.samples.append({"timestamp": 0.0, "freq_khz": {"0": 3_000_000}, "temp_max_c": None})

    def stop(self):
        self.stopped = True
        return self


class TestUnpinnedGatePublicSampler(unittest.TestCase):
    def test_uses_only_public_sampler_api(self):
        s = _PublicOnlySampler()
        proc = probe_runner._run_with_unpinned_gate(
            [sys.executable, "-c", "import time; time.sleep(0.2)"], sampler=s, env=dict(os.environ))
        self.assertEqual(proc.returncode, 0)
        self.assertTrue(s.stopped)
        self.assertEqual(s.resets, 1)
        self.assertGreaterEqual(len(s.samples), 2)

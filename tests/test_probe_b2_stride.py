"""Deterministic offline unit tests for #270 B1 pending state, B2 stride probe, and evo2/probe.sbatch."""
from __future__ import annotations

import json
import os
import pathlib
import site
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_b2_stride  # noqa: E402
import probe_grid  # noqa: E402
import probe_record  # noqa: E402

B1_YAML = ROOT / "benchmarks" / "probes" / "B1-cache-blocking.yaml"
B2_270_YAML = ROOT / "benchmarks" / "probes" / "b2-stride" / "B2-stride-270.yaml"
B2_UPANEL_YAML = ROOT / "benchmarks" / "probes" / "b2-stride" / "B2-trsm-upanel-234.yaml"


def _make_fake_evo2_root(root: pathlib.Path, *, cpus: int = 16) -> pathlib.Path:
    (root / "proc" / "self").mkdir(parents=True, exist_ok=True)
    (root / "proc" / "cpuinfo").write_text(
        "model name\t: AMD RYZEN AI MAX+ 395 w/ Radeon 8060S\n", encoding="utf-8"
    )
    (root / "proc" / "self" / "status").write_text("Cpus_allowed_list:\t0-15\n", encoding="utf-8")
    cpu_root = root / "sys" / "devices" / "system" / "cpu"
    (cpu_root / "cpufreq").mkdir(parents=True, exist_ok=True)
    (cpu_root / "smt").mkdir(parents=True, exist_ok=True)
    (cpu_root / "online").write_text(f"0-{cpus - 1}\n", encoding="utf-8")
    (cpu_root / "smt" / "active").write_text("0\n", encoding="utf-8")
    (cpu_root / "cpufreq" / "boost").write_text("0\n", encoding="utf-8")
    for c in range(cpus):
        cdir = cpu_root / f"cpu{c}" / "cpufreq"
        cdir.mkdir(parents=True, exist_ok=True)
        (cdir / "boost").write_text("0\n", encoding="utf-8")
        (cdir / "scaling_max_freq").write_text("3000000\n", encoding="utf-8")
        (cdir / "scaling_cur_freq").write_text("2990000\n", encoding="utf-8")
        (cdir / "scaling_governor").write_text("performance\n", encoding="utf-8")
    return root


class TestB1PendingAndB2Grids(unittest.TestCase):
    def test_b1_is_wired_against_t4a_gemm_41(self):
        grid = probe_grid.load_probe_grid(B1_YAML)
        self.assertEqual(grid["class"], "B1")
        self.assertEqual(grid["producer"]["status"], "wired")
        self.assertEqual(grid["producer"]["entrypoint"], "scripts/probe_b1.py")
        self.assertNotIn("Closes #270", B1_YAML.read_text(encoding="utf-8"))

    def test_b2_270_grid_validates_and_expands_all_primitives_and_orders(self):
        grid = probe_grid.load_probe_grid(B2_270_YAML)
        self.assertEqual(grid["id"], "B2-stride-270")
        self.assertEqual(grid["class"], "B2")
        self.assertEqual(grid["producer"]["status"], "wired")
        self.assertEqual(grid["target"]["primitives"], ["gemm", "trsm", "gemmt", "syrk"])
        cells = probe_grid.expand_probe_cells(grid)
        # 1 width x 4 primitives x 1 dtype x 2 orders (f, c) x 4 shapes (512, 1023, 1024, 1025) = 32 cells
        self.assertEqual(len(cells), 32)
        self.assertEqual({c["order"] for c in cells}, {"f", "c"})
        self.assertEqual({c["m"] for c in cells}, {512, 1023, 1024, 1025})

    def test_b2_upanel_234_grid_validates_and_covers_ld_512_520_1023_1024_1025_1032(self):
        grid = probe_grid.load_probe_grid(B2_UPANEL_YAML)
        self.assertEqual(grid["id"], "B2-trsm-upanel-234")
        self.assertEqual(grid["class"], "B2")
        self.assertEqual(grid["producer"]["status"], "wired")
        cells = probe_grid.expand_probe_cells(grid)
        # 1 width x 1 primitive x 1 dtype x 2 orders x 1 shape (16x16x16) = 2 cells
        self.assertEqual(len(cells), 2)
        lds = {16 + c["knob_value"] for c in grid["candidates"]}
        self.assertEqual(lds, {512, 520, 1023, 1024, 1025, 1032})

    def test_dry_run_both_b2_grids(self):
        with tempfile.TemporaryDirectory() as td:
            host_root = _make_fake_evo2_root(pathlib.Path(td))
            for gpath in (B2_270_YAML, B2_UPANEL_YAML):
                rc = probe_b2_stride.main(
                    ["--grid", str(gpath), "--dry-run"], root=ROOT, host_root=host_root
                )
                self.assertEqual(rc, 0)

    def test_dry_run_fails_closed_when_power_telemetry_is_unreadable(self):
        cases = (
            ("governor", "governor", lambda cpu_root: (cpu_root / "cpu0" / "cpufreq" / "scaling_governor").unlink()),
            ("boost", "boost", lambda cpu_root: [
                (cpu_root / f"cpu{c}" / "cpufreq" / "boost").unlink() for c in range(16)
            ] + [(cpu_root / "cpufreq" / "boost").unlink()]),
            ("active MHz", "scaling_cur_freq", lambda cpu_root: [
                (cpu_root / f"cpu{c}" / "cpufreq" / "scaling_cur_freq").unlink() for c in range(16)
            ]),
            ("max MHz", "scaling_max_freq", lambda cpu_root: (cpu_root / "cpu0" / "cpufreq" / "scaling_max_freq").unlink()),
        )
        for label, needle, break_telemetry in cases:
            with self.subTest(label=label), tempfile.TemporaryDirectory() as td:
                host_root = _make_fake_evo2_root(pathlib.Path(td))
                cpu_root = host_root / "sys" / "devices" / "system" / "cpu"
                break_telemetry(cpu_root)
                with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, needle):
                    probe_b2_stride.main(
                        ["--grid", str(B2_UPANEL_YAML), "--dry-run"],
                        root=ROOT,
                        host_root=host_root,
                    )

    def test_out_dir_refuses_target_probes_and_worker_slot_before_creating_dirs(self):
        with tempfile.TemporaryDirectory() as td:
            td_path = pathlib.Path(td)
            bad_paths = (
                ROOT / "target" / "probes" / "b2-refused-test-out",
                td_path / "target" / "probes" / "b2-refused-test-out",
                td_path / "projects" / "workers" / "w-test" / "out",
            )
            for bad in bad_paths:
                with self.subTest(path=str(bad)):
                    with self.assertRaises(probe_b2_stride.ProbeB2Error):
                        probe_b2_stride.validate_out_dir(bad, root=ROOT, home=td_path)
                    with self.assertRaises(probe_b2_stride.ProbeB2Error):
                        probe_b2_stride.main(
                            ["--grid", str(B2_UPANEL_YAML), "--dry-run", "--out", str(bad)],
                            root=ROOT,
                        )
                    self.assertFalse(bad.exists())

        with tempfile.TemporaryDirectory() as td:
            td_path = pathlib.Path(td)
            with mock.patch.dict(
                os.environ, {"HOME": td, "SLURM_JOB_ID": "4242"}, clear=False
            ):
                for bad in (
                    ROOT / "target" / "probes" / "b2-refused-test-out",
                    td_path / "projects" / "workers" / "w-test" / "out",
                ):
                    with self.subTest(main_path=str(bad)):
                        with self.assertRaises(probe_b2_stride.ProbeB2Error):
                            probe_b2_stride.main(
                                ["--grid", str(B2_UPANEL_YAML), "--out", str(bad)], root=ROOT
                            )
                        self.assertFalse(bad.exists())
                # No explicit --out: the old target/probes default is refused too.
                with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, "target/probes"):
                    probe_b2_stride.main(["--grid", str(B2_UPANEL_YAML)], root=ROOT)

    def test_dry_run_refuses_native_rustflags(self):
        with tempfile.TemporaryDirectory() as td:
            host_root = _make_fake_evo2_root(pathlib.Path(td))
            for env_key, value in (
                ("RUSTFLAGS", "-C target-cpu=native"),
                ("CARGO_ENCODED_RUSTFLAGS", "-C\x1ftarget-cpu=native"),
            ):
                with self.subTest(env_key=env_key):
                    clean = {k: v for k, v in os.environ.items()
                             if k not in ("RUSTFLAGS", "CARGO_ENCODED_RUSTFLAGS")}
                    clean[env_key] = value
                    with mock.patch.dict(os.environ, clean, clear=True):
                        with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, "target-cpu=native"):
                            probe_b2_stride.main(
                                ["--grid", str(B2_UPANEL_YAML), "--dry-run"],
                                root=ROOT,
                                host_root=host_root,
                            )

    def test_runner_retry_keeps_only_accepted_attempt_rows(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            host = _make_fake_evo2_root(root / "host")
            out = root / "out"
            attempts = []
            accepted_rows = []

            def run(cmd, **kwargs):
                rep = int(cmd[cmd.index("--rep") + 1])
                out_path = pathlib.Path(cmd[cmd.index("--out") + 1])
                # The producer unlinks the attempt file before invoking pinned.sh.
                if rep == 0:
                    self.assertFalse(out_path.exists())
                pathlib.Path(cmd[cmd.index("--affinity-out") + 1]).write_text(
                    json.dumps({"Cpus_allowed_list": "15", "placement": "allocated"})
                )
                rows = []
                for name, pad in (arg.split(":") for arg in cmd[cmd.index("--candidates") + 1].split(",")):
                    rows.append(dict(primitive="trsm_unit_lower", dtype="f64", m=16, n=16, k=16,
                                     order="f", shape_group="upanel-b16", candidate=name,
                                     knob_value=int(pad), rep=rep, passed=True, samples_ns=[100],
                                     isa="x86_64-v4"))
                # Simulate pinned.sh re-executing the probe once (first attempt rejected after
                # the run, second accepted). The fixed binary truncates the same --out path.
                out_path.write_text("\n".join(map(json.dumps, rows)) + "\n")
                rows2 = [dict(r, samples_ns=[200]) for r in rows]
                out_path.write_text("\n".join(map(json.dumps, rows2)) + "\n")
                attempts.append(out_path.read_text().count("\n"))
                if rep == 0:
                    accepted_rows.extend(rows2)
                return subprocess.CompletedProcess(cmd, 0)

            meta = {
                "host": {"power": {"governor": "performance", "scaling_max_freq_khz": 3000000,
                                   "cpufreq_boost": 0}},
                "host_class": "fake-evo2",
            }
            with mock.patch.dict(os.environ, {"PINNED_PLACEMENT": "allocated"}), \
                 mock.patch.object(probe_b2_stride, "campaign_lock", return_value=mock.MagicMock()), \
                 mock.patch.object(probe_b2_stride.tune_sweep, "_git_rev_and_dirty", return_value=("a" * 40, False)), \
                 mock.patch.object(probe_b2_stride, "build_probe_binary",
                                   return_value={"path": "stub", "target_cpu": "default", "sha256": "deadbeef",
                                                 "colmat_commit": "b" * 40, "colmat_dirty": False}), \
                 mock.patch.object(probe_b2_stride, "_rustc_version", return_value="rustc test"), \
                 mock.patch.object(probe_b2_stride, "resolve_placement", return_value="allocated"), \
                 mock.patch.object(probe_b2_stride.subprocess, "run", side_effect=run), \
                 mock.patch.object(probe_b2_stride.probe_grid, "collect_probe_host_metadata", return_value=meta), \
                 mock.patch.object(probe_b2_stride, "build_records", return_value=[{"fake": 1}]), \
                 mock.patch.object(probe_b2_stride, "validate_records_strict", return_value=[]), \
                 mock.patch.object(probe_b2_stride, "format_summary_markdown", return_value="summary"), \
                 mock.patch.object(probe_b2_stride, "ActiveFreqSampler") as sampler:
                sampler.return_value.stop.return_value = [{"freq_khz": {"15": 3000000}}]
                rc = probe_b2_stride.main(
                    ["--grid", str(B2_UPANEL_YAML), "--orders", "f", "--out", str(out),
                     "--slurm-job-id", "4242"],
                    host_root=host,
                )
            self.assertEqual(rc, 0)
            self.assertEqual(len(attempts), 5)
            self.assertTrue(all(count == len(accepted_rows) for count in attempts))
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["status"], "ok")
            self.assertEqual(manifest["failed_cells"], [])
            self.assertTrue((out / "records.jsonl").exists())

    def test_allocated_dry_run_checks_cpu_outside_profile(self):
        with tempfile.TemporaryDirectory() as td, mock.patch.dict(os.environ, {"PINNED_PLACEMENT": "allocated"}):
            host = _make_fake_evo2_root(pathlib.Path(td), cpus=17)
            (host / probe_b2_stride.CPU_SYSFS / "cpu16/cpufreq/scaling_cur_freq").unlink()
            with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, "scaling_cur_freq.*CPU 16"):
                probe_b2_stride.main(["--grid", str(B2_UPANEL_YAML), "--dry-run"], host_root=host)

    def test_runner_fails_closed_on_bad_affinity_or_incomplete_attempts(self):
        for case in ("unchecked CPU", "incomplete matrix", "missing frequency"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as td:
                root = pathlib.Path(td)
                host = _make_fake_evo2_root(root / "host")
                out = root / "out"

                def run(cmd, **kwargs):
                    rep = int(cmd[cmd.index("--rep") + 1])
                    cpu = "16" if case == "unchecked CPU" else "15"
                    pathlib.Path(cmd[cmd.index("--affinity-out") + 1]).write_text(
                        json.dumps({"Cpus_allowed_list": cpu, "placement": "allocated"})
                    )
                    rows = []
                    for name, pad in (arg.split(":") for arg in cmd[cmd.index("--candidates") + 1].split(",")):
                        if case == "incomplete matrix" and (name == "ld-512" or (name == "ld-520" and rep == 0)):
                            continue
                        rows.append(dict(primitive="trsm_unit_lower", dtype="f64", m=16, n=16, k=16,
                                         order="f", shape_group="upanel-b16", candidate=name, knob_value=int(pad),
                                         rep=rep, passed=not (case == "incomplete matrix" and name == "ld-1023" and rep == 1),
                                         samples_ns=[] if case == "incomplete matrix" and name == "ld-1024" and rep == 2 else [100]))
                    pathlib.Path(cmd[cmd.index("--out") + 1]).write_text("\n".join(map(json.dumps, rows)))
                    return subprocess.CompletedProcess(cmd, 0)

                with mock.patch.dict(os.environ, {"PINNED_PLACEMENT": "allocated"}), \
                     mock.patch.object(probe_b2_stride, "campaign_lock", return_value=mock.MagicMock()), \
                     mock.patch.object(probe_b2_stride.tune_sweep, "_git_rev_and_dirty", return_value=("a" * 40, False)), \
                     mock.patch.object(probe_b2_stride, "build_probe_binary", return_value={"path": "stub"}), \
                     mock.patch.object(probe_b2_stride, "resolve_placement", return_value="allocated"), \
                     mock.patch.object(probe_b2_stride.subprocess, "run", side_effect=run), \
                     mock.patch.object(probe_b2_stride, "ActiveFreqSampler") as sampler:
                    sampler.return_value.stop.side_effect = lambda: (
                        [] if case == "missing frequency" and sampler.call_count == 1
                        else [{"freq_khz": {"15": 3000000}}]
                    )
                    needle = "outside telemetry-checked CPUs" if case == "unchecked CPU" else "frequency check ok="
                    with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, needle):
                        probe_b2_stride.main(["--grid", str(B2_UPANEL_YAML), "--orders", "f", "--out", str(out),
                                              "--slurm-job-id", "4242"], host_root=host)
                    self.assertIn(15, sampler.call_args.args[0])
                self.assertFalse((out / "records.jsonl").exists())
                if case == "unchecked CPU":
                    manifest = json.loads((out / "manifest.json").read_text())
                    self.assertEqual(manifest["status"], "failed")
                    self.assertEqual(len(manifest["failed_cells"]), 30)
                    self.assertIn("outside telemetry-checked CPUs", manifest["execution_error"])
                    continue
                manifest = json.loads((out / "manifest.json").read_text())
                self.assertEqual(manifest["status"], "failed")
                if case == "incomplete matrix":
                    self.assertEqual({(c["candidate"], c["rep"], c["reason"]) for c in manifest["failed_cells"]},
                                     {("ld-512", rep, "missing row") for rep in range(5)} |
                                     {("ld-520", 0, "missing row"), ("ld-1023", 1, "numerical validation failed"),
                                      ("ld-1024", 2, "no timing samples")})
                else:
                    self.assertFalse(manifest["frequency"]["freq_active_core_ok"])
                    self.assertEqual(manifest["failed_cells"], [])

    def test_runner_launch_exception_writes_failed_manifest_then_raises(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            host = _make_fake_evo2_root(root / "host")
            out = root / "out"
            with mock.patch.dict(os.environ, {"PINNED_PLACEMENT": "allocated"}), \
                 mock.patch.object(probe_b2_stride, "campaign_lock", return_value=mock.MagicMock()), \
                 mock.patch.object(probe_b2_stride.tune_sweep, "_git_rev_and_dirty", return_value=("a" * 40, False)), \
                 mock.patch.object(probe_b2_stride, "build_probe_binary", return_value={"path": "stub"}), \
                 mock.patch.object(probe_b2_stride, "resolve_placement", return_value="allocated"), \
                 mock.patch.object(probe_b2_stride.subprocess, "run", side_effect=FileNotFoundError("stub missing")), \
                 mock.patch.object(probe_b2_stride, "ActiveFreqSampler") as sampler:
                sampler.return_value.stop.return_value = []
                with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, "probe launch failed"):
                    probe_b2_stride.main(
                        ["--grid", str(B2_UPANEL_YAML), "--orders", "f", "--out", str(out),
                         "--slurm-job-id", "4242"],
                        host_root=host,
                    )
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("FileNotFoundError", manifest["execution_error"])
            self.assertIn("stub missing", manifest["execution_error"])
            self.assertEqual(len(manifest["failed_cells"]), 30)
            self.assertFalse((out / "records.jsonl").exists())

    def test_runner_truncated_jsonl_writes_failed_manifest_and_uses_valid_rows(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            host = _make_fake_evo2_root(root / "host")
            out = root / "out"

            def run(cmd, **kwargs):
                pathlib.Path(cmd[cmd.index("--affinity-out") + 1]).write_text(
                    json.dumps({"Cpus_allowed_list": "15", "placement": "allocated"})
                )
                good = dict(primitive="trsm_unit_lower", dtype="f64", m=16, n=16, k=16,
                            order="f", shape_group="upanel-b16", candidate="ld-512", knob_value=496,
                            rep=0, passed=True, samples_ns=[100])
                pathlib.Path(cmd[cmd.index("--out") + 1]).write_text(
                    json.dumps(good) + "\n" + '{"primitive":'
                )
                return subprocess.CompletedProcess(cmd, 0)

            with mock.patch.dict(os.environ, {"PINNED_PLACEMENT": "allocated"}), \
                 mock.patch.object(probe_b2_stride, "campaign_lock", return_value=mock.MagicMock()), \
                 mock.patch.object(probe_b2_stride.tune_sweep, "_git_rev_and_dirty", return_value=("a" * 40, False)), \
                 mock.patch.object(probe_b2_stride, "build_probe_binary", return_value={"path": "stub"}), \
                 mock.patch.object(probe_b2_stride, "resolve_placement", return_value="allocated"), \
                 mock.patch.object(probe_b2_stride.subprocess, "run", side_effect=run), \
                 mock.patch.object(probe_b2_stride, "ActiveFreqSampler") as sampler:
                sampler.return_value.stop.return_value = [{"freq_khz": {"15": 3000000}}]
                with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, "invalid JSON"):
                    probe_b2_stride.main(
                        ["--grid", str(B2_UPANEL_YAML), "--orders", "f", "--out", str(out),
                         "--slurm-job-id", "4242"],
                        host_root=host,
                    )
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("rep 0 line 2: invalid JSON", manifest["execution_error"])
            failed_keys = {(c["candidate"], c["rep"]) for c in manifest["failed_cells"]}
            self.assertNotIn(("ld-512", 0), failed_keys)
            self.assertIn(("ld-520", 0), failed_keys)
            self.assertFalse((out / "records.jsonl").exists())

    def test_runner_validation_failure_writes_failed_manifest_then_raises(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            host = _make_fake_evo2_root(root / "host")
            out = root / "out"

            def run(cmd, **kwargs):
                rep = int(cmd[cmd.index("--rep") + 1])
                pathlib.Path(cmd[cmd.index("--affinity-out") + 1]).write_text(
                    json.dumps({"Cpus_allowed_list": "15", "placement": "allocated"})
                )
                rows = []
                for name, pad in (arg.split(":") for arg in cmd[cmd.index("--candidates") + 1].split(",")):
                    rows.append(dict(primitive="trsm_unit_lower", dtype="f64", m=16, n=16, k=16,
                                     order="f", shape_group="upanel-b16", candidate=name,
                                     knob_value=int(pad), rep=rep, passed=True, samples_ns=[100],
                                     isa="x86_64-v4"))
                pathlib.Path(cmd[cmd.index("--out") + 1]).write_text("\n".join(map(json.dumps, rows)))
                return subprocess.CompletedProcess(cmd, 0)

            meta = {
                "host": {"power": {"governor": "performance", "scaling_max_freq_khz": 3000000,
                                   "cpufreq_boost": 0}},
                "host_class": "fake-evo2",
            }
            with mock.patch.dict(os.environ, {"PINNED_PLACEMENT": "allocated"}), \
                 mock.patch.object(probe_b2_stride, "campaign_lock", return_value=mock.MagicMock()), \
                 mock.patch.object(probe_b2_stride.tune_sweep, "_git_rev_and_dirty", return_value=("a" * 40, False)), \
                 mock.patch.object(probe_b2_stride, "build_probe_binary",
                                   return_value={"path": "stub", "target_cpu": "default", "sha256": "deadbeef",
                                                 "colmat_commit": "b" * 40, "colmat_dirty": False}), \
                 mock.patch.object(probe_b2_stride, "_rustc_version", return_value="rustc test"), \
                 mock.patch.object(probe_b2_stride, "resolve_placement", return_value="allocated"), \
                 mock.patch.object(probe_b2_stride.subprocess, "run", side_effect=run), \
                 mock.patch.object(probe_b2_stride.probe_grid, "collect_probe_host_metadata", return_value=meta), \
                 mock.patch.object(probe_b2_stride, "build_records", return_value=[{"fake": 1}]), \
                 mock.patch.object(probe_b2_stride, "validate_records_strict", return_value=["record[1] schema: boom"]), \
                 mock.patch.object(probe_b2_stride, "ActiveFreqSampler") as sampler:
                sampler.return_value.stop.return_value = [{"freq_khz": {"15": 3000000}}]
                with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, "record validation failed"):
                    probe_b2_stride.main(
                        ["--grid", str(B2_UPANEL_YAML), "--orders", "f", "--out", str(out),
                         "--slurm-job-id", "4242"],
                        host_root=host,
                    )
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["status"], "failed")
            self.assertEqual(manifest["validation_errors"], ["record[1] schema: boom"])
            self.assertFalse((out / "records.jsonl").exists())

    def test_runner_missing_host_power_telemetry_writes_failed_manifest(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            host = _make_fake_evo2_root(root / "host")
            out = root / "out"

            def run(cmd, **kwargs):
                rep = int(cmd[cmd.index("--rep") + 1])
                pathlib.Path(cmd[cmd.index("--affinity-out") + 1]).write_text(
                    json.dumps({"Cpus_allowed_list": "15", "placement": "allocated"})
                )
                rows = []
                for name, pad in (arg.split(":") for arg in cmd[cmd.index("--candidates") + 1].split(",")):
                    rows.append(dict(primitive="trsm_unit_lower", dtype="f64", m=16, n=16, k=16,
                                     order="f", shape_group="upanel-b16", candidate=name,
                                     knob_value=int(pad), rep=rep, passed=True, samples_ns=[100],
                                     isa="x86_64-v4"))
                pathlib.Path(cmd[cmd.index("--out") + 1]).write_text("\n".join(map(json.dumps, rows)))
                return subprocess.CompletedProcess(cmd, 0)

            meta = {"host": {"power": {}}, "host_class": "fake-evo2"}
            with mock.patch.dict(os.environ, {"PINNED_PLACEMENT": "allocated"}), \
                 mock.patch.object(probe_b2_stride, "campaign_lock", return_value=mock.MagicMock()), \
                 mock.patch.object(probe_b2_stride.tune_sweep, "_git_rev_and_dirty", return_value=("a" * 40, False)), \
                 mock.patch.object(probe_b2_stride, "build_probe_binary", return_value={"path": "stub"}), \
                 mock.patch.object(probe_b2_stride, "resolve_placement", return_value="allocated"), \
                 mock.patch.object(probe_b2_stride.subprocess, "run", side_effect=run), \
                 mock.patch.object(probe_b2_stride.probe_grid, "collect_probe_host_metadata", return_value=meta), \
                 mock.patch.object(probe_b2_stride, "ActiveFreqSampler") as sampler:
                sampler.return_value.stop.return_value = [{"freq_khz": {"15": 3000000}}]
                with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, "missing required governor"):
                    probe_b2_stride.main(
                        ["--grid", str(B2_UPANEL_YAML), "--orders", "f", "--out", str(out),
                         "--slurm-job-id", "4242"],
                        host_root=host,
                    )
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["status"], "failed")
            self.assertIn("missing required governor", manifest["execution_error"])
            self.assertFalse((out / "records.jsonl").exists())

    def test_contradicting_ambient_placement_is_refused(self):
        # The profile of the grid declares `allocated`; every path refuses an ambient `declared`.
        for extra in (["--dry-run"], ["--slurm-job-id", "4242"], ["--slurm-job-id", "4242", "--skip-pinning"]):
            with self.subTest(args=extra), tempfile.TemporaryDirectory() as td, \
                    mock.patch.dict(os.environ, {"PINNED_PLACEMENT": "declared"}), \
                    mock.patch.object(probe_b2_stride, "build_probe_binary") as build:
                out = pathlib.Path(td) / "out"
                with self.assertRaisesRegex(SystemExit, "PINNED_PLACEMENT=declared is refused"):
                    probe_b2_stride.main(["--grid", str(B2_UPANEL_YAML), "--out", str(out), *extra])
                build.assert_not_called()
                self.assertFalse(out.exists())

    def test_skip_pinning_requires_allow_dirty(self):
        with mock.patch.object(probe_b2_stride, "resolve_placement", return_value="allocated"):
            with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, "pass --allow-dirty"):
                probe_b2_stride.main(["--grid", str(B2_UPANEL_YAML), "--skip-pinning"])

    def test_skip_pinning_refuses_a_cpu_set_other_than_the_planned_one(self):
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            host = _make_fake_evo2_root(root / "host")
            out = root / "out"

            def run(cmd, **kwargs):
                self.assertEqual(cmd[0], "stub")
                self.assertEqual(kwargs["env"]["FBENCH_PLACEMENT"], "unpinned")
                pathlib.Path(cmd[cmd.index("--affinity-out") + 1]).write_text(
                    json.dumps({"Cpus_allowed_list": "15", "placement": "unpinned"})
                )
                return subprocess.CompletedProcess(cmd, 0)

            with mock.patch.dict(os.environ, {"FBENCH_PLACEMENT": "allocated"}), \
                 mock.patch.object(probe_b2_stride, "resolve_placement", return_value="allocated"), \
                 mock.patch.object(probe_b2_stride, "campaign_lock", return_value=mock.MagicMock()), \
                 mock.patch.object(probe_b2_stride.tune_sweep, "_git_rev_and_dirty", return_value=("a" * 40, False)), \
                 mock.patch.object(probe_b2_stride, "build_probe_binary", return_value={"path": "stub"}), \
                 mock.patch.object(probe_b2_stride.subprocess, "run", side_effect=run), \
                 mock.patch.object(probe_b2_stride, "ActiveFreqSampler") as sampler:
                sampler.return_value.stop.return_value = [{"freq_khz": {"15": 3000000}}]
                with self.assertRaisesRegex(probe_b2_stride.ProbeB2Error, "contradicts the planned CPU set"):
                    probe_b2_stride.main(
                        ["--grid", str(B2_UPANEL_YAML), "--orders", "f", "--out", str(out),
                         "--slurm-job-id", "4242", "--skip-pinning", "--allow-dirty"],
                        host_root=host,
                    )
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["placement"]["mode"], "unpinned")
            self.assertEqual(manifest["placement"]["pinning"], "skipped")

    def test_native_target_cpu_and_missing_slurm_refused(self):
        with self.assertRaises(probe_b2_stride.ProbeB2Error):
            probe_b2_stride._check_no_native_env("native")
        with self.assertRaises(probe_b2_stride.ProbeB2Error):
            probe_b2_stride._preflight_slurm_job_id("")

    def test_c_order_row_major_pow2_record_passes_schema_and_grid_check(self):
        grid = probe_grid.load_probe_grid(B2_270_YAML)
        raw_rows = [
            {
                "primitive": "gemmt",
                "dtype": "f64",
                "m": 512,
                "n": 512,
                "k": 512,
                "order": "c",
                "shape_group": "aliasing-cliffs",
                "width_requested": 1,
                "width_effective": 1,
                "candidate": "pad-0",
                "knob_value": 0,
                "layout_class": "row-major-pow2",
                "ld": 512,
                "row_stride": 512,
                "col_stride": 1,
                "strides": {"a": [512, 1], "b": [512, 1], "c": [512, 1]},
                "isa": "x86_64+avx512f+avx2+fma",
                "rep": rep,
                "passed": True,
                "residual": 1.0e-15,
                "samples_ns": [100_000 + rep * 10] * 11,
            }
            for rep in range(5)
        ]
        freq = probe_b2_stride.summarize_freq_reps(
            [[{"freq_khz": {"0": 2995000}, "temp_max_c": 58.0}] for _ in range(5)]
        )
        self.assertTrue(freq["freq_active_core_ok"])
        records = probe_b2_stride.build_records(
            grid,
            raw_rows,
            harness_rev="a" * 40,
            colmat_rev="b" * 40,
            harness_dirty=False,
            colmat_dirty=False,
            toolchain={"rustc": "rustc 1.85.0", "target_cpu": "default"},
            binary_sha256="c" * 64,
            host_class="evo2-zen5-16c-smt-off",
            placement_mode="allocated",
            observed_affinity={"Cpus_allowed_list": "0", "placement": "allocated"},
            cpu_set_info={"measured": "0", "l3_domain": "0-7", "node": 0},
            freq_summary=freq,
            slurm_job_id="4242",
        )
        self.assertEqual(len(records), 1)
        errs = probe_b2_stride.validate_records_strict(records, grid)
        self.assertEqual(errs, [], errs)

    def test_upanel_trsm_records_pass_schema_and_grid_check(self):
        grid = probe_grid.load_probe_grid(B2_UPANEL_YAML)
        raw_rows = []
        for order, lc, rs, cs in (
            ("f", "col-major-padded", 1, 512),
            ("c", "row-major-padded", 512, 1),
        ):
            for rep in range(5):
                raw_rows.append(
                    {
                        "primitive": "trsm_unit_lower",
                        "dtype": "f64",
                        "m": 16,
                        "n": 16,
                        "k": 16,
                        "order": order,
                        "shape_group": "upanel-b16",
                        "width_requested": 1,
                        "width_effective": 1,
                        "candidate": "ld-512",
                        "knob_value": 496,
                        "layout_class": lc,
                        "ld": 512,
                        "row_stride": rs,
                        "col_stride": cs,
                        "strides": {"l": [rs, cs], "c": [rs, cs]},
                        "isa": "x86_64+avx512f+avx2+fma",
                        "rep": rep,
                        "passed": True,
                        "residual": 1.0e-16,
                        "samples_ns": [1500 + rep] * 11,
                    }
                )
        freq = probe_b2_stride.summarize_freq_reps(
            [[{"freq_khz": {"0": 2990000}, "temp_max_c": 55.0}] for _ in range(5)]
        )
        records = probe_b2_stride.build_records(
            grid,
            raw_rows,
            harness_rev="a" * 40,
            colmat_rev="b" * 40,
            harness_dirty=False,
            colmat_dirty=False,
            toolchain={"rustc": "rustc 1.85.0", "target_cpu": "default"},
            binary_sha256="d" * 64,
            host_class="evo2-zen5-16c-smt-off",
            placement_mode="allocated",
            observed_affinity={"Cpus_allowed_list": "0", "placement": "allocated"},
            cpu_set_info={"measured": "0", "l3_domain": "0-7", "node": 0},
            freq_summary=freq,
            slurm_job_id="4243",
        )
        self.assertEqual(len(records), 2)
        errs = probe_b2_stride.validate_records_strict(records, grid)
        self.assertEqual(errs, [], errs)


class TestEvo2ProbeSbatch(unittest.TestCase):
    def test_probe_sbatch_refuses_worker_slot_and_target_probes_out_dir(self):
        sbatch = ROOT / "scripts" / "evo2" / "probe.sbatch"
        with tempfile.TemporaryDirectory() as td:
            td_path = pathlib.Path(td)
            env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": td}
            for bad in (
                td_path / "projects" / "workers" / "w-test" / "out",
                td_path / "target" / "probes" / "out",
            ):
                with self.subTest(path=str(bad)):
                    proc = subprocess.run(
                        ["bash", str(sbatch), "scripts/probe_b2_stride.py", str(B2_UPANEL_YAML), str(bad)],
                        cwd=str(ROOT),
                        env=env,
                        capture_output=True,
                        text=True,
                    )
                    self.assertNotEqual(proc.returncode, 0)
                    self.assertIn("refusing out_dir", proc.stderr)
                    self.assertFalse(bad.exists())

    def test_output_guards_resolve_relative_paths_from_checkout(self):
        with tempfile.TemporaryDirectory() as td:
            cwd = pathlib.Path(td)
            checkout = cwd / "checkout"
            checkout.mkdir()
            bad_parent = checkout / "target" / "probes"
            (checkout / "results").symlink_to(bad_parent, target_is_directory=True)
            env = {**os.environ, "EVO2_CHECKOUT": str(checkout)}
            proc = subprocess.run(
                ["bash", str(ROOT / "scripts/evo2/probe.sbatch"), "scripts/probe_b2_stride.py",
                 str(B2_UPANEL_YAML), "results/out"],
                cwd=cwd, env=env, capture_output=True, text=True,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn(f"refusing out_dir inside target/probes: {bad_parent / 'out'}", proc.stderr)
            self.assertFalse(bad_parent.exists())
            for out_args in ([], ["--out", "checkout/results/out", "--dry-run"]):
                proc = subprocess.run(
                    [sys.executable, str(ROOT / "scripts/probe_b2_stride.py"), "--grid", str(B2_UPANEL_YAML),
                     "--slurm-job-id", "4242", *out_args],
                    cwd=cwd, env=env, capture_output=True, text=True,
                )
                self.assertNotEqual(proc.returncode, 0)
                reason = "target/probes" if out_args else "(?:target/probes|a worker slot)"
                self.assertRegex(proc.stderr, rf"refusing --out .*inside {reason}")
                self.assertFalse(bad_parent.exists())

    def test_probe_sbatch_refuses_outside_slurm(self):
        sbatch = ROOT / "scripts" / "evo2" / "probe.sbatch"
        env = {k: v for k, v in os.environ.items() if not k.startswith("SLURM_")}
        proc = subprocess.run(
            ["bash", str(sbatch), "scripts/probe_b2_stride.py", str(B2_UPANEL_YAML), "/tmp/out-ignored"],
            cwd=str(ROOT),
            env=env,
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("SLURM_JOB_ID is unset", proc.stderr)

    def test_probe_sbatch_passes_offline_fake_evo2_with_two_arg_power_check(self):
        sbatch = ROOT / "scripts" / "evo2" / "probe.sbatch"
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            # Fake /proc and /sys for evo2 (Ryzen AI MAX+ 395, 16 CPUs, boost=0, 3000000, performance)
            (root / "proc" / "self").mkdir(parents=True)
            (root / "proc" / "cpuinfo").write_text(
                "model name\t: AMD RYZEN AI MAX+ 395 w/ Radeon 8060S\n", encoding="utf-8"
            )
            (root / "proc" / "self" / "status").write_text(
                "Cpus_allowed_list:\t0-15\n", encoding="utf-8"
            )
            cpu_root = root / "sys" / "devices" / "system" / "cpu"
            (cpu_root / "cpufreq").mkdir(parents=True)
            (cpu_root / "smt").mkdir(parents=True)
            (cpu_root / "online").write_text("0-15\n", encoding="utf-8")
            (cpu_root / "smt" / "active").write_text("0\n", encoding="utf-8")
            (cpu_root / "cpufreq" / "boost").write_text("0\n", encoding="utf-8")
            for c in range(16):
                cdir = cpu_root / f"cpu{c}" / "cpufreq"
                cdir.mkdir(parents=True)
                (cdir / "boost").write_text("0\n", encoding="utf-8")
                (cdir / "scaling_max_freq").write_text("3000000\n", encoding="utf-8")
                (cdir / "scaling_governor").write_text("performance\n", encoding="utf-8")

            fake_idle = root / "idle_cpus.py"
            fake_idle.write_text("import sys; sys.exit(0)\n", encoding="utf-8")
            fake_probe = root / "fake_probe.py"
            marker = root / "probe_args.json"
            fake_probe.write_text(
                f"import json, sys, pathlib\npathlib.Path({str(marker)!r}).write_text(json.dumps(sys.argv[1:]))\n",
                encoding="utf-8",
            )
            out_dir = root / "out"
            env = {
                "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
                "HOME": str(root),
                # Isolate HOME without hiding user-installed Python dependencies (e.g. campaign_toolkit).
                "PYTHONUSERBASE": site.getuserbase(),
                "SLURM_JOB_ID": "9999",
                "SLURM_JOB_PARTITION": "perf",
                "SLURM_TIMELIMIT": "00:30:00",
                "EVO2_HOST_ROOT": str(root),
                "EVO2_CHECKOUT": str(ROOT),
                "EVO2_SCRIPTS_DIR": str(ROOT / "scripts" / "evo2"),
                "EVO2_IDLE_CPUS_SCRIPT": str(fake_idle),
                "EVO2_EVIDENCE_ROOT": str(root / "evidence"),
                "EVO2_PYTHON": sys.executable,
                "EVO2_DISABLE_SQUEUE": "1",
            }
            proc = subprocess.run(
                ["bash", str(sbatch), str(fake_probe), str(B2_UPANEL_YAML), str(out_dir)],
                cwd=str(ROOT),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, f"stdout={proc.stdout}\nstderr={proc.stderr}")
            argv = json.loads(marker.read_text(encoding="utf-8"))
            self.assertIn("--slurm-job-id", argv)
            self.assertIn("9999", argv)
            self.assertIn("evo2-zen5-16c-smt-off", argv)


class TestB2ShapeFilterAndActiveFreq(unittest.TestCase):
    def test_expand_probe_cells_shapes_single_cell_and_fail_closed(self):
        grid = probe_grid.load_probe_grid(B2_270_YAML)
        cells = probe_grid.expand_probe_cells(
            grid, targets=["gemm"], orders=["f"], shapes=["512x512x512"]
        )
        self.assertEqual(len(cells), 1)
        self.assertEqual((cells[0]["primitive"], cells[0]["order"], cells[0]["m"]), ("gemm", "f", 512))
        with self.assertRaises(probe_grid.ProbeGridError):
            probe_grid.expand_probe_cells(grid, shapes=["777x777x777"])

    def test_probe_b2_stride_dry_run_single_shape_and_undeclared_shape(self):
        with tempfile.TemporaryDirectory() as td:
            root = _make_fake_evo2_root(pathlib.Path(td))
            rc = probe_b2_stride.main(
                [
                    "--grid", str(B2_270_YAML),
                    "--primitives", "gemm",
                    "--orders", "f",
                    "--shapes", "512x512x512",
                    "--dry-run",
                ],
                host_root=root,
            )
            self.assertEqual(rc, 0)
            with self.assertRaises(probe_b2_stride.ProbeB2Error):
                probe_b2_stride.main(
                    [
                        "--grid", str(B2_270_YAML),
                        "--shapes", "999x999x999",
                        "--dry-run",
                    ],
                    host_root=root,
                )

    def test_summarize_freq_reps_tracks_idle_min_freq_samples_separately(self):
        rep_samples = [
            [
                {"freq_khz": {"0": 2000000, "8": 2000000}, "temp_max_c": 40.0},
                {"freq_khz": {"0": 2985000, "8": 2000000}, "temp_max_c": 42.0},
            ]
            for _ in range(5)
        ]
        summary = probe_b2_stride.summarize_freq_reps(
            rep_samples,
            rep_cpus=[[0] for _ in range(5)],
            idle_min_freq_khz=2000000,
        )
        self.assertTrue(summary["freq_active_core_ok"])
        self.assertEqual(summary["freq_active_peak_min_khz"], 2985000)
        self.assertEqual(summary["raw_min_khz"], 2000000)
        self.assertEqual(summary["idle_min_freq_readings"], 5)
        self.assertEqual(summary["active_readings_ge_floor"], 5)

    def test_probe_runner_summarize_frequency_filters_to_observed_cpus(self):
        import probe_runner

        samples = [
            {"freq_khz": {"0": 2985000, "8": 2000000}},
            {"freq_khz": {"0": 2000000, "8": 2000000}},
        ]
        summary = probe_runner.summarize_frequency(samples, [0], 2_850_000)
        self.assertTrue(summary["freq_active_core_ok"])
        self.assertEqual(summary["freq_active_peak_min_khz"], 2985000)
        self.assertEqual(summary["per_cpu_peak_khz"], {"0": 2985000})

    def test_probe_runner_fresh_record_carries_frequency_block(self):
        """A record built by probe_runner.build_timing_records carries the full `frequency` block
        (raw min/max, active peak min/mean, idle-min readings), not just the peak min."""
        import probe_runner

        windows = [
            [{"freq_khz": {"0": 2000000, "8": 2000000}}, {"freq_khz": {"0": 2984000, "8": 2000000}}],
            [{"freq_khz": {"0": 2000000, "8": 2000000}}, {"freq_khz": {"0": 2990000, "8": 2000000}}],
        ]
        merged = None
        for w in windows:
            summ = probe_runner.summarize_frequency(w, [0], 2_850_000, idle_min_freq_khz=2_000_000)
            merged = probe_runner._merge_freq(merged, summ, 2_850_000)
        grid = probe_grid.load_probe_grid(ROOT / "benchmarks" / "probes" / "B2-stride-sensitivity.yaml")
        rows = []
        for cand, pad in (("pad-0", 0), ("pad-8", 8)):
            ld = 512 + pad
            for rep in range(2):
                rows.append(
                    {
                        "primitive": "trsm", "dtype": "f64", "m": 512, "n": 16, "k": 512, "order": "f",
                        "group": "aliasing-cliffs", "candidate": cand, "knob_value": pad,
                        "layout_class": "col-major-pow2" if pad == 0 else "col-major-padded",
                        "width_requested": 1, "width_effective": 1, "isa": "x86_64+avx2+fma",
                        "strides": {"l": [1, ld], "c": [1, ld]}, "row_stride": 1, "col_stride": ld,
                        "rep": rep, "passed": True, "residual": 1e-15,
                        "samples_ns": [5000 + i for i in range(11)],
                    }
                )
        records = probe_runner.build_timing_records(
            grid,
            rows,
            harness_rev="1" * 40,
            colmat_rev="2" * 40,
            toolchain={"rustc": "rustc 1.100.0 (test)", "target_cpu": "default"},
            binary_sha256="a" * 64,
            host_class="x86_64-avx2-test-host",
            placement_mode="declared",
            observed_affinity={"1": {"placement": "declared", "Cpus_allowed_list": "0"}},
            resolved_cpu_sets={"1": {"measured": "0"}},
            freq_by_width={"1": merged},
            slurm_job_id="4242",
        )
        self.assertEqual(len(records), 2)
        for rec in records:
            freq = rec["frequency"]
            self.assertIsInstance(freq, dict)
            self.assertEqual(freq["freq_active_peak_min_khz"], 2984000)
            self.assertEqual(rec["freq_active_peak_min_khz"], 2984000)
            self.assertEqual(freq["rep_peaks_khz"], [2984000, 2990000])
            self.assertEqual(freq["freq_active_peak_mean_mhz"], 2987.0)
            self.assertEqual(freq["raw_min_khz"], 2000000)
            self.assertEqual(freq["raw_max_khz"], 2990000)
            self.assertEqual(freq["idle_min_freq_khz"], 2000000)
            # CPU 8 is outside the observed set: only CPU 0's two idle readings count.
            self.assertEqual(freq["idle_min_freq_readings"], 2)
            self.assertNotIn("per_cpu_peak_khz", freq)
            errs = probe_record.validate_probe_record(rec, strict_binary_sha256=True, legacy=False)
            self.assertEqual(errs, [], errs)

    def test_probe_runner_idle_readings_unknown_without_scaling_min_freq(self):
        import probe_runner

        summ = probe_runner.summarize_frequency([{"freq_khz": {"0": 2984000}}], [0], 2_850_000)
        self.assertIsNone(summ["idle_min_freq_khz"])
        self.assertIsNone(summ["idle_min_freq_readings"])
        merged = probe_runner._merge_freq(probe_runner._merge_freq(None, summ, 2_850_000), summ, 2_850_000)
        self.assertIsNone(merged["idle_min_freq_readings"])


if __name__ == "__main__":
    unittest.main()

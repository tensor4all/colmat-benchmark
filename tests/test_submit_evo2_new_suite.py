"""Offline tests for the `ql-polar` cell and `submit-evo2-new-suite` (colmat-benchmark#84)."""
import contextlib
import csv
import hashlib
import importlib.machinery
import importlib.util
import io
import json
import os
import pathlib
import site
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))
import test_evo2_sbatch as runner_helpers  # noqa: E402
PROFILE_PATH = ROOT / "scripts" / "submit" / "hosts" / "evo2.json"
SUITE_PATH = ROOT / "benchmarks" / "suites" / "colmat-kernels-ql-polar.yaml"
CSV_HEADER = [
    "regime", "family", "dtype", "order", "m", "n", "k", "batch", "row",
    "threads", "total_ms", "per_item_us", "status", "note", "samples_ms",
    "rayon_threads", "vendor_threads", "profile",
]


def load():
    path = str(ROOT / "scripts" / "submit" / "submit-evo2-new-suite")
    loader = importlib.machinery.SourceFileLoader("submit_new_suite", path)
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    loader.exec_module(module)
    return module


M = load()


def write_ql_polar_smoke_run(run_dir: pathlib.Path, git_repo: pathlib.Path, commit: str,
                             *, vendor: str = "mkl", bad_row: bool = False):
    """Write a complete v2 smoke run for `colmat-kernels-ql-polar` under `run_dir`."""
    run_dir.mkdir(parents=True, exist_ok=True)
    profile = "evo2-zen5-16c-smt-off"
    regime = "ql-polar-square"
    families = ["qr", "ql", "lq", "rq", "qp3", "polar_svd", "polar_qdwh"]
    threads_list = [1, 4, 8, 16]
    cpu_sets = {"1": "0", "4": "0-3", "8": "0-7", "16": "0-15"}
    engines = ["colmat", "faer", f"lapack-{vendor}"]
    repeats = len(engines)  # 3 complete rotation sets
    reps = 5
    verify_files = []
    result_files = []
    guard_logs = []

    for threads in threads_list:
        vname = f"verify-{regime}-{threads}t.csv"
        verify_files.append(vname)
        guard_logs.append(f"verify-{regime}-{threads}t.guard")
        with (run_dir / vname).open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(CSV_HEADER)
            for family in families:
                for engine in engines:
                    status = "skipped" if (family == "polar_qdwh" and engine != "colmat") else "ok"
                    writer.writerow([
                        regime, family, "f64", "f", "64", "64", "", "1", engine,
                        str(threads), "", "", status, "", "", str(threads), str(threads), profile,
                    ])
        for repeat in range(repeats):
            rname = f"run{repeat}-{regime}-{threads}t.csv"
            result_files.append(rname)
            guard_logs.append(f"run{repeat}-{regime}-{threads}t.guard")
            rotation = repeat % len(engines)
            ordered_engines = engines[rotation:] + engines[:rotation]
            with (run_dir / rname).open("w", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(CSV_HEADER)
                for family in families:
                    for engine in ordered_engines:
                        if bad_row and repeat == 0 and threads == 1 and family == "ql" and engine == "colmat":
                            writer.writerow([
                                regime, family, "f64", "f", "64", "64", "", "1", engine,
                                str(threads), "", "", "failed", "synthetic failure", "",
                                str(threads), str(threads), profile,
                            ])
                            continue
                        if family == "polar_qdwh" and engine != "colmat":
                            writer.writerow([
                                regime, family, "f64", "f", "64", "64", "", "1", engine,
                                str(threads), "", "", "skipped", "", "",
                                str(threads), str(threads), profile,
                            ])
                        else:
                            samples = [0.25] * reps
                            writer.writerow([
                                regime, family, "f64", "f", "64", "64", "", "1", engine,
                                str(threads), "0.250000", "250.000000", "ok", "",
                                json.dumps(samples), str(threads), str(threads), profile,
                            ])

    suite_sha = hashlib.sha256(SUITE_PATH.read_bytes()).hexdigest()
    manifest = {
        "schema_version": 1,
        "target_profile": profile,
        "suite_id": "colmat-kernels-ql-polar",
        "suite_file": "benchmarks/suites/colmat-kernels-ql-polar.yaml",
        "suite_sha256": suite_sha,
        "timestamp": "2026-12-23T00:00:00Z",
        "command": f"scripts/record_run.py {profile} colmat-kernels-ql-polar --vendor {vendor} --no-publish",
        "library": {
            "url": "https://github.com/tensor4all/colmat-rs",
            "commit": commit,
            "dirty": False,
            "features": ["std", "rayon"],
            "measured_path": str(git_repo),
            "version": "0.35.0",
        },
        "upstream": {
            "url": "https://codeberg.org/sarah-quinones/faer",
            "commit": commit,
            "version": "0.24.4",
            "ref": "faer-v0.24.4",
            "dirty": False,
            "measured_path": str(git_repo),
        },
        "vendor": {
            "name": vendor,
            "linkage": "shared",
            "version": "2026.2",
            "config": None,
            "corename": None,
            "parallel": None,
            "procs": None,
            "build_env": "MKLROOT=/opt/intel/oneapi/mkl/2026.2",
        },
        "harness": {
            "commit": commit,
            "dirty": False,
            "outputs_dirty": False,
            "excluded_outputs": ["data/results", "result"],
            "excluded_sibling_outputs": [],
        },
        "toolkit": {
            "commit": commit,
            "dirty": False,
            "measured_path": str(git_repo),
        },
        "verification_files": verify_files,
        "binary": {
            "path": "/tmp/fbench",
            "sha256": "0" * 64,
        },
        "host": {
            "power": {
                "cpufreq_boost": "0",
                "governor": "performance",
                "scaling_max_freq_khz": "3000000",
                "boost_disabled": True,
            },
            "numa": {"nodes": 1, "cpulists": {"0": "0-15"}, "balancing": "0"},
            "role": "measurement",
            "hostname": "EVO-X2",
            "cpu": "AMD Ryzen AI MAX+ 395",
            "os": "Linux 7.0.0",
            "arch": "x86_64",
            "logical_cpus": 16,
            "l3": "64 MiB (2 instances)",
            "l3_domains": "0-7: 32 MiB shared; 8-15: 32 MiB shared",
        },
        "build": {
            "toolchain": {"rustc": "rustc 1.100.0", "rustc_release": "1.100.0"},
        },
        "threads": {
            "counts": threads_list,
            "cpu_sets": cpu_sets,
            "pinned": True,
            "allocation": {
                "source": "Cpus_allowed_list of /proc/self/status",
                "required_placement": "allocated",
                "ok": True,
                "rows": {
                    str(t): {
                        "placement": "allocated",
                        "declared": cpu_sets[str(t)],
                        "recorded": cpu_sets[str(t)],
                        "recorded_count": t,
                        "nodes": str(t),
                        "cells": 4,
                        "matches_declaration": True,
                        "symmetric": True,
                        "problems": [],
                    }
                    for t in threads_list
                },
            },
            "env": {"OMP_NUM_THREADS": None},
        },
        "timing_policy": {
            "version": 2,
            "minimum_untimed_priming_ms": 250,
            "statistic": "median",
            "row_rotation_step": 1,
            "repetitions": reps,
        },
        "guards": {
            "idle_window_seconds": 3,
            "max_busy_percent": 5.0,
            "attempts": 8,
            "sibling_aware": True,
            "logs": guard_logs,
        },
        "providers": [
            {"name": "colmat", "version": None, "commit": None, "path": None},
            {"name": "faer", "version": None, "commit": None, "path": None},
            {"name": vendor, "version": "2026.2", "commit": None, "path": None},
        ],
        "invalidated_by": ["faer/src/**"],
        "result_files": result_files,
        "run_spec": {
            "populations": [{
                "regime": regime,
                "families": families,
                "n": ["64"],
                "batch": [1],
            }],
            "dtypes": ["f64"],
            "order": ["f"],
            "engines": engines,
            "aa": repeats,
            "covers_declared_suite": False,
        },
    }
    run_yaml = run_dir / "run.yaml"
    run_yaml.write_text(yaml.safe_dump(manifest, sort_keys=False))
    return run_yaml


def write_receipt(checkout, job_id: str, run_dir: pathlib.Path, *,
                  started_epoch: int | None = None, finished_epoch: int | None = None):
    """What the runner leaves after its end-of-run check passed."""
    checkout = pathlib.Path(checkout)
    receipt = checkout / "target" / "evo2-completion" / job_id
    receipt.parent.mkdir(parents=True, exist_ok=True)
    run = (run_dir / "run.yaml").relative_to(checkout)
    csvs = sorted(
        p for p in run_dir.glob("run*.csv")
        if p.is_file() and not p.name.endswith(".freq.csv")
    )
    mtimes = [int(p.stat().st_mtime) for p in csvs]
    now = int(run_dir.stat().st_mtime)
    if started_epoch is None:
        started_epoch = min(mtimes) if mtimes else now
    if finished_epoch is None:
        finished_epoch = max(mtimes) if mtimes else started_epoch
    lines = [
        f"job_id={job_id}",
        f"started_epoch={started_epoch}",
        f"finished_epoch={finished_epoch}",
        f"run={run}",
    ]
    for csv_path in csvs:
        digest = hashlib.sha256(csv_path.read_bytes()).hexdigest()
        mtime = int(csv_path.stat().st_mtime)
        lines.append(f"csv={csv_path.relative_to(checkout)} sha256={digest} mtime={mtime}")
    receipt.write_text("\n".join(lines) + "\n")


class CellTest(unittest.TestCase):
    def parse(self, cell, *extra):
        script = ('source "$1"; shift; evo2_parse_args bench "$@"; '
                  'echo "$EVO2_SUITE"')
        return subprocess.run(["bash", "-c", script, "_", str(ROOT / "scripts/evo2/common.sh"),
                               cell, "mkl", *extra], text=True, capture_output=True)

    def test_ql_polar_cell_selects_the_suite(self):
        res = self.parse("ql-polar")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(res.stdout.strip(), "colmat-kernels-ql-polar")

    def test_suite_token_cannot_be_smuggled(self):
        res = self.parse("small", "--", "--no-publish", "colmat-kernels-ql-polar")
        self.assertEqual(res.returncode, 2)

    def test_evo2_profile_declares_ql_polar_suite_and_allowed_cell(self):
        profile = json.loads(PROFILE_PATH.read_text())
        self.assertIn("colmat-kernels-ql-polar", profile["grid"]["suites_order"])
        meta = profile["grid"]["suites"].get("colmat-kernels-ql-polar")
        self.assertIsInstance(meta, dict)
        self.assertEqual(meta["cell"], "ql-polar")
        self.assertEqual(meta["file"], "benchmarks/suites/colmat-kernels-ql-polar.yaml")
        self.assertIn("ql-polar", profile["sbatch"]["allowed_cells"])
        suite, _ = M.resolve_cell_suite(profile, "ql-polar")
        self.assertEqual(suite, "colmat-kernels-ql-polar")
        for vendor in profile["grid"]["vendors"]:
            grid = M.core.suite_grid(
                ROOT, {**meta, "suite": "colmat-kernels-ql-polar"},
                profile["target_profile"], vendor,
            )
            self.assertTrue(grid["candidates"])
            self.assertIn(f"lapack-{vendor}", grid["engines"])


class SubmitTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name).resolve()
        self.work_root = self.tmp / "work" / "colmat-evo2"
        (self.work_root / "ql-polar-mkl").mkdir(parents=True)
        (self.work_root / "ql-polar-openblas").mkdir(parents=True)
        self.receipt = self.tmp / "receipt"
        self.submitted = []
        self.submitted_records = []
        self.state = ("COMPLETED", "0:0")
        self.smoke_yaml = "x: 1\n"
        self.write_smoke_yaml = True
        self.write_receipt = True
        self.smoke_csvs = ()

    def submit(self, *extra, vendors=("mkl",), work_root="DEFAULT", walltime="12:00:00",
               threads=None, errors=(), profile_path=None, allow_batch=True,
               scontrol_mode="ok", observed_hostname="EVO-X2"):
        def sbatch(profile, named, args=None, env_overrides=None):
            self.submitted.append(named["job_name"])
            self.submitted_records.append({
                "named": dict(named),
                "args": list(args or ()),
                "env": dict(env_overrides or {}),
            })
            if "smoke" in named["job_name"] and self.write_smoke_yaml:
                run_dir = (
                    pathlib.Path(named["checkout"])
                    / "data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/smoke"
                )
                run_dir.mkdir(parents=True, exist_ok=True)
                (run_dir / "run.yaml").write_text(self.smoke_yaml)
                for name in self.smoke_csvs:
                    (run_dir / name).write_text("fresh\n")
                if self.write_receipt:
                    write_receipt(named["checkout"], str(len(self.submitted)), run_dir)
            return str(len(self.submitted))

        argv = ["--cell", "ql-polar"]
        for vendor in vendors:
            argv.extend(["--vendor", vendor])
        if threads is not None:
            for item in threads:
                argv.extend(["--threads", str(item)])
        if work_root != "DEFAULT":
            argv.extend(["--work-root", str(work_root)])
        argv.extend(["--walltime", str(walltime), "--dry-run-receipt", str(self.receipt),
                     "--poll-seconds", "0"])
        if allow_batch:
            argv.append("--allow-batch")
        argv.extend(extra)

        def fake_run(cmd, *a, **kw):
            if len(cmd) >= 4 and cmd[1:3] == ["show", "partition"]:
                if scontrol_mode == "missing":
                    raise FileNotFoundError(2, "No such file or directory", cmd[0])
                if scontrol_mode == "error":
                    return subprocess.CompletedProcess(
                        cmd, 1, "", "slurm_load_partitions error: Unable to contact controller\n"
                    )
                if scontrol_mode == "short":
                    return subprocess.CompletedProcess(
                        cmd, 0, f"PartitionName={cmd[3]} MaxTime=00:30:00 State=UP\n", ""
                    )
                return subprocess.CompletedProcess(
                    cmd, 0, f"PartitionName={cmd[3]} MaxTime=12:00:00 State=UP\n", ""
                )
            return subprocess.CompletedProcess(cmd, 0, "", "")

        env_patch = {"HOME": str(self.tmp)}
        stderr_buf = io.StringIO()
        stdout_buf = io.StringIO()
        with mock.patch.dict(os.environ, env_patch, clear=False), \
                mock.patch.object(M.core, "check_pins", return_value=["a" * 40]), \
                mock.patch.object(M.core, "check_one_pin", return_value="a" * 40), \
                mock.patch.object(M.core, "check_toolkit_import",
                                  return_value=("/usr/bin/python3", "allocated")), \
                mock.patch.object(M.core, "observed_hostname",
                                  return_value=observed_hostname), \
                mock.patch.object(M.core, "submit_sbatch", sbatch), \
                mock.patch.object(M.core, "validate_record", return_value=list(errors)), \
                mock.patch.object(M, "job_state", lambda job_id: self.state), \
                mock.patch.object(M.subprocess, "run", side_effect=fake_run) as run, \
                contextlib.redirect_stdout(stdout_buf), \
                contextlib.redirect_stderr(stderr_buf):
            code = M.main(argv, profile_path=profile_path)
        self.commands = [
            call.args[0] for call in run.call_args_list
            if not (len(call.args[0]) >= 3 and call.args[0][1:3] == ["show", "partition"])
        ]
        self.stdout = stdout_buf.getvalue()
        self.stderr = stderr_buf.getvalue()
        return code

    def test_default_work_root_uses_profile_under_home_work(self):
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        # 1 smoke + 4 per-thread production jobs (1T, 4T, 8T, 16T).
        self.assertEqual(len(self.commands), 5)
        expected_chdir = f"--chdir={self.work_root / 'ql-polar-mkl'}"
        for command in self.commands:
            self.assertIn(expected_chdir, command)

    def test_default_evo2_output_and_sbatch_argv_match_recorded_baseline(self):
        # Recorded before the host table was adopted (tests/fixtures/evo2_host_baseline.json).
        def norm(text):
            return str(text).replace(str(self.tmp), "<ROOT>")

        baseline = json.loads(
            (ROOT / "tests/fixtures/evo2_host_baseline.json").read_text()
        )["submit_evo2_new_suite"]
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        self.assertEqual(baseline["dry_stdout"], norm(self.stdout))
        self.assertEqual(baseline["dry_commands"],
                         [[norm(a) for a in cmd] for cmd in self.commands])
        self.assertEqual(self.submit(), 0, self.stderr)
        self.assertEqual(baseline["live_stdout"], norm(self.stdout))
        self.assertEqual(baseline["submitted"], self.submitted)
        actual_records = [{
            "named": {k: norm(v) for k, v in rec["named"].items()},
            "args": [norm(a) for a in rec["args"]],
            "env": {k: norm(v) for k, v in rec["env"].items()},
        } for rec in self.submitted_records]
        self.assertEqual(baseline["submitted_records"], actual_records)

    def test_second_host_uses_the_host_table_work_root(self):
        from campaign_toolkit import hosts as bench_hosts
        second = bench_hosts.Host(
            name="evo3", ssh_route="evo3", ssh_route_env="EVO3_SSH",
            hostname="EVO-X3", hardware_profile="evo2-zen5-16c-smt-off",
            work_root="$HOME/bench-work", notes="made-up second host for tests")
        work_root = self.tmp / "bench-work" / "colmat-evo2"
        (work_root / "ql-polar-mkl").mkdir(parents=True)
        with mock.patch.dict(bench_hosts.HOSTS, {"evo3": second}):
            code = self.submit("--dry-run", "--host", "evo3", observed_hostname="EVO-X3")
        self.assertEqual(code, 0, self.stderr)
        expected = f"--chdir={work_root / 'ql-polar-mkl'}"
        for command in self.commands:
            self.assertIn(expected, command)

    def test_second_host_hostname_mismatch_is_refused_before_sbatch(self):
        from campaign_toolkit import hosts as bench_hosts
        second = bench_hosts.Host(
            name="evo3", ssh_route="evo3", ssh_route_env="EVO3_SSH",
            hostname="EVO-X3", hardware_profile="evo2-zen5-16c-smt-off",
            work_root="$HOME/bench-work", notes="made-up second host for tests")
        work_root = self.tmp / "bench-work" / "colmat-evo2"
        (work_root / "ql-polar-mkl").mkdir(parents=True)
        with mock.patch.dict(bench_hosts.HOSTS, {"evo3": second}):
            code = self.submit("--dry-run", "--host", "evo3", observed_hostname="EVO-X2")
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("hostname mismatch", self.stderr)
        self.assertIn("EVO-X3", self.stderr)
        self.assertIn("EVO-X2", self.stderr)
        self.assertEqual(self.commands, [])
        self.assertEqual(self.submitted, [])

    def test_default_evo2_refuses_second_host_hostname_before_sbatch(self):
        code = self.submit("--dry-run", observed_hostname="EVO-X3")
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("hostname mismatch", self.stderr)
        self.assertIn("EVO-X2", self.stderr)
        self.assertIn("EVO-X3", self.stderr)
        self.assertEqual(self.commands, [])
        self.assertEqual(self.submitted, [])

    def test_dry_run_receipt_includes_host_on_shared_work_root(self):
        from campaign_toolkit import hosts as bench_hosts
        second = bench_hosts.Host(
            name="evo3", ssh_route="evo3", ssh_route_env="EVO3_SSH",
            hostname="EVO-X3", hardware_profile="evo2-zen5-16c-smt-off",
            work_root="$HOME/work", notes="shares evo2 work root")
        with mock.patch.dict(bench_hosts.HOSTS, {"evo3": second}):
            self.assertEqual(
                self.submit("--dry-run", observed_hostname="EVO-X2"), 0, self.stderr)
            code = self.submit("--host", "evo3", observed_hostname="EVO-X3")
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("no matching passing dry-run receipt", self.stderr)
        self.assertEqual(self.submitted, [])

    def test_resolve_work_root_rejects_unexpanded_or_unset_home(self):
        cases = ("${HOME}/work", "~/work", "$BENCH_ROOT/work")
        with mock.patch.dict(os.environ, {"HOME": ""}):
            for allowed in cases:
                with self.subTest(allowed=allowed):
                    with self.assertRaises(M.core.PreflightError) as ctx:
                        M.resolve_work_root({"host_work_root": allowed}, None)
                    self.assertEqual(ctx.exception.code, M.core.EXIT_USAGE)
        with mock.patch.dict(os.environ, {"HOME": str(self.tmp)}):
            with self.assertRaises(M.core.PreflightError) as ctx:
                M.resolve_work_root(
                    {"host_work_root": "$HOME/work"},
                    "$BENCH_ROOT/work/colmat-evo2")
            self.assertEqual(ctx.exception.code, M.core.EXIT_USAGE)
            self.assertIn("unset variable", ctx.exception.message)
            self.assertEqual(
                self.tmp / "work" / "colmat-evo2",
                M.resolve_work_root({"host_work_root": "~/work"},
                                     "~/work/colmat-evo2"))

    def test_work_root_error_example_uses_host_work_root(self):
        with mock.patch.dict(os.environ, {"HOME": str(self.tmp)}):
            with self.assertRaises(M.core.PreflightError) as ctx:
                M.resolve_work_root(
                    {"host_work_root": "$HOME/bench-work", "campaign": "colmat-evo2"},
                    str(self.tmp / "work" / "colmat-evo2"))
            self.assertEqual(ctx.exception.code, M.core.EXIT_USAGE)
            self.assertIn("$HOME/bench-work/colmat-evo2", ctx.exception.message)
            self.assertNotIn("$HOME/work/colmat-evo2", ctx.exception.message)

    def test_unknown_host_is_refused_before_sbatch(self):
        code = self.submit("--dry-run", "--host", "not-a-host")
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("unknown bench host", self.stderr)
        self.assertEqual(self.commands, [])
        self.assertEqual(self.submitted, [])

    def test_empty_host_option_is_refused_before_sbatch(self):
        for bad in ("", "   "):
            with self.subTest(host=bad):
                code = self.submit("--dry-run", "--host", bad,
                                   work_root=self.work_root, observed_hostname="EVO-X3")
                self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
                self.assertIn("--host must not be empty", self.stderr)
                self.assertEqual(self.commands, [])
                self.assertEqual(self.submitted, [])

    def test_unset_home_error_names_host_work_root(self):
        with mock.patch.dict(os.environ, {"HOME": ""}):
            with self.assertRaises(M.core.PreflightError) as ctx:
                M.resolve_work_root({"host_work_root": "$HOME/bench-work"}, None)
        self.assertEqual(ctx.exception.code, M.core.EXIT_USAGE)
        self.assertIn("$HOME/bench-work/", ctx.exception.message)

    def test_work_root_outside_home_work_is_refused(self):
        outside = self.tmp / "outside"
        outside.mkdir()
        escaped = self.tmp / "work" / "escape"
        escaped.symlink_to(outside)
        bad_roots = [
            pathlib.Path("/tmp/colmat-evo2-outside"),
            self.tmp / "other" / "colmat-evo2",
            self.tmp / "work" / ".." / "other",
            self.tmp / "work",
            escaped,
        ]
        for bad in bad_roots:
            with self.subTest(work_root=str(bad)):
                code = self.submit("--dry-run", work_root=bad)
                self.assertEqual(code, M.core.EXIT_USAGE)
                self.assertEqual(self.commands, [])
                self.assertEqual(self.submitted, [])

    def test_repeated_cell_is_refused_before_any_sbatch(self):
        # `submit` already passes `--cell ql-polar`; argparse must not let a later one win.
        for mode in (("--dry-run",), ()):
            for repeat in (("--cell", "ql-polar"), ("--cell", "small"), ("--cell=large",),
                           ("--cel", "ql-polar")):
                with self.subTest(mode=mode, repeat=repeat):
                    code = self.submit(*repeat, *mode)
                    self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
                    self.assertIn("--cell must be given exactly once", self.stderr)
                    self.assertEqual(self.commands, [])
                    self.assertEqual(self.submitted, [])
                    self.assertFalse(self.receipt.exists())

    def test_cell_outside_profile_allowed_cells_is_refused(self):
        profile = json.loads(PROFILE_PATH.read_text())
        profile["repo_root"] = str(ROOT)
        profile["sbatch"]["allowed_cells"] = ["small", "large"]
        custom = self.tmp / "evo2-no-ql-polar.json"
        custom.write_text(json.dumps(profile))
        code = self.submit("--dry-run", profile_path=custom)
        self.assertEqual(code, M.core.EXIT_USAGE)
        self.assertIn("invalid cell 'ql-polar'", self.stderr)
        self.assertEqual(self.commands, [])
        self.assertEqual(self.submitted, [])

    def test_dry_run_only_tests_and_submits_nothing(self):
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        self.assertEqual(self.submitted, [])
        # 1 smoke + 4 per-thread production lines (1T, 4T, 8T, 16T).
        self.assertEqual(len(self.commands), 5)
        for command in self.commands:
            self.assertEqual(command[:2], ["sbatch", "--test-only"])
            self.assertIn("--exclusive", command)
        prod_cmds = self.commands[1:]
        for threads, cmd in zip(("1", "4", "8", "16"), prod_cmds):
            self.assertIn(f"--job-name=colmat-evo2-ql-polar-mkl-{threads}t", cmd)
            self.assertIn("--threads", cmd)
            self.assertEqual(cmd[cmd.index("--threads") + 1], threads)
            self.assertIn("--no-publish", cmd)
        self.assertIn("dry_run_plan suite=colmat-kernels-ql-polar", self.stdout)
        for threads in ("1", "4", "8", "16"):
            self.assertIn(
                f"dry_run suite=colmat-kernels-ql-polar vendor=mkl threads={threads} "
                f"walltime=12:00:00",
                self.stdout,
            )
            self.assertIn(f"run0-ql-polar-square-{threads}t.csv", self.stdout)
            self.assertIn(f"run2-ql-polar-tall-{threads}t.csv", self.stdout)

    def test_submission_needs_a_receipt(self):
        self.assertNotEqual(self.submit(), 0)
        self.assertEqual(self.submitted, [])

    def test_dry_run_fingerprint_is_independent_of_vendor_order(self):
        self.assertEqual(
            self.submit("--dry-run", vendors=("mkl,openblas",), threads=("16,4",)),
            0, self.stderr,
        )
        self.assertEqual(
            self.submit(vendors=("openblas,mkl",), threads=("4,16",)),
            0, self.stderr,
        )
        self.assertEqual(
            self.submitted,
            [
                "colmat-evo2-smoke-ql-polar-openblas",
                "colmat-evo2-smoke-ql-polar-mkl",
                "colmat-evo2-ql-polar-openblas-4t",
                "colmat-evo2-ql-polar-openblas-16t",
                "colmat-evo2-ql-polar-mkl-4t",
                "colmat-evo2-ql-polar-mkl-16t",
            ],
        )

    def test_production_follows_a_passing_smoke(self):
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        self.assertEqual(self.submit(), 0, self.stderr)
        self.assertEqual(
            self.submitted,
            [
                "colmat-evo2-smoke-ql-polar-mkl",
                "colmat-evo2-ql-polar-mkl-1t",
                "colmat-evo2-ql-polar-mkl-4t",
                "colmat-evo2-ql-polar-mkl-8t",
                "colmat-evo2-ql-polar-mkl-16t",
            ],
        )
        prod_records = self.submitted_records[1:]
        for threads, expected_obs, rec in zip(
            ("1", "4", "8", "16"), ("8-15", "8-15", "8-15", None), prod_records
        ):
            self.assertEqual(rec["args"], ["--threads", threads, "--no-publish"])
            self.assertEqual(rec["env"].get("EVO2_RECORDER_TASKSET"), expected_obs)

    def test_threads_selector_filters_production_jobs_and_rejects_unknown(self):
        self.assertEqual(self.submit("--dry-run", threads=("4,16",)), 0, self.stderr)
        self.assertEqual(len(self.commands), 3)
        self.assertEqual(self.submit(threads=("4", "16")), 0, self.stderr)
        self.assertEqual(
            self.submitted,
            [
                "colmat-evo2-smoke-ql-polar-mkl",
                "colmat-evo2-ql-polar-mkl-4t",
                "colmat-evo2-ql-polar-mkl-16t",
            ],
        )
        for bad in (("2",), ("32",), ("4,99",), ("bogus",)):
            for extra in (("--dry-run",), ()):
                with self.subTest(threads=bad, extra=extra):
                    self.submitted.clear()
                    code = self.submit(*extra, threads=bad)
                    self.assertEqual(code, M.core.EXIT_USAGE)
                    self.assertEqual(self.commands, [])
                    self.assertEqual(self.submitted, [])

    def test_walltime_above_12h_or_invalid_is_refused_before_sbatch(self):
        self.assertEqual(self.submit("--dry-run", walltime="12:00:00"), 0, self.stderr)
        bad_walltimes = [
            "12:00:01",
            "12:01:00",
            "13:00:00",
            "1-00:00:00",
            "721",
            "UNLIMITED",
            "00:00:00",
            "not-a-time",
        ]
        for bad in bad_walltimes:
            for extra in (("--dry-run",), ()):
                with self.subTest(walltime=bad, extra=extra):
                    self.submitted.clear()
                    code = self.submit(*extra, walltime=bad)
                    self.assertEqual(code, M.core.EXIT_USAGE)
                    self.assertEqual(self.commands, [])
                    self.assertEqual(self.submitted, [])

    def test_failed_smoke_blocks_production(self):
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        self.state = ("FAILED", "2:0")
        self.assertEqual(self.submit(), M.core.EXIT_SMOKE)
        self.assertEqual(len(self.submitted), 1)

    def test_invalid_smoke_output_blocks_production(self):
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        self.assertEqual(self.submit(errors=["bad"]), M.core.EXIT_VALIDATOR)
        self.assertEqual(len(self.submitted), 1)

    def test_new_run_without_this_jobs_receipt_blocks_production(self):
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        self.write_receipt = False
        # A receipt of another job does not vouch for this one.
        checkout = self.work_root / "ql-polar-mkl"
        other = checkout / "data/results/other"
        other.mkdir(parents=True)
        (other / "run.yaml").write_text("x: 1\n")
        write_receipt(checkout, "999", other)
        for state in (("COMPLETED", "0:0"), (M.PURGED, "")):
            with self.subTest(state=state[0]):
                self.submitted.clear()
                self.state = state
                for run in checkout.glob("data/results/*/*/smoke/run.yaml"):
                    run.unlink()
                self.assertEqual(self.submit(), M.core.EXIT_SMOKE)
                self.assertIn("no completion receipt", self.stderr)
                self.assertEqual(len(self.submitted), 1)

    def test_results_symlink_outside_work_root_is_refused(self):
        outside = self.tmp / "outside-results"
        outside.mkdir()
        data = self.work_root / "ql-polar-mkl" / "data"
        suite_dir = data / "results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar"
        for link in (data / "results", suite_dir):
            with self.subTest(link=link.name):
                link.parent.mkdir(parents=True, exist_ok=True)
                link.symlink_to(outside)
                self.assertEqual(self.submit("--dry-run"), M.core.EXIT_USAGE)
                self.assertIn("outside work-root", self.stderr)
                self.assertEqual(self.commands, [])
                self.assertEqual(self.submitted, [])
                link.unlink()

    def test_results_symlink_inside_work_root_is_accepted(self):
        # A sibling of the checkout inside the campaign: accepted before submission and again
        # when the finished smoke job's run.yaml and CSVs are verified.
        inside = self.work_root / "shared-results"
        inside.mkdir()
        data = self.work_root / "ql-polar-mkl" / "data"
        data.mkdir()
        (data / "results").symlink_to(inside)
        self.smoke_csvs = ("run0-ql-polar-square-1t.csv",)
        self.smoke_yaml = f"result_files:\n  - {self.smoke_csvs[0]}\n"
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        self.assertEqual(self.submit(), 0, self.stderr)
        self.assertEqual(len(self.submitted), 5)
        [written] = inside.glob("*/*/smoke/" + self.smoke_csvs[0])
        self.assertTrue(written.is_file())

    def test_failed_evidence_symlink_outside_work_root_is_refused(self):
        outside = self.tmp / "outside-evidence"
        outside.mkdir()
        dangling = self.tmp / "outside-evidence-dangling"
        link = self.work_root / "ql-polar-mkl" / "failed-evidence"
        # Passing dry run before the symlink exists gives a valid receipt for real mode too.
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        for target in (outside, dangling):
            link.symlink_to(target)
            try:
                for extra in (("--dry-run",), ()):
                    with self.subTest(target=target.name, extra=extra):
                        self.submitted.clear()
                        self.assertEqual(self.submit(*extra), M.core.EXIT_USAGE)
                        self.assertIn("evidence directory", self.stderr)
                        self.assertIn("outside work-root", self.stderr)
                        self.assertEqual(self.commands, [])
                        self.assertEqual(self.submitted, [])
            finally:
                link.unlink()

    def test_unsafe_per_job_evidence_paths_are_refused_before_submission(self):
        outside = self.tmp / "outside-evidence"
        outside.mkdir()
        root = self.work_root / "ql-polar-mkl" / "failed-evidence"
        root.mkdir()
        (root / "41").mkdir()
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        leaf = root / "42"
        for kind in ("symlink", "dangling symlink", "file"):
            if kind == "file":
                leaf.touch()
                message = "per-job evidence path is not a directory"
            else:
                leaf.symlink_to(outside if kind == "symlink" else outside / "missing")
                message = "per-job evidence directory must not be a symlink"
            try:
                for extra in (("--dry-run",), ()):
                    with self.subTest(kind=kind, extra=extra):
                        self.assertEqual(self.submit(*extra), M.core.EXIT_USAGE)
                        self.assertIn(message, self.stderr)
                        self.assertIn(str(leaf), self.stderr)
                        self.assertEqual(self.commands, [])
                        self.assertEqual(self.submitted, [])
            finally:
                leaf.unlink()

    def test_failed_evidence_symlink_inside_work_root_is_accepted(self):
        inside = self.work_root / "shared-evidence"
        inside.mkdir()
        link = self.work_root / "ql-polar-mkl" / "failed-evidence"
        link.symlink_to(inside)
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        self.assertEqual(self.submit(), 0, self.stderr)
        self.assertEqual(len(self.submitted), 5)

    def test_output_override_that_could_leave_the_campaign_is_refused(self):
        outside = self.tmp / "projects" / "workers" / "x"
        outside.mkdir(parents=True)
        link = self.work_root / "mirror"
        link.symlink_to(outside)
        values = [
            "",
            outside,
            link,
            self.work_root / ".." / ".." / "projects" / "workers" / "x",
            # Refused even inside the campaign: a path checked now can be re-pointed before the job runs.
            self.work_root / "inside",
        ]
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        for name in ("EVO2_OUTPUT_ROOT", "PINNED_EVIDENCE_DIR"):
            for value in values:
                for extra in (("--dry-run",), ()):
                    with self.subTest(name=name, value=str(value), extra=extra), \
                            mock.patch.dict(os.environ, {name: str(value)}):
                        self.assertEqual(self.submit(*extra), M.core.EXIT_USAGE)
                        self.assertIn(f"refusing ambient {name}", self.stderr)
                        self.assertEqual(self.commands, [])
                        self.assertEqual(self.submitted, [])

    def test_job_state_parses_scontrol_output_and_purged_vs_error(self):
        completed = subprocess.CompletedProcess(
            [], 0,
            "JobId=42 JobName=colmat-evo2-smoke-ql-polar-mkl JobState=COMPLETED ExitCode=0:0\n",
            "",
        )
        with mock.patch.object(M.subprocess, "run", return_value=completed):
            self.assertEqual(M.job_state("42"), ("COMPLETED", "0:0"))

        purged = subprocess.CompletedProcess(
            [], 1, "", "slurm_load_jobs error: Invalid job id specified\n",
        )
        with mock.patch.object(M.subprocess, "run", return_value=purged):
            self.assertEqual(M.job_state("42"), (M.PURGED, ""))

        controller_err = subprocess.CompletedProcess(
            [], 1, "", "slurm_load_jobs error: Unable to contact slurm controller\n",
        )
        with mock.patch.object(M.subprocess, "run", return_value=controller_err):
            with self.assertRaises(M.core.PreflightError) as ctx:
                M.job_state("42")
            self.assertEqual(ctx.exception.code, M.core.EXIT_SMOKE)

    def test_purged_smoke_judges_from_valid_run_yaml_and_rejects_missing_or_failed_cells(self):
        self.assertEqual(self.submit("--dry-run"), 0, self.stderr)
        self.state = (M.PURGED, "")
        self.assertEqual(self.submit(), 0, self.stderr)
        self.assertEqual(
            self.submitted,
            [
                "colmat-evo2-smoke-ql-polar-mkl",
                "colmat-evo2-ql-polar-mkl-1t",
                "colmat-evo2-ql-polar-mkl-4t",
                "colmat-evo2-ql-polar-mkl-8t",
                "colmat-evo2-ql-polar-mkl-16t",
            ],
        )
        self.assertIn("purged from scontrol", self.stderr)

        # Purged smoke that wrote no run.yaml must block production.
        self.submitted.clear()
        self.write_smoke_yaml = False
        shutil_target = (self.work_root / "ql-polar-mkl" / "data")
        for p in sorted(shutil_target.rglob("*"), reverse=True):
            if p.is_file():
                p.unlink()
            else:
                p.rmdir()
        self.assertEqual(self.submit(), M.core.EXIT_SMOKE)
        self.assertEqual(len(self.submitted), 1)

        # Purged smoke that recorded failed_cells must block production.
        self.submitted.clear()
        self.write_smoke_yaml = True
        self.smoke_yaml = "failed_cells:\n  - cell: run0-ql-polar-square-1t\n"
        self.assertEqual(self.submit(), M.core.EXIT_VALIDATOR)
        self.assertEqual(len(self.submitted), 1)

    def test_live_partition_limit_unavailable_or_exceeded_blocks_before_test_only_sbatch(self):
        for scontrol_mode, walltime, expected_err in (
            ("missing", "12:00:00", "--partition-time-limit"),
            ("error", "12:00:00", "scontrol show partition bench failed"),
            ("short", "01:00:00", "00:30:00"),
        ):
            for mode in (("--dry-run",), ()):
                with self.subTest(scontrol_mode=scontrol_mode, mode=mode):
                    self.submitted.clear()
                    code = self.submit(
                        *mode, walltime=walltime, scontrol_mode=scontrol_mode,
                    )
                    self.assertEqual(code, M.core.EXIT_WALLTIME, self.stderr)
                    self.assertIn(expected_err, self.stderr)
                    self.assertEqual(self.commands, [])
                    self.assertEqual(self.submitted, [])

    def test_jobs_tsv_export_path_is_resolved_absolute(self):
        relative = os.path.relpath(self.tmp / "custom-jobs.tsv", ROOT)
        self.assertEqual(
            self.submit("--dry-run", "--jobs-tsv", relative, threads=("1",)),
            0, self.stderr,
        )
        self.submitted_records.clear()
        self.assertEqual(
            self.submit("--jobs-tsv", relative, threads=("1",)),
            0, self.stderr,
        )
        prod = [
            r for r in self.submitted_records
            if "smoke" not in r["named"]["job_name"]
        ]
        self.assertEqual(len(prod), 1)
        self.assertEqual(
            prod[0]["env"]["EVO2_CHAIN_JOBS_TSV"],
            str((self.tmp / "custom-jobs.tsv").resolve()),
        )

    def test_missing_partition_in_base_args_blocks_before_test_only_sbatch(self):
        profile = json.loads(PROFILE_PATH.read_text())
        profile["repo_root"] = str(ROOT)
        profile["sbatch"]["base_args"] = [
            a for a in profile["sbatch"]["base_args"] if not a.startswith("--partition=")
        ]
        custom = self.tmp / "evo2-no-partition.json"
        custom.write_text(json.dumps(profile))
        code = self.submit("--dry-run", profile_path=custom)
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("target partition", self.stderr)
        self.assertEqual(self.commands, [])
        self.assertEqual(self.submitted, [])

    def test_one_cell_gate_and_campaign_ledger_enforced_before_any_sbatch(self):
        jobs_tsv = self.work_root / "jobs.tsv"

        # 1. Default multi-cell (4 thread rows) without --allow-batch is refused BEFORE sbatch --test-only.
        code = self.submit("--dry-run", "--init-campaign", allow_batch=False)
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("4", self.stderr)
        self.assertEqual(self.commands, [])
        self.assertEqual(self.submitted, [])

        # 2. Single cell with missing jobs.tsv and no --init-campaign is refused BEFORE sbatch --test-only.
        code = self.submit("--dry-run", threads=("1",), allow_batch=False)
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("--init-campaign", self.stderr)
        self.assertEqual(self.commands, [])
        self.assertEqual(self.submitted, [])

        # 3. Single cell WITH --init-campaign: dry-run tests smoke+1T only (no ledger yet);
        #    live submit records ql-polar:mkl:1t in jobs.tsv.
        self.assertEqual(
            self.submit("--dry-run", "--init-campaign", threads=("1",), allow_batch=False),
            0, self.stderr,
        )
        self.assertEqual(len(self.commands), 2)
        self.assertFalse(jobs_tsv.exists())

        self.assertEqual(
            self.submit("--init-campaign", threads=("1",), allow_batch=False),
            0, self.stderr,
        )
        self.assertEqual(
            self.submitted,
            ["colmat-evo2-smoke-ql-polar-mkl", "colmat-evo2-ql-polar-mkl-1t"],
        )
        self.assertTrue(jobs_tsv.is_file())
        self.assertIn("cell\tql-polar:mkl:1t\t2\n", jobs_tsv.read_text())

        # 4. Follow-up cell without --after-row is refused BEFORE sbatch --test-only.
        for mode in (("--dry-run",), ()):
            self.submitted.clear()
            code = self.submit(*mode, threads=("4",), allow_batch=False)
            self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
            self.assertIn("ql-polar:mkl:1t", self.stderr)
            self.assertEqual(self.commands, [])
            self.assertEqual(self.submitted, [])

        # 5. Re-passing --init-campaign once jobs.tsv has a prior cell is refused BEFORE sbatch --test-only.
        code = self.submit("--dry-run", "--init-campaign", threads=("4",), allow_batch=False)
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("refusing --init-campaign", self.stderr)
        self.assertEqual(self.commands, [])

        # 6. Wrong-cell --after-row (4t CSV or openblas run.yaml) is refused BEFORE sbatch --test-only.
        bad_dir = self.work_root / "ql-polar-mkl" / "bad-4t"
        bad_dir.mkdir(parents=True)
        bad_4t_csv = bad_dir / "run0-ql-polar-square-4t.csv"
        bad_4t_csv.write_text(
            "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,status\n"
            "ql-polar-square,qp3,f64,f,64,64,,1,lapack-mkl,4,0.42,ok\n"
        )
        code = self.submit(
            "--dry-run", "--after-row", str(bad_4t_csv), threads=("4",), allow_batch=False,
        )
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("expected '1'", self.stderr)
        self.assertEqual(self.commands, [])

        # 7. Valid --after-row matching preceding cell ql-polar:mkl:1t succeeds and records ql-polar:mkl:4t.
        good_dir = self.work_root / "ql-polar-mkl" / "20261224T000000Z-j2"
        good_dir.mkdir(parents=True)
        good_csv = good_dir / "run0-ql-polar-square-1t.csv"
        good_csv.write_text(
            "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,status\n"
            "ql-polar-square,qp3,f64,f,64,64,,1,lapack-mkl,1,0.42,ok\n"
        )
        good_yaml = good_dir / "run.yaml"
        good_yaml.write_text(yaml.safe_dump({
            "suite_id": "colmat-kernels-ql-polar",
            "vendor": {"name": "mkl"},
            "threads": {"counts": [1], "allocation": {"ok": True}},
            "result_files": ["run0-ql-polar-square-1t.csv"],
        }))
        self.assertEqual(
            self.submit(
                "--dry-run", "--after-row", str(good_yaml), threads=("4",), allow_batch=False,
            ),
            0, self.stderr,
        )
        self.assertEqual(len(self.commands), 2)
        self.submitted.clear()
        for prev_smoke in (self.work_root / "ql-polar-mkl").glob("data/results/*/*/smoke/run.yaml"):
            prev_smoke.unlink()
        self.assertEqual(
            self.submit("--after-row", str(good_yaml), threads=("4",), allow_batch=False),
            0, self.stderr,
        )
        self.assertIn("cell\tql-polar:mkl:4t\t", jobs_tsv.read_text())

        # 8. Losing jobs.tsv after submissions blocks follow-up --dry-run with ZERO sbatch calls.
        jobs_tsv.unlink()
        code = self.submit("--dry-run", threads=("8",), allow_batch=False)
        self.assertEqual(code, M.core.EXIT_USAGE, self.stderr)
        self.assertIn("missing campaign history", self.stderr)
        self.assertEqual(self.commands, [])


class RecordingPathTest(unittest.TestCase):
    """End-to-end offline tests driving real preflight_core helpers without Slurm."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = pathlib.Path(tmp.name).resolve()
        self.work_root = self.tmp / "work" / "colmat-evo2"
        self.checkout = self.work_root / "ql-polar-mkl"
        self.checkout.mkdir(parents=True)
        self.bin = self.tmp / "bin"
        self.bin.mkdir()
        self.state_dir = self.tmp / "state"
        self.state_dir.mkdir()
        self.receipt = self.tmp / "receipt"
        self.git_repo = self.tmp / "fake-git"
        self.git_repo.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.git_repo)], check=True)
        subprocess.run(["git", "-C", str(self.git_repo), "config", "user.email", "t@example.invalid"],
                       check=True)
        subprocess.run(["git", "-C", str(self.git_repo), "config", "user.name", "t"], check=True)
        (self.git_repo / "README").write_text("ok\n")
        subprocess.run(["git", "-C", str(self.git_repo), "add", "README"], check=True)
        subprocess.run(["git", "-C", str(self.git_repo), "commit", "-q", "-m", "init"], check=True)
        self.commit = subprocess.run(
            ["git", "-C", str(self.git_repo), "rev-parse", "HEAD"],
            check=True, text=True, capture_output=True,
        ).stdout.strip()
        self._install_fake_slurm()

    def _install_fake_slurm(self):
        # Fake sbatch parses its own argv (--chdir, cell, vendor, --job-name) and writes a real
        # v2 run directory for colmat-kernels-ql-polar using the helper in this test module.
        sbatch = self.bin / "sbatch"
        sbatch.write_text(textwrap.dedent(f"""\
            #!{sys.executable}
            import json, os, pathlib, sys
            sys.path.insert(0, {str(ROOT / "tests")!r})
            import test_submit_evo2_new_suite as helpers

            args = sys.argv[1:]
            state_dir = pathlib.Path(os.environ["TEST_SLURM_STATE"])
            log = state_dir / "sbatch_calls.jsonl"
            with log.open("a") as fh:
                fh.write(json.dumps(args) + "\\n")
            if "--test-only" in args:
                sys.exit(0)
            counter = state_dir / "job_id"
            job_id = int(counter.read_text()) + 1 if counter.exists() else 100
            counter.write_text(str(job_id))
            chdir = next(a.split("=", 1)[1] for a in args if a.startswith("--chdir="))
            job_name = next(a.split("=", 1)[1] for a in args if a.startswith("--job-name="))
            script_idx = next(i for i, a in enumerate(args) if a.endswith("run.sbatch"))
            cell = args[script_idx + 1]
            vendor = args[script_idx + 2]
            suite_map = {{"small": "colmat-kernels", "large": "colmat-kernels-large",
                          "ql-polar": "colmat-kernels-ql-polar"}}
            if "-smoke-" in job_name:
                run_dir = (
                    pathlib.Path(chdir)
                    / "data" / "results" / "evo2-zen5-16c-smt-off"
                    / suite_map[cell] / f"20261223T000000Z-smoke-j{{job_id}}"
                )
                helpers.write_ql_polar_smoke_run(
                    run_dir,
                    pathlib.Path(os.environ["TEST_GIT_REPO"]),
                    os.environ["TEST_GIT_COMMIT"],
                    vendor=vendor,
                    bad_row=os.environ.get("TEST_BAD_SMOKE_ROW") == "1",
                )
                helpers.write_receipt(chdir, str(job_id), run_dir)
            print(job_id)
        """))
        sbatch.chmod(0o755)

        scontrol = self.bin / "scontrol"
        scontrol.write_text(textwrap.dedent(f"""\
            #!{sys.executable}
            import os, sys
            if sys.argv[1:3] == ["show", "partition"] and len(sys.argv) == 4:
                print(f"PartitionName={{sys.argv[3]}} MaxTime=12:00:00 State=UP")
                sys.exit(0)
            mode = os.environ.get("TEST_SCONTROL_MODE", "completed")
            job_id = sys.argv[-1]
            if mode == "purged":
                print("slurm_load_jobs error: Invalid job id specified", file=sys.stderr)
                sys.exit(1)
            print(f"JobId={{job_id}} JobName=smoke JobState=COMPLETED Reason=None ExitCode=0:0")
        """))
        scontrol.chmod(0o755)

    def _run(self, *extra, scontrol_mode="completed", bad_smoke_row=False,
             allow_batch=True, with_scontrol=True):
        if with_scontrol:
            path_val = f"{self.bin}{os.pathsep}{os.environ['PATH']}"
        else:
            no_scontrol_bin = self.tmp / "bin-no-scontrol"
            no_scontrol_bin.mkdir(exist_ok=True)
            sbatch_link = no_scontrol_bin / "sbatch"
            if not sbatch_link.exists():
                sbatch_link.symlink_to(self.bin / "sbatch")
            path_val = str(no_scontrol_bin)
        env_patch = {
            "HOME": str(self.tmp),
            "PYTHONUSERBASE": os.environ.get("PYTHONUSERBASE") or site.getuserbase(),
            "PATH": path_val,
            "TEST_SLURM_STATE": str(self.state_dir),
            "TEST_GIT_REPO": str(self.git_repo),
            "TEST_GIT_COMMIT": self.commit,
            "TEST_SCONTROL_MODE": scontrol_mode,
            "TEST_BAD_SMOKE_ROW": "1" if bad_smoke_row else "0",
        }
        argv = ["--cell", "ql-polar", "--vendor", "mkl", "--walltime", "12:00:00",
                "--dry-run-receipt", str(self.receipt), "--poll-seconds", "0"]
        if allow_batch:
            argv.append("--allow-batch")
        argv.extend(extra)
        stdout_buf = io.StringIO()
        stderr_buf = io.StringIO()
        with mock.patch.dict(os.environ, env_patch, clear=False), \
                mock.patch.object(M.core, "check_pins", return_value=[self.commit]), \
                mock.patch.object(M.core, "check_one_pin", return_value=self.commit), \
                mock.patch.object(M.core, "check_toolkit_import",
                                  return_value=(sys.executable, "allocated")), \
                mock.patch.object(M.core, "observed_hostname", return_value="EVO-X2"), \
                contextlib.redirect_stdout(stdout_buf), \
                contextlib.redirect_stderr(stderr_buf):
            code = M.main(argv)
        return code, stdout_buf.getvalue(), stderr_buf.getvalue()

    def _sbatch_calls(self):
        log = self.state_dir / "sbatch_calls.jsonl"
        if not log.exists():
            return []
        return [json.loads(line) for line in log.read_text().splitlines() if line.strip()]

    def test_real_preflight_core_recording_path_for_new_suite(self):
        records = (self.checkout / "data" / "results" / "evo2-zen5-16c-smt-off"
                   / "colmat-kernels-ql-polar")
        # Suite has no prior record directory at all before smoke runs.
        self.assertFalse(records.exists())
        self.assertEqual(M.core.list_run_yamls(records), set())

        code, out, err = self._run("--dry-run")
        self.assertEqual(code, 0, err)
        for threads in ("1", "4", "8", "16"):
            self.assertIn(
                f"dry_run suite=colmat-kernels-ql-polar vendor=mkl threads={threads} "
                f"walltime=12:00:00",
                out,
            )
        # Only --test-only invocations during dry run (1 smoke + 4 per-thread production).
        self.assertEqual(len(self._sbatch_calls()), 5)
        self.assertTrue(all("--test-only" in c for c in self._sbatch_calls()))

        code, out, err = self._run()
        self.assertEqual(code, 0, err)
        self.assertIn("smoke_job_id=100 vendor=mkl", out)
        for idx, threads in enumerate(("1", "4", "8", "16"), start=101):
            self.assertIn(f"production_job_id={idx} vendor=mkl threads={threads}", out)
        # Real list_run_yamls sees the new smoke run written under the computed records dir.
        yamls = M.core.list_run_yamls(records)
        self.assertEqual(len(yamls), 1)
        real_submissions = [c for c in self._sbatch_calls() if "--test-only" not in c]
        self.assertEqual(len(real_submissions), 5)
        self.assertIn("--job-name=colmat-evo2-smoke-ql-polar-mkl", real_submissions[0])
        for threads, sub in zip(("1", "4", "8", "16"), real_submissions[1:]):
            self.assertIn(f"--job-name=colmat-evo2-ql-polar-mkl-{threads}t", sub)
            self.assertIn("--exclusive", sub)
            self.assertIn("--threads", sub)
            self.assertEqual(sub[sub.index("--threads") + 1], threads)
            self.assertIn("--no-publish", sub)

    def test_real_validator_rejects_bad_smoke_record_and_blocks_production(self):
        code, _, err = self._run("--dry-run")
        self.assertEqual(code, 0, err)
        code, out, err = self._run(bad_smoke_row=True)
        self.assertEqual(code, M.core.EXIT_VALIDATOR, err)
        self.assertIn("failed the validator", err)
        self.assertNotIn("production_job_id=", out)
        real_submissions = [c for c in self._sbatch_calls() if "--test-only" not in c]
        self.assertEqual(len(real_submissions), 1)
        self.assertIn("--job-name=colmat-evo2-smoke-ql-polar-mkl", real_submissions[0])

    def test_real_recording_path_accepts_purged_completed_smoke(self):
        code, _, err = self._run("--dry-run")
        self.assertEqual(code, 0, err)
        code, out, err = self._run(scontrol_mode="purged")
        self.assertEqual(code, 0, err)
        self.assertIn("purged from scontrol", err)
        self.assertIn("smoke_job_id=100 vendor=mkl", out)
        for idx, threads in enumerate(("1", "4", "8", "16"), start=101):
            self.assertIn(f"production_job_id={idx} vendor=mkl threads={threads}", out)

    def _install_real_runner(self, *, drift: bool):
        """Make the fake sbatch run the real evo2 runner against a synthetic host."""
        runner = runner_helpers
        runner.make_fake_checkout(self.checkout, self.state_dir)
        host = runner.make_synthetic_host(self.tmp / "host")
        runner_bin = runner.make_fake_bin(self.tmp / "runner-bin")
        (self.checkout / "scripts" / "record_run.py").write_text(textwrap.dedent(f"""\
            import os, pathlib, sys
            sys.path.insert(0, {str(ROOT / "tests")!r})
            import test_submit_evo2_new_suite as helpers

            job = os.environ["SLURM_JOB_ID"]
            helpers.write_ql_polar_smoke_run(
                pathlib.Path.cwd() / "data/results/evo2-zen5-16c-smt-off"
                / "colmat-kernels-ql-polar" / f"20261223T000000Z-smoke-j{{job}}",
                pathlib.Path(os.environ["TEST_GIT_REPO"]), os.environ["TEST_GIT_COMMIT"])
            if {drift!r}:
                host = pathlib.Path(os.environ["EVO2_HOST_ROOT"])
                (host / "sys/devices/system/cpu/cpu2/cpufreq/boost").parent.mkdir(
                    parents=True, exist_ok=True)
                (host / "sys/devices/system/cpu/cpu2/cpufreq/boost").write_text("1\\n")
        """))
        sbatch = self.bin / "sbatch"
        sbatch.write_text(textwrap.dedent(f"""\
            #!{sys.executable}
            import os, pathlib, subprocess, sys
            args = sys.argv[1:]
            if "--test-only" in args:
                sys.exit(0)
            state = pathlib.Path(os.environ["TEST_SLURM_STATE"])
            with (state / "submitted").open("a") as fh:
                fh.write(" ".join(args) + "\\n")
            job_id = str(99 + len((state / "submitted").read_text().splitlines()))
            if any("-smoke-" in a for a in args):
                script = next(i for i, a in enumerate(args) if a.endswith("run.sbatch"))
                # Other tests leave these set in the process environment.
                clean = ("SLURM_", "PINNED_", "BENCHMARK_", "FBENCH_", "EVO2_", "CARGO_BUILD_JOBS")
                env = {{k: v for k, v in os.environ.items() if not k.startswith(clean)}}
                env.update(PATH={str(runner_bin)!r} + os.pathsep + os.environ["PATH"],
                           EVO2_HOST_ROOT={str(host)!r}, EVO2_WORK_ROOT={str(self.work_root)!r},
                           EVO2_DISABLE_SQUEUE="1", PINNED_IDLE_SECONDS="0", PINNED_WAIT="0",
                           EVO2_PYTHON=sys.executable,
                           # The test overrides HOME; keep user-installed dependencies visible.
                           PYTHONUSERBASE={site.getuserbase()!r},
                           TEST_STATE_DIR=str(state), SLURM_JOB_ID=job_id,
                           SLURM_JOB_PARTITION="bench")
                res = subprocess.run(["bash", args[script], *args[script + 1:]],
                                     env=env, text=True, capture_output=True)
                (state / "runner.rc").write_text(str(res.returncode))
                (state / "runner.err").write_text(res.stderr)
            print(job_id)
        """))

    def test_end_of_run_drift_then_purge_blocks_production(self):
        self._install_real_runner(drift=True)
        code, _, err = self._run("--dry-run")
        self.assertEqual(code, 0, err)
        code, out, err = self._run(scontrol_mode="purged")
        runner_err = (self.state_dir / "runner.err").read_text()
        self.assertIn("post-measurement power drift", runner_err)
        self.assertEqual((self.state_dir / "runner.rc").read_text(), "2", runner_err)
        # The record is on disk and valid; only the end-of-run check failed.
        [record] = self.checkout.glob("data/results/*/*/*/run.yaml")
        profile = json.loads(PROFILE_PATH.read_text())
        self.assertEqual(M.core.validate_record(profile, ROOT, PROFILE_PATH.parent, record), [])
        self.assertEqual(code, M.core.EXIT_SMOKE, err)
        self.assertIn("normal completion not confirmed", err)
        self.assertNotIn("production_job_id=", out)
        self.assertEqual(len((self.state_dir / "submitted").read_text().splitlines()), 1)

    def test_real_runner_receipt_allows_production_after_purge(self):
        self._install_real_runner(drift=False)
        code, _, err = self._run("--dry-run")
        self.assertEqual(code, 0, err)
        code, out, err = self._run(scontrol_mode="purged")
        self.assertEqual(code, 0, err + (self.state_dir / "runner.err").read_text())
        for idx, threads in enumerate(("1", "4", "8", "16"), start=101):
            self.assertIn(f"production_job_id={idx} vendor=mkl threads={threads}", out)
        # Verify the real runner wrote per-CSV provenance into its completion receipt.
        receipt_text = (self.checkout / "target/evo2-completion/100").read_text()
        self.assertIn("started_epoch=", receipt_text)
        self.assertIn("finished_epoch=", receipt_text)
        self.assertIn("csv=data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/", receipt_text)

    def test_split_27_csv_provenance_fresh_and_excludes_job_1015(self):
        """Drive real run.sbatch/common.sh on a temp tree: 3 split jobs write 27 fresh CSVs,
        each named in its job's completion receipt and manifest, with zero reuse from job 1015."""
        large_checkout = self.work_root / "large-aocl"
        large_checkout.mkdir(parents=True)
        runner_helpers.make_fake_checkout(large_checkout, self.state_dir)
        host = runner_helpers.make_synthetic_host(self.tmp / "host-large")
        runner_bin = runner_helpers.make_fake_bin(self.tmp / "runner-bin-large")

        # Seed a stale partial job 1015 directory (6 leftover run0-*.csv files, no run.yaml,
        # old mtime, no completion receipt) — must never be reused by the split jobs.
        suite_dir = (
            large_checkout / "data" / "results" / "evo2-zen5-16c-smt-off" / "colmat-kernels-large"
        )
        job1015_dir = suite_dir / "20261221T171641Z-evo2-large-aocl-j1015"
        job1015_dir.mkdir(parents=True)
        stale_epoch = 1700000000
        for regime in ("gemm-large", "linalg-large"):
            for threads in ("4", "8", "16"):
                stale_csv = job1015_dir / f"run0-{regime}-{threads}t.csv"
                stale_csv.write_text("stale,job,1015\n")
                os.utime(stale_csv, (stale_epoch, stale_epoch))

        # Synthetic record_run.py that honors --threads and writes the 9 fresh CSVs + run.yaml
        # into a job-stamped directory under the checkout's computed record path (no hard-coded path).
        regimes = ("linalg-boundary", "linalg-large", "gemm-large")
        (large_checkout / "scripts" / "record_run.py").write_text(textwrap.dedent(f"""\
            import os, pathlib, sys, yaml
            argv = sys.argv[1:]
            profile, suite = argv[0], argv[1]
            threads = argv[argv.index("--threads") + 1]
            job_id = os.environ["SLURM_JOB_ID"]
            run_dir = (
                pathlib.Path.cwd() / "data" / "results" / profile / suite
                / f"20261223T000000Z-evo2-large-aocl-{{threads}}t-j{{job_id}}"
            )
            run_dir.mkdir(parents=True, exist_ok=True)
            result_files = []
            for repeat in range(3):
                for regime in {regimes!r}:
                    name = f"run{{repeat}}-{{regime}}-{{threads}}t.csv"
                    (run_dir / name).write_text(f"job={{job_id}},threads={{threads}},regime={{regime}},r={{repeat}}\\n")
                    result_files.append(name)
            (run_dir / "run.yaml").write_text(yaml.safe_dump({{
                "schema_version": 1,
                "target_profile": profile,
                "suite_id": suite,
                "result_files": result_files,
                "threads": {{"counts": [int(threads)]}},
            }}, sort_keys=False))
        """))

        # Run 3 real split jobs (4T, 8T, 16T) through scripts/evo2/run.sbatch.
        clean = ("SLURM_", "PINNED_", "BENCHMARK_", "FBENCH_", "EVO2_", "CARGO_BUILD_JOBS")
        base_env = {k: v for k, v in os.environ.items() if not k.startswith(clean)}
        base_env.update(
            HOME=str(self.tmp),
            PATH=f"{runner_bin}{os.pathsep}{os.environ['PATH']}",
            EVO2_HOST_ROOT=str(host),
            EVO2_WORK_ROOT=str(self.work_root),
            EVO2_DISABLE_SQUEUE="1",
            PINNED_IDLE_SECONDS="0",
            PINNED_WAIT="0",
            EVO2_PYTHON=sys.executable,
            PYTHONUSERBASE=site.getuserbase(),
            TEST_STATE_DIR=str(self.state_dir),
            SLURM_JOB_PARTITION="bench",
        )
        run_sbatch = str(ROOT / "scripts" / "evo2" / "run.sbatch")
        job_specs = []
        for job_id, threads in (("1506", "4"), ("1507", "8"), ("1508", "16")):
            env = dict(base_env, SLURM_JOB_ID=job_id)
            res = subprocess.run(
                ["bash", run_sbatch, "large", "aocl", "--", "--threads", threads, "--no-publish"],
                cwd=str(large_checkout), env=env, text=True, capture_output=True,
            )
            self.assertEqual(res.returncode, 0, res.stderr + res.stdout)
            expected = M.expected_csvs_for_thread(regimes, threads, aa=3)
            self.assertEqual(len(expected), 9)
            job_specs.append((job_id, expected))

        # Verify full 27-CSV provenance across the 3 jobs, with job 1015 excluded.
        summary = M.verify_split_provenance(
            large_checkout, self.work_root, job_specs, forbidden_dirs=[job1015_dir],
        )
        self.assertEqual(summary["total_csvs"], 27)
        self.assertEqual(len(summary["jobs"]), 3)
        for job_info in summary["jobs"]:
            self.assertEqual(len(job_info["csvs"]), 9)
            self.assertNotIn("j1015", job_info["run_dir"])
            for entry in job_info["csvs"]:
                self.assertGreaterEqual(entry["mtime"], job_info["started_epoch"])
                self.assertLessEqual(entry["mtime"], job_info["finished_epoch"] + 1)
                self.assertFalse(entry["path"].is_relative_to(job1015_dir))

        # Negative 1: tampering with a CSV on disk after job completion fails closed.
        first_csv = summary["jobs"][0]["csvs"][0]["path"]
        saved_bytes = first_csv.read_bytes()
        saved_stat = first_csv.stat()
        first_csv.write_text("tampered\n")
        with self.assertRaises(M.core.PreflightError) as ctx:
            M.verify_split_provenance(
                large_checkout, self.work_root, job_specs, forbidden_dirs=[job1015_dir],
            )
        self.assertEqual(ctx.exception.code, M.core.EXIT_SMOKE)
        self.assertIn("sha256 mismatch", ctx.exception.message)
        first_csv.write_bytes(saved_bytes)
        os.utime(first_csv, ns=(saved_stat.st_atime_ns, saved_stat.st_mtime_ns))

        # Negative 2: reusing a stale job-1015 CSV path in a receipt fails closed.
        receipt_1506 = large_checkout / "target" / "evo2-completion" / "1506"
        saved_receipt = receipt_1506.read_text()
        stale_rel = (job1015_dir / "run0-gemm-large-4t.csv").relative_to(large_checkout)
        stale_sha = hashlib.sha256((job1015_dir / "run0-gemm-large-4t.csv").read_bytes()).hexdigest()
        mutated = [
            (f"csv={stale_rel} sha256={stale_sha} mtime={stale_epoch}"
             if "run0-gemm-large-4t.csv" in line else line)
            for line in saved_receipt.splitlines()
        ]
        receipt_1506.write_text("\n".join(mutated) + "\n")
        with self.assertRaises(M.core.PreflightError) as ctx:
            M.verify_split_provenance(
                large_checkout, self.work_root, job_specs, forbidden_dirs=[job1015_dir],
            )
        self.assertEqual(ctx.exception.code, M.core.EXIT_SMOKE)
        self.assertIn("outside this job's run directory", ctx.exception.message)

        # Negative 3: dropping 1 of the 27 CSVs from a receipt fails closed.
        dropped = [line for line in saved_receipt.splitlines() if "run2-gemm-large-4t.csv" not in line]
        receipt_1506.write_text("\n".join(dropped) + "\n")
        with self.assertRaises(M.core.PreflightError) as ctx:
            M.verify_split_provenance(
                large_checkout, self.work_root, job_specs, forbidden_dirs=[job1015_dir],
            )
        self.assertEqual(ctx.exception.code, M.core.EXIT_SMOKE)
        self.assertIn("not written fresh", ctx.exception.message)

        # Negative 4: a CSV copied into the job's run dir with a stale mtime predating
        # started_epoch (e.g. cp -p from job 1015) fails closed.
        stale_mtime_lines = [
            (line.rsplit("mtime=", 1)[0] + f"mtime={stale_epoch}"
             if "run0-gemm-large-4t.csv" in line else line)
            for line in saved_receipt.splitlines()
        ]
        receipt_1506.write_text("\n".join(stale_mtime_lines) + "\n")
        with self.assertRaises(M.core.PreflightError) as ctx:
            M.verify_split_provenance(
                large_checkout, self.work_root, job_specs, forbidden_dirs=[job1015_dir],
            )
        self.assertEqual(ctx.exception.code, M.core.EXIT_SMOKE)
        self.assertIn("predates job start", ctx.exception.message)
        receipt_1506.write_text(saved_receipt)

        # Negative 5: a byte-identical CSV carrying a stale on-disk mtime, receipt untouched.
        first_csv.unlink()
        first_csv.write_bytes(saved_bytes)
        os.utime(first_csv, (stale_epoch, stale_epoch))
        with self.assertRaises(M.core.PreflightError) as ctx:
            M.verify_split_provenance(
                large_checkout, self.work_root, job_specs, forbidden_dirs=[job1015_dir],
            )
        self.assertEqual(ctx.exception.code, M.core.EXIT_SMOKE)
        self.assertIn("mtime mismatch", ctx.exception.message)

    def test_missing_scontrol_blocks_before_any_test_only_sbatch(self):
        # Hide scontrol (and give no --partition-time-limit): must fail closed with ZERO sbatch calls.
        code, _, err = self._run(
            "--dry-run", "--threads", "1", "--init-campaign",
            allow_batch=False, with_scontrol=False,
        )
        self.assertEqual(code, M.core.EXIT_WALLTIME, err)
        self.assertIn("--partition-time-limit", err)
        self.assertEqual(self._sbatch_calls(), [])


if __name__ == "__main__":
    unittest.main()

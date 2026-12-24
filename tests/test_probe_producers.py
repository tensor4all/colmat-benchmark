"""Hermetic fake-checkout tests for the wired probe producers (#281).

Every producer invocation runs from a throwaway checkout populated from the repository's
scripts and declared grids, never from the real checkout, with no network and no Slurm host.
"""
from __future__ import annotations

import fcntl
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import textwrap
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
    ("K2-leaf-kernels.yaml", "probe_k2.py", "probe_k2", "timing"),
    ("F3-scratch-bounds.yaml", "probe_f3.py", "probe_f3", "timing"),
    ("K3-copy-packing.yaml", "probe_k3.py", "probe_k3", "timing"),
)

NEW_PRODUCERS = (
    ("probe_f1.py", "next-probes"),
    ("probe_f2.py", "next-probes"),
    ("probe_s1.py", "next-probes"),
    ("probe_s2.py", "next-probes"),
    ("probe_k2.py", "next-probes"),
    ("probe_f3.py", "next-probes"),
    ("probe_k3.py", "k3-probe"),
    ("probe_b1.py", "b1-probe"),
)

PRODUCER_SCRIPTS = (
    "probe_runner.py",
    "probe_grid.py",
    "probe_record.py",
    "tune_sweep.py",
    "cpu_sets.py",
    "probe_c.py",
    "probe_m.py",
    "probe_b2.py",
    "probe_b2_stride.py",
    "probe_t1.py",
    "probe_t1c.py",
    "probe_t4p.py",
    "probe_d.py",
    "probe_f1.py",
    "probe_f2.py",
    "probe_s1.py",
    "probe_s2.py",
    "probe_k2.py",
    "probe_f3.py",
    "probe_k3.py",
    "probe_b1.py",
)

FIXED_HARNESS_REV = "1" * 40
FIXED_COLMAT_REV = "2" * 40
FIXED_BIN_SHA = "a" * 64
FIXED_TOOLCHAIN = {"rustc": "rustc 1.100.0 (test)", "target_cpu": "default"}
FIXED_HOST_CLASS = "x86_64-avx2-test-host"


def _clean_env(**extra: str) -> dict[str, str]:
    env = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith(("SLURM_", "PINNED_", "BENCHMARK_", "FBENCH_", "EVO2_"))
    }
    env.pop("RUSTFLAGS", None)
    env.pop("CARGO_ENCODED_RUSTFLAGS", None)
    env.pop("CARGO_TARGET_DIR", None)
    env.pop("CARGO_BUILD_TARGET", None)
    env.update(extra)
    return env


def make_fake_checkout(checkout: pathlib.Path, *, with_git: bool = False) -> pathlib.Path:
    """Create a minimal checkout with the real producer scripts/grids and stub pins/workspaces."""
    scripts = checkout / "scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    for name in PRODUCER_SCRIPTS:
        shutil.copy2(SCRIPTS_DIR / name, scripts / name)

    shutil.copytree(PROBES_DIR, checkout / "benchmarks" / "probes")
    shutil.copy2(ROOT / "benchmarks" / "profiles.yaml", checkout / "benchmarks" / "profiles.yaml")
    shutil.copy2(ROOT / "benchmarks" / "campaign.yaml", checkout / "benchmarks" / "campaign.yaml")

    (checkout / "pins").mkdir(parents=True, exist_ok=True)
    (checkout / "pins" / "colmat.rev").write_text("4" * 40 + "\n", encoding="utf-8")

    next_probes = checkout / "next-probes"
    next_probes.mkdir(parents=True, exist_ok=True)
    (next_probes / "Cargo.lock").write_text(
        '[[package]]\nname = "colmat-core"\nversion = "0.0.0"\n'
        'source = "git+https://example.invalid/colmat-next-rs?rev=' + "5" * 40 + '#"\n',
        encoding="utf-8",
    )
    k3_probe = checkout / "k3-probe"
    k3_probe.mkdir(parents=True, exist_ok=True)
    shutil.copy2(next_probes / "Cargo.lock", k3_probe / "Cargo.lock")
    b1_probe = checkout / "b1-probe"
    b1_probe.mkdir(parents=True, exist_ok=True)
    (b1_probe / "Cargo.lock").write_text(
        '[[package]]\nname = "t4a-private-gemm-x86"\nversion = "0.0.0"\n'
        'source = "git+https://example.invalid/t4a-private-gemm-x86?rev=' + "6" * 40 + '#"\n',
        encoding="utf-8",
    )

    if with_git:
        env = {
            **os.environ,
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "test",
            "GIT_AUTHOR_EMAIL": "test@example.invalid",
            "GIT_COMMITTER_NAME": "test",
            "GIT_COMMITTER_EMAIL": "test@example.invalid",
        }
        subprocess.run(["git", "init", "-q", str(checkout)], check=True, env=env)
        subprocess.run(["git", "-C", str(checkout), "add", "-A"], check=True, env=env)
        subprocess.run(
            ["git", "-C", str(checkout), "-c", "commit.gpgsign=false", "commit", "-qm", "fake checkout"],
            check=True,
            env=env,
        )
    return checkout


FAKE_PROBE_F1 = textwrap.dedent(
    """\
    import json, sys
    args = dict(zip(sys.argv[1::2], sys.argv[2::2]))
    rows = []
    with open(args["--cells-file"], encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            driver, dtype, m, n, width = line.rstrip("\\n").split("\\t")
            m, n, width = int(m), int(n), int(width)
            rows.append({
                "driver": driver, "dtype": dtype, "m": m, "n": n,
                "width_requested": width, "width_effective": width,
                "order": "f", "isa": "x86_64+avx2+fma",
                "strides": {"a": [1, n]}, "row_stride": 1, "col_stride": n,
                "layout_class": "col-major",
                "counters": {"calls": 3, "plan_builds": 3, "scratch_queries": 3,
                             "validations": 3, "dispatches": 0},
                "residual": 1.0e-12, "passed": True,
            })
    with open(args["--out"], "w", encoding="utf-8") as out:
        for row in rows:
            out.write(json.dumps(row) + "\\n")
    """
)

FAKE_PROBE_S1 = textwrap.dedent(
    """\
    import json, sys
    args = dict(zip(sys.argv[1::2], sys.argv[2::2]))
    rows = []
    with open(args["--cells-file"], encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            primitive, dtype, m, n, k, order, group, width = line.rstrip("\\n").split("\\t")
            m, n, k, width = int(m), int(n), int(k), int(width)
            strides = [1, n] if order == "f" else [n, 1]
            rows.append({
                "primitive": primitive, "dtype": dtype, "m": m, "n": n, "k": k,
                "order": order, "group": group,
                "width_requested": width, "width_effective": width,
                "layout_class": "col-major" if order == "f" else "row-major",
                "strides": {"a": strides, "b": strides, "c": strides},
                "row_stride": strides[0], "col_stride": strides[1],
                "isa": "x86_64+avx2+fma",
                "kernel": "x86_avx2",
                "counters": {"calls": 1, "dispatches": 0, "routes": {"x86_avx2": 1}},
                "passed": True,
            })
    with open(args["--out"], "w", encoding="utf-8") as out:
        for row in rows:
            out.write(json.dumps(row) + "\\n")
    """
)


class TestWiredProbeProducers(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp = tempfile.TemporaryDirectory(prefix="probe-producers-test-")
        cls.checkout = make_fake_checkout(pathlib.Path(cls._tmp.name) / "checkout")

    @classmethod
    def tearDownClass(cls) -> None:
        cls._tmp.cleanup()

    def _grids_dir(self) -> pathlib.Path:
        return self.checkout / "benchmarks" / "probes"

    def test_all_new_producers_dry_run_cleanly(self):
        for grid_file, script_name, _bin_name, expected_mode in WIRED_PRODUCERS:
            with self.subTest(script=script_name):
                proc = subprocess.run(
                    [sys.executable, str(self.checkout / "scripts" / script_name), "--dry-run"],
                    cwd=str(self.checkout),
                    env=_clean_env(),
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertIn(f"mode={expected_mode}", proc.stdout)
                self.assertIn(grid_file.replace(".yaml", ""), proc.stdout)

    def _assert_missing_pin_or_checkout_fails_loudly(self, script: str, workspace: str) -> None:
        cases = (
            ("pin", lambda checkout: (checkout / "pins" / "colmat.rev").unlink(),
             ("missing pin file", "pins/colmat.rev")),
            ("checkout", lambda checkout: shutil.rmtree(checkout / workspace),
             ("missing probe checkout", workspace)),
            ("lock", lambda checkout: (checkout / workspace / "Cargo.lock").unlink(),
             ("has no Cargo.lock", workspace)),
        )
        for label, break_checkout, needles in cases:
            with self.subTest(case=label), tempfile.TemporaryDirectory(prefix="probe-missing-") as td:
                checkout = make_fake_checkout(pathlib.Path(td) / "checkout")
                break_checkout(checkout)
                out = pathlib.Path(td) / "out"
                proc = subprocess.run(
                    [sys.executable, str(checkout / "scripts" / script), "--out", str(out)],
                    cwd=str(checkout),
                    env=_clean_env(),
                    capture_output=True,
                    text=True,
                )
                self.assertNotEqual(proc.returncode, 0, proc.stdout + proc.stderr)
                self.assertNotIn("Traceback", proc.stderr)
                self.assertIn("ERROR:", proc.stderr)
                for needle in needles:
                    self.assertIn(needle, proc.stderr)
                self.assertFalse(out.exists())

    def test_f1_missing_pin_or_checkout_fails_loudly(self):
        self._assert_missing_pin_or_checkout_fails_loudly("probe_f1.py", "next-probes")

    def test_f2_missing_pin_or_checkout_fails_loudly(self):
        self._assert_missing_pin_or_checkout_fails_loudly("probe_f2.py", "next-probes")

    def test_s1_missing_pin_or_checkout_fails_loudly(self):
        self._assert_missing_pin_or_checkout_fails_loudly("probe_s1.py", "next-probes")

    def test_s2_missing_pin_or_checkout_fails_loudly(self):
        self._assert_missing_pin_or_checkout_fails_loudly("probe_s2.py", "next-probes")

    def test_b1_missing_pin_or_checkout_fails_loudly(self):
        self._assert_missing_pin_or_checkout_fails_loudly("probe_b1.py", "b1-probe")

    def test_k2_missing_pin_or_checkout_fails_loudly(self):
        self._assert_missing_pin_or_checkout_fails_loudly("probe_k2.py", "next-probes")

    def test_k3_missing_pin_or_checkout_fails_loudly(self):
        self._assert_missing_pin_or_checkout_fails_loudly("probe_k3.py", "k3-probe")

    def test_f3_missing_pin_or_checkout_fails_loudly(self):
        self._assert_missing_pin_or_checkout_fails_loudly("probe_f3.py", "next-probes")

    def test_timing_producers_refuse_missing_slurm_job_id(self):
        for script in ("probe_f2.py", "probe_s2.py", "probe_k2.py", "probe_f3.py", "probe_k3.py", "probe_b1.py"):
            with self.subTest(script=script), tempfile.TemporaryDirectory(prefix="probe-noslurm-") as td:
                proc = subprocess.run(
                    [sys.executable, str(self.checkout / "scripts" / script), "--out", str(pathlib.Path(td) / "out")],
                    cwd=str(self.checkout),
                    env=_clean_env(),
                    capture_output=True,
                    text=True,
                )
                self.assertNotEqual(proc.returncode, 0)
                self.assertIn("SLURM_JOB_ID", proc.stderr)

    def test_producers_refuse_native_target_cpu(self):
        proc = subprocess.run(
            [sys.executable, str(self.checkout / "scripts" / "probe_c.py"), "--dry-run", "--target-cpu", "native"],
            cwd=str(self.checkout),
            env=_clean_env(),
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

    def _write_fake_cargo(self, cargo_bin: pathlib.Path, stub: pathlib.Path) -> None:
        cargo_bin.mkdir()
        fake_cargo = cargo_bin / "cargo"
        fake_cargo.write_text(
            "#!" + sys.executable + "\n"
            "import json, os, pathlib, shutil, sys\n"
            "args = sys.argv[1:]\n"
            "manifest = pathlib.Path(args[args.index('--manifest-path') + 1])\n"
            "bin_name = args[args.index('--bin') + 1]\n"
            "profile = 'release' if '--release' in args else 'debug'\n"
            "target_root = pathlib.Path(os.environ.get('CARGO_TARGET_DIR') or (manifest.parent / 'target'))\n"
            "triple = os.environ.get('CARGO_BUILD_TARGET')\n"
            "dest_dir = (target_root / triple / profile) if triple else (target_root / profile)\n"
            "dest_dir.mkdir(parents=True, exist_ok=True)\n"
            "dest = dest_dir / bin_name\n"
            f"shutil.copy2({str(stub)!r}, dest)\n"
            "dest.chmod(0o755)\n"
            "print(json.dumps({'reason': 'compiler-artifact',\n"
            "                  'target': {'name': bin_name, 'kind': ['bin']},\n"
            "                  'executable': str(dest)}))\n",
            encoding="utf-8",
        )
        fake_cargo.chmod(0o755)

    def _run_counting_producer(self, script: str, stub_source: str, extra_args: list[str]) -> tuple[int, dict, list[dict]]:
        with tempfile.TemporaryDirectory(prefix="probe-counting-") as td:
            root = pathlib.Path(td)
            checkout = make_fake_checkout(root / "checkout", with_git=True)
            stub = root / f"fake_{script.replace('.py', '')}"
            stub.write_text("#!" + sys.executable + "\n" + stub_source, encoding="utf-8")
            stub.chmod(0o755)
            # Standalone-workspace producers refuse --binary, so drive the normal cargo build path
            # with a fake cargo that installs the stub under the fixture-owned target dir and
            # reports that executable as a compiler-artifact message.
            cargo_bin = root / "bin"
            self._write_fake_cargo(cargo_bin, stub)
            out = root / "out"
            target_dir = root / "cargo-target"
            proc = subprocess.run(
                [
                    sys.executable,
                    str(checkout / "scripts" / script),
                    "--out", str(out),
                    *extra_args,
                ],
                cwd=str(checkout),
                env=_clean_env(
                    PATH=str(cargo_bin) + os.pathsep + os.environ.get("PATH", ""),
                    CARGO_TARGET_DIR=str(target_dir),
                ),
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            records = [
                json.loads(line)
                for line in (out / "records.jsonl").read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
            return proc.returncode, manifest, records

    def test_cargo_executable_path_comes_from_cargo_report_not_guessed_profile_dir(self):
        # With CARGO_BUILD_TARGET set, Cargo writes under target/<triple>/<profile>/; a stale
        # binary parked at the guessed target/<profile>/ path must not be picked up.
        with tempfile.TemporaryDirectory(prefix="probe-cargo-target-") as td:
            root = pathlib.Path(td)
            checkout = make_fake_checkout(root / "checkout", with_git=True)
            stub = root / "fake_probe_f1"
            stub.write_text("#!" + sys.executable + "\n" + FAKE_PROBE_F1, encoding="utf-8")
            stub.chmod(0o755)
            cargo_bin = root / "bin"
            self._write_fake_cargo(cargo_bin, stub)
            target_dir = root / "cargo-target"
            guessed = target_dir / "release" / "probe_f1"
            guessed.parent.mkdir(parents=True, exist_ok=True)
            guessed.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
            guessed.chmod(0o755)
            out = root / "out"
            proc = subprocess.run(
                [
                    sys.executable,
                    str(checkout / "scripts" / "probe_f1.py"),
                    "--out", str(out),
                    "--dtypes", "f64",
                    "--shapes", "16x16",
                ],
                cwd=str(checkout),
                env=_clean_env(
                    PATH=str(cargo_bin) + os.pathsep + os.environ.get("PATH", ""),
                    CARGO_TARGET_DIR=str(target_dir),
                    CARGO_BUILD_TARGET="x86_64-unknown-linux-gnu",
                ),
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            actual = (target_dir / "x86_64-unknown-linux-gnu" / "release" / "probe_f1").resolve()
            self.assertEqual(pathlib.Path(manifest["binary"]["path"]), actual)
            self.assertNotEqual(pathlib.Path(manifest["binary"]["path"]), guessed.resolve())
            self.assertEqual(manifest["binary"]["sha256"], probe_runner.tune_sweep.sha256_file(actual))

    def test_new_producers_refuse_colmat_flags_without_binary(self):
        for script in ("probe_f1.py", "probe_f2.py", "probe_s1.py", "probe_s2.py", "probe_k2.py", "probe_f3.py", "probe_k3.py", "probe_b1.py"):
            for flag in ("--colmat-rev", "--colmat-checkout"):
                for dry_run in (False, True):
                    with self.subTest(script=script, flag=flag, dry_run=dry_run), tempfile.TemporaryDirectory(
                        prefix="probe-colmat-flag-"
                    ) as td:
                        tmp = pathlib.Path(td)
                        identity = FIXED_COLMAT_REV if flag == "--colmat-rev" else str(tmp / "checkout")
                        out = tmp / "out"
                        argv = [
                            sys.executable,
                            str(self.checkout / "scripts" / script),
                            flag, identity,
                            "--out", str(out),
                        ]
                        if dry_run:
                            argv.append("--dry-run")
                        proc = subprocess.run(
                            argv,
                            cwd=str(self.checkout),
                            env=_clean_env(),
                            capture_output=True,
                            text=True,
                        )
                        self.assertNotEqual(proc.returncode, 0, proc.stdout + proc.stderr)
                        self.assertNotIn("Traceback", proc.stderr)
                        self.assertIn("ERROR:", proc.stderr)
                        self.assertIn("--colmat-rev", proc.stderr)
                        self.assertIn("--colmat-checkout", proc.stderr)
                        self.assertFalse(out.exists())

    def test_new_producers_refuse_empty_binary_for_external_workspaces(self):
        for script in ("probe_f1.py", "probe_f2.py", "probe_s1.py", "probe_s2.py", "probe_k2.py", "probe_f3.py", "probe_k3.py", "probe_b1.py"):
            for flag in ("--colmat-rev", "--colmat-checkout"):
                for dry_run in (False, True):
                    with self.subTest(script=script, flag=flag, dry_run=dry_run), tempfile.TemporaryDirectory(
                        prefix="probe-empty-binary-"
                    ) as td:
                        tmp = pathlib.Path(td)
                        identity = FIXED_COLMAT_REV if flag == "--colmat-rev" else str(tmp / "checkout")
                        out = tmp / "out"
                        argv = [
                            sys.executable,
                            str(self.checkout / "scripts" / script),
                            "--binary", "",
                            flag, identity,
                            "--out", str(out),
                        ]
                        if dry_run:
                            argv.append("--dry-run")
                        proc = subprocess.run(
                            argv,
                            cwd=str(self.checkout),
                            env=_clean_env(),
                            capture_output=True,
                            text=True,
                        )
                        self.assertNotEqual(proc.returncode, 0, proc.stdout + proc.stderr)
                        self.assertNotIn("Traceback", proc.stderr)
                        self.assertIn("ERROR:", proc.stderr)
                        self.assertIn("--binary is refused", proc.stderr)
                        self.assertFalse(out.exists())

    def test_new_producers_refuse_binary_for_external_workspaces(self):
        for script in ("probe_f1.py", "probe_f2.py", "probe_s1.py", "probe_s2.py", "probe_k2.py", "probe_f3.py", "probe_k3.py", "probe_b1.py"):
            for flag in ("--colmat-rev", "--colmat-checkout"):
                for dry_run in (False, True):
                    with self.subTest(script=script, flag=flag, dry_run=dry_run), tempfile.TemporaryDirectory(
                        prefix="probe-binary-"
                    ) as td:
                        tmp = pathlib.Path(td)
                        stub = tmp / "fake_bin"
                        stub.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
                        stub.chmod(0o755)
                        identity = FIXED_COLMAT_REV if flag == "--colmat-rev" else str(tmp / "checkout")
                        out = tmp / "out"
                        argv = [
                            sys.executable,
                            str(self.checkout / "scripts" / script),
                            "--binary", str(stub),
                            flag, identity,
                            "--out", str(out),
                        ]
                        if dry_run:
                            argv.append("--dry-run")
                        proc = subprocess.run(
                            argv,
                            cwd=str(self.checkout),
                            env=_clean_env(),
                            capture_output=True,
                            text=True,
                        )
                        self.assertNotEqual(proc.returncode, 0, proc.stdout + proc.stderr)
                        self.assertNotIn("Traceback", proc.stderr)
                        self.assertIn("ERROR:", proc.stderr)
                        self.assertIn("--binary is refused", proc.stderr)
                        self.assertFalse(out.exists())

    def test_f1_fake_binary_assembles_and_validates_records(self):
        rc, manifest, records = self._run_counting_producer(
            "probe_f1.py",
            FAKE_PROBE_F1,
            ["--dtypes", "f64", "--shapes", "16x16"],
        )
        self.assertEqual(rc, 0)
        self.assertEqual(manifest["status"], "ok")
        self.assertEqual(manifest["records_count"], 2)
        grid = probe_grid.load_probe_grid(self._grids_dir() / "F1-call-counts.yaml")
        self.assertEqual(probe_runner.validate_records_strict(records, grid), [])

    def test_s1_fake_binary_assembles_and_validates_records(self):
        rc, manifest, records = self._run_counting_producer(
            "probe_s1.py",
            FAKE_PROBE_S1,
            ["--dtypes", "f64", "--shapes", "64x64x64", "--widths", "1"],
        )
        self.assertEqual(rc, 0)
        self.assertEqual(manifest["status"], "ok")
        self.assertEqual(manifest["records_count"], 2)
        grid = probe_grid.load_probe_grid(self._grids_dir() / "S1-kernel-route.yaml")
        self.assertEqual(probe_runner.validate_records_strict(records, grid), [])

    def test_build_c_records_validates_against_wired_grid(self):
        grid = probe_grid.load_probe_grid(self._grids_dir() / "C-contract.yaml")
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
                grid = probe_grid.load_probe_grid(self._grids_dir() / grid_file)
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
                grid = probe_grid.load_probe_grid(self._grids_dir() / grid_file)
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

        f1_grid = probe_grid.load_probe_grid(self._grids_dir() / "F1-call-counts.yaml")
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

        s1_grid = probe_grid.load_probe_grid(self._grids_dir() / "S1-kernel-route.yaml")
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

    def test_k2_and_f3_record_builders_validate_against_wired_grids(self):
        freq_ok = {"freq_active_peak_min_khz": 3_000_000, "freq_active_core_ok": True}
        revs = {"base": "2" * 40, "candidate": "3" * 40}

        k2_grid = probe_grid.load_probe_grid(self._grids_dir() / "K2-leaf-kernels.yaml")
        k2_row = {
            "primitive": "potrf_leaf",
            "dtype": "f64",
            "m": 16,
            "n": 16,
            "k": None,
            "order": "f",
            "group": "leaf-sizes",
            "candidate": "default",
            "knob_value": "default",
            "kernel": "simd",
            "width_requested": 1,
            "width_effective": 1,
            "layout_class": "col-major",
            "strides": {"a": [1, 16]},
            "row_stride": 1,
            "col_stride": 16,
            "isa": "x86_64+avx2+fma",
            "rep": 0,
            "residual": 1.0e-15,
            "passed": True,
            "samples_ns": [100 + i for i in range(11)],
        }
        k2_rows = []
        for r in (0, 1):
            rr = dict(k2_row)
            rr["rep"] = r
            k2_rows.append(rr)
        k2_records = probe_runner.build_timing_records(
            k2_grid,
            k2_rows,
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
        self.assertEqual(probe_runner.validate_records_strict(k2_records, k2_grid), [])

        f3_grid = probe_grid.load_probe_grid(self._grids_dir() / "F3-scratch-bounds.yaml")
        f3_row = {
            "primitive": "gemm",
            "dtype": "f64",
            "m": 64,
            "n": 64,
            "k": 64,
            "order": "f",
            "group": "scratch-sizes",
            "candidate": "default",
            "knob_value": "default",
            "width_requested": 1,
            "width_effective": 1,
            "layout_class": "col-major",
            "strides": {"a": [1, 64], "b": [1, 64], "c": [1, 64]},
            "row_stride": 1,
            "col_stride": 64,
            "isa": "x86_64+avx2+fma",
            "rep": 0,
            "scratch_bytes": 65536,
            "counters": {"scratch_bytes": 65536, "scratch_high_water_bytes": 32768},
            "residual": 1.0e-15,
            "passed": True,
            "samples_ns": [100 + i for i in range(11)],
        }
        f3_rows = []
        for r in (0, 1):
            rr = dict(f3_row)
            rr["rep"] = r
            f3_rows.append(rr)
        f3_records = probe_runner.build_timing_records(
            f3_grid,
            f3_rows,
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
        self.assertEqual(probe_runner.validate_records_strict(f3_records, f3_grid), [])


if __name__ == "__main__":
    unittest.main()

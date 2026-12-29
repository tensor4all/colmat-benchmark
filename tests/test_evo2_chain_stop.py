"""Offline tests for the evo2 runtime chain-stop rule (owner instruction 2026-12-29).

Runs a tiny per-cell wrapper that sources scripts/evo2/common.sh with fake
sbatch/scancel/scontrol binaries on PATH: no real Slurm, no evo host, no allocation.
"""
from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import tempfile
import textwrap
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
COMMON = ROOT / "scripts" / "evo2" / "common.sh"
GUARD_COMMON = ROOT / "scripts" / "evo2" / "submit_guard_common.sh"
EVO2 = ROOT / "scripts" / "evo2"


class Evo2ChainStopTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="evo2-chain-stop-test-")
        self.addCleanup(self._tmp.cleanup)
        self.tmp = pathlib.Path(self._tmp.name)
        self.bin_dir = self.tmp / "bin"
        self.bin_dir.mkdir()
        for name in ("sbatch", "scancel", "scontrol"):
            script = self.bin_dir / name
            script.write_text(
                textwrap.dedent(
                    f"""\
                    #!/usr/bin/env bash
                    printf '%s\\n' "$*" >> "{self.bin_dir}/{name}.log"
                    exit 0
                    """
                ),
                encoding="utf-8",
            )
            script.chmod(0o755)
        self.wrapper = self.tmp / "cell-wrapper.sh"
        self.wrapper.write_text(
            textwrap.dedent(
                f"""\
                #!/usr/bin/env bash
                set -euo pipefail
                source "{COMMON}"
                echo "cell stdout line"
                if [[ "${{TEST_MODE:-fail}}" == "success" ]]; then
                    echo "cell ok" >&2
                    exit 0
                fi
                echo "${{TEST_MSG:-}}" >&2
                exit "${{TEST_RC:-1}}"
                """
            ),
            encoding="utf-8",
        )
        self.wrapper.chmod(0o755)

    def _write_jobs(
        self, name: str, job_ids: list[str], *, job_col: str = "job_id"
    ) -> pathlib.Path:
        jobs = self.tmp / f"{name}.tsv"
        lines = [f"step\tcell_id\t{job_col}"]
        lines.extend(f"cell\tcell-{jid}\t{jid}" for jid in job_ids)
        jobs.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return jobs

    def _run_cell(
        self,
        jobs: pathlib.Path,
        jid: str,
        *,
        rc: int = 1,
        msg: str = "ERROR: build failed",
        success: bool = False,
    ) -> subprocess.CompletedProcess[str]:
        env = dict(os.environ)
        env["PATH"] = f"{self.bin_dir}{os.pathsep}{env.get('PATH', '')}"
        env["SLURM_JOB_ID"] = jid
        env["EVO2_CHAIN_JOBS_TSV"] = str(jobs)
        env["TEST_RC"] = str(rc)
        env["TEST_MSG"] = msg
        env["TEST_MODE"] = "success" if success else "fail"
        return subprocess.run(
            ["bash", str(self.wrapper)],
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )

    def _log(self, name: str) -> list[str]:
        path = self.bin_dir / f"{name}.log"
        if not path.exists():
            return []
        return [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln]

    def test_two_consecutive_identical_failures_stop_the_chain(self) -> None:
        jobs = self._write_jobs(
            "repeat", ["2001", "2002", "2003", "2004"], job_col="sbatch_job_id"
        )

        first = self._run_cell(jobs, "2001", rc=1, msg="ERROR: build failed job=2001")
        self.assertEqual(first.returncode, 1)
        self.assertEqual(self._log("scancel"), [])
        self.assertNotIn("chain stopped: repeat failure", jobs.read_text(encoding="utf-8"))

        second = self._run_cell(jobs, "2002", rc=1, msg="ERROR: build failed job=2002")
        self.assertEqual(second.returncode, 1)
        self.assertEqual(self._log("scancel"), ["2003", "2004"])
        jobs_text = jobs.read_text(encoding="utf-8")
        self.assertIn("chain stopped: repeat failure", jobs_text)
        self.assertIn("job=2002", jobs_text)
        self.assertIn("next=2003 2004", jobs_text)
        failures = (self.tmp / "repeat.tsv.failures.tsv").read_text(encoding="utf-8")
        self.assertIn("2001\t1\t", failures)
        self.assertIn("2002\t1\t", failures)
        # Only fake scancel ran; no real sbatch/scontrol was invoked.
        self.assertEqual(self._log("sbatch"), [])
        self.assertEqual(self._log("scontrol"), [])

    def test_two_different_failures_do_not_stop_the_chain(self) -> None:
        jobs = self._write_jobs("different", ["3001", "3002", "3003", "3004"])

        self.assertEqual(
            self._run_cell(jobs, "3001", rc=1, msg="ERROR: build failed").returncode, 1
        )
        self.assertEqual(
            self._run_cell(jobs, "3002", rc=1, msg="ERROR: disk full").returncode, 1
        )
        self.assertEqual(self._log("scancel"), [])
        self.assertNotIn("chain stopped: repeat failure", jobs.read_text(encoding="utf-8"))

        # Same reason but a different exit code is also a different signature.
        self.assertEqual(
            self._run_cell(jobs, "3003", rc=2, msg="ERROR: disk full").returncode, 2
        )
        self.assertEqual(self._log("scancel"), [])

        self.assertNotIn("chain stopped: repeat failure", jobs.read_text(encoding="utf-8"))

    def test_two_silent_failures_do_not_count_as_the_same_reason(self) -> None:
        jobs = self._write_jobs("silent", ["3501", "3502", "3503"])
        self.assertEqual(self._run_cell(jobs, "3501", rc=1, msg="").returncode, 1)
        self.assertEqual(self._run_cell(jobs, "3502", rc=1, msg="").returncode, 1)
        self.assertEqual(self._log("scancel"), [])
        self.assertNotIn("chain stopped: repeat failure", jobs.read_text(encoding="utf-8"))

    def test_success_does_not_stop_and_resets_the_preceding_failure(self) -> None:
        jobs = self._write_jobs("success", ["4001", "4002", "4003", "4004"])

        ok = self._run_cell(jobs, "4001", success=True)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertFalse((self.tmp / "success.tsv.failures.tsv").exists())
        self.assertEqual(self._log("scancel"), [])

        self.assertEqual(
            self._run_cell(jobs, "4002", rc=1, msg="ERROR: build failed").returncode, 1
        )
        self.assertEqual(self._run_cell(jobs, "4003", success=True).returncode, 0)
        self.assertEqual(
            self._run_cell(jobs, "4004", rc=1, msg="ERROR: build failed").returncode, 1
        )
        self.assertEqual(self._log("scancel"), [])
        self.assertNotIn("chain stopped: repeat failure", jobs.read_text(encoding="utf-8"))


class Evo2ChainSubmitWiringTest(unittest.TestCase):
    """Offline checks that evo2 submit scripts reject bad jobs.tsv paths and export the chain env."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="evo2-chain-wiring-test-")
        self.addCleanup(self._tmp.cleanup)
        self.tmp = pathlib.Path(self._tmp.name)
        self.bin_dir = self.tmp / "bin"
        self.bin_dir.mkdir()
        self.calls_log = self.tmp / "sbatch.calls"
        counter = self.bin_dir / "sbatch.counter"
        sbatch = self.bin_dir / "sbatch"
        sbatch.write_text(
            textwrap.dedent(
                f"""\
                #!{sys.executable}
                import pathlib, sys
                args = sys.argv[1:]
                with pathlib.Path({str(self.calls_log)!r}).open("a", encoding="utf-8") as fh:
                    fh.write(" ".join(args) + "\\n")
                if "--test-only" in args:
                    print("sbatch: test-only ok")
                    raise SystemExit(0)
                cpath = pathlib.Path({str(counter)!r})
                jid = int(cpath.read_text()) if cpath.exists() else 5000
                cpath.write_text(str(jid + 1))
                print(f"{{jid}};cluster")
                """
            ),
            encoding="utf-8",
        )
        sbatch.chmod(0o755)
        self.harness = self.tmp / "harness"
        (self.harness / "scripts" / "evo2").mkdir(parents=True)
        for name in ("gevd.sbatch", "p239_2_gevd.sbatch", "p281_438.sbatch"):
            (self.harness / "scripts" / "evo2" / name).write_text(
                "#!/usr/bin/env bash\n", encoding="utf-8"
            )

    def _calls(self) -> list[str]:
        if not self.calls_log.exists():
            return []
        return [
            ln for ln in self.calls_log.read_text(encoding="utf-8").splitlines() if ln
        ]

    def _reset_calls(self) -> None:
        self.calls_log.unlink(missing_ok=True)
        (self.bin_dir / "sbatch.counter").unlink(missing_ok=True)

    def _run(self, script: str, args: list[str], extra_env: dict[str, str] | None = None):
        env = dict(os.environ)
        env["PATH"] = f"{self.bin_dir}{os.pathsep}{env.get('PATH', '')}"
        env["SBATCH_BIN"] = str(self.bin_dir / "sbatch")
        env["EVO2_PYTHON"] = sys.executable
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            ["bash", str(EVO2 / script), *args],
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )

    def _invocations(self, work_dir: pathlib.Path):
        return (
            (
                "submit_gevd.sh",
                ["--probe", "p301.1", "--work-dir", str(work_dir),
                 "--harness-dir", str(self.harness)],
                {},
            ),
            (
                "submit_p239_2_gevd.sh",
                ["--work-dir", str(work_dir), "--harness-dir", str(self.harness)],
                {},
            ),
            (
                "submit_p281_438.sh",
                ["--mode", "pilot", "--work-dir", str(work_dir),
                 "--harness-dir", str(self.harness), "--pin", "a" * 40],
                {},
            ),
            (
                "submit_gemm_nano_gate_438.sh",
                ["--work-dir", str(work_dir), "--partition-time-limit", "00:30:00",
                 "--all", "--allow-batch", "--dry-run"],
                {"NANO438_SKIP_TOOLKIT_CHECK": "1"},
            ),
            (
                "submit_qr_rebaseline_82.sh",
                ["--work-dir", str(work_dir), "--partition-time-limit", "00:30:00",
                 "--all", "--allow-batch", "--dry-run"],
                {"QR82_SKIP_TOOLKIT_CHECK": "1"},
            ),
            (
                "submit_svd_thin_271.sh",
                ["--work-dir", str(work_dir), "--partition-time-limit", "00:30:00",
                 "--all", "--allow-batch", "--dry-run"],
                {},
            ),
        )

    def test_export_fragment_rejects_comma_and_whitespace(self) -> None:
        for bad in ("/tmp/a,b/jobs.tsv", "/tmp/a b/jobs.tsv", "/tmp/a\tb/jobs.tsv"):
            with self.subTest(path=bad):
                proc = subprocess.run(
                    ["bash", "-c", 'source "$1"; evo2_chain_export_fragment "$2"',
                     "_", str(GUARD_COMMON), bad],
                    text=True,
                    capture_output=True,
                    check=False,
                )
                self.assertEqual(proc.returncode, 2)
                self.assertEqual(proc.stdout, "")
                self.assertIn("must not contain commas or whitespace", proc.stderr)
        good = "/tmp/work/jobs.tsv"
        proc = subprocess.run(
            ["bash", "-c", 'source "$1"; evo2_chain_export_fragment "$2"',
             "_", str(GUARD_COMMON), good],
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout, f"EVO2_CHAIN_JOBS_TSV={good}")

    def test_submit_scripts_reject_bad_jobs_tsv_path_before_sbatch(self) -> None:
        for bad_name in ("bad,work", "bad work"):
            for script, args, extra_env in self._invocations(self.tmp / bad_name):
                with self.subTest(script=script, bad=bad_name):
                    self._reset_calls()
                    proc = self._run(script, args, extra_env)
                    self.assertEqual(proc.returncode, 2, proc.stdout + proc.stderr)
                    self.assertIn("must not contain commas or whitespace", proc.stderr)
                    self.assertEqual(self._calls(), [])

    def test_submit_scripts_export_chain_jobs_tsv(self) -> None:
        for script, args, extra_env in self._invocations(self.tmp / "work"):
            with self.subTest(script=script):
                self._reset_calls()
                # Replace the shared work dir with a per-script one so ledgers stay separate.
                script_args = [
                    str(self.tmp / script.removesuffix(".sh") / "work")
                    if a == str(self.tmp / "work") else a
                    for a in args
                ]
                work_dir = self.tmp / script.removesuffix(".sh") / "work"
                work_dir.mkdir(parents=True, exist_ok=True)
                proc = self._run(script, script_args, extra_env)
                self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
                calls = self._calls()
                self.assertTrue(calls)
                expected = f"EVO2_CHAIN_JOBS_TSV={work_dir / 'jobs.tsv'}"
                for call in calls:
                    self.assertIn(expected, call)


if __name__ == "__main__":
    unittest.main()

"""Offline tests for the evo2 runtime chain-stop rule (owner instruction 2026-12-29).

Runs a tiny per-cell wrapper that sources scripts/evo2/common.sh with fake
sbatch/scancel/scontrol binaries on PATH: no real Slurm, no evo host, no allocation.
"""
from __future__ import annotations

import os
import pathlib
import subprocess
import tempfile
import textwrap
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
COMMON = ROOT / "scripts" / "evo2" / "common.sh"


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


if __name__ == "__main__":
    unittest.main()

"""Offline tests for scripts/submit/evo2_submit_guard.py and evo2 submit preflight guards.

Uses fixed scontrol fixture output and local fake `sbatch` / `scontrol` shims:
no Slurm daemon, no allocation, and no network access.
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
GUARD = ROOT / "scripts" / "submit" / "evo2_submit_guard.py"
PERF_FIXTURE = ROOT / "tests" / "fixtures" / "scontrol_show_partition_perf.txt"

sys.path.insert(0, str(ROOT / "scripts" / "submit"))
import evo2_submit_guard as guard  # noqa: E402


def _write_fake_scontrol(bin_dir: pathlib.Path, fixture_text: str) -> pathlib.Path:
    script = bin_dir / "scontrol"
    payload_file = bin_dir / "scontrol_partition_output.txt"
    payload_file.write_text(fixture_text, encoding="utf-8")
    script.write_text(
        textwrap.dedent(
            f"""\
            #!{sys.executable}
            import pathlib, sys
            args = sys.argv[1:]
            if args[:2] == ["show", "partition"] and len(args) == 3:
                sys.stdout.write(pathlib.Path({str(payload_file)!r}).read_text(encoding="utf-8"))
                sys.exit(0)
            sys.stderr.write(f"unexpected scontrol argv: {{args!r}}\\n")
            sys.exit(1)
            """
        ),
        encoding="utf-8",
    )
    script.chmod(0o755)
    return script


def _write_fake_sbatch(bin_dir: pathlib.Path, calls_log: pathlib.Path) -> pathlib.Path:
    script = bin_dir / "sbatch"
    counter = bin_dir / "sbatch_counter"
    script.write_text(
        textwrap.dedent(
            f"""\
            #!{sys.executable}
            import pathlib, sys
            cpath = pathlib.Path({str(counter)!r})
            jid = int(cpath.read_text()) if cpath.exists() else 3000
            cpath.write_text(str(jid + 1))
            with pathlib.Path({str(calls_log)!r}).open("a", encoding="utf-8") as fh:
                fh.write(" ".join(sys.argv[1:]) + "\\n")
            print(str(jid))
            """
        ),
        encoding="utf-8",
    )
    script.chmod(0o755)
    return script


def _write_valid_tsv(path: pathlib.Path) -> pathlib.Path:
    path.write_text(
        "colmat_sha\tcell_id\tstatus\ttime_ms\tfreq_verdict\tguard_ok\n"
        "deadbeef\tcell-1\tok\t1.234\tPASS\tTrue\n",
        encoding="utf-8",
    )
    return path


def _write_valid_csv(path: pathlib.Path) -> pathlib.Path:
    path.write_text(
        "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,status\n"
        "qp3,qp3,f64,f,64,64,,1,colmat,1,0.42,ok\n",
        encoding="utf-8",
    )
    return path


class Evo2SubmitGuardTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="evo2-submit-guard-test-")
        self.addCleanup(self._tmp.cleanup)
        self.tmp = pathlib.Path(self._tmp.name)
        self.bin_dir = self.tmp / "bin"
        self.bin_dir.mkdir()
        self.calls_log = self.tmp / "sbatch.calls"
        self.fake_sbatch = _write_fake_sbatch(self.bin_dir, self.calls_log)
        self.perf_fixture_text = PERF_FIXTURE.read_text(encoding="utf-8")
        self.fake_scontrol = _write_fake_scontrol(self.bin_dir, self.perf_fixture_text)
        self.sbatch_script = self.tmp / "cell.sbatch"
        self.sbatch_script.write_text(
            "#!/usr/bin/env bash\n"
            "#SBATCH -p perf\n"
            "#SBATCH -t 00:30:00\n"
            "echo ok\n",
            encoding="utf-8",
        )

    def _run_guard(self, *args: str, env_override: dict[str, str] | None = None):
        env = dict(os.environ)
        env["PATH"] = f"{self.bin_dir}{os.pathsep}{env.get('PATH', '')}"
        env["SBATCH_BIN"] = str(self.fake_sbatch)
        env["SCONTROL_BIN"] = str(self.fake_scontrol)
        if env_override:
            env.update(env_override)
        return subprocess.run(
            [sys.executable, str(GUARD), *args],
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )

    def _sbatch_calls(self) -> list[str]:
        if not self.calls_log.exists():
            return []
        return [ln for ln in self.calls_log.read_text(encoding="utf-8").splitlines() if ln.strip()]

    def test_refuses_time_above_partition_limit_from_fake_scontrol(self) -> None:
        proc = self._run_guard(
            "sbatch",
            "--",
            "--parsable",
            "--partition=perf",
            "--time=1:00:00",
            str(self.sbatch_script),
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("1:00:00", proc.stderr)
        self.assertIn("00:30:00", proc.stderr)
        self.assertIn("perf", proc.stderr)
        self.assertEqual(self._sbatch_calls(), [])

    def test_refuses_time_above_offline_partition_time_limit_without_slurm(self) -> None:
        proc = self._run_guard(
            "sbatch",
            "--partition-time-limit", "00:30:00",
            "--",
            "--parsable",
            "-p", "perf",
            "-t", "01:00:00",
            str(self.sbatch_script),
            env_override={"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"},
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("01:00:00", proc.stderr)
        self.assertIn("00:30:00", proc.stderr)
        self.assertEqual(self._sbatch_calls(), [])

    def test_allows_time_within_partition_limit_from_fixture_and_offline_override(self) -> None:
        p1 = self._run_guard(
            "sbatch",
            "--scontrol-output", str(PERF_FIXTURE),
            "--",
            "--parsable",
            "-p", "perf",
            "-t", "00:30:00",
            str(self.sbatch_script),
            env_override={"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"},
        )
        self.assertEqual(p1.returncode, 0, p1.stderr)
        self.assertEqual(len(self._sbatch_calls()), 1)

        p2 = self._run_guard(
            "sbatch",
            "--partition-time-limit", "00:30:00",
            "--",
            "--parsable",
            str(self.sbatch_script),
            env_override={"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"},
        )
        self.assertEqual(p2.returncode, 0, p2.stderr)
        self.assertEqual(len(self._sbatch_calls()), 2)

    def test_fails_closed_when_scontrol_absent_and_no_offline_override(self) -> None:
        proc = self._run_guard(
            "check",
            "--partition", "perf",
            "--time", "00:30:00",
            env_override={"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"},
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("--partition-time-limit", proc.stderr)

    def test_unlimited_partition_accepts_bounded_time_and_refuses_unlimited_request(self) -> None:
        unlimited_file = self.tmp / "unlimited.txt"
        unlimited_file.write_text("PartitionName=bench MaxTime=UNLIMITED State=UP\n", encoding="utf-8")
        ok = self._run_guard(
            "check",
            "--partition", "bench",
            "--time", "12:00:00",
            "--scontrol-output", str(unlimited_file),
        )
        self.assertEqual(ok.returncode, 0, ok.stderr)

        bad = self._run_guard(
            "check",
            "--partition", "bench",
            "--time", "UNLIMITED",
            "--scontrol-output", str(unlimited_file),
        )
        self.assertNotEqual(bad.returncode, 0)

    def test_refuses_batch_over_one_job_by_default(self) -> None:
        proc = self._run_guard(
            "check",
            "--partition", "perf",
            "--time", "00:30:00",
            "--partition-time-limit", "00:30:00",
            "--job-count", "2",
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("2", proc.stderr)
        self.assertIn("--after-row", proc.stderr)
        self.assertIn("--allow-batch", proc.stderr)

    def test_second_submission_refused_until_first_row_is_present_and_valid(self) -> None:
        jobs_tsv = self.tmp / "jobs.tsv"

        # 1st submission (1 cell) succeeds and records itself in jobs.tsv.
        first = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-1",
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(len(self._sbatch_calls()), 1)

        # 2nd submission with no --after-row is refused before sbatch.
        second_no_row = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-2",
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertNotEqual(second_no_row.returncode, 0)
        self.assertIn("--after-row", second_no_row.stderr)
        self.assertEqual(len(self._sbatch_calls()), 1)

        # 2nd submission with missing --after-row is refused before sbatch.
        missing_row = self.tmp / "missing.tsv"
        second_missing = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-2",
            "--after-row", str(missing_row),
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertNotEqual(second_missing.returncode, 0)
        self.assertIn("does not exist", second_missing.stderr)
        self.assertEqual(len(self._sbatch_calls()), 1)

        # 2nd submission with invalid rows (empty, header-only, failed status, bad freq_verdict,
        # non-positive timing, failed run.yaml) is refused before sbatch.
        bad_cases: list[tuple[str, str, str]] = [
            ("empty.tsv", "", "empty"),
            ("header_only.tsv", "cell_id\tstatus\ttime_ms\n", "no data rows"),
            ("failed.tsv", "cell_id\tstatus\ttime_ms\ncell-1\tfailed\t1.0\n", "invalid status"),
            ("bad_freq.tsv", "cell_id\tstatus\ttime_ms\tfreq_verdict\ncell-1\tok\t1.0\tFAIL\n", "freq_verdict"),
            ("zero_time.csv", "status,total_ms\nok,0.0\n", "non-positive"),
            ("failed_run.yaml", '{"failed_cells": ["cell-1"], "result_files": ["run0-a.csv"]}\n', "failed_cells"),
        ]
        for fname, content, expected_msg in bad_cases:
            with self.subTest(bad_row=fname):
                p = self.tmp / fname
                p.write_text(content, encoding="utf-8")
                res = self._run_guard(
                    "sbatch",
                    "--jobs-tsv", str(jobs_tsv),
                    "--cell-id", "cell-2",
                    "--after-row", str(p),
                    "--",
                    "--parsable",
                    str(self.sbatch_script),
                )
                self.assertNotEqual(res.returncode, 0)
                self.assertIn(expected_msg, res.stderr)
                self.assertEqual(len(self._sbatch_calls()), 1)

        # 2nd submission with a valid TSV row succeeds!
        good_tsv = _write_valid_tsv(self.tmp / "cell-1.tsv")
        second_ok = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-2",
            "--after-row", str(good_tsv),
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertEqual(second_ok.returncode, 0, second_ok.stderr)
        self.assertEqual(len(self._sbatch_calls()), 2)

        # Valid CSV and valid run.yaml manifests are also accepted.
        run_dir = self.tmp / "run1"
        run_dir.mkdir()
        good_csv = _write_valid_csv(run_dir / "run0-qp3-1t.csv")
        run_yaml = run_dir / "run.yaml"
        run_yaml.write_text(
            '{"result_files": ["run0-qp3-1t.csv"], "threads": {"allocation": {"ok": true}}}\n',
            encoding="utf-8",
        )
        for valid_path in (good_csv, run_yaml):
            with self.subTest(valid_row=valid_path.name):
                res = self._run_guard(
                    "check",
                    "--partition", "perf",
                    "--time", "00:30:00",
                    "--partition-time-limit", "00:30:00",
                    "--jobs-tsv", str(jobs_tsv),
                    "--after-row", str(valid_path),
                )
                self.assertEqual(res.returncode, 0, res.stderr)

    def test_allow_batch_prints_bypassed_rule_and_still_enforces_time_limit(self) -> None:
        ok = self._run_guard(
            "check",
            "--partition", "perf",
            "--time", "00:30:00",
            "--partition-time-limit", "00:30:00",
            "--job-count", "123",
            "--allow-batch",
        )
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("--allow-batch", ok.stderr)
        self.assertIn("one-cell-first", ok.stderr)

        # --allow-batch must NEVER bypass the partition TimeLimit check.
        bad = self._run_guard(
            "check",
            "--partition", "perf",
            "--time", "1:00:00",
            "--partition-time-limit", "00:30:00",
            "--job-count", "123",
            "--allow-batch",
        )
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("1:00:00", bad.stderr)
        self.assertIn("00:30:00", bad.stderr)

    def test_parse_scontrol_partition_timelimit_handles_multiline_and_single_line(self) -> None:
        raw, sec = guard.parse_scontrol_partition_timelimit(self.perf_fixture_text, "perf")
        self.assertEqual(raw, "00:30:00")
        self.assertEqual(sec, 1800)

        one_line = "PartitionName=perf Default=NO MaxTime=00:30:00 State=UP\n"
        raw2, sec2 = guard.parse_scontrol_partition_timelimit(one_line, "perf")
        self.assertEqual(raw2, "00:30:00")
        self.assertEqual(sec2, 1800)

        with self.assertRaises(guard.GuardError):
            guard.parse_scontrol_partition_timelimit(one_line, "bench")


if __name__ == "__main__":
    unittest.main()

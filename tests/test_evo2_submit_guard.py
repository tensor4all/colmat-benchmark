"""Offline tests for scripts/submit/evo2_submit_guard.py and evo2 submit preflight guards.

Uses fixed scontrol fixture output and local fake `sbatch` / `scontrol` shims:
no Slurm daemon, no allocation, and no network access.
"""
from __future__ import annotations

import os
import pathlib
import shutil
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


def _write_valid_tsv(
    path: pathlib.Path,
    *,
    cell_id: str = "cell-1",
    slurm_job_id: str | None = None,
) -> pathlib.Path:
    if slurm_job_id is not None:
        path.write_text(
            "colmat_sha\tcell_id\tslurm_job_id\tstatus\ttime_ms\tfreq_verdict\tguard_ok\n"
            f"deadbeef\t{cell_id}\t{slurm_job_id}\tok\t1.234\tPASS\tTrue\n",
            encoding="utf-8",
        )
    else:
        path.write_text(
            "colmat_sha\tcell_id\tstatus\ttime_ms\tfreq_verdict\tguard_ok\n"
            f"deadbeef\t{cell_id}\tok\t1.234\tPASS\tTrue\n",
            encoding="utf-8",
        )
    return path


def _write_valid_csv(
    path: pathlib.Path,
    *,
    regime: str = "ql-polar-square",
    vendor: str = "mkl",
    threads: str = "1",
) -> pathlib.Path:
    path.write_text(
        "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,status\n"
        f"{regime},qp3,f64,f,64,64,,1,colmat,{threads},0.42,ok\n"
        f"{regime},qp3,f64,f,64,64,,1,lapack-{vendor},{threads},0.45,ok\n",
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

    def test_refuses_conflicting_sbatch_overrides_before_invoking_sbatch(self) -> None:
        for option, override, forwarded in (
            ("--partition", "perf", "other"),
            ("--time", "00:10:00", "01:00:00"),
        ):
            with self.subTest(option=option):
                partition = forwarded if option == "--partition" else "perf"
                walltime = forwarded if option == "--time" else "00:10:00"
                proc = self._run_guard(
                    "sbatch", option, override,
                    "--partition-time-limit", "00:30:00", "--init-campaign",
                    "--", "--test-only", f"--partition={partition}", f"--time={walltime}",
                    str(self.sbatch_script),
                )
                self.assertEqual(self._sbatch_calls(), [])
                self.assertNotEqual(proc.returncode, 0)
                self.assertIn(f"guard {option}", proc.stderr)
                self.assertIn(forwarded, proc.stderr)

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
            "--init-campaign",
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
            "--init-campaign",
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
            "--init-campaign",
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
            "--init-campaign",
        )
        self.assertEqual(ok.returncode, 0, ok.stderr)

        bad = self._run_guard(
            "check",
            "--partition", "bench",
            "--time", "UNLIMITED",
            "--scontrol-output", str(unlimited_file),
            "--init-campaign",
        )
        self.assertNotEqual(bad.returncode, 0)

    def test_refuses_batch_over_one_job_by_default(self) -> None:
        proc = self._run_guard(
            "check",
            "--partition", "perf",
            "--time", "00:30:00",
            "--partition-time-limit", "00:30:00",
            "--init-campaign",
            "--job-count", "2",
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("2", proc.stderr)
        self.assertIn("--allow-batch", proc.stderr)

    def test_second_submission_refused_until_preceding_cell_row_is_present_and_matches(self) -> None:
        jobs_tsv = self.tmp / "jobs.tsv"

        # Missing ledger without --init-campaign is refused (not treated as zero prior jobs).
        uninit = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-1",
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertNotEqual(uninit.returncode, 0)
        self.assertIn("--init-campaign", uninit.stderr)
        self.assertEqual(self._sbatch_calls(), [])

        # 1st submission with explicit --init-campaign succeeds and records cell-1 (job 3000).
        first = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-1",
            "--init-campaign",
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(len(self._sbatch_calls()), 1)

        # Re-passing --init-campaign once the ledger records a prior cell is refused.
        reinit = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-2",
            "--init-campaign",
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertNotEqual(reinit.returncode, 0)
        self.assertIn("refusing --init-campaign", reinit.stderr)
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

        # 2nd submission with invalid rows OR structurally valid rows for the wrong cell/job
        # is refused before sbatch.
        bad_cases: list[tuple[str, str, str]] = [
            ("empty.tsv", "", "empty"),
            ("header_only.tsv", "cell_id\tstatus\ttime_ms\n", "no data rows"),
            ("failed.tsv", "cell_id\tstatus\ttime_ms\ncell-1\tfailed\t1.0\n", "invalid status"),
            ("bad_freq.tsv", "cell_id\tstatus\ttime_ms\tfreq_verdict\ncell-1\tok\t1.0\tFAIL\n", "freq_verdict"),
            ("zero_time.csv", "status,total_ms\nok,0.0\n", "non-positive"),
            ("failed_run.yaml", '{"failed_cells": ["cell-1"], "result_files": ["run0-a.csv"]}\n', "failed_cells"),
            ("wrong_cell.tsv", "colmat_sha\tcell_id\tstatus\ttime_ms\tguard_ok\ndeadbeef\tcell-99\tok\t1.0\tTrue\n", "expected preceding cell 'cell-1'"),
            ("wrong_job.tsv", "colmat_sha\tcell_id\tslurm_job_id\tstatus\ttime_ms\ndeadbeef\tcell-1\t9999\tok\t1.0\n", "expected preceding job_id '3000'"),
            ("blank_job.tsv", "colmat_sha\tcell_id\tslurm_job_id\tstatus\ttime_ms\ndeadbeef\tcell-1\t\tok\t1.0\n", "expected preceding job_id '3000'"),
            ("no_job_col.csv", "cell_id,status,time_ms\ncell-1,ok,1.0\n", "does not identify preceding job_id '3000'"),
            ("no_job_col.tsv", "colmat_sha\tcell_id\tstatus\ttime_ms\ndeadbeef\tcell-1\tok\t1.0\n", "does not identify preceding job_id '3000'"),
            ("no_job_field.jsonl", '{"cell_id": "cell-1", "status": "ok", "time_ms": 1.0}\n', "does not identify preceding job_id '3000'"),
            ("wrong_job_field.jsonl", '{"cell_id": "cell-1", "slurm_job_id": "9999", "status": "ok"}\n', "expected preceding job_id '3000'"),
            ("truncated.tsv", "colmat_sha\tcell_id\tstatus\ttime_ms\ndeadbeef\tcell-1\n", "truncated"),
            ("extra_cols.tsv", "colmat_sha\tcell_id\tstatus\ttime_ms\n\t\t\t\tEXTRA\n", "extra malformed columns"),
            ("unrelated.csv", "regime,row,threads,total_ms,status\nqp3,colmat,1,0.42,ok\n", "no 'cell_id' column"),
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

        # 2nd submission with a valid TSV matching cell-1 (and job 3000) succeeds and records cell-2!
        good_tsv = _write_valid_tsv(self.tmp / "cell-1.tsv", cell_id="cell-1", slurm_job_id="3000")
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

        # 3rd submission reusing cell-1.tsv when preceding cell is now cell-2 is refused!
        stale_cell = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-3",
            "--after-row", str(good_tsv),
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertNotEqual(stale_cell.returncode, 0)
        self.assertIn("expected preceding cell 'cell-2'", stale_cell.stderr)
        self.assertEqual(len(self._sbatch_calls()), 2)

        # Losing jobs.tsv (or an empty 0-byte ledger) after submissions refuses the next
        # single-cell invocation (zero sbatch).
        jobs_tsv.unlink()
        lost_ledger = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-3",
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertNotEqual(lost_ledger.returncode, 0)
        self.assertIn("missing campaign history", lost_ledger.stderr)
        self.assertEqual(len(self._sbatch_calls()), 2)

        jobs_tsv.write_text("", encoding="utf-8")
        empty_ledger = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(jobs_tsv),
            "--cell-id", "cell-3",
            "--",
            "--parsable",
            str(self.sbatch_script),
        )
        self.assertNotEqual(empty_ledger.returncode, 0)
        self.assertIn("missing campaign history", empty_ledger.stderr)
        self.assertEqual(len(self._sbatch_calls()), 2)

        # --test-only through `sbatch` wrapper checks the guard without recording a job in jobs.tsv.
        test_only_ledger = self.tmp / "test_only_jobs.tsv"
        test_only_res = self._run_guard(
            "sbatch",
            "--jobs-tsv", str(test_only_ledger),
            "--cell-id", "cell-1",
            "--init-campaign",
            "--",
            "--test-only",
            str(self.sbatch_script),
        )
        self.assertEqual(test_only_res.returncode, 0, test_only_res.stderr)
        self.assertFalse(test_only_ledger.exists())
        self.assertEqual(len(self._sbatch_calls()), 3)
        self.assertIn("--test-only", self._sbatch_calls()[-1])

    def test_preceding_job_attribution_required_for_csv_and_jsonl(self) -> None:
        ledger = self.tmp / "attr_jobs.tsv"
        ledger.write_text("step\tcell_id\tjob_id\ncell\tcell-1\t3000\n", encoding="utf-8")

        def run_check(row_path: pathlib.Path):
            return self._run_guard(
                "check",
                "--partition", "perf",
                "--time", "00:30:00",
                "--partition-time-limit", "00:30:00",
                "--jobs-tsv", str(ledger),
                "--after-row", str(row_path),
            )

        # (a) CSV row with right cell_id and no job-ID column (and no -j3000 dir) does NOT unlock.
        unattr_csv = self.tmp / "stale_cell1.csv"
        unattr_csv.write_text("cell_id,status,time_ms\ncell-1,ok,1.23\n", encoding="utf-8")
        res_csv_no_job = run_check(unattr_csv)
        self.assertNotEqual(res_csv_no_job.returncode, 0)
        self.assertIn("does not identify preceding job_id '3000'", res_csv_no_job.stderr)

        # (b) JSONL row with right cell_id and no job-ID field (and no -j3000 dir) does NOT unlock.
        unattr_jsonl = self.tmp / "stale_cell1.jsonl"
        unattr_jsonl.write_text('{"cell_id": "cell-1", "status": "ok", "time_ms": 1.23}\n', encoding="utf-8")
        res_jsonl_no_job = run_check(unattr_jsonl)
        self.assertNotEqual(res_jsonl_no_job.returncode, 0)
        self.assertIn("does not identify preceding job_id '3000'", res_jsonl_no_job.stderr)

        # (c) Matching row-level job id in CSV or JSONL (slurm_job_id or job_id) DOES unlock,
        # while a matching -j3000 parent directory alone without row-level job_id is REFUSED.
        ok_csv_slurm = self.tmp / "ok_slurm.csv"
        ok_csv_slurm.write_text("cell_id,slurm_job_id,status,time_ms\ncell-1,3000,ok,1.23\n", encoding="utf-8")
        ok_csv_job = self.tmp / "ok_job.csv"
        ok_csv_job.write_text("cell_id,job_id,status,time_ms\ncell-1,3000,ok,1.23\n", encoding="utf-8")
        ok_jsonl_slurm = self.tmp / "ok_slurm.jsonl"
        ok_jsonl_slurm.write_text('{"cell_id": "cell-1", "slurm_job_id": "3000", "status": "ok"}\n', encoding="utf-8")
        ok_jsonl_job = self.tmp / "ok_job.jsonl"
        ok_jsonl_job.write_text('{"cell_id": "cell-1", "job_id": 3000, "status": "ok"}\n', encoding="utf-8")
        job_dir = self.tmp / "20261224T000000Z-j3000"
        job_dir.mkdir()
        ok_dir_csv = job_dir / "cell-1-with-job.csv"
        ok_dir_csv.write_text("cell_id,job_id,status,time_ms\ncell-1,3000,ok,1.23\n", encoding="utf-8")
        ok_dir_jsonl = job_dir / "cell-1-with-job.jsonl"
        ok_dir_jsonl.write_text('{"cell_id": "cell-1", "job_id": "3000", "status": "ok"}\n', encoding="utf-8")
        for ok_path in (ok_csv_slurm, ok_csv_job, ok_jsonl_slurm, ok_jsonl_job, ok_dir_csv, ok_dir_jsonl):
            with self.subTest(attributed_row=ok_path.name):
                res = run_check(ok_path)
                self.assertEqual(res.returncode, 0, res.stderr)

        no_job_dir_csv = job_dir / "cell-1.csv"
        no_job_dir_csv.write_text("cell_id,status,time_ms\ncell-1,ok,1.23\n", encoding="utf-8")
        no_job_dir_jsonl = job_dir / "cell-1.jsonl"
        no_job_dir_jsonl.write_text('{"cell_id": "cell-1", "status": "ok"}\n', encoding="utf-8")
        for bad_path in (no_job_dir_csv, no_job_dir_jsonl):
            with self.subTest(dir_only_no_row_job=bad_path.name):
                res = run_check(bad_path)
                self.assertNotEqual(res.returncode, 0)
                self.assertIn("does not identify preceding job_id '3000'", res.stderr)

        # Conflicting -j9999 parent directory is refused even when the row carries cell_id / job_id.
        wrong_dir = self.tmp / "20261224T000000Z-j9999"
        wrong_dir.mkdir()
        conflict_csv = wrong_dir / "conflict.csv"
        conflict_csv.write_text("cell_id,slurm_job_id,status,time_ms\ncell-1,3000,ok,1.23\n", encoding="utf-8")
        conflict_jsonl = wrong_dir / "conflict.jsonl"
        conflict_jsonl.write_text('{"cell_id": "cell-1", "slurm_job_id": "3000", "status": "ok"}\n', encoding="utf-8")
        for bad_path in (conflict_csv, conflict_jsonl):
            with self.subTest(conflicting_dir=bad_path.name):
                res = run_check(bad_path)
                self.assertNotEqual(res.returncode, 0)
                self.assertIn("expected preceding job_id '3000'", res.stderr)

    def test_csv_mixed_or_missing_job_id_rows_rejected(self) -> None:
        ledger = self.tmp / "csv_attr_jobs.tsv"
        ledger.write_text("step\tcell_id\tjob_id\ncell\tcell-1\t123\n", encoding="utf-8")
        scontrol_free_env = {"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"}

        def run_check(row_path: pathlib.Path):
            return self._run_guard(
                "check",
                "--partition", "perf",
                "--time", "00:30:00",
                "--partition-time-limit", "00:30:00",
                "--jobs-tsv", str(ledger),
                "--after-row", str(row_path),
                env_override=scontrol_free_env,
            )

        run_dir = self.tmp / "run-j123"
        run_dir.mkdir()
        bad_cases: list[tuple[pathlib.Path, str, str]] = [
            (
                self.tmp / "mixed_jobs.csv",
                "cell_id,job_id,status,time_ms\ncell-1,123,ok,1.0\ncell-1,999,ok,1.1\n",
                "999",
            ),
            (
                self.tmp / "missing_job_row.csv",
                "cell_id,job_id,status,time_ms\ncell-1,123,ok,1.0\ncell-1,,ok,1.1\n",
                "missing",
            ),
            (
                self.tmp / "dual_col_conflict.csv",
                "cell_id,slurm_job_id,job_id,status,time_ms\ncell-1,123,999,ok,1.0\n",
                "999",
            ),
            (
                run_dir / "mixed_jobs_in_j123.csv",
                "cell_id,job_id,status,time_ms\ncell-1,123,ok,1.0\ncell-1,999,ok,1.1\n",
                "999",
            ),
            (
                run_dir / "missing_job_in_j123.csv",
                "cell_id,job_id,status,time_ms\ncell-1,123,ok,1.0\ncell-1,,ok,1.1\n",
                "missing",
            ),
        ]
        for path, content, expected_err in bad_cases:
            with self.subTest(csv_case=path.name):
                path.write_text(content, encoding="utf-8")
                res = run_check(path)
                self.assertNotEqual(res.returncode, 0, f"{path.name} unexpectedly passed")
                self.assertIn(expected_err, res.stderr)
                self.assertIn("expected preceding job_id '123'", res.stderr)

        # Positive control: every matching row for cell-1 carries job 123 (prior cell-0 row allowed).
        good_csv = self.tmp / "all_matching_123.csv"
        good_csv.write_text(
            "cell_id,job_id,status,time_ms\n"
            "cell-0,100,ok,0.9\n"
            "cell-1,123,ok,1.0\n"
            "cell-1,123,ok,1.1\n",
            encoding="utf-8",
        )
        ok = run_check(good_csv)
        self.assertEqual(ok.returncode, 0, ok.stderr)

    def test_jsonl_mixed_or_missing_job_id_rows_rejected(self) -> None:
        ledger = self.tmp / "jsonl_attr_jobs.tsv"
        ledger.write_text("step\tcell_id\tjob_id\ncell\tcell-1\t123\n", encoding="utf-8")
        scontrol_free_env = {"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"}

        def run_check(row_path: pathlib.Path):
            return self._run_guard(
                "check",
                "--partition", "perf",
                "--time", "00:30:00",
                "--partition-time-limit", "00:30:00",
                "--jobs-tsv", str(ledger),
                "--after-row", str(row_path),
                env_override=scontrol_free_env,
            )

        run_dir = self.tmp / "jsonl-j123"
        run_dir.mkdir()
        bad_cases: list[tuple[pathlib.Path, str, str]] = [
            (
                self.tmp / "mixed_jobs.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok"}\n'
                '{"cell_id": "cell-1", "job_id": "999", "status": "ok"}\n',
                "999",
            ),
            (
                self.tmp / "missing_job_key.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok"}\n'
                '{"cell_id": "cell-1", "status": "ok"}\n',
                "missing",
            ),
            (
                self.tmp / "blank_job_val.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok"}\n'
                '{"cell_id": "cell-1", "job_id": "", "status": "ok"}\n',
                "missing",
            ),
            (
                self.tmp / "null_job_val.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok"}\n'
                '{"cell_id": "cell-1", "job_id": null, "status": "ok"}\n',
                "missing",
            ),
            (
                self.tmp / "dual_key_conflict.jsonl",
                '{"cell_id": "cell-1", "slurm_job_id": "123", "job_id": "999", "status": "ok"}\n',
                "999",
            ),
            (
                run_dir / "mixed_in_j123.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok"}\n'
                '{"cell_id": "cell-1", "job_id": "999", "status": "ok"}\n',
                "999",
            ),
            (
                run_dir / "missing_in_j123.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok"}\n'
                '{"cell_id": "cell-1", "status": "ok"}\n',
                "missing",
            ),
        ]
        for path, content, expected_err in bad_cases:
            with self.subTest(jsonl_case=path.name):
                path.write_text(content, encoding="utf-8")
                res = run_check(path)
                self.assertNotEqual(res.returncode, 0, f"{path.name} unexpectedly passed")
                self.assertIn(expected_err, res.stderr)
                self.assertIn("expected preceding job_id '123'", res.stderr)

        # Positive control: every matching record for cell-1 carries job 123 (prior cell-0 allowed).
        good_jsonl = self.tmp / "all_matching_123.jsonl"
        good_jsonl.write_text(
            '{"cell_id": "cell-0", "job_id": "100", "status": "ok"}\n'
            '{"cell_id": "cell-1", "slurm_job_id": "123", "status": "ok"}\n'
            '{"cell_id": "cell-1", "job_id": 123, "status": "ok"}\n',
            encoding="utf-8",
        )
        ok = run_check(good_jsonl)
        self.assertEqual(ok.returncode, 0, ok.stderr)

    def test_jsonl_non_ok_or_invalid_measurement_rows_rejected(self) -> None:
        ledger = self.tmp / "jsonl_ok_jobs.tsv"
        ledger.write_text("step\tcell_id\tjob_id\ncell\tcell-1\t123\n", encoding="utf-8")
        scontrol_free_env = {"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"}

        def run_check(row_path: pathlib.Path):
            return self._run_guard(
                "check",
                "--partition", "perf",
                "--time", "00:30:00",
                "--partition-time-limit", "00:30:00",
                "--jobs-tsv", str(ledger),
                "--after-row", str(row_path),
                env_override=scontrol_free_env,
            )

        bad_cases: list[tuple[pathlib.Path, str, str]] = [
            (
                self.tmp / "skipped_only.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "skipped"}\n',
                "no 'ok' measurement records for preceding cell 'cell-1'",
            ),
            (
                self.tmp / "missing_status.jsonl",
                '{"cell_id": "cell-1", "job_id": "123"}\n',
                "invalid status",
            ),
            (
                self.tmp / "timeout.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "timeout"}\n',
                "invalid status",
            ),
            (
                self.tmp / "pending.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "pending"}\n',
                "invalid status",
            ),
            (
                self.tmp / "refused.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "refused"}\n',
                "invalid status",
            ),
            (
                self.tmp / "negative_time.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok", "time_ms": -1}\n',
                "non-positive/invalid time_ms",
            ),
            (
                self.tmp / "failed_verdict.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok", "time_ms": 1.0, '
                '"freq_verdict": "FAIL", "guard_ok": false}\n',
                "freq_verdict",
            ),
            (
                self.tmp / "guard_failed.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok", "time_ms": 1.0, '
                '"freq_verdict": "PASS", "guard_ok": false}\n',
                "guard_ok",
            ),
        ]
        for path, content, expected_err in bad_cases:
            with self.subTest(jsonl_case=path.name):
                path.write_text(content, encoding="utf-8")
                res = run_check(path)
                self.assertNotEqual(res.returncode, 0, f"{path.name} unexpectedly passed")
                self.assertIn(expected_err, res.stderr)

        good_jsonl = self.tmp / "ok_with_checks.jsonl"
        good_jsonl.write_text(
            '{"cell_id": "cell-1", "job_id": "123", "status": "skipped"}\n'
            '{"cell_id": "cell-1", "job_id": "123", "status": "ok", "time_ms": 1.0, '
            '"freq_verdict": "PASS", "guard_ok": true}\n',
            encoding="utf-8",
        )
        ok = run_check(good_jsonl)
        self.assertEqual(ok.returncode, 0, ok.stderr)

    def test_structured_csv_without_cell_id_rejects_conflicting_or_missing_row_job_id(self) -> None:
        ledger = self.tmp / "structured_job_conflict.tsv"
        ledger.write_text("step\tcell_id\tjob_id\ncell\tql-polar:mkl:1t\t123\n", encoding="utf-8")
        scontrol_free_env = {"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"}

        run_dir = self.tmp / "ql-polar-mkl" / "run-j123"
        run_dir.mkdir(parents=True)

        def run_check(row_path: pathlib.Path):
            return self._run_guard(
                "check",
                "--partition", "perf",
                "--time", "00:30:00",
                "--partition-time-limit", "00:30:00",
                "--jobs-tsv", str(ledger),
                "--after-row", str(row_path),
                env_override=scontrol_free_env,
            )

        bad_cases: list[tuple[str, str, str]] = [
            (
                "run0-ql-polar-only-999.csv",
                "regime,row,threads,total_ms,status,job_id\n"
                "ql-polar-square,lapack-mkl,1,0.45,ok,999\n",
                "999",
            ),
            (
                "run0-ql-polar-slurm-999.csv",
                "regime,row,threads,total_ms,status,slurm_job_id\n"
                "ql-polar-square,lapack-mkl,1,0.45,ok,999\n",
                "999",
            ),
            (
                "run0-ql-polar-mixed-123-999.csv",
                "regime,row,threads,total_ms,status,job_id\n"
                "ql-polar-square,colmat,1,0.42,ok,123\n"
                "ql-polar-square,lapack-mkl,1,0.45,ok,999\n",
                "999",
            ),
            (
                "run0-ql-polar-missing-job.csv",
                "regime,row,threads,total_ms,status,job_id\n"
                "ql-polar-square,colmat,1,0.42,ok,123\n"
                "ql-polar-square,lapack-mkl,1,0.45,ok,\n",
                "missing",
            ),
        ]
        for fname, content, expected_err in bad_cases:
            with self.subTest(structured_csv=fname):
                p = run_dir / fname
                p.write_text(content, encoding="utf-8")
                res = run_check(p)
                self.assertNotEqual(res.returncode, 0, f"{fname} unexpectedly passed")
                self.assertIn(expected_err, res.stderr)
                self.assertIn("expected preceding job_id '123'", res.stderr)

        # Positive control: structured CSV under run-j123 where every row has job_id=123 passes.
        good_csv = run_dir / "run0-ql-polar-all-123.csv"
        good_csv.write_text(
            "regime,row,threads,total_ms,status,job_id\n"
            "ql-polar-square,colmat,1,0.42,ok,123\n"
            "ql-polar-square,lapack-mkl,1,0.45,ok,123\n",
            encoding="utf-8",
        )
        ok = run_check(good_csv)
        self.assertEqual(ok.returncode, 0, ok.stderr)

    def test_run_dir_without_row_job_id_rejected_for_csv_tsv_jsonl(self) -> None:
        ledger = self.tmp / "dir_no_row_job.tsv"
        ledger.write_text("step\tcell_id\tjob_id\ncell\tcell-1\t123\n", encoding="utf-8")
        structured_ledger = self.tmp / "dir_no_row_job_structured.tsv"
        structured_ledger.write_text(
            "step\tcell_id\tjob_id\ncell\tql-polar:mkl:1t\t123\n", encoding="utf-8"
        )
        scontrol_free_env = {"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"}

        def run_check(row_path: pathlib.Path, *, use_ledger: pathlib.Path = ledger):
            return self._run_guard(
                "check",
                "--partition", "perf",
                "--time", "00:30:00",
                "--partition-time-limit", "00:30:00",
                "--jobs-tsv", str(use_ledger),
                "--after-row", str(row_path),
                env_override=scontrol_free_env,
            )

        run_dir = self.tmp / "run-j123"
        run_dir.mkdir()
        no_job_cases: list[tuple[pathlib.Path, str, pathlib.Path]] = [
            (
                run_dir / "no_job.csv",
                "cell_id,status,time_ms\ncell-1,ok,1.0\n",
                ledger,
            ),
            (
                run_dir / "no_job.tsv",
                "cell_id\tstatus\ttime_ms\ncell-1\tok\t1.0\n",
                ledger,
            ),
            (
                run_dir / "no_job.jsonl",
                '{"cell_id": "cell-1", "status": "ok", "time_ms": 1.0}\n',
                ledger,
            ),
        ]
        structured_dir = self.tmp / "ql-polar-mkl" / "run-j123"
        structured_dir.mkdir(parents=True)
        no_job_cases.append(
            (
                structured_dir / "run0-ql-polar-square-1t.csv",
                "regime,row,threads,total_ms,status\n"
                "ql-polar-square,colmat,1,0.42,ok\n"
                "ql-polar-square,lapack-mkl,1,0.45,ok\n",
                structured_ledger,
            )
        )
        for path, content, use_ledger in no_job_cases:
            with self.subTest(no_row_job_under_run_j123=path.name):
                path.write_text(content, encoding="utf-8")
                res = run_check(path, use_ledger=use_ledger)
                self.assertNotEqual(res.returncode, 0, f"{path.name} unexpectedly passed")
                self.assertIn("does not identify preceding job_id '123'", res.stderr)

        # Positive controls: matching row-level job_id=123 under run-j123 passes.
        good_cases: list[tuple[pathlib.Path, str, pathlib.Path]] = [
            (
                run_dir / "with_job.csv",
                "cell_id,job_id,status,time_ms\ncell-1,123,ok,1.0\n",
                ledger,
            ),
            (
                run_dir / "with_job.tsv",
                "cell_id\tslurm_job_id\tstatus\ttime_ms\ncell-1\t123\tok\t1.0\n",
                ledger,
            ),
            (
                run_dir / "with_job.jsonl",
                '{"cell_id": "cell-1", "job_id": "123", "status": "ok", "time_ms": 1.0}\n',
                ledger,
            ),
            (
                structured_dir / "run0-ql-polar-with-job.csv",
                "regime,row,threads,total_ms,status,job_id\n"
                "ql-polar-square,colmat,1,0.42,ok,123\n"
                "ql-polar-square,lapack-mkl,1,0.45,ok,123\n",
                structured_ledger,
            ),
        ]
        for path, content, use_ledger in good_cases:
            with self.subTest(with_row_job_under_run_j123=path.name):
                path.write_text(content, encoding="utf-8")
                res = run_check(path, use_ledger=use_ledger)
                self.assertEqual(res.returncode, 0, res.stderr)

    def test_skipped_rows_attributed_before_filtering_for_csv_and_tsv(self) -> None:
        ledger = self.tmp / "skipped_attr.tsv"
        ledger.write_text("step\tcell_id\tjob_id\ncell\tcell-1\t123\n", encoding="utf-8")
        structured_ledger = self.tmp / "skipped_attr_structured.tsv"
        structured_ledger.write_text(
            "step\tcell_id\tjob_id\ncell\tql-polar:mkl:1t\t123\n", encoding="utf-8"
        )
        scontrol_free_env = {"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"}

        def run_check(row_path: pathlib.Path, *, use_ledger: pathlib.Path = ledger):
            return self._run_guard(
                "check",
                "--partition", "perf",
                "--time", "00:30:00",
                "--partition-time-limit", "00:30:00",
                "--jobs-tsv", str(use_ledger),
                "--after-row", str(row_path),
                env_override=scontrol_free_env,
            )

        structured_dir = self.tmp / "ql-polar-mkl" / "skip-j123"
        structured_dir.mkdir(parents=True)
        bad_cases: list[tuple[pathlib.Path, str, str, str, pathlib.Path]] = [
            (
                self.tmp / "ok_123_skipped_999.csv",
                "cell_id,job_id,status,time_ms\n"
                "cell-1,123,ok,1.0\n"
                "cell-1,999,skipped,\n",
                "999",
                "expected preceding job_id '123'",
                ledger,
            ),
            (
                self.tmp / "ok_123_skipped_999.tsv",
                "cell_id\tjob_id\tstatus\ttime_ms\n"
                "cell-1\t123\tok\t1.0\n"
                "cell-1\t999\tskipped\t\n",
                "999",
                "expected preceding job_id '123'",
                ledger,
            ),
            (
                self.tmp / "ok_123_skipped_blank.csv",
                "cell_id,job_id,status,time_ms\n"
                "cell-1,123,ok,1.0\n"
                "cell-1,,skipped,\n",
                "missing",
                "expected preceding job_id '123'",
                ledger,
            ),
            (
                self.tmp / "ok_123_skipped_blank.tsv",
                "cell_id\tslurm_job_id\tstatus\ttime_ms\n"
                "cell-1\t123\tok\t1.0\n"
                "cell-1\t\tskipped\t\n",
                "missing",
                "expected preceding job_id '123'",
                ledger,
            ),
            (
                self.tmp / "only_skipped_999.csv",
                "cell_id,job_id,status,time_ms\n"
                "cell-1,999,skipped,\n",
                "999",
                "expected preceding job_id '123'",
                ledger,
            ),
            (
                self.tmp / "other_cell_ok_target_skipped.csv",
                "cell_id,job_id,status,time_ms\n"
                "cell-0,100,ok,0.9\n"
                "cell-1,123,skipped,\n",
                "no 'ok' measurement rows",
                "cell-1",
                ledger,
            ),
            (
                structured_dir / "run0-ql-polar-skipped-999.csv",
                "regime,row,threads,total_ms,status,job_id\n"
                "ql-polar-square,colmat,1,0.42,ok,123\n"
                "ql-polar-square,lapack-mkl,1,,skipped,999\n",
                "999",
                "expected preceding job_id '123'",
                structured_ledger,
            ),
        ]
        for path, content, err1, err2, use_ledger in bad_cases:
            with self.subTest(skipped_case=path.name):
                path.write_text(content, encoding="utf-8")
                res = run_check(path, use_ledger=use_ledger)
                self.assertNotEqual(res.returncode, 0, f"{path.name} unexpectedly passed")
                self.assertIn(err1, res.stderr)
                self.assertIn(err2, res.stderr)

        # Positive controls: ok row + skipped row both attributed to job 123 pass.
        good_csv = self.tmp / "ok_and_skipped_123.csv"
        good_csv.write_text(
            "cell_id,job_id,status,time_ms\n"
            "cell-1,123,ok,1.0\n"
            "cell-1,123,skipped,\n",
            encoding="utf-8",
        )
        good_tsv = self.tmp / "ok_and_skipped_123.tsv"
        good_tsv.write_text(
            "cell_id\tslurm_job_id\tstatus\ttime_ms\n"
            "cell-1\t123\tok\t1.0\n"
            "cell-1\t123\tskipped\t\n",
            encoding="utf-8",
        )
        for path in (good_csv, good_tsv):
            with self.subTest(skipped_ok_case=path.name):
                res = run_check(path)
                self.assertEqual(res.returncode, 0, res.stderr)

    def test_structured_after_row_requires_ok_in_matching_regime(self) -> None:
        ledger = self.tmp / "jobs.tsv"
        ledger.write_text(
            "step\tcell_id\tjob_id\ncell\tql-polar:mkl:1t\t123\n", encoding="utf-8"
        )
        for suffix, delim in (("csv", ","), ("tsv", "\t")):
            with self.subTest(suffix=suffix):
                path = self.tmp / f"mixed-regimes.{suffix}"
                path.write_text(
                    "regime,row,threads,total_ms,status,job_id\n"
                    "ql-polar-square,lapack-mkl,1,,skipped,123\n"
                    "other-regime,lapack-mkl,1,0.42,ok,123\n".replace(",", delim),
                    encoding="utf-8",
                )
                res = self._run_guard(
                    "check",
                    "--partition", "perf",
                    "--time", "00:30:00",
                    "--partition-time-limit", "00:30:00",
                    "--jobs-tsv", str(ledger),
                    "--after-row", str(path),
                    env_override={"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"},
                )
                self.assertNotEqual(res.returncode, 0)
                self.assertIn("no 'ok' measurement rows", res.stderr)
                self.assertIn("ql-polar:mkl:1t", res.stderr)

    def test_structured_after_row_rejects_regime_at_wrong_thread_count(self) -> None:
        ledger = self.tmp / "jobs.tsv"
        ledger.write_text(
            "step\tcell_id\tjob_id\ncell\tql-polar:mkl:1t\t123\n", encoding="utf-8"
        )
        path = self.tmp / "mixed-regimes.csv"
        path.write_text(
            "regime,row,threads,total_ms,status,job_id\n"
            "ql-polar-square,lapack-mkl,4,0.4,ok,123\n"
            "other,lapack-mkl,1,0.42,ok,123\n",
            encoding="utf-8",
        )
        res = self._run_guard(
            "check",
            "--partition", "perf",
            "--time", "00:30:00",
            "--partition-time-limit", "00:30:00",
            "--jobs-tsv", str(ledger),
            "--after-row", str(path),
            env_override={"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("no 'ok' measurement rows", res.stderr)
        self.assertIn("ql-polar:mkl:1t", res.stderr)

    def _check_vendor_row(self, name: str, rows: str, *, via_run_yaml: bool):
        """Check rows of job 123 against a ql-polar:mkl:1t ledger, directly or through run.yaml."""
        ledger = self.tmp / "vendor_jobs.tsv"
        ledger.write_text(
            "step\tcell_id\tjob_id\ncell\tql-polar:mkl:1t\t123\n", encoding="utf-8"
        )
        run_dir = self.tmp / name / "20261225T000000Z-j123"
        run_dir.mkdir(parents=True, exist_ok=True)
        path = run_dir / "run0-rows.csv"
        path.write_text("regime,row,threads,total_ms,status,job_id\n" + rows, encoding="utf-8")
        if via_run_yaml:
            path = run_dir / "run.yaml"
            path.write_text(
                '{"suite_id": "colmat-kernels-ql-polar", "vendor": {"name": "mkl"}, '
                '"result_files": ["run0-rows.csv"], "threads": {"counts": [1, 4]}}\n',
                encoding="utf-8",
            )
        return self._run_guard(
            "check",
            "--partition", "perf",
            "--time", "00:30:00",
            "--partition-time-limit", "00:30:00",
            "--jobs-tsv", str(ledger),
            "--after-row", str(path),
            env_override={"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"},
        )

    def test_structured_after_row_rejects_ok_from_other_engine(self) -> None:
        skipped_mkl = "ql-polar-square,lapack-mkl,1,,skipped,123\n"
        cases = {
            "openblas-ok": skipped_mkl + "ql-polar-square,lapack-openblas,1,0.42,ok,123\n",
            "colmat-ok": skipped_mkl + "ql-polar-square,colmat,1,0.42,ok,123\n",
            "mkl-ok-at-wrong-threads": (
                "ql-polar-square,lapack-mkl,4,0.4,ok,123\n"
                "ql-polar-square,lapack-openblas,1,0.42,ok,123\n"
            ),
        }
        for name, rows in cases.items():
            for via_run_yaml in (False, True):
                with self.subTest(case=name, via_run_yaml=via_run_yaml):
                    res = self._check_vendor_row(name, rows, via_run_yaml=via_run_yaml)
                    self.assertEqual(res.returncode, 2, res.stderr)
                    self.assertIn("no 'ok' measurement rows", res.stderr)
                    self.assertIn("ql-polar:mkl:1t", res.stderr)

    def test_structured_after_row_accepts_vendor_ok_and_path_only_regime(self) -> None:
        cases = {
            "mkl-ok": (
                "ql-polar-square,colmat,1,0.40,ok,123\n"
                "ql-polar-square,lapack-mkl,1,0.42,ok,123\n"
            ),
            # The regime does not name the cell; only the `<cell>-<vendor>` directory does.
            "ql-polar-mkl": "linalg-boundary,lapack-mkl,1,0.42,ok,123\n",
        }
        for name, rows in cases.items():
            for via_run_yaml in (False, True):
                with self.subTest(case=name, via_run_yaml=via_run_yaml):
                    res = self._check_vendor_row(name, rows, via_run_yaml=via_run_yaml)
                    self.assertEqual(res.returncode, 0, res.stderr)

    def test_help_documents_verification_commands_and_platform_notes(self) -> None:
        scontrol_free_env = {"PATH": "/nonexistent", "SCONTROL_BIN": "/nonexistent/scontrol"}
        res = self._run_guard("--help", env_override=scontrol_free_env)
        self.assertEqual(res.returncode, 0, res.stderr)
        out = res.stdout
        expected_snippets = (
            "python3 -m venv /tmp/colmat-bench-venv",
            "/tmp/colmat-bench-venv/bin/python -m pip install -r requirements.txt",
            "/tmp/colmat-bench-venv/bin/python -m unittest",
            "tests.test_evo2_submit_guard",
            "tests.test_gemm_nano_gate_438_suite",
            "tests.test_qr_rebaseline_82",
            "tests.test_submit_evo2_new_suite",
            "tests.test_submit_evo2_preflight",
            "tests.test_svd_thin_271_suite",
            "python3 -m unittest",
            "os.sched_getaffinity",
            "scripts/p100/measure.py",
            "realpath -m",
        )
        for snippet in expected_snippets:
            with self.subTest(help_snippet=snippet):
                self.assertIn(snippet, out)

    def test_header_only_ledger_treated_as_empty_history(self) -> None:
        cases = (
            ("header_only", "step\tcell_id\tjob_id\n"),
            ("header_and_comments", "# campaign ledger\nstep\tcell_id\tjob_id\n\n"),
            ("header_and_build_verify_only", "step\tcell_id\tjob_id\nbuild-verify\tbuild-verify\t2999\n"),
        )
        for label, content in cases:
            with self.subTest(ledger_case=label):
                ledger = self.tmp / f"{label}_jobs.tsv"
                ledger.write_text(content, encoding="utf-8")
                self.assertIsNone(guard.read_prior_cell_jobs(ledger))

                before_calls = len(self._sbatch_calls())
                refused = self._run_guard(
                    "sbatch",
                    "--jobs-tsv", str(ledger),
                    "--cell-id", "cell-1",
                    "--",
                    "--parsable",
                    str(self.sbatch_script),
                )
                self.assertNotEqual(refused.returncode, 0)
                self.assertIn("missing campaign history", refused.stderr)
                self.assertIn("--init-campaign", refused.stderr)
                self.assertEqual(len(self._sbatch_calls()), before_calls)

                # Explicit --init-campaign permits the first cell, same as a missing ledger.
                allowed = self._run_guard(
                    "sbatch",
                    "--jobs-tsv", str(ledger),
                    "--cell-id", "cell-1",
                    "--init-campaign",
                    "--",
                    "--parsable",
                    str(self.sbatch_script),
                )
                self.assertEqual(allowed.returncode, 0, allowed.stderr)
                self.assertEqual(len(self._sbatch_calls()), before_calls + 1)

    def test_structured_cell_matching_for_csv_and_run_yaml(self) -> None:
        ledger = self.tmp / "suite_jobs.tsv"
        ledger.write_text("step\tcell_id\tjob_id\ncell\tql-polar:mkl:1t\t101\n", encoding="utf-8")

        run_dir = self.tmp / "ql-polar-mkl" / "20261224T000000Z-j101"
        run_dir.mkdir(parents=True)
        run_csv = _write_valid_csv(
            run_dir / "run0-ql-polar-square-1t.csv",
            regime="ql-polar-square", vendor="mkl", threads="1",
        )
        good_direct_csv = run_dir / "run0-ql-polar-square-1t-attributed.csv"
        good_direct_csv.write_text(
            "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,status,job_id\n"
            "ql-polar-square,qp3,f64,f,64,64,,1,colmat,1,0.42,ok,101\n"
            "ql-polar-square,qp3,f64,f,64,64,,1,lapack-mkl,1,0.45,ok,101\n",
            encoding="utf-8",
        )
        run_yaml = run_dir / "run.yaml"
        run_yaml.write_text(
            '{"suite_id": "colmat-kernels-ql-polar", "vendor": {"name": "mkl"}, '
            '"result_files": ["run0-ql-polar-square-1t.csv"], '
            '"threads": {"counts": [1], "allocation": {"ok": true}}}\n',
            encoding="utf-8",
        )
        for valid_path in (good_direct_csv, run_yaml):
            with self.subTest(valid_row=valid_path.name):
                res = self._run_guard(
                    "check",
                    "--partition", "perf",
                    "--time", "00:30:00",
                    "--partition-time-limit", "00:30:00",
                    "--jobs-tsv", str(ledger),
                    "--after-row", str(valid_path),
                )
                self.assertEqual(res.returncode, 0, res.stderr)

        # Direct CSV without a row-level job_id column is refused even under -j101.
        direct_no_job = self._run_guard(
            "check",
            "--partition", "perf",
            "--time", "00:30:00",
            "--partition-time-limit", "00:30:00",
            "--jobs-tsv", str(ledger),
            "--after-row", str(run_csv),
        )
        self.assertNotEqual(direct_no_job.returncode, 0)
        self.assertIn("does not identify preceding job_id '101'", direct_no_job.stderr)

        # Wrong threads (4t), wrong vendor (openblas), or wrong job_id (-j999) are refused!
        wrong_dir = self.tmp / "ql-polar-openblas" / "20261224T000000Z-j101"
        wrong_dir.mkdir(parents=True)
        wrong_vendor_csv = _write_valid_csv(
            wrong_dir / "run0-ql-polar-square-1t.csv",
            regime="ql-polar-square", vendor="openblas", threads="1",
        )
        wrong_threads_csv = _write_valid_csv(
            run_dir / "run0-ql-polar-square-4t.csv",
            regime="ql-polar-square", vendor="mkl", threads="4",
        )
        wrong_vendor_yaml = wrong_dir / "run.yaml"
        wrong_vendor_yaml.write_text(
            '{"suite_id": "colmat-kernels-ql-polar", "vendor": {"name": "openblas"}, '
            '"result_files": ["run0-ql-polar-square-1t.csv"], '
            '"threads": {"counts": [1], "allocation": {"ok": true}}}\n',
            encoding="utf-8",
        )
        wrong_job_dir = self.tmp / "ql-polar-mkl" / "20261224T000000Z-j999"
        wrong_job_dir.mkdir(parents=True)
        _write_valid_csv(
            wrong_job_dir / "run0-ql-polar-square-1t.csv",
            regime="ql-polar-square", vendor="mkl", threads="1",
        )
        wrong_job_yaml = wrong_job_dir / "run.yaml"
        wrong_job_yaml.write_text(
            '{"suite_id": "colmat-kernels-ql-polar", "vendor": {"name": "mkl"}, '
            '"result_files": ["run0-ql-polar-square-1t.csv"], '
            '"threads": {"counts": [1], "allocation": {"ok": true}}}\n',
            encoding="utf-8",
        )
        unattributed_dir = self.tmp / "ql-polar-mkl" / "smoke"
        unattributed_dir.mkdir(parents=True)
        unattributed_csv = _write_valid_csv(
            unattributed_dir / "run0-ql-polar-square-1t.csv",
            regime="ql-polar-square", vendor="mkl", threads="1",
        )
        unattributed_yaml = unattributed_dir / "run.yaml"
        unattributed_yaml.write_text(
            '{"suite_id": "colmat-kernels-ql-polar", "vendor": {"name": "mkl"}, '
            '"result_files": ["run0-ql-polar-square-1t.csv"], '
            '"threads": {"counts": [1], "allocation": {"ok": true}}}\n',
            encoding="utf-8",
        )
        for bad_path, expected_err in (
            (wrong_vendor_csv, "lapack-mkl"),
            (wrong_threads_csv, "expected '1'"),
            (wrong_vendor_yaml, "expected 'mkl'"),
            (wrong_job_yaml, "expected preceding job_id '101'"),
            (unattributed_csv, "does not identify preceding job_id '101'"),
            (unattributed_yaml, "does not identify preceding job_id '101'"),
        ):
            with self.subTest(bad_row=str(bad_path)):
                res = self._run_guard(
                    "check",
                    "--partition", "perf",
                    "--time", "00:30:00",
                    "--partition-time-limit", "00:30:00",
                    "--jobs-tsv", str(ledger),
                    "--after-row", str(bad_path),
                )
                self.assertNotEqual(res.returncode, 0)
                self.assertIn(expected_err, res.stderr)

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

    def test_preflight_core_partition_limit_check_refuses_over_limit_before_sbatch(self) -> None:
        import preflight_core as core

        profile = {
            "sbatch": {
                "base_args": ["--parsable", "--partition=perf", "--exclusive"],
            },
            "slurm": {
                "scontrol_command": [str(self.fake_scontrol)],
            },
        }
        # Live scontrol fixture check: 01:00:00 > perf MaxTime 00:30:00 -> EXIT_WALLTIME.
        with self.assertRaises(core.PreflightError) as cm:
            core.check_jobs_against_partition_limit(
                profile, ["00:30:00", "01:00:00"], query_live=True
            )
        self.assertEqual(cm.exception.code, core.EXIT_WALLTIME)
        self.assertIn("01:00:00", cm.exception.message)
        self.assertIn("00:30:00", cm.exception.message)
        self.assertIn("perf", cm.exception.message)

        # Offline override works with no scontrol at all.
        offline_profile = {
            "sbatch": {"base_args": ["--parsable", "--partition=perf", "--exclusive"]},
            "slurm": {"scontrol_command": ["/nonexistent/scontrol"]},
        }
        with self.assertRaises(core.PreflightError) as cm2:
            core.check_jobs_against_partition_limit(
                offline_profile, ["01:00:00"], partition_time_limit="00:30:00", query_live=False
            )
        self.assertEqual(cm2.exception.code, core.EXIT_WALLTIME)
        self.assertIn("01:00:00", cm2.exception.message)
        self.assertIn("00:30:00", cm2.exception.message)

        # Within limit passes cleanly.
        core.check_jobs_against_partition_limit(
            offline_profile, ["00:30:00"], partition_time_limit="00:30:00", query_live=False
        )

        # Missing partition in base_args fails closed (EXIT_USAGE).
        no_part_profile = {
            "sbatch": {"base_args": ["--parsable", "--exclusive"]},
            "slurm": {"scontrol_command": [str(self.fake_scontrol)]},
        }
        with self.assertRaises(core.PreflightError) as cm3:
            core.check_jobs_against_partition_limit(
                no_part_profile, ["00:30:00"], partition_time_limit="00:30:00", query_live=False
            )
        self.assertEqual(cm3.exception.code, core.EXIT_USAGE)
        self.assertIn("target partition", cm3.exception.message)

        # No scontrol and no offline limit fails closed (EXIT_WALLTIME).
        no_scontrol_profile = {
            "sbatch": {"base_args": ["--parsable", "--partition=perf", "--exclusive"]},
            "slurm": {"accounting_command": ["/nonexistent/sacct"]},
        }
        with self.assertRaises(core.PreflightError) as cm4:
            core.check_jobs_against_partition_limit(
                no_scontrol_profile, ["00:30:00"], partition_time_limit=None, query_live=True
            )
        self.assertEqual(cm4.exception.code, core.EXIT_WALLTIME)
        self.assertIn("--partition-time-limit", cm4.exception.message)

        # query_live=False without offline limit also fails closed (EXIT_WALLTIME).
        with self.assertRaises(core.PreflightError) as cm5:
            core.check_jobs_against_partition_limit(
                profile, ["00:30:00"], partition_time_limit=None, query_live=False
            )
        self.assertEqual(cm5.exception.code, core.EXIT_WALLTIME)
        self.assertIn("--partition-time-limit", cm5.exception.message)

    def _find_bash4(self) -> str:
        candidates = ["/opt/homebrew/bin/bash", "/usr/local/bin/bash", "/usr/bin/bash", "/bin/bash"]
        for cand in candidates:
            if not pathlib.Path(cand).is_file():
                continue
            ver = subprocess.run(
                [cand, "-c", "echo ${BASH_VERSINFO[0]}"],
                text=True, capture_output=True, check=False,
            )
            if ver.returncode == 0 and ver.stdout.strip().isdigit() and int(ver.stdout.strip()) >= 4:
                return cand
        self.skipTest("Bash 4+ required for per-cell submit_*.sh integration test")

    def _path_without_scontrol(self, scratch_dir: pathlib.Path) -> str:
        base_path = "/usr/bin:/bin"
        if shutil.which("scontrol", path=base_path) is None:
            return base_path
        clean_bin = scratch_dir / "no-scontrol-bin"
        clean_bin.mkdir(exist_ok=True)
        for tool in ("awk", "bash", "cat", "dirname", "env", "mkdir", "python3", "rm", "sed", "sh", "tr"):
            src = shutil.which(tool, path=base_path)
            if src:
                dst = clean_bin / tool
                if not dst.exists():
                    dst.symlink_to(src)
        return str(clean_bin)

    def test_shell_submitters_fail_closed_and_enforce_guard_end_to_end(self) -> None:
        bash_bin = self._find_bash4()
        scripts_spec = (
            (
                "submit_gemm_nano_gate_438.sh",
                "gemm_nano_gate_438.sbatch",
                "gemm_nano_gate_438.py",
                {"NANO438_SKIP_TOOLKIT_CHECK": "1"},
            ),
            (
                "submit_qr_rebaseline_82.sh",
                "qr_rebaseline_82.sbatch",
                "qr_rebaseline_82.py",
                {"QR82_SKIP_TOOLKIT_CHECK": "1"},
            ),
            (
                "submit_svd_thin_271.sh",
                "svd_thin_271.sbatch",
                "svd_thin_271.py",
                {},
            ),
        )
        for submit_name, sbatch_name, py_name, extra_env in scripts_spec:
            with self.subTest(script=submit_name):
                case_dir = self.tmp / submit_name.removesuffix(".sh")
                case_dir.mkdir()
                calls_log = case_dir / "sbatch.calls"
                fake_sbatch = _write_fake_sbatch(case_dir, calls_log)

                def sbatch_calls() -> list[str]:
                    if not calls_log.exists():
                        return []
                    return [
                        ln for ln in calls_log.read_text(encoding="utf-8").splitlines()
                        if ln.strip()
                    ]

                harness = case_dir / "harness"
                (harness / "scripts" / "evo2").mkdir(parents=True)
                (harness / "scripts" / "submit").mkdir(parents=True)
                (harness / "scripts" / "submit" / "evo2_submit_guard.py").symlink_to(GUARD)
                (harness / "scripts" / "evo2" / sbatch_name).symlink_to(
                    ROOT / "scripts" / "evo2" / sbatch_name
                )
                (harness / "scripts" / "evo2" / "submit_guard_common.sh").symlink_to(
                    ROOT / "scripts" / "evo2" / "submit_guard_common.sh"
                )
                (harness / "scripts" / py_name).write_text(
                    "#!/usr/bin/env python3\n"
                    "print('cell_id\\tdesc')\n"
                    "print('cell-1\\tfirst')\n"
                    "print('cell-2\\tsecond')\n"
                    "print('cell-3\\tthird')\n",
                    encoding="utf-8",
                )
                work_dir = case_dir / "campaign-work"
                submit_sh = ROOT / "scripts" / "evo2" / submit_name

                no_scontrol_path = self._path_without_scontrol(case_dir)

                def run_submit(*extra: str, with_scontrol: bool = True):
                    env = dict(os.environ)
                    if with_scontrol:
                        env["PATH"] = f"{self.bin_dir}{os.pathsep}{env.get('PATH', '')}"
                        env["SCONTROL_BIN"] = str(self.fake_scontrol)
                    else:
                        env["PATH"] = no_scontrol_path
                        env.pop("SCONTROL_BIN", None)
                    env["SBATCH_BIN"] = str(fake_sbatch)
                    env.update(extra_env)
                    return subprocess.run(
                        [
                            bash_bin,
                            str(submit_sh),
                            "--harness-dir", str(harness),
                            "--work-dir", str(work_dir),
                            "--python", sys.executable,
                            *extra,
                        ],
                        env=env,
                        text=True,
                        capture_output=True,
                        check=False,
                    )

                # (a) Default --dry-run, --submit, and --init-campaign with missing scontrol and
                #     no offline limit -> FAIL CLOSED with ZERO sbatch calls (including --test-only).
                for extra_flags in (("--dry-run",), ("--submit",), ("--dry-run", "--init-campaign")):
                    res = run_submit(*extra_flags, with_scontrol=False)
                    self.assertNotEqual(res.returncode, 0, f"{submit_name} {extra_flags} passed without scontrol")
                    self.assertIn("--partition-time-limit", res.stderr)
                    self.assertEqual(sbatch_calls(), [])

                # (b) --dry-run with working scontrol but missing jobs.tsv and no --init-campaign ->
                #     FAIL CLOSED with ZERO sbatch calls.
                no_init = run_submit("--dry-run")
                self.assertNotEqual(no_init.returncode, 0)
                self.assertIn("--init-campaign", no_init.stderr)
                self.assertEqual(sbatch_calls(), [])

                # (c) --dry-run --all --init-campaign (3 planned cells, no --allow-batch) ->
                #     FAIL CLOSED with ZERO sbatch calls (real planned-cell count guarded).
                dry_all = run_submit("--dry-run", "--all", "--init-campaign")
                self.assertNotEqual(dry_all.returncode, 0)
                self.assertIn("3", dry_all.stderr)
                self.assertEqual(sbatch_calls(), [])

                # (d) --time above perf TimeLimit (00:30:00) -> FAIL CLOSED with ZERO sbatch calls.
                over = run_submit("--dry-run", "--init-campaign", "--time", "1:00:00")
                self.assertNotEqual(over.returncode, 0)
                self.assertIn("1:00:00", over.stderr)
                self.assertIn("00:30:00", over.stderr)
                self.assertEqual(sbatch_calls(), [])

                # (e) --dry-run --init-campaign -> PASSES, runs sbatch --test-only for build-verify + cell-1 ONLY,
                #     does not create jobs.tsv.
                dry_one = run_submit("--dry-run", "--init-campaign")
                self.assertEqual(dry_one.returncode, 0, dry_one.stdout + dry_one.stderr)
                self.assertEqual(len(sbatch_calls()), 2)
                self.assertTrue(all("--test-only" in c for c in sbatch_calls()))
                self.assertFalse((work_dir / "jobs.tsv").exists())

                # (f) --submit --init-campaign -> submits build-verify + ONLY cell-1, writes jobs.tsv.
                first = run_submit("--submit", "--init-campaign")
                self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
                live_calls_1 = [c for c in sbatch_calls() if "--test-only" not in c]
                self.assertEqual(len(live_calls_1), 2)  # build-verify + cell-1
                self.assertIn("cell-1", live_calls_1[1])
                self.assertNotIn("cell-2", "\n".join(live_calls_1))
                calls_after_first = len(sbatch_calls())

                # (g) Follow-up --dry-run AND --submit without --after-row -> ZERO new sbatch calls.
                for mode_flag in ("--dry-run", "--submit"):
                    res = run_submit(mode_flag)
                    self.assertNotEqual(res.returncode, 0)
                    self.assertIn("--after-row", res.stderr)
                    self.assertEqual(len(sbatch_calls()), calls_after_first)

                # (h) Re-passing --init-campaign once ledger exists -> ZERO new sbatch calls.
                reinit = run_submit("--submit", "--init-campaign")
                self.assertNotEqual(reinit.returncode, 0)
                self.assertIn("refusing --init-campaign", reinit.stderr)
                self.assertEqual(len(sbatch_calls()), calls_after_first)

                # (i) Wrong-cell and unattributed --after-row -> ZERO new sbatch calls.
                cell1_entries = guard.read_prior_cell_jobs(work_dir / "jobs.tsv")
                self.assertIsNotNone(cell1_entries)
                cell1_jid = cell1_entries[-1]["job_id"]
                wrong_row = _write_valid_tsv(
                    case_dir / "cell-99.tsv", cell_id="cell-99", slurm_job_id=cell1_jid
                )
                second_wrong = run_submit("--submit", "--after-row", str(wrong_row))
                self.assertNotEqual(second_wrong.returncode, 0)
                self.assertIn("expected preceding cell 'cell-1'", second_wrong.stderr)
                self.assertEqual(len(sbatch_calls()), calls_after_first)

                unattr_row = _write_valid_tsv(case_dir / "cell-1-no-job.tsv", cell_id="cell-1")
                second_unattr = run_submit("--submit", "--after-row", str(unattr_row))
                self.assertNotEqual(second_unattr.returncode, 0)
                self.assertIn(f"does not identify preceding job_id {cell1_jid!r}", second_unattr.stderr)
                self.assertEqual(len(sbatch_calls()), calls_after_first)

                # (j) Valid --after-row matching cell-1 AND its job_id -> succeeds, reuses build-verify, submits cell-2.
                good_row = _write_valid_tsv(
                    case_dir / "cell-1-ok.tsv", cell_id="cell-1", slurm_job_id=cell1_jid
                )
                second_ok = run_submit("--submit", "--after-row", str(good_row))
                self.assertEqual(second_ok.returncode, 0, second_ok.stdout + second_ok.stderr)
                live_calls_2 = [c for c in sbatch_calls() if "--test-only" not in c]
                self.assertEqual(len(live_calls_2), 3)  # build-verify + cell-1 + cell-2
                self.assertIn("cell-2", live_calls_2[2])
                calls_after_second = len(sbatch_calls())

                # (k) Deleting jobs.tsv (lost ledger) blocks follow-up --dry-run and --submit with ZERO new sbatch calls.
                saved_ledger = (work_dir / "jobs.tsv").read_text(encoding="utf-8")
                (work_dir / "jobs.tsv").unlink()
                for mode_flag in ("--dry-run", "--submit"):
                    lost = run_submit(mode_flag)
                    self.assertNotEqual(lost.returncode, 0)
                    self.assertIn("missing campaign history", lost.stderr)
                    self.assertEqual(len(sbatch_calls()), calls_after_second)
                (work_dir / "jobs.tsv").write_text(saved_ledger, encoding="utf-8")

                # (l) --allow-batch prints bypassed rule and submits remaining cell (cell-3).
                bypass = run_submit("--submit", "--allow-batch")
                self.assertEqual(bypass.returncode, 0, bypass.stdout + bypass.stderr)
                self.assertIn("--allow-batch", bypass.stderr)
                self.assertIn("one-cell-first", bypass.stderr)
                live_calls_3 = [c for c in sbatch_calls() if "--test-only" not in c]
                self.assertEqual(len(live_calls_3), 4)  # build-verify + cell-1 + cell-2 + cell-3
                self.assertIn("cell-3", live_calls_3[3])
                expected_chain = f"EVO2_CHAIN_JOBS_TSV={work_dir / 'jobs.tsv'}"
                for call in sbatch_calls():
                    self.assertIn(expected_chain, call)


if __name__ == "__main__":
    unittest.main()

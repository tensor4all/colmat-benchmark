"""Offline tests for the shared scripts/evo2/{gevd.sbatch,submit_gevd.sh} pair."""
from __future__ import annotations

import hashlib
import os
import pathlib
import subprocess
import sys
import tempfile
import textwrap
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
EVO2 = ROOT / "scripts" / "evo2"
SBATCH = EVO2 / "gevd.sbatch"
SUBMIT = EVO2 / "submit_gevd.sh"
HEADER = [
    "colmat_sha", "cell", "action", "dtype", "n", "threads",
    "block_width", "variant", "sbatch_job_id", "dependency", "script_sha256",
]
P301_CELLS = [
    "f64-n256-t1-w64", "c64-n256-t1-w64",
    "f64-n1024-t1-w64", "c64-n1024-t1-w64",
    "f64-n2048-t1-w64", "c64-n2048-t1-w64",
    "f64-n1024-t1-w32", "c64-n1024-t1-w32",
    "f64-n1024-t1-w128", "c64-n1024-t1-w128",
]
P310_CELLS = [
    "f64-n256-t4-w64", "c64-n256-t4-w64",
    "f64-n1024-t4-w64", "c64-n1024-t4-w64",
    "f64-n2048-t4-w64", "c64-n2048-t4-w64",
    "f64-n256-t8-w64", "c64-n256-t8-w64",
    "f64-n1024-t8-w64", "c64-n1024-t8-w64",
    "f64-n2048-t8-w64", "c64-n2048-t8-w64",
]


def _write_fake_sbatch(bin_dir: pathlib.Path, *, mode: str = "ok") -> pathlib.Path:
    script = bin_dir / "sbatch"
    script.write_text(
        textwrap.dedent(
            f"""\
            #!{sys.executable}
            import pathlib, sys
            args = sys.argv[1:]
            with pathlib.Path({str(bin_dir / 'calls.log')!r}).open("a") as fh:
                fh.write(" ".join(args) + "\\n")
            if "--test-only" in args:
                print("sbatch: test-only ok")
                sys.exit(0)
            if {mode!r} == "fail":
                sys.stderr.write("sbatch: submit failed\\n")
                sys.exit(1)
            if {mode!r} == "empty":
                sys.exit(0)
            counter = pathlib.Path({str(bin_dir / 'counter')!r})
            jid = int(counter.read_text()) if counter.exists() else 5000
            counter.write_text(str(jid + 1))
            print(f"{{jid}};cluster")
            """
        ),
        encoding="utf-8",
    )
    script.chmod(0o755)
    return script


class SharedGevdSubmitTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="gevd-submit-test-")
        self.addCleanup(self._tmp.cleanup)
        self.tmp = pathlib.Path(self._tmp.name)
        self.bin_dir = self.tmp / "bin"
        self.bin_dir.mkdir()
        self.harness = self.tmp / "harness"
        (self.harness / "scripts" / "evo2").mkdir(parents=True)
        (self.harness / "scripts" / "evo2" / "gevd.sbatch").write_text(
            SBATCH.read_text(encoding="utf-8"), encoding="utf-8"
        )
        self.home = self.tmp / "home"
        self.home.mkdir()

    def _run(self, *args: str, mode: str = "ok"):
        _write_fake_sbatch(self.bin_dir, mode=mode)
        env = dict(os.environ)
        env["HOME"] = str(self.home)
        env["PATH"] = f"{self.bin_dir}{os.pathsep}{env.get('PATH', '')}"
        return subprocess.run(
            ["bash", str(SUBMIT), *args],
            env=env,
            text=True,
            capture_output=True,
            check=False,
        )

    def _calls(self) -> list[str]:
        path = self.bin_dir / "calls.log"
        if not path.exists():
            return []
        return path.read_text(encoding="utf-8").splitlines()

    def test_scripts_parse(self) -> None:
        for path in (SBATCH, SUBMIT):
            proc = subprocess.run(["bash", "-n", str(path)], text=True, capture_output=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_p301_1_probe_selects_data_dir_log_names_and_records_script_sha(self) -> None:
        proc = self._run("--probe", "p301.1", "--harness-dir", str(self.harness))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        work_dir = self.home / "work" / "gevd-p301.1"
        jobs = (work_dir / "jobs.tsv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(jobs[0].split("\t"), HEADER)
        rows = [line.split("\t") for line in jobs[1:]]
        self.assertEqual([r[1] for r in rows], ["build", *P301_CELLS])
        expected_sha = hashlib.sha256(SBATCH.read_bytes()).hexdigest()
        for row in rows:
            self.assertEqual(row[10], expected_sha)
        variants = {r[1]: r[7] for r in rows if r[2] == "cell"}
        self.assertEqual(variants["f64-n1024-t1-w64"], "pinned-public-api")
        self.assertEqual(variants["f64-n1024-t1-w32"], "benchmark-mirror")
        self.assertEqual(variants["f64-n1024-t1-w128"], "benchmark-mirror")
        self.assertTrue((work_dir / "logs" / "dry" / "build.log").exists())
        self.assertTrue((work_dir / "logs" / "dry" / "f64-n1024-t1-w32.log").exists())

        live_calls = [c for c in self._calls() if " --test-only " not in f" {c} "]
        self.assertEqual(len(live_calls), 1 + len(P301_CELLS))
        for call in live_calls:
            self.assertIn("--job-name=p301.1-", call)
            self.assertIn("--export=ALL,GEVD_PROBE=p301.1,GEVD_ACTION=", call)
            self.assertIn(f"--chdir={self.harness}", call)
        self.assertIn("--job-name=p301.1-build", live_calls[0])
        self.assertIn("--job-name=p301.1-c64-n1024-t1-w128", live_calls[-1])
        self.assertIn("--dependency=afterany:5000", live_calls[1])
        self.assertIn("--dependency=afterany:5001", live_calls[2])

    def test_p310_2_probe_grid_and_probe_export(self) -> None:
        proc = self._run(
            "--probe", "p310.2", "--work-dir", str(self.tmp / "work310"),
            "--harness-dir", str(self.harness),
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        work_dir = self.tmp / "work310"
        jobs = (work_dir / "jobs.tsv").read_text(encoding="utf-8").splitlines()
        rows = [line.split("\t") for line in jobs[1:]]
        self.assertEqual([r[1] for r in rows], ["build", *P310_CELLS])
        self.assertTrue(all(r[7] == "pinned-public-api" for r in rows[1:]))
        self.assertTrue(all("--export=ALL,GEVD_PROBE=p310.2,GEVD_ACTION=" in c
                            for c in self._calls()))

    def test_sbatch_failure_exits_2_without_appending(self) -> None:
        work_dir = self.tmp / "fail"
        proc = self._run(
            "--probe", "p301.1", "--work-dir", str(work_dir),
            "--harness-dir", str(self.harness), mode="fail",
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("ERROR: sbatch failed for build", proc.stderr)
        jobs = (work_dir / "jobs.tsv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(jobs), 1)

    def test_empty_sbatch_job_id_exits_2_without_appending(self) -> None:
        work_dir = self.tmp / "empty"
        proc = self._run(
            "--probe", "p301.1", "--work-dir", str(work_dir),
            "--harness-dir", str(self.harness), mode="empty",
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("ERROR: sbatch returned no job id for build", proc.stderr)
        jobs = (work_dir / "jobs.tsv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(jobs), 1)

    def test_legacy_jobs_header_is_refused_before_sbatch(self) -> None:
        work_dir = self.tmp / "legacy"
        work_dir.mkdir()
        legacy = "colmat_sha\tcell\taction\tdtype\tn\tthreads\tblock_width\tvariant\tsbatch_job_id\tdependency\n"
        (work_dir / "jobs.tsv").write_text(legacy, encoding="utf-8")
        proc = self._run(
            "--probe", "p301.1", "--work-dir", str(work_dir),
            "--harness-dir", str(self.harness),
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("unexpected header", proc.stderr)
        self.assertEqual((work_dir / "jobs.tsv").read_text(encoding="utf-8"), legacy)
        self.assertEqual(self._calls(), [])

    def test_unknown_probe_is_refused(self) -> None:
        proc = self._run("--probe", "p999.9", "--harness-dir", str(self.harness))
        self.assertEqual(proc.returncode, 2)
        self.assertIn("unknown --probe", proc.stderr)


if __name__ == "__main__":
    unittest.main()

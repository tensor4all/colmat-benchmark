"""Offline tests for scripts/ohtaka/campaign/ (the p3.2 job table and its two Slurm traps).

Everything runs against this repository's own scripts: `--dry-run` prints the exact
`record_run.py` command line of every arm and builds/times/records/submits nothing, so no host,
allocation, Slurm daemon or network is touched here.
"""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN = ROOT / "scripts" / "ohtaka" / "campaign"
SUBMIT = CAMPAIGN / "submit.sh"

# The p3.2 job table (step p3.2, 2026-12-16). One line per arm: suite, vendor, threads.
EXPECTED = {
    "cpu-1": [
        ("faer-kernels-ohtaka-small", "openblas", "1,16,32,64,128"),
        ("faer-kernels-ohtaka-small", "mkl", "1,16,32,64,128"),
        ("faer-kernels-ohtaka-small", "aocl", "1,16,32,64,128"),
        ("faer-kernels-ohtaka-c64", "openblas", "64,128"),
        ("faer-kernels-ohtaka-c64", "mkl", "64,128"),
    ],
    "cpu-2": [
        ("faer-kernels-ohtaka-c64", "aocl", "64,128"),
        ("faer-kernels-ohtaka-large", "mkl", "16,32,64,128"),
    ],
    "fat-1": [
        ("faer-kernels-ohtaka-fat-small", "mkl", "112"),
        ("faer-kernels-ohtaka-fat-c64", "mkl", "112"),
        ("faer-kernels-ohtaka-fat-large", "mkl", "112"),
    ],
    "smoke-1": [
        ("faer-kernels-ohtaka-small", "openblas", "1"),
    ],
    "smoke-2": [
        ("faer-kernels-ohtaka-fat-small", "mkl", "16"),
    ],
}

PROFILE = {"cpu-1": "ohtaka-cpu", "cpu-2": "ohtaka-cpu", "fat-1": "ohtaka-fat",
           "smoke-1": "ohtaka-cpu", "smoke-2": "ohtaka-fat"}
BATCH = ("cpu-1", "cpu-2", "fat-1")

# `record_run.py <profile> <suite> --vendor <arm> --threads <list>`
ARM = re.compile(r"record_run\.py (\S+) (\S+) --vendor (\S+) --threads (\S+)")


def run(args, cwd=ROOT, env=None):
    base = dict(os.environ)
    for name in ("SLURM_JOB_ID", "SLURM_SUBMIT_DIR", "OHK_DRY"):
        base.pop(name, None)
    base.update(env or {})
    return subprocess.run(["bash", *map(str, args)], cwd=str(cwd), env=base,
                          capture_output=True, text=True, timeout=120)


def arms(text):
    """Every `record_run.py` arm a dry run printed, as (profile, suite, vendor, threads)."""
    return ARM.findall(text)


class OhtakaCampaignOfflineTest(unittest.TestCase):
    def test_job_table_is_the_five_queues(self):
        """Each queue's dry run lists exactly its p3.2 arms, in that order, in its own checkout."""
        for queue, expected in EXPECTED.items():
            with self.subTest(queue=queue):
                done = run([CAMPAIGN / f"{queue}.sbatch", "--dry-run"])
                self.assertEqual(0, done.returncode, done.stderr)
                self.assertEqual([(PROFILE[queue], *arm) for arm in expected],
                                 arms(done.stdout))
                # The checkout is per queue: two concurrent jobs must not share the recorder's lock.
                self.assertIn(f"/checkout-{queue}/extern/colmat", done.stdout)

    def test_fat_jobs_are_mkl_only(self):
        """ohtaka-fat is measured against MKL only (#156): no OpenBLAS or AOCL arm in fat-1."""
        vendors = {vendor for _, _, vendor, _ in arms(run([CAMPAIGN / "fat-1.sbatch", "--dry-run"]).stdout)}
        self.assertEqual({"mkl"}, vendors)

    def test_smokes_are_not_evidence(self):
        """A smoke publishes nothing and says out loud that its budget is below the frozen v2 one."""
        for queue in ("smoke-1", "smoke-2"):
            with self.subTest(queue=queue):
                out = run([CAMPAIGN / f"{queue}.sbatch", "--dry-run"]).stdout
                self.assertIn("--reps 1 --prime-ms 50 --no-publish --allow-sub-frozen", out)

    def test_dry_run_touches_nothing(self):
        """--dry-run neither creates the campaign root nor records anything."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "campaign"
            done = run([SUBMIT, "--dry-run", "--root", root])
            self.assertEqual(0, done.returncode, done.stderr)
            self.assertFalse(root.exists(), "--dry-run created the campaign root")

    def test_submit_dry_run_names_every_queue_and_partition(self):
        done = run([SUBMIT, "--dry-run"])
        self.assertEqual(0, done.returncode, done.stderr)
        partitions = {"cpu-1": "F1cpu", "cpu-2": "F1cpu", "fat-1": "F2fat",
                      "smoke-1": "i8cpu", "smoke-2": "i1fat"}
        for queue, partition in partitions.items():
            self.assertIn(f"== queue {queue}: ", done.stdout)
            self.assertIn(f"partition {partition}", done.stdout)
            self.assertIn(f"scripts/ohtaka/campaign/{queue}.sbatch", done.stdout)

    def test_unknown_queue_is_refused(self):
        done = run([SUBMIT, "--queue", "cpu-9", "--dry-run"])
        self.assertEqual(2, done.returncode)
        self.assertIn("unknown queue", done.stderr)

    def test_batch_queue_without_a_judged_smoke_is_refused(self):
        """A batch queue needs --smoke-job (judged with sacct), and the refusal comes before any clone."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "campaign"
            done = run([SUBMIT, "--queue", "cpu-1", "--root", root])
            self.assertEqual(2, done.returncode)
            self.assertIn("--smoke-job", done.stderr)
            self.assertFalse(root.exists(), "a refused submission prepared a checkout first")

    def test_timelimit_raise_is_its_own_command(self):
        """The TimeLimit update names the job and the time only; a Dependency= there was refused (2026-12-15)."""
        done = run([SUBMIT, "--dry-run", "--queue", "cpu-1"])
        self.assertEqual(0, done.returncode, done.stderr)
        updates = [line.strip() for line in done.stdout.splitlines() if "scontrol update" in line]
        self.assertEqual(1, len(updates), updates)
        self.assertIn("TimeLimit=24:00:00", updates[0])
        self.assertNotIn("Dependency", updates[0])

    def test_smoke_verdict_is_read_with_sacct(self):
        """`scontrol show job` is empty for a finished job; the verdict has to come from accounting."""
        done = run([SUBMIT, "--dry-run", "--smoke-job", "3257237", "--smoke-job", "3257238"])
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("sacct -j 3257237,3257238 --format=JobID,State,ExitCode", done.stdout)
        self.assertNotIn("scontrol show job", done.stdout)


if __name__ == "__main__":
    unittest.main()

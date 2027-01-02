"""Offline tests for scripts/submit/submit-evo2 and its shared preflight core.

Every Slurm command (`sbatch`, `sacct`) and the validator hook are local fakes in
a temporary directory.  No Slurm daemon, allocation, network or real measurement
record is touched.
"""
import csv
import json
import os
from pathlib import Path
import shutil
import site
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parents[1]
SUBMIT = ROOT / "scripts" / "submit" / "submit-evo2"
PROFILE_NAME = "evo2-zen5-16c-smt-off"
# The real host profile's base args, so a flag lost there fails these tests.
BASE_ARGS = json.loads((ROOT / "scripts/submit/hosts/evo2.json").read_text())["sbatch"]["base_args"]
# (threads, measured, observer). Observer sets differ per row so a constant cannot pass.
THREAD_ROWS = ((1, "0", "8-15"), (4, "0-3", "12-15"))


def cpu_set(spec):
    cpus = set()
    for part in filter(None, spec.split(",")):
        lo, _, hi = part.partition("-")
        cpus.update(range(int(lo), int(hi or lo) + 1))
    return cpus


def real_thread_rows(*threads):
    profiles = yaml.safe_load((ROOT / "benchmarks/profiles.yaml").read_text())["profiles"]
    rows = next(p for p in profiles
                if isinstance(p, dict) and p.get("name") == PROFILE_NAME)["thread_rows"]
    by_threads = {row["threads"]: row for row in rows}
    return tuple((t, by_threads[t]["measured"], by_threads[t]["observer"]) for t in threads)

SUITE_YAML = """\
schema_version: 1
id: {suite_id}
family_groups:
  gemm: [gemm]
  factor: [lu]
runs:
  - threads: {threads}
    profile_threads:
      evo2-zen5-16c-smt-off: {threads}
    dtypes: [f64, c64]
    order: [c, f]
    engines: [colmat, faer, lapack-openblas, lapack-mkl, lapack-aocl]
    vendor_families:
      openblas: [gemm]
    populations:
      - regime: gemm-small
        groups: [gemm]
        n: ["64x64x64", "32x32x32"]
        batch: [1]
      - regime: linalg-small
        groups: [factor]
        n: ["128", "32"]
        batch: [1]
"""


sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "scripts" / "submit"))
import preflight_core  # noqa: E402
import test_evo2_sbatch as evo2_harness  # noqa: E402

LARGE_DEFAULT = ["linalg-large", "gemm-large", "linalg-boundary"]


def run_cmd(argv, cwd, env=None):
    return subprocess.run(argv, cwd=str(cwd), env=env, text=True, capture_output=True,
                          timeout=60)


class Fixture:
    def __init__(self, testcase, *, history_rows=4, total_ms=1.0,
                 walltime=None, validator_rc=0, sacct_state="COMPLETED", sacct_exit="0:0",
                 thread_rows=THREAD_ROWS):
        self.thread_rows = thread_rows
        self.threads = [row[0] for row in thread_rows]
        self.tmp = tempfile.TemporaryDirectory(prefix="evo2-preflight-test-")
        testcase.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.state = self.root / "state"
        self.state.mkdir()
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.repo = self.root / "repo"
        self._make_repo()
        (self.repo / "work").mkdir()
        self._make_suites()
        self._make_history(history_rows, total_ms)
        self._make_fakes()
        self.profile = self._write_profile(walltime or {})
        self.env = dict(os.environ)
        self.env.update({
            "EVO2_SUBMIT_PROFILE": str(self.profile),
            "PATH": f"{self.bin}{os.pathsep}{os.environ['PATH']}",
            "EVO2_PYTHON": "/ambient/python",
            "TEST_STATE_DIR": str(self.state),
            "TEST_SACCT_STATE": sacct_state,
            "TEST_SACCT_EXIT": sacct_exit,
            "TEST_VALIDATOR_RC": str(validator_rc),
            "TEST_PROFILE": PROFILE_NAME,
            "TEST_SUITE": "colmat-kernels",
        })
        # The git test repo must not inherit a caller's git identity/location overrides.
        for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
            self.env.pop(key, None)

    def _git(self, *args):
        return subprocess.run(["git", "-C", str(self.repo), *args], check=True,
                              text=True, capture_output=True)

    def _make_repo(self):
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", "-b", "main", str(self.repo)], check=True)
        self._git("config", "user.email", "test@example.invalid")
        self._git("config", "user.name", "test")
        (self.repo / "README").write_text("fixture\n")
        self._git("add", "README")
        self._git("commit", "-q", "-m", "fixture")
        good = self._git("rev-parse", "HEAD").stdout.strip()
        url = "https://github.com/example/campaign-toolkit"
        remote = self.root / "remote.git"
        self._git("clone", "-q", "--bare", ".", str(remote))
        self._git("remote", "add", "origin", url)
        self._git("config", f"url.{remote}.insteadOf", url)
        (self.repo / "requirements.txt").write_text(
            f"-e git+{url}@{good}#egg=campaign-toolkit\n")

    def publish_feature_only(self):
        self._git("push", "origin", "HEAD:refs/heads/feature")
        self._git("fetch", "origin", "feature")

    def make_unreachable_head(self):
        (self.repo / "README").write_text("unpushed\n")
        self._git("add", "README")
        self._git("commit", "-q", "-m", "unpushed local commit")

    def _make_suites(self):
        campaign = self.repo / "benchmarks" / "campaign.yaml"
        campaign.parent.mkdir(parents=True, exist_ok=True)
        campaign.write_text(
            "vendor_providers: [openblas, mkl, aocl]\n"
            "engines:\n"
            "  colmat: colmat\n  faer: faer\n  lapack-openblas: openblas\n"
            "  lapack-mkl: mkl\n  lapack-aocl: aocl\n"
        )
        for suite_id in ("colmat-kernels", "colmat-kernels-large"):
            path = self.repo / "benchmarks" / "suites" / f"{suite_id}.yaml"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(SUITE_YAML.format(suite_id=suite_id, threads=self.threads))
        (self.repo / "benchmarks" / "profiles.yaml").write_text(
            "schema_version: 1\nprofiles:\n"
            f"  - name: {PROFILE_NAME}\n"
            "    thread_rows:\n"
            + "".join(f'      - {{threads: {t}, measured: "{m}", observer: "{o}"}}\n'
                      for t, m, o in self.thread_rows)
        )

    def _make_history(self, history_rows, total_ms):
        if history_rows <= 0:
            return
        populations = [
            ("gemm-small", "gemm", ["64x64x64", "32x32x32"]),
            ("linalg-small", "lu", ["128", "32"]),
        ]
        for vendor in ("mkl", "openblas", "aocl"):
            pops = populations[:1] if vendor == "openblas" else populations
            engines = ["colmat", "faer", f"lapack-{vendor}"]
            for suite_id in ("colmat-kernels", "colmat-kernels-large"):
                run_dir = (self.repo / "history" / PROFILE_NAME / suite_id /
                           f"20260101T000000Z-{vendor}")
                run_dir.mkdir(parents=True, exist_ok=True)
                manifest = {
                    "target_profile": PROFILE_NAME,
                    "suite_id": suite_id,
                    "vendor": {"name": vendor},
                    "timestamp": "2026-01-01T00:00:00Z",
                    "timing_policy": {"minimum_untimed_priming_ms": 250, "repetitions": 5},
                    "threads": {"counts": self.threads},
                    "run_spec": {
                        "aa": 3,
                        "engines": engines,
                        "dtypes": ["f64", "c64"],
                        "order": ["c", "f"],
                        "populations": [
                            {"regime": regime, "families": [family],
                             "n": shapes, "batch": [1]}
                            for regime, family, shapes in pops
                        ],
                    },
                    "result_files": ["run0-cells.csv"],
                }
                (run_dir / "run.yaml").write_text(json.dumps(manifest))
                lines = [
                    "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,"
                    "per_item_us,status,note,samples_ms"
                ]
                for regime, family, shapes in pops:
                    for shape in shapes:
                        for dtype in ("f64", "c64"):
                            for order in ("c", "f"):
                                for threads in self.threads:
                                    if family == "gemm":
                                        m, n, k = shape.split("x")
                                    else:
                                        m, n, k = shape, shape, ""
                                    for engine in engines:
                                        lines.append(
                                            f"{regime},{family},{dtype},{order},{m},{n},{k},1,"
                                            f"{engine},{threads},{total_ms},{total_ms * 1000},"
                                            f"\"ok\",,\"[1, 1, 1, 1, 1]\""
                                        )
                (run_dir / "run0-cells.csv").write_text("\n".join(lines) + "\n")

    def _make_fakes(self):
        gh = self.bin / "gh"
        gh.write_text('''#!/bin/sh
[ "$1 $2 $3 $4" = 'api repos/example/campaign-toolkit --jq .default_branch' ] || exit 1
printf 'main\\n'
''')
        gh.chmod(0o755)
        sbatch = self.bin / "fake-sbatch"
        sbatch.write_text(textwrap.dedent(f"""\
            #!{sys.executable}
            import json, os, pathlib, sys
            state = pathlib.Path(os.environ["TEST_STATE_DIR"])
            counter = state / "next_id"
            job_id = int(counter.read_text()) if counter.exists() else 500
            counter.write_text(str(job_id + 1))
            argv = sys.argv[1:]
            cwd = os.getcwd()
            is_smoke = any(a.startswith("--job-name=") and "-smoke-" in a for a in argv)
            with (state / "sbatch_calls.jsonl").open("a") as handle:
                handle.write(json.dumps({{"id": str(job_id), "argv": argv,
                                           "cwd": cwd, "smoke": is_smoke,
                                           "python": os.environ.get("EVO2_PYTHON"),
                                           "estimate": os.environ.get("EVO2_WALLTIME_ESTIMATE"),
                                           "observer_env": os.environ.get(
                                               "EVO2_RECORDER_TASKSET")}}) + "\\n")
            if is_smoke:
                chdir = next(a.split("=", 1)[1] for a in argv if a.startswith("--chdir="))
                profile = os.environ["TEST_PROFILE"]
                suite = os.environ["TEST_SUITE"]
                run_dir = (pathlib.Path(chdir) / "data" / "results" / profile / suite /
                           f"20260101T000000Z-smoke-j{{job_id}}")
                run_dir.mkdir(parents=True, exist_ok=True)
                (run_dir / "run.yaml").write_text("fake smoke manifest\\n")
            elif os.environ.get("TEST_NO_PRODUCTION_ROW") != "1":
                chdir = next(a.split("=", 1)[1] for a in argv if a.startswith("--chdir="))
                profile = os.environ["TEST_PROFILE"]
                script_idx = argv.index("scripts/evo2/run.sbatch")
                cell = argv[script_idx + 1]
                vendor = argv[script_idx + 2]
                suite = {{"small": "colmat-kernels", "large": "colmat-kernels-large"}}.get(
                    cell, os.environ["TEST_SUITE"]
                )
                threads = argv[argv.index("--threads") + 1] if "--threads" in argv else "1"
                run_dir = (pathlib.Path(chdir) / "data" / "results" / profile / suite /
                           f"20260101T000000Z-prod-j{{job_id}}")
                run_dir.mkdir(parents=True, exist_ok=True)
                manifest = {{
                    "target_profile": profile,
                    "suite_id": suite,
                    "vendor": {{"name": vendor}},
                    "threads": {{"counts": [int(threads)]}},
                    "result_files": ["run0-cells.csv"],
                }}
                (run_dir / "run.yaml").write_text(json.dumps(manifest) + "\\n")
                (run_dir / "run0-cells.csv").write_text(
                    "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,"
                    "per_item_us,status,note,samples_ms\\n"
                    f"gemm-small,gemm,f64,c,32,32,32,1,colmat,{{threads}},1.0,1000,ok,,[1]\\n"
                )
            print(str(job_id))
        """))
        sbatch.chmod(0o755)

        sacct = self.bin / "fake-sacct"
        sacct.write_text(textwrap.dedent("""\
            #!{python}
            import os, sys
            args = sys.argv[1:]
            job_id = args[args.index("-j") + 1] if "-j" in args else ""
            state = os.environ.get("TEST_SACCT_STATE", "COMPLETED")
            exitcode = os.environ.get("TEST_SACCT_EXIT", "0:0")
            print(f"{job_id}|{state}|{exitcode}")
        """.replace("{python}", sys.executable)))
        sacct.chmod(0o755)

        scontrol = self.bin / "fake-scontrol-default"
        scontrol.write_text(textwrap.dedent("""\
            #!{python}
            import sys
            args = sys.argv[1:]
            if args[:2] == ["show", "config"]:
                print("AccountingStorageType   = accounting_storage/slurmdbd")
                sys.exit(0)
            if args[:2] == ["show", "partition"] and len(args) == 3:
                print(f"PartitionName={args[2]} MaxTime=12:00:00 State=UP")
                sys.exit(0)
            print(f"unexpected scontrol argv: {args!r}", file=sys.stderr)
            sys.exit(2)
        """.replace("{python}", sys.executable)))
        scontrol.chmod(0o755)

        validator = self.bin / "fake-validator"
        validator.write_text(textwrap.dedent("""\
            #!{python}
            import json, os, pathlib, sys
            state = pathlib.Path(os.environ["TEST_STATE_DIR"])
            with (state / "validator_calls.jsonl").open("a") as handle:
                handle.write(json.dumps({"argv": sys.argv[1:]}) + "\\n")
            rc = int(os.environ.get("TEST_VALIDATOR_RC", "0"))
            if rc:
                print("synthetic validator failure", file=sys.stderr)
            sys.exit(rc)
        """.replace("{python}", sys.executable)))
        validator.chmod(0o755)

        toolkit_ok = self.bin / "fake-python-ok"
        toolkit_ok.write_text(
            "#!/usr/bin/env bash\n"
            "echo \"$*\" >> \"$TEST_STATE_DIR/toolkit_python_calls.log\"\n"
            "echo declared\n"
            "exit 0\n"
        )
        toolkit_ok.chmod(0o755)
        toolkit_fail = self.bin / "fake-python-fail"
        toolkit_fail.write_text(
            "#!/usr/bin/env bash\n"
            "echo \"ModuleNotFoundError: No module named 'campaign_toolkit'\" >&2\n"
            "exit 1\n"
        )
        toolkit_fail.chmod(0o755)
        self.sbatch = sbatch
        self.sacct = sacct
        self.scontrol = scontrol
        self.validator = validator
        self.toolkit_ok = toolkit_ok
        self.toolkit_fail = toolkit_fail

    def _write_profile(self, walltime):
        profile = {
            "name": "test-host",
            "repo_root": "repo",
            "target_profile": PROFILE_NAME,
            "grid": {
                "suites_order": ["colmat-kernels", "colmat-kernels-large"],
                "vendors": ["mkl", "openblas", "aocl"],
                "suites": {
                    "colmat-kernels": {
                        "cell": "small",
                        "file": "benchmarks/suites/colmat-kernels.yaml",
                    },
                    "colmat-kernels-large": {
                        "cell": "large",
                        "file": "benchmarks/suites/colmat-kernels-large.yaml",
                    },
                },
            },
            "library": {
                "pin_checks": [{"name": "harness", "repo": ".", "rev": "HEAD"}],
            },
            "sbatch": {
                "program": [str(self.sbatch)],
                "script": "scripts/evo2/run.sbatch",
                "base_args": BASE_ARGS,
                "allowed_cells": ["small", "large"],
                "job_name_prefix": "colmat-evo2",
                "work_root": "work",
                "checkout_template": "{work_root}/{cell}-{vendor}",
            },
            "slurm": {
                "accounting_command": [str(self.sacct)],
                "accounting_args": [
                    "-j", "{job_id}", "--format=JobID,State,ExitCode", "-P", "-X", "-n",
                ],
                "scontrol_command": [str(self.scontrol)],
                "poll_interval_sec": 0,
                "smoke_timeout_sec": 5,
            },
            "toolkit": {
                "python": [str(self.toolkit_ok)],
            },
            "validator": {
                "command": [sys.executable, str(self.validator), "{record}"],
            },
            "record_dir": {
                "history": "history",
                "job_template": "{checkout}/data/results/{target_profile}/{suite}",
            },
            "walltime": {
                "safety_factor": 2.0,
                "fixed_overhead_sec": 3600,
                "max_sec": 43200,
                "smoke_sec": 3600,
                "round_up_sec": 300,
                "production_timing": {"aa": 3, "reps": 5, "prime_ms": 250},
            },
            "profiles_file": "benchmarks/profiles.yaml",
            "smoke": {"observer_env": "EVO2_RECORDER_TASKSET",
                      "extra_passthrough": ["--no-publish"]},
        }
        profile["walltime"].update(walltime)
        path = self.root / "profile.json"
        path.write_text(json.dumps(profile))
        return path

    def set_observed_hostname(self, hostname, extra_hosts=()):
        """Install an offline sitecustomize hook for the subprocess hostname check."""
        hook = self.root / "host-hook"
        hook.mkdir(exist_ok=True)
        lines = ["import socket", "from campaign_toolkit import hosts as bench_hosts",
                 f"socket.gethostname = lambda: {hostname!r}"]
        for fields in extra_hosts:
            lines.append(f"bench_hosts.HOSTS[{fields['name']!r}] = bench_hosts.Host(**{fields!r})")
        (hook / "sitecustomize.py").write_text("\n".join(lines) + "\n")
        existing = [p for p in self.env.get("PYTHONPATH", "").split(os.pathsep)
                    if p and p != str(hook)]
        self.env["PYTHONPATH"] = os.pathsep.join([str(hook), *existing])

    def create_checkouts(self, *pairs):
        for cell, vendor in pairs:
            (self.repo / "work" / f"{cell}-{vendor}").mkdir(parents=True, exist_ok=True)

    def submit(self, *args):
        return run_cmd([sys.executable, str(SUBMIT), "--dry-run-receipt",
                        str(self.root / "receipt"), *args], self.root, env=self.env)

    def submit_after_dry_run(self, *args):
        dry = self.submit(*args, "--dry-run")
        if dry.returncode or self.sbatch_calls():
            raise AssertionError(f"dry run failed or submitted: {dry.stderr}")
        return self.submit(*args)

    def sbatch_calls(self):
        path = self.state / "sbatch_calls.jsonl"
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]

    def validator_calls(self):
        path = self.state / "validator_calls.jsonl"
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


class SubmitEvo2PreflightTest(unittest.TestCase):
    def test_unreachable_pin_sha_stops_before_sbatch(self):
        fixture = Fixture(self)
        fixture.make_unreachable_head()
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(3, done.returncode, done.stderr)
        self.assertIn("not reachable from the default branch", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())
        self.assertEqual("", done.stdout)

    def test_feature_only_toolkit_pin_is_refused(self):
        fixture = Fixture(self)
        default = fixture._git("rev-parse", "HEAD").stdout.strip()
        fixture.make_unreachable_head()
        fixture.publish_feature_only()
        feature = fixture._git("rev-parse", "refs/remotes/origin/feature").stdout.strip()
        fixture._git("reset", "--hard", default)
        requirements = fixture.repo / "requirements.txt"
        requirements.write_text(requirements.read_text().replace(default, feature))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(3, done.returncode, done.stderr)
        self.assertIn(f"pin={feature} branch=main: not reachable", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_walltime_shortage_prints_split_plan_and_stops_before_sbatch(self):
        fixture = Fixture(
            self,
            total_ms=1000.0,
            walltime={"safety_factor": 1.0, "fixed_overhead_sec": 100,
                      "max_sec": 600, "round_up_sec": 1, "smoke_sec": 100},
        )
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(4, done.returncode, done.stderr)
        plans = [dict(field.split("=", 1) for field in line.split()[1:])
                 for line in done.stdout.splitlines() if line.startswith("split_plan ")]
        # All regimes of a thread row must appear in one numbered split plan.
        for threads in (1, 4):
            mine = [plan for plan in plans if json.loads(plan["keep"])[0].endswith(f"/{threads}T")]
            self.assertEqual([str(i) for i in range(1, len(mine) + 1)],
                             [plan["job"] for plan in mine])
            kept = [json.loads(plan["keep"]) for plan in mine]
            all_kept = [cell for chunk in kept for cell in chunk]
            expected = {f"{regime}/{family}/{shape}/{dtype}/{order}/{threads}T"
                        for regime, family, shapes in (("linalg-small", "lu", ("128", "32")),
                                                       ("gemm-small", "gemm", ("64x64x64", "32x32x32")))
                        for shape in shapes for dtype in ("f64", "c64") for order in ("c", "f")}
            self.assertEqual(expected, set(all_kept))
            self.assertEqual(len(expected), len(all_kept))
            for i, plan in enumerate(mine):
                self.assertLessEqual(plan["walltime"], "00:10:00")
                self.assertEqual([cell for chunk in kept[i + 1:] for cell in chunk],
                                 json.loads(plan["defer"]))
        self.assertEqual([], fixture.sbatch_calls())

    def test_individually_over_limit_cell_refuses_before_sbatch(self):
        fixture = Fixture(self, total_ms=1000.0,
                          walltime={"safety_factor": 1.0, "fixed_overhead_sec": 100,
                                    "max_sec": 101, "round_up_sec": 1})
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(4, done.returncode)
        self.assertIn("colmat-kernels/mkl cell linalg-small/lu/128/f64/c/1T alone requires "
                      "00:02:28, exceeding the partition maximum 00:01:41", done.stderr)
        self.assertNotIn("OVER_MAX", done.stdout + done.stderr)
        self.assertNotIn("split_plan", done.stdout)
        self.assertEqual([], fixture.sbatch_calls())

    def test_missing_records_stops_before_sbatch(self):
        fixture = Fixture(self, history_rows=0)
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(4, done.returncode, done.stderr)
        self.assertIn("cannot estimate walltime", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_missing_required_argument_exits_2_without_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit("--suite", "colmat-kernels")
        self.assertEqual(2, done.returncode, done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

        # A profile job spec with the required `cell` removed fails before sbatch too.
        profile = json.loads(fixture.profile.read_text())
        del profile["grid"]["suites"]["colmat-kernels"]["cell"]
        fixture.profile.write_text(json.dumps(profile))
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(2, done.returncode, done.stderr)
        self.assertIn("missing required 'cell'", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_validator_failure_blocks_production_submission(self):
        fixture = Fixture(self, validator_rc=1)
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(6, done.returncode, done.stderr)
        self.assertIn("smoke job 500", done.stderr)
        self.assertIn("synthetic validator failure", done.stderr)
        calls = fixture.sbatch_calls()
        self.assertEqual(1, len(calls), calls)
        self.assertTrue(calls[0]["smoke"])
        self.assertEqual(1, len(fixture.validator_calls()))
        self.assertNotIn("production_job_id", done.stdout)

    def test_failed_smoke_job_blocks_production_submission(self):
        fixture = Fixture(self, sacct_state="FAILED", sacct_exit="1:0")
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(5, done.returncode, done.stderr)
        self.assertIn("smoke job 500", done.stderr)
        self.assertIn("ended in state 'FAILED'", done.stderr)
        calls = fixture.sbatch_calls()
        self.assertEqual(1, len(calls), calls)
        self.assertTrue(calls[0]["smoke"])
        self.assertEqual([], fixture.validator_calls())
        self.assertNotIn("production_job_id", done.stdout)

    def remove_large_gemm_shape(self, fixture):
        path, = (fixture.repo / "history" / PROFILE_NAME / "colmat-kernels-large").glob(
            "*-mkl/run.yaml")
        manifest = json.loads(path.read_text())
        manifest["run_spec"]["populations"][0]["n"] = ["32x32x32"]
        path.write_text(json.dumps(manifest))
        csv_path = path.with_name("run0-cells.csv")
        csv_path.write_text("".join(line for line in csv_path.read_text().splitlines(True)
                                    if ",64,64,64," not in line))
        return path

    def test_bootstrap_changes_receipt_and_logs_in_both_modes(self):
        fixture = Fixture(self, walltime={"fixed_overhead_sec": 0, "round_up_sec": 1,
                                          "safety_factor": 1})
        fixture.create_checkouts(("large", "mkl"))
        fixture.env["TEST_SUITE"] = "colmat-kernels-large"
        args = ("--suite", "colmat-kernels-large", "--vendor", "mkl")
        receipt = fixture.root / "receipt"
        complete = fixture.submit(*args, "--dry-run")
        self.assertEqual(0, complete.returncode, complete.stderr)
        self.assertNotIn("bootstrap_estimate", complete.stdout)
        complete_receipt = receipt.read_bytes()
        path = self.remove_large_gemm_shape(fixture)
        refused = fixture.submit(*args)
        self.assertNotEqual(0, refused.returncode)
        self.assertEqual([], fixture.sbatch_calls())
        partial = fixture.submit(*args, "--dry-run")
        self.assertEqual(0, partial.returncode, partial.stderr)
        line = (f"bootstrap_estimate suite=colmat-kernels-large vendor=mkl source={path} "
                "imputed=8 of 32 walltime=00:01:41")
        self.assertIn(line, partial.stdout.splitlines())
        self.assertNotEqual(complete_receipt, receipt.read_bytes())
        submitted = fixture.submit(*args)
        self.assertEqual(0, submitted.returncode, submitted.stderr)
        self.assertIn(line, submitted.stdout.splitlines())

    def test_bootstrap_over_limit_refuses_with_split_plan(self):
        fixture = Fixture(self, walltime={"fixed_overhead_sec": 0, "round_up_sec": 1,
                                          "safety_factor": 1, "max_sec": 50})
        fixture.create_checkouts(("large", "mkl"))
        self.remove_large_gemm_shape(fixture)
        done = fixture.submit("--suite", "colmat-kernels-large", "--vendor", "mkl", "--dry-run")
        self.assertEqual(4, done.returncode, done.stderr)
        self.assertIn("split plan printed to stdout", done.stderr)
        self.assertIn("includes bootstrap estimates for", done.stderr)
        self.assertIn("bootstrap_estimate", done.stdout)
        imputed = [int(line.split(" imputed=")[1].split()[0])
                   for line in done.stdout.splitlines() if line.startswith("split_plan ")]
        self.assertEqual(8, sum(imputed))
        self.assertEqual([], fixture.sbatch_calls())

    def test_single_imputed_cell_over_limit_says_it_is_an_estimate(self):
        fixture = Fixture(self, total_ms=1000.0,
                          walltime={"fixed_overhead_sec": 0, "round_up_sec": 1,
                                    "safety_factor": 1, "max_sec": 50})
        fixture.create_checkouts(("large", "mkl"))
        self.remove_large_gemm_shape(fixture)
        # 64x64x64 from 32x32x32 is 8 x 47.25 s = 378 s, so the first imputed cell is too long.
        done = fixture.submit("--suite", "colmat-kernels-large", "--vendor", "mkl",
                              "--regimes", "gemm-small", "--dry-run")
        self.assertEqual(4, done.returncode, done.stderr)
        self.assertIn("(bootstrap estimate, not a measurement of this cell)", done.stderr)

    def test_donor_matches_threads_and_order_before_falling_back(self):
        # (csv seconds per (order, threads) of the 32x32x32 donor) -> imputed seconds at 1T/c.
        for times, expected in (
            # Same threads and order wins over a slower donor elsewhere.
            ({("c", 1): 1000, ("f", 1): 2000, ("c", 4): 3000}, "00:08:00"),
            # No c-order donor at 1T: the other order at the same thread count.
            ({("f", 1): 2000, ("c", 4): 3000}, "00:13:00"),
            # Only a 4T donor: slowed by the thread ratio, 4 times.
            ({("c", 4): 3000}, "01:14:00"),
        ):
            with self.subTest(donors=sorted(times)):
                self.assertEqual(expected, self._imputed_gemm_walltime(times))

    def _imputed_gemm_walltime(self, times):
        """Estimate 64x64x64/f64/c/1T from 32x32x32 donors alone; return the 1T job time."""
        fixture = Fixture(self, history_rows=0, walltime={
            "fixed_overhead_sec": 0, "round_up_sec": 60, "safety_factor": 1})
        fixture.create_checkouts(("small", "mkl"))
        suite = fixture.repo / "benchmarks" / "suites" / "colmat-kernels.yaml"
        suite.write_text(suite.read_text().replace("dtypes: [f64, c64]", "dtypes: [f64]")
                         .replace("order: [c, f]", "order: [c]"))
        run_dir = fixture.repo / "history" / PROFILE_NAME / "colmat-kernels" / "partial"
        run_dir.mkdir(parents=True)
        (run_dir / "run.yaml").write_text(json.dumps({
            "target_profile": PROFILE_NAME, "suite_id": "colmat-kernels",
            "vendor": {"name": "mkl"}, "timestamp": "2026-01-01T00:00:00Z",
            "threads": {"counts": [1, 4]},
            "run_spec": {"aa": 3, "dtypes": ["f64"], "order": ["c", "f"],
                         "engines": ["colmat", "faer", "lapack-mkl"],
                         "populations": [{"regime": "gemm-small", "families": ["gemm"],
                                          "n": ["32x32x32"], "batch": [1]}]},
            "result_files": ["run0-cells.csv"],
        }))
        lines = ["regime,family,dtype,order,m,n,k,row,threads,total_ms,status"]
        for order in ("c", "f"):
            for threads in (1, 4):
                ms = times.get((order, threads))
                lines += [f"gemm-small,gemm,f64,{order},32,32,32,{engine},{threads},{ms or ''},"
                          f"{'ok' if ms else 'skipped'}"
                          for engine in ("colmat", "faer", "lapack-mkl")]
        (run_dir / "run0-cells.csv").write_text("\n".join(lines) + "\n")
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                              "--regimes", "gemm-small", "--dry-run")
        self.assertEqual(0, done.returncode, done.stderr)
        line, = [x for x in done.stdout.splitlines() if " threads=1 " in x]
        return line.rsplit("=", 1)[1]

    def test_all_skipped_donor_group_is_refused_with_the_reason(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("large", "mkl"))
        path = self.remove_large_gemm_shape(fixture)
        csv_path = path.with_name("run0-cells.csv")
        csv_path.write_text("".join(
            line.replace('"ok"', '"skipped"') if line.startswith("gemm-small,") else line
            for line in csv_path.read_text().splitlines(True)))
        done = fixture.submit("--suite", "colmat-kernels-large", "--vendor", "mkl", "--dry-run")
        self.assertEqual(4, done.returncode, done.stderr)
        self.assertIn("skipped rows carry no time", done.stderr)

    def test_bootstrap_refuses_without_same_regime_donor(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("large", "mkl"))
        path = self.remove_large_gemm_shape(fixture)
        manifest = json.loads(path.read_text())
        manifest["run_spec"]["populations"].pop(0)
        path.write_text(json.dumps(manifest))
        done = fixture.submit("--suite", "colmat-kernels-large", "--vendor", "mkl", "--dry-run")
        self.assertEqual(4, done.returncode, done.stderr)
        self.assertIn("no measured donor for ('gemm-small', 'gemm', '32x32x32'", done.stderr)
        self.assertIn("16 affected unit(s) (16 of 32 selected units)", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def add_unrecorded_large_tier(self, fixture):
        """A declared large regime no record has, and a default set that leaves it out."""
        suite = fixture.repo / "benchmarks" / "suites" / "colmat-kernels-large.yaml"
        suite.write_text(suite.read_text() + textwrap.indent(textwrap.dedent("""\
            - regime: gemm-huge
              groups: [gemm]
              n: ["128x128x128"]
              batch: [1]
            """), "      "))
        profile = json.loads(fixture.profile.read_text())
        profile["grid"]["suites"]["colmat-kernels-large"]["default_regimes"] = [
            "gemm-small", "linalg-small"]
        fixture.profile.write_text(json.dumps(profile))

    def test_default_regimes_apply_without_the_flag_and_refusal_stays(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("large", "mkl"))
        fixture.env["TEST_SUITE"] = "colmat-kernels-large"
        self.add_unrecorded_large_tier(fixture)
        args = ("--suite", "colmat-kernels-large", "--vendor", "mkl")

        dry = fixture.submit(*args, "--dry-run")
        self.assertEqual(0, dry.returncode, dry.stderr)
        self.assertIn("default_regimes suite=colmat-kernels-large regimes=gemm-small,linalg-small",
                      dry.stderr)
        self.assertNotIn("gemm-huge", dry.stdout)
        # Naming the same set gives the same receipt, so it submits against that dry run.
        done = fixture.submit(*args, "--regimes", "linalg-small,gemm-small")
        self.assertEqual(0, done.returncode, done.stderr)
        for call in fixture.sbatch_calls()[1:]:
            self.assertEqual("linalg-small,gemm-small",
                             call["argv"][call["argv"].index("--regimes") + 1])

        calls = len(fixture.sbatch_calls())
        refused = fixture.submit(*args, "--regimes", "gemm-huge", "--dry-run")
        self.assertEqual(4, refused.returncode, refused.stderr)
        self.assertIn("no measured donor for ('gemm-huge', 'gemm', '128x128x128'", refused.stderr)
        self.assertIn("8 affected unit(s);", refused.stderr)
        self.assertNotIn("of 8 selected units", refused.stderr)
        self.assertEqual(calls, len(fixture.sbatch_calls()))

    def test_default_regimes_must_be_declared_by_the_suite(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("large", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        meta = profile["grid"]["suites"]["colmat-kernels-large"]
        for bad, message in (("gemm-small", "must be a list"),
                             (["nope"], "declares no regime(s) ['nope']")):
            meta["default_regimes"] = bad
            fixture.profile.write_text(json.dumps(profile))
            done = fixture.submit("--suite", "colmat-kernels-large", "--vendor", "mkl", "--dry-run")
            self.assertEqual(2, done.returncode, done.stderr)
            self.assertIn(message, done.stderr)

    def test_evo2_large_default_leaves_out_only_the_adoption_tiers(self):
        profile = json.loads((ROOT / "scripts/submit/hosts/evo2.json").read_text())
        meta = profile["grid"]["suites"]["colmat-kernels-large"]
        self.assertEqual(LARGE_DEFAULT, meta["default_regimes"])
        suite = yaml.safe_load((ROOT / meta["file"]).read_text())
        declared = [p["regime"] for p in suite["runs"][0]["populations"]]
        self.assertEqual({"linalg-big", "gemm-huge"}, set(declared) - set(LARGE_DEFAULT))

    def test_scaling_work_is_cubic_for_every_shape_form(self):
        for shape, work in (("2048", 2048 ** 3), ("4096x256", 4096 * 256 * 256),
                            ("256x4096", 256 * 4096 * 256), ("2048x16x240", 2048 * 16 * 240)):
            self.assertEqual(work, preflight_core.scaling_work(shape), shape)
        # 1024 -> 4096 is 64 times the work, not the 16 times of an area count.
        self.assertEqual(64 * preflight_core.scaling_work("1024"),
                         preflight_core.scaling_work("4096"))

    def test_bootstrap_estimator_ratios_for_cubic_and_rectangular_doubling(self):
        """Assert estimate_from_records scales linalg-big, linalg-boundary, 2D and GEMM exactly."""
        cases = (
            ("linalg-big", "lu", "2048", "4096", 8.0),
            ("linalg-boundary", "lu", "255", "513", (513 ** 3) / (255 ** 3)),
            ("linalg-rect", "qr", "256x128", "512x256", 8.0),
            ("linalg-rect", "qr", "256x128", "256x256", 4.0),
            ("linalg-rect", "qr", "256x128", "384x192", 3.375),
            ("linalg-rect", "qr", "256x192", "384x256", (384 * 256 * 256) / (256 * 192 * 192)),
            ("gemm-huge", "gemm", "1024x1024x1024", "2048x2048x2048", 8.0),
        )
        for regime, family, donor_shape, target_shape, expected_ratio in cases:
            with self.subTest(regime=regime, donor=donor_shape, target=target_shape):
                with tempfile.TemporaryDirectory(prefix="evo2-ratio-test-") as tmp:
                    root = Path(tmp)
                    run_dir = root / "history" / PROFILE_NAME / "colmat-kernels-large" / "donor"
                    run_dir.mkdir(parents=True)
                    engines = ["colmat", "faer", "lapack-mkl"]
                    (run_dir / "run.yaml").write_text(json.dumps({
                        "target_profile": PROFILE_NAME,
                        "suite_id": "colmat-kernels-large",
                        "vendor": {"name": "mkl"},
                        "timestamp": "2026-01-01T00:00:00Z",
                        "threads": {"counts": [4]},
                        "run_spec": {
                            "aa": 3, "dtypes": ["f64"], "order": ["c"],
                            "engines": engines,
                            "populations": [{"regime": regime, "families": [family],
                                             "n": [donor_shape], "batch": [1]}],
                        },
                        "result_files": ["run0-cells.csv"],
                    }))
                    parts = donor_shape.split("x")
                    if len(parts) == 1:
                        m, n, k = parts[0], parts[0], ""
                    elif len(parts) == 2:
                        m, n, k = parts[0], parts[1], ""
                    else:
                        m, k, n = parts[0], parts[1], parts[2]
                    rows = ["regime,family,dtype,order,m,n,k,row,threads,total_ms,status"]
                    rows += [f"{regime},{family},f64,c,{m},{n},{k},{engine},4,100.0,ok"
                             for engine in engines]
                    (run_dir / "run0-cells.csv").write_text("\n".join(rows) + "\n")
                    profile = {
                        "target_profile": PROFILE_NAME,
                        "record_dir": {"history": "history"},
                        "walltime": {"production_timing": {"aa": 3, "reps": 5, "prime_ms": 250}},
                    }
                    grid = [
                        {"regime": regime, "family": family, "shape": s,
                         "dtype": "f64", "order": "c", "threads": "4"}
                        for s in (donor_shape, target_shape)
                    ]
                    cells, _ = preflight_core.estimate_from_records(
                        profile, root, "colmat-kernels-large", "mkl", grid, engines)
                    by_shape = {c["shape"]: c for c in cells}
                    self.assertFalse(by_shape[donor_shape].get("imputed"))
                    self.assertTrue(by_shape[target_shape].get("imputed"))
                    donor_sec = by_shape[donor_shape]["seconds"]
                    target_sec = by_shape[target_shape]["seconds"]
                    self.assertEqual(donor_sec * expected_ratio, target_sec)
                    self.assertEqual(expected_ratio, target_sec / donor_sec)

    def test_bootstrap_scales_a_square_linalg_donor_by_the_cube(self):
        fixture = Fixture(self, total_ms=1000.0,
                          walltime={"fixed_overhead_sec": 0, "round_up_sec": 1,
                                    "safety_factor": 1})
        fixture.create_checkouts(("large", "mkl"))
        path, = (fixture.repo / "history" / PROFILE_NAME / "colmat-kernels-large").glob(
            "*-mkl/run.yaml")
        manifest = json.loads(path.read_text())
        manifest["run_spec"]["populations"][1]["n"] = ["32"]
        path.write_text(json.dumps(manifest))
        csv_path = path.with_name("run0-cells.csv")
        csv_path.write_text("".join(line for line in csv_path.read_text().splitlines(True)
                                    if ",128,128,," not in line))
        done = fixture.submit("--suite", "colmat-kernels-large", "--vendor", "mkl", "--dry-run")
        self.assertEqual(0, done.returncode, done.stderr)
        # A unit is 3 engines x 3 x (0.25 + 5 x 1.0) = 47.25 s. Per thread row: 12 measured
        # units (567 s) and 4 lu/128 units from lu/32 at (128/32)^3 = 64 times (12096 s).
        self.assertEqual(
            ["03:31:03", "03:31:03"],
            [line.rsplit("=", 1)[1] for line in done.stdout.splitlines()
             if line.startswith("dry_run suite=")])

    def _add_partial_record(self, fixture, name, shapes, status, *, pops=None):
        run_dir = fixture.repo / "history" / PROFILE_NAME / "colmat-kernels" / name
        run_dir.mkdir(parents=True)
        populations = pops or [("linalg-small", "lu", shapes)]
        (run_dir / "run.yaml").write_text(json.dumps({
            "target_profile": PROFILE_NAME, "suite_id": "colmat-kernels",
            "vendor": {"name": "mkl"}, "timestamp": name,
            "threads": {"counts": [1, 4]},
            "run_spec": {"aa": 3, "dtypes": ["f64", "c64"], "order": ["c", "f"],
                         "engines": ["colmat", "faer", "lapack-mkl"],
                         "populations": [
                             {"regime": regime, "families": [family], "n": ns, "batch": [1]}
                             for regime, family, ns in populations
                         ]},
            "result_files": ["run0-cells.csv"],
        }))
        rows = ["regime,family,dtype,order,m,n,k,row,threads,total_ms,status"]
        for regime, family, ns in populations:
            for shape in ns:
                parts = shape.split("x")
                if len(parts) == 3:
                    m, k, n = parts
                else:
                    m, n, k = shape, shape, ""
                rows += [
                    f"{regime},{family},{dtype},{order},{m},{n},{k},{engine},{threads},1.0,{status}"
                    for dtype in ("f64", "c64") for order in ("c", "f")
                    for threads in (1, 4) for engine in ("colmat", "faer", "lapack-mkl")
                ]
        (run_dir / "run0-cells.csv").write_text("\n".join(rows) + "\n")
        return run_dir / "run.yaml"

    def test_partial_records_walk_past_unusable_and_missing_donor_candidates(self):
        # 1. A failed wider record is skipped in favour of the next usable partial record.
        fixture = Fixture(self, history_rows=0)
        fixture.create_checkouts(("small", "mkl"))
        usable = self._add_partial_record(fixture, "20260102-narrow", ["32"], "ok")
        self._add_partial_record(fixture, "20260101-wide", ["32", "128"], "failed")
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                              "--regimes", "linalg-small", "--dry-run")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn(f"bootstrap_estimate suite=colmat-kernels vendor=mkl source={usable}",
                      done.stdout)

        # 2. On a coverage tie (16 missing each), the newer partial lacking a gemm-small donor
        #    is skipped in favour of the older partial that covers both regimes.
        fixture = Fixture(self, history_rows=0)
        fixture.create_checkouts(("small", "mkl"))
        self._add_partial_record(
            fixture, "20260103-linalg-only", [], "ok",
            pops=[("linalg-small", "lu", ["32", "128"])],
        )
        both = self._add_partial_record(
            fixture, "20260102-both-regimes", [], "ok",
            pops=[("linalg-small", "lu", ["32"]), ("gemm-small", "gemm", ["32x32x32"])],
        )
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn(f"bootstrap_estimate suite=colmat-kernels vendor=mkl source={both} "
                      "imputed=16 of 32", done.stdout)

        # 3. Also walk past a strictly wider partial record that lacks a donor (more covered units,
        #    fewer missing units) to a narrower partial that has donors for every missing unit.
        fixture = Fixture(self, history_rows=0)
        fixture.create_checkouts(("small", "mkl"))
        # Add a third linalg shape so linalg-only covers 24/40 (16 missing) while both-regimes
        # covers 16/40 (24 missing).
        suite = fixture.repo / "benchmarks" / "suites" / "colmat-kernels.yaml"
        suite.write_text(suite.read_text().replace('n: ["128", "32"]', 'n: ["256", "128", "32"]'))
        self._add_partial_record(
            fixture, "20260101-wider-no-gemm", [], "ok",
            pops=[("linalg-small", "lu", ["32", "128", "256"])],
        )
        narrower_both = self._add_partial_record(
            fixture, "20260102-narrower-both", [], "ok",
            pops=[("linalg-small", "lu", ["32"]), ("gemm-small", "gemm", ["32x32x32"])],
        )
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn(f"bootstrap_estimate suite=colmat-kernels vendor=mkl source={narrower_both} "
                      "imputed=24 of 40", done.stdout)

        # 4. Fails with EXIT_WALLTIME only when NO partial record can serve as a donor.
        fixture = Fixture(self, history_rows=0)
        fixture.create_checkouts(("small", "mkl"))
        first = self._add_partial_record(
            fixture, "20260103-linalg-a", [], "ok",
            pops=[("linalg-small", "lu", ["32", "128"])],
        )
        self._add_partial_record(
            fixture, "20260102-linalg-b", [], "ok",
            pops=[("linalg-small", "lu", ["32"])],
        )
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(4, done.returncode, done.stderr)
        self.assertIn(str(first), done.stderr)
        self.assertIn("no measured donor for ('gemm-small', 'gemm', '32x32x32'", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_unreadable_csv_falls_back_to_lower_ranked_record_or_exits_4(self):
        # 1. Invalid UTF-8 in the highest-ranked record falls back to a usable lower-ranked record.
        fixture = Fixture(self, history_rows=0)
        fixture.create_checkouts(("small", "mkl"))
        bad_utf8 = self._add_partial_record(fixture, "20260103-bad-utf8", ["32", "128"], "ok")
        bad_utf8.with_name("run0-cells.csv").write_bytes(b"regime,family\n\xff\xfe\x80\n")
        usable = self._add_partial_record(fixture, "20260102-usable", ["32"], "ok")
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                              "--regimes", "linalg-small", "--dry-run")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn(f"bootstrap_estimate suite=colmat-kernels vendor=mkl source={usable}",
                      done.stdout)
        self.assertEqual([], fixture.sbatch_calls())

        # 2. Invalid UTF-8 with no usable lower-ranked record exits 4 with the highest-ranked
        #    candidate's decode failure reason (never an unhandled traceback).
        fixture = Fixture(self, history_rows=0)
        fixture.create_checkouts(("small", "mkl"))
        bad_utf8 = self._add_partial_record(fixture, "20260103-bad-utf8", ["32", "128"], "ok")
        bad_utf8.with_name("run0-cells.csv").write_bytes(b"regime,family\n\xff\xfe\x80\n")
        self._add_partial_record(fixture, "20260102-failed", ["32"], "failed")
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                              "--regimes", "linalg-small", "--dry-run")
        self.assertEqual(4, done.returncode, done.stderr)
        self.assertNotIn("Traceback", done.stderr)
        self.assertIn(str(bad_utf8), done.stderr)
        self.assertIn("cannot read CSV run0-cells.csv", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

        # 3. csv.Error (field exceeding csv.field_size_limit) and OSError during CSV read
        #    are treated as candidate read failures and fall back to a usable record.
        fixture = Fixture(self, history_rows=0)
        bad_csv = self._add_partial_record(fixture, "20260104-bad-csv", ["32", "128"], "ok")
        bad_csv.with_name("run0-cells.csv").write_bytes(
            b"regime,family\n" + b"a" * (csv.field_size_limit() + 1) + b"\n"
        )
        profile = json.loads(fixture.profile.read_text())
        grid = preflight_core.suite_grid(
            fixture.repo, profile["grid"]["suites"]["colmat-kernels"], PROFILE_NAME, "mkl",
        )
        selected = [c for c in grid["candidates"] if c["regime"] == "linalg-small"]
        with self.assertRaises(preflight_core.PreflightError) as raised:
            preflight_core.estimate_from_records(
                profile, fixture.repo, "colmat-kernels", "mkl", selected, grid["engines"],
            )
        self.assertEqual(preflight_core.EXIT_WALLTIME, raised.exception.code)
        self.assertIn(f"{bad_csv}: cannot read CSV run0-cells.csv", raised.exception.message)

        bad_io = self._add_partial_record(fixture, "20260103-io-err", ["32", "128"], "ok")
        bad_io_csv = bad_io.with_name("run0-cells.csv")
        usable = self._add_partial_record(fixture, "20260102-usable", ["32"], "ok")
        real_open = Path.open

        def failing_open(path_self, *args, **kwargs):
            if path_self == bad_io_csv:
                raise PermissionError("simulated permission denied")
            return real_open(path_self, *args, **kwargs)

        with mock.patch.object(Path, "open", failing_open):
            cells, evidence = preflight_core.estimate_from_records(
                profile, fixture.repo, "colmat-kernels", "mkl", selected, grid["engines"],
            )
        self.assertTrue(cells)
        self.assertEqual(str(usable), evidence[0])

    def test_newer_partial_record_falls_back_to_complete_record(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        partial = fixture.repo / "history" / PROFILE_NAME / "colmat-kernels" / "20261231T000000Z-smoke-mkl"
        partial.mkdir(parents=True)
        (partial / "run.yaml").write_text(json.dumps({
            "target_profile": PROFILE_NAME,
            "suite_id": "colmat-kernels",
            "vendor": {"name": "mkl"},
            "timestamp": "2026-12-31T00:00:00Z",
            "threads": {"counts": [4]},
            "timing_policy": {"minimum_untimed_priming_ms": 250, "repetitions": 5},
            "run_spec": {"aa": 3, "dtypes": ["f64"], "order": ["c"],
                         "engines": ["colmat", "faer", "lapack-mkl"],
                         "populations": [{"regime": "linalg-small", "families": ["lu"],
                                          "n": ["32"], "batch": [1]}]},
            "result_files": ["run0-cells.csv"],
        }))
        (partial / "run0-cells.csv").write_text(
            "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,"
            "per_item_us,status,note,samples_ms\n"
            "linalg-small,lu,f64,c,32,32,,1,colmat,4,1.0,1000,\"ok\",,\"[1,1,1,1,1]\"\n"
        )
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual(3, len(fixture.sbatch_calls()))

    def test_record_missing_production_engine_stops_before_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        run_yaml = (fixture.repo / "history" / PROFILE_NAME / "colmat-kernels" /
                    "20260101T000000Z-mkl" / "run.yaml")
        manifest = json.loads(run_yaml.read_text())
        manifest["run_spec"]["engines"] = ["colmat", "lapack-mkl"]
        run_yaml.write_text(json.dumps(manifest))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(4, done.returncode, done.stderr)
        self.assertIn("production engine", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_missing_campaign_toolkit_import_stops_before_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        profile["toolkit"]["python"] = [str(fixture.toolkit_fail)]
        fixture.profile.write_text(json.dumps(profile))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(8, done.returncode, done.stderr)
        self.assertIn("campaign_toolkit", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_missing_campaign_toolkit_import_with_host_profile_is_exit_8(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        profile["host"] = "evo2"
        fixture.profile.write_text(json.dumps(profile))
        sabotage = fixture.root / "no-toolkit"
        (sabotage / "campaign_toolkit").mkdir(parents=True)
        (sabotage / "campaign_toolkit" / "__init__.py").write_text(
            "raise ImportError(\"No module named 'campaign_toolkit'\")\n")
        existing = fixture.env.get("PYTHONPATH", "")
        fixture.env["PYTHONPATH"] = os.pathsep.join(
            [str(sabotage)] + ([existing] if existing else []))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(8, done.returncode, done.stderr)
        self.assertIn("campaign_toolkit", done.stderr)
        self.assertNotIn("Traceback", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_smoke_cell_is_derived_from_grid_and_cli_cell_is_refused(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        refused = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                                 "--cell", "small")
        self.assertEqual(2, refused.returncode, refused.stderr)
        self.assertEqual([], fixture.sbatch_calls())
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(0, done.returncode, done.stderr)
        smoke = fixture.sbatch_calls()[0]
        tail = smoke["argv"][smoke["argv"].index("--") + 1:]
        self.assertEqual(
            ["--layout", "c", "--regimes", "linalg-small", "--families", "lu", "--shapes", "32",
             "--dtypes", "f64", "--threads", "1", "--no-publish"], tail)
        self.assertEqual("8-15", smoke["observer_env"])

    def test_failed_timing_row_stops_before_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        csv_path = (fixture.repo / "history" / PROFILE_NAME / "colmat-kernels" /
                    "20260101T000000Z-mkl" / "run0-cells.csv")
        csv_path.write_text(csv_path.read_text() +
                            "gemm-small,gemm,f64,c,64,64,64,1,colmat,1,1.0,1000,failed,,[1]\n")
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(4, done.returncode, done.stderr)
        self.assertIn("failed", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_ambient_checkout_override_is_refused_before_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        profile["sbatch"]["refuse_env"] = ["EVO2_CHECKOUT"]
        fixture.profile.write_text(json.dumps(profile))
        fixture.env["EVO2_CHECKOUT"] = "/tmp/somewhere-else"
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(2, done.returncode, done.stderr)
        self.assertIn("refusing ambient EVO2_CHECKOUT", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_unreachable_job_checkout_head_stops_before_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        checkout = fixture.repo / "work" / "small-mkl"
        subprocess.run(["git", "init", "-q", "-b", "main", str(checkout)], check=True)
        for args in (("config", "user.email", "test@example.invalid"),
                     ("config", "user.name", "test")):
            subprocess.run(["git", "-C", str(checkout), *args], check=True)
        (checkout / "file").write_text("unpushed\n")
        subprocess.run(["git", "-C", str(checkout), "add", "file"], check=True)
        subprocess.run(["git", "-C", str(checkout), "commit", "-q", "-m", "local"], check=True)
        profile = json.loads(fixture.profile.read_text())
        profile["library"]["job_pin_checks"] = [
            {"name": "job-harness", "repo": "{checkout}", "rev": "HEAD"},
        ]
        fixture.profile.write_text(json.dumps(profile))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(3, done.returncode, done.stderr)
        self.assertIn("job-harness", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_dry_run_never_submits_even_smoke(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("dry_run smoke=", done.stdout)
        self.assertEqual([], fixture.sbatch_calls())

    def test_submit_requires_matching_dry_run_receipt(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"), ("small", "openblas"))
        args = ("--suite", "colmat-kernels", "--vendor")
        missing = fixture.submit(*args, "mkl")
        self.assertEqual(2, missing.returncode, missing.stderr)
        self.assertIn("no matching passing dry-run receipt", missing.stderr)
        dry = fixture.submit(*args, "openblas", "--dry-run")
        self.assertEqual(0, dry.returncode, dry.stderr)
        wrong = fixture.submit(*args, "mkl")
        self.assertEqual(2, wrong.returncode, wrong.stderr)
        self.assertIn("no matching passing dry-run receipt", wrong.stderr)
        dry = fixture.submit(*args, "mkl", "--dry-run")
        self.assertEqual(0, dry.returncode, dry.stderr)
        fixture.env["MKLROOT"] = "/different/mkl"
        changed = fixture.submit(*args, "mkl")
        self.assertEqual(2, changed.returncode, changed.stderr)
        self.assertIn("no matching passing dry-run receipt", changed.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_split_retains_cell_whose_engines_all_skipped(self):
        fixture = Fixture(self, total_ms=1000.0,
                          walltime={"safety_factor": 1.0, "fixed_overhead_sec": 100,
                                    "max_sec": 250, "round_up_sec": 1})
        fixture.create_checkouts(("small", "mkl"))
        csv_path = (fixture.repo / "history" / PROFILE_NAME / "colmat-kernels" /
                    "20260101T000000Z-mkl" / "run0-cells.csv")
        prefix = "linalg-small,lu,c64,f,32,32,,1,"
        rows = csv_path.read_text().splitlines()
        csv_path.write_text("\n".join(
            row.replace('"ok"', '"skipped"') if row.startswith(prefix) else row
            for row in rows) + "\n")
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(4, done.returncode, done.stderr)
        kept = [cell for line in done.stdout.splitlines() if line.startswith("split_plan ")
                for cell in json.loads(line.split(" keep=")[1].split(" defer=")[0])]
        self.assertEqual(32, len(set(kept)))
        self.assertIn("linalg-small/lu/32/c64/f/1T", kept)
        self.assertIn("linalg-small/lu/32/c64/f/4T", kept)
        self.assertEqual([], fixture.sbatch_calls())

    def test_happy_path_smoke_is_smallest_auto_cell_and_production_chains_afterany(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"), ("small", "openblas"))
        done = fixture.submit_after_dry_run(
            "--min-queued", "4", "--suite", "colmat-kernels",
            "--vendor", "mkl", "--vendor", "openblas",
        )
        self.assertEqual(0, done.returncode, done.stderr)
        calls = fixture.sbatch_calls()
        self.assertEqual(5, len(calls), calls)
        smoke, *production = calls

        self.assertTrue(smoke["smoke"])
        self.assertEqual("500", smoke["id"])
        self.assertFalse(any(a.startswith("--dependency=") for a in smoke["argv"]))
        self.assertIn("--time=01:00:00", smoke["argv"])
        self.assertIn("--job-name=colmat-evo2-smoke-small-mkl", smoke["argv"])
        self.assertIn("--chdir=" + str(fixture.repo / "work" / "small-mkl"), smoke["argv"])
        self.assertEqual("8-15", smoke["observer_env"])
        self.assertTrue((fixture.state / "toolkit_python_calls.log").exists())
        for call in fixture.sbatch_calls():
            self.assertEqual(str(fixture.toolkit_ok), call["python"])
            self.assertIn(f"--time={call['estimate']}", call["argv"])
        # The grid definition has 32x32x32 gemm (work 32768) and 32 lu (work 1024):
        # linalg-small/lu/32 at 1T is the mechanically smallest cell.
        self.assertIn("--", smoke["argv"])
        tail = smoke["argv"][smoke["argv"].index("--") + 1:]
        self.assertEqual(
            ["--layout", "c", "--regimes", "linalg-small", "--families", "lu", "--shapes", "32",
             "--dtypes", "f64", "--threads", "1", "--no-publish"],
            tail,
        )
        self.assertIn("scripts/evo2/run.sbatch", smoke["argv"])
        script_index = smoke["argv"].index("scripts/evo2/run.sbatch")
        self.assertEqual(["small", "mkl"], smoke["argv"][script_index + 1:script_index + 3])

        previous = None
        expected = [("mkl", "linalg-small,gemm-small", threads) for threads in ("1", "4")]
        expected += [("openblas", "gemm-small", threads) for threads in ("1", "4")]
        self.assertEqual(len(expected), len(production))
        for call, (vendor, regimes, threads) in zip(production, expected):
            self.assertFalse(call["smoke"])
            self.assertIn(f"--job-name=colmat-evo2-small-{vendor}-{threads}t",
                          call["argv"])
            self.assertIn("--chdir=" + str(fixture.repo / "work" / f"small-{vendor}"),
                          call["argv"])
            script_index = call["argv"].index("scripts/evo2/run.sbatch")
            self.assertEqual(
                ["small", vendor, "--", "--threads", threads, "--regimes", regimes,
                 "--no-publish"],
                call["argv"][script_index + 1:])
            dependencies = [a for a in call["argv"] if a.startswith("--dependency=")]
            self.assertEqual([f"--dependency=afterany:{previous}"] if previous else [],
                             dependencies)
            self.assertEqual({"1": "8-15", "4": "12-15"}[threads], call["observer_env"])
            previous = call["id"]

        # Smoke and production use the same named sbatch argv builder (same base args/script).
        for call in calls:
            flags = dict(a.split("=", 1) for a in call["argv"] if a.startswith("--") and "=" in a)
            expected_prefix = [
                "--parsable", "--partition=bench", "--nodes=1", "--ntasks=1",
                "--cpus-per-task=16", "--exclusive",
                f"--chdir={call['cwd']}", f"--job-name={flags['--job-name']}",
                f"--time={call['estimate']}",
            ]
            if "--dependency" in flags:
                expected_prefix.append(f"--dependency={flags['--dependency']}")
            expected_prefix.append("scripts/evo2/run.sbatch")
            self.assertEqual(expected_prefix, call["argv"][:len(expected_prefix)])

        self.assertEqual(1, len(fixture.validator_calls()))
        self.assertEqual(
            "smoke_job_id=500\n" + "".join(f"production_job_id={i}\n" for i in range(501, 505)),
            done.stdout,
        )

    def test_default_evo2_output_and_sbatch_argv_match_recorded_baseline(self):
        # The recorded output was captured before the host table was adopted (tests/fixtures/
        # evo2_host_baseline.json).  With the default evo2 host the dry-run text and every
        # sbatch argv must stay character-for-character the same.
        fixture = Fixture(self)
        real = json.loads((ROOT / "scripts/submit/hosts/evo2.json").read_text())
        profile = json.loads(fixture.profile.read_text())
        profile["host"] = "evo2"
        profile["campaign"] = "colmat-evo2"
        profile["sbatch"].pop("work_root", None)
        profile["sbatch"]["job_name_prefix"] = real["sbatch"]["job_name_prefix"]
        profile["sbatch"]["base_args"] = real["sbatch"]["base_args"]
        profile["sbatch"]["allowed_cells"] = real["sbatch"]["allowed_cells"]
        fixture.profile.write_text(json.dumps(profile))
        fixture.env["HOME"] = str(fixture.root)
        fixture.env["PYTHONUSERBASE"] = os.environ.get("PYTHONUSERBASE") or site.getuserbase()
        fixture.set_observed_hostname("EVO-X2")
        fixture.create_checkouts(("small", "mkl"), ("small", "openblas"))
        for name in ("small-mkl", "small-openblas"):
            dst = fixture.root / "work" / "colmat-evo2" / name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(fixture.repo / "work" / name, dst, dirs_exist_ok=True)

        args = ("--min-queued", "4", "--suite", "colmat-kernels",
                "--vendor", "mkl", "--vendor", "openblas")
        dry = fixture.submit(*args, "--dry-run")
        self.assertEqual(0, dry.returncode, dry.stderr)
        done = fixture.submit(*args)
        self.assertEqual(0, done.returncode, done.stderr)

        def norm(text):
            return str(text).replace(str(fixture.root), "<ROOT>")

        baseline = json.loads((ROOT / "tests/fixtures/evo2_host_baseline.json").read_text())["submit_evo2"]
        self.assertEqual(baseline["dry_stdout"], norm(dry.stdout))
        self.assertEqual(baseline["live_stdout"], norm(done.stdout))
        actual = [{
            "id": c["id"], "smoke": c["smoke"],
            "argv": [norm(a) for a in c["argv"]], "cwd": norm(c["cwd"]),
            "observer_env": c["observer_env"], "python": norm(c["python"]),
            "estimate": c["estimate"],
        } for c in fixture.sbatch_calls()]
        self.assertEqual(baseline["calls"], actual)

    def test_second_host_uses_the_host_table_work_root(self):
        profile = {
            "host": "evo3", "campaign": "colmat-evo2",
            "sbatch": {"work_root": "$HOME/work/colmat-evo2"},
        }
        from campaign_toolkit import hosts as bench_hosts
        second = bench_hosts.Host(
            name="evo3", ssh_route="evo3", ssh_route_env="EVO3_SSH",
            hostname="EVO-X3", hardware_profile=PROFILE_NAME,
            work_root="$HOME/bench-work", notes="made-up second host for tests")
        with mock.patch.dict(bench_hosts.HOSTS, {"evo3": second}), \
                mock.patch.object(preflight_core, "observed_hostname", return_value="EVO-X3"):
            preflight_core.apply_bench_host(profile)
        self.assertEqual("$HOME/bench-work/colmat-evo2", profile["sbatch"]["work_root"])
        self.assertEqual("$HOME/bench-work", profile["host_work_root"])
        self.assertEqual("evo3", profile["host"])
        self.assertNotIn("ssh_route", profile)

    def test_second_host_hostname_mismatch_is_refused(self):
        from campaign_toolkit import hosts as bench_hosts
        second = bench_hosts.Host(
            name="evo3", ssh_route="evo3", ssh_route_env="EVO3_SSH",
            hostname="EVO-X3", hardware_profile=PROFILE_NAME,
            work_root="$HOME/bench-work", notes="made-up second host for tests")
        with mock.patch.dict(bench_hosts.HOSTS, {"evo3": second}), \
                mock.patch.object(preflight_core, "observed_hostname", return_value="EVO-X2"):
            with self.assertRaises(preflight_core.PreflightError) as ctx:
                preflight_core.apply_bench_host({"host": "evo3", "campaign": "colmat-evo2"})
        self.assertEqual(preflight_core.EXIT_USAGE, ctx.exception.code)
        self.assertIn("hostname mismatch", ctx.exception.message)
        self.assertIn("EVO-X3", ctx.exception.message)
        self.assertIn("EVO-X2", ctx.exception.message)

    def test_second_host_hostname_match_is_accepted(self):
        from campaign_toolkit import hosts as bench_hosts
        second = bench_hosts.Host(
            name="evo3", ssh_route="evo3", ssh_route_env="EVO3_SSH",
            hostname="EVO-X3", hardware_profile=PROFILE_NAME,
            work_root="$HOME/bench-work", notes="made-up second host for tests")
        profile = {"host": "evo3", "campaign": "colmat-evo2"}
        with mock.patch.dict(bench_hosts.HOSTS, {"evo3": second}), \
                mock.patch.object(preflight_core, "observed_hostname", return_value="EVO-X3"):
            preflight_core.apply_bench_host(profile)
        self.assertEqual("$HOME/bench-work/colmat-evo2", profile["sbatch"]["work_root"])
        self.assertEqual("evo3", profile["host"])

    def test_hostname_mismatch_on_default_evo2_is_refused_before_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        profile["host"] = "evo2"
        fixture.profile.write_text(json.dumps(profile))
        fixture.set_observed_hostname("EVO-X3")
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(2, done.returncode, done.stderr)
        self.assertIn("hostname mismatch", done.stderr)
        self.assertIn("EVO-X2", done.stderr)
        self.assertIn("EVO-X3", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_host_option_second_host_mismatch_is_refused_before_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        second = {
            "name": "evo3", "ssh_route": "evo3", "ssh_route_env": "EVO3_SSH",
            "hostname": "EVO-X3", "hardware_profile": PROFILE_NAME,
            "work_root": "$HOME/bench-work", "notes": "made-up second host for tests",
        }
        fixture.set_observed_hostname("EVO-X2", extra_hosts=(second,))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                              "--host", "evo3", "--dry-run")
        self.assertEqual(2, done.returncode, done.stderr)
        self.assertIn("hostname mismatch", done.stderr)
        self.assertIn("EVO-X3", done.stderr)
        self.assertIn("EVO-X2", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_unknown_host_is_refused_before_sbatch(self):
        fixture = Fixture(self)
        profile = json.loads(fixture.profile.read_text())
        profile["host"] = "evo2"
        fixture.profile.write_text(json.dumps(profile))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                              "--host", "not-a-host", "--dry-run")
        self.assertEqual(2, done.returncode, done.stderr)
        self.assertIn("unknown bench host", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_empty_host_option_is_refused_before_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        profile["host"] = "evo2"
        fixture.profile.write_text(json.dumps(profile))
        for bad in ("", "   "):
            with self.subTest(host=bad):
                done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                                      "--host", bad, "--dry-run")
                self.assertEqual(2, done.returncode, done.stderr)
                self.assertIn("--host must not be empty", done.stderr)
                self.assertEqual([], fixture.sbatch_calls())

    def test_empty_host_option_is_refused_by_apply_bench_host(self):
        for bad in ("", " \t "):
            with self.subTest(host=bad):
                with self.assertRaises(preflight_core.PreflightError) as ctx:
                    preflight_core.apply_bench_host(
                        {"host": "evo2", "campaign": "colmat-evo2"}, bad)
                self.assertEqual(preflight_core.EXIT_USAGE, ctx.exception.code)
                self.assertIn("--host must not be empty", ctx.exception.message)

    def test_hostname_oserror_fails_cleanly_with_exit_usage(self):
        profile = {"host": "evo2", "campaign": "colmat-evo2"}
        with mock.patch.object(preflight_core, "observed_hostname",
                               side_effect=OSError("gethostname failed")):
            with self.assertRaises(preflight_core.PreflightError) as ctx:
                preflight_core.apply_bench_host(profile)
        self.assertEqual(preflight_core.EXIT_USAGE, ctx.exception.code)
        self.assertIn("cannot determine the local hostname", ctx.exception.message)

    def test_profile_without_exclusive_is_refused_before_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        profile["sbatch"]["base_args"] = [a for a in BASE_ARGS if a != "--exclusive"]
        fixture.profile.write_text(json.dumps(profile))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(2, done.returncode, done.stderr)
        self.assertIn("must contain --exclusive", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_exclusive_in_program_does_not_stand_in_for_base_args(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        profile["sbatch"]["program"].append("--exclusive")
        profile["sbatch"]["base_args"] = [a for a in BASE_ARGS if a != "--exclusive"]
        fixture.profile.write_text(json.dumps(profile))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(2, done.returncode, done.stderr)
        self.assertIn("must contain --exclusive", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_row_without_observer_does_not_inherit_the_submitters_pin(self):
        fixture = Fixture(self, thread_rows=((1, "0", "9"), (4, "0-3", "12-15"), (16, "0-15", "")))
        fixture.create_checkouts(("small", "mkl"))
        fixture.env["EVO2_RECORDER_TASKSET"] = "3"
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(0, done.returncode, done.stderr)
        smoke, *production = fixture.sbatch_calls()
        self.assertEqual("9", smoke["observer_env"])
        self.assertEqual(
            [("1", "9"), ("4", "12-15"), ("16", None)],
            [(c["argv"][c["argv"].index("--threads") + 1], c["observer_env"]) for c in production])

    def test_declared_observer_pins_only_the_recorder_for_1_4_16_threads(self):
        """Each production job's env and script args, run through the real run.sbatch."""
        rows = real_thread_rows(1, 4, 16)
        fixture = Fixture(self, thread_rows=rows)
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl",
                                            "--regimes", "linalg-small")
        self.assertEqual(0, done.returncode, done.stderr)
        production = fixture.sbatch_calls()[1:]
        self.assertEqual(len(rows), len(production))
        for call, (threads, measured, observer) in zip(production, rows):
            with self.subTest(threads=threads):
                self.assertEqual(threads, len(cpu_set(measured)))
                self.assertEqual(set(), cpu_set(measured) & cpu_set(observer))
                self.assertEqual(observer or None, call["observer_env"])
                pins = self._run_job_script(call)
                if not observer:
                    self.assertEqual([], pins)
                    continue
                self.assertEqual(1, len(pins), pins)
                flag, cpus, _python, script = pins[0].split()[:4]
                self.assertEqual(("-c", observer), (flag, cpus))
                self.assertTrue(script.endswith("/scripts/record_run.py"), pins[0])

    def _run_job_script(self, call):
        """Run run.sbatch as `call` would on a fake evo2; return the `taskset` invocations."""
        with tempfile.TemporaryDirectory(prefix="evo2-pin-test-") as tmp:
            root = Path(tmp).resolve()
            state = root / "state"
            state.mkdir()
            host = evo2_harness.make_synthetic_host(root / "host")
            checkout = evo2_harness.make_fake_checkout(root / "work" / "small-mkl", state)
            bindir = evo2_harness.make_fake_bin(root / "bin")
            (bindir / "taskset").write_text(
                '#!/bin/sh\necho "$*" >> "$TEST_STATE_DIR/taskset.log"\nshift 2\nexec "$@"\n')
            prefixes = ("SLURM_", "PINNED_", "BENCHMARK_", "FBENCH_", "EVO2_", "CARGO_BUILD_JOBS")
            env = {k: v for k, v in os.environ.items() if not k.startswith(prefixes)}
            env.update({
                "PATH": f"{bindir}{os.pathsep}{env['PATH']}",
                "EVO2_HOST_ROOT": str(host), "EVO2_WORK_ROOT": str(root / "work"),
                "EVO2_PYTHON": sys.executable, "EVO2_DISABLE_SQUEUE": "1",
                "PINNED_IDLE_SECONDS": "0", "PINNED_WAIT": "0",
                "TEST_STATE_DIR": str(state),
                "SLURM_JOB_ID": "4242", "SLURM_JOB_PARTITION": "bench",
            })
            if call["observer_env"]:
                env["EVO2_RECORDER_TASKSET"] = call["observer_env"]
            args = call["argv"][call["argv"].index("scripts/evo2/run.sbatch") + 1:]
            done = run_cmd(["bash", str(ROOT / "scripts/evo2/run.sbatch"), *args], checkout, env)
            self.assertEqual(0, done.returncode, done.stderr)
            self.assertTrue((state / "record.json").exists())
            log = state / "taskset.log"
            return log.read_text().splitlines() if log.exists() else []

    def test_shell_scripts_never_apply_the_recorder_pin_to_the_measured_command(self):
        # Read from the source: pinned.sh launches the measured command, and under
        # `placement: allocated` it binds through Slurm, not through the recorder's variable.
        pinned = (ROOT / "benchmarks/scripts/pinned.sh").read_text()
        self.assertNotIn("EVO2_RECORDER_TASKSET", pinned)
        launches = [line.strip() for line in pinned.splitlines()
                    if line.strip().startswith("pin=(srun")]
        self.assertEqual(1, len(launches), launches)
        self.assertRegex(launches[0], r"^pin=\(srun --ntasks=1 --cpus-per-task=.* --exact\) ;;$")
        code = [line.strip() for line in (ROOT / "scripts/evo2/common.sh").read_text().splitlines()
                if not line.strip().startswith("#")]
        self.assertEqual(['recorder_prefix=(taskset -c "$EVO2_RECORDER_TASKSET")'],
                         [line for line in code if "taskset -c" in line])
        expansions = [line for line in code if "recorder_prefix[@]" in line]
        self.assertEqual(1, len(expansions), expansions)
        self.assertIn("scripts/record_run.py", expansions[0])

    def test_each_thread_job_estimates_all_selected_regimes(self):
        fixture = Fixture(self, total_ms=1000.0)
        fixture.create_checkouts(("small", "mkl"))
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(0, done.returncode, done.stderr)
        # Two regimes at 378 s each: 3600 + 2 x 756 rounds up to 5400 s.
        self.assertEqual(
            [f"dry_run suite=colmat-kernels vendor=mkl threads={t} "
             "regimes=linalg-small,gemm-small walltime=01:30:00" for t in (1, 4)],
            done.stdout.splitlines()[1:])
        self.assertEqual(2, len((fixture.root / "receipt").read_text().splitlines()))

    def test_regime_selection_limits_estimate_and_jobs(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        args = ("--suite", "colmat-kernels", "--vendor", "mkl", "--regimes")
        unknown = fixture.submit(*args, "nope", "--dry-run")
        self.assertEqual(2, unknown.returncode, unknown.stderr)
        done = fixture.submit_after_dry_run(*args, "gemm-small")
        self.assertEqual(0, done.returncode, done.stderr)
        for call in fixture.sbatch_calls()[1:]:
            self.assertEqual("gemm-small", call["argv"][call["argv"].index("--regimes") + 1])

    def test_each_job_needs_its_own_dry_run_line(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        args = ("--suite", "colmat-kernels", "--vendor", "mkl")
        dry = fixture.submit(*args, "--dry-run")
        self.assertEqual(0, dry.returncode, dry.stderr)
        receipt = fixture.root / "receipt"
        lines = receipt.read_text().splitlines()
        self.assertEqual(2, len(lines))
        receipt.write_text("".join(line + "\n" for line in lines[:-1]))
        done = fixture.submit(*args)
        self.assertEqual(2, done.returncode, done.stderr)
        self.assertIn("threads=4 regimes=linalg-small,gemm-small", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_suite_all_requires_history_unless_ql_polar_is_excluded(self):
        real_profile = json.loads((ROOT / "scripts/submit/hosts/evo2.json").read_text())
        fixture = Fixture(self)
        profile = json.loads(fixture.profile.read_text())
        profile["grid"]["suites_order"] = real_profile["grid"]["suites_order"]
        profile["grid"]["suites"] = real_profile["grid"]["suites"]
        # The fixture's suite YAML does not declare the real default regimes.
        for meta in profile["grid"]["suites"].values():
            meta.pop("default_regimes", None)
        profile["sbatch"]["allowed_cells"] = real_profile["sbatch"]["allowed_cells"]
        fixture.profile.write_text(json.dumps(profile))
        ql_yaml = fixture.repo / "benchmarks" / "suites" / "colmat-kernels-ql-polar.yaml"
        ql_yaml.write_text(SUITE_YAML.format(suite_id="colmat-kernels-ql-polar",
                                             threads=fixture.threads))
        fixture.create_checkouts(("small", "mkl"), ("large", "mkl"))
        done = fixture.submit("--suite", "all", "--vendor", "mkl", "--dry-run")
        self.assertEqual(preflight_core.EXIT_WALLTIME, done.returncode, done.stderr)
        self.assertIn("cannot estimate walltime for suite=colmat-kernels-ql-polar", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

        # An excluded suite is not loaded or estimated, even if its grid is unavailable.
        ql_yaml.unlink()
        args = ("--suite", "all", "--vendor", "mkl", "--skip-suite", "colmat-kernels-ql-polar")
        dry = fixture.submit(*args, "--dry-run")
        self.assertEqual(0, dry.returncode, dry.stderr)
        receipt = fixture.root / "receipt"
        lines = receipt.read_text().splitlines(keepends=True)
        self.assertEqual(4, len(lines))
        receipt.write_text("".join(lines[:-1]))
        refused = fixture.submit("--min-queued", "4", *args)
        self.assertEqual(2, refused.returncode, refused.stderr)
        self.assertIn("no matching passing dry-run receipt", refused.stderr)
        self.assertEqual([], fixture.sbatch_calls())
        receipt.write_text("".join(lines))
        done = fixture.submit(*args)
        self.assertEqual(0, done.returncode, done.stderr)
        smoke, *production = fixture.sbatch_calls()
        self.assertTrue(smoke["smoke"])
        self.assertEqual(sorted(f"--job-name=colmat-evo2-{cell}-mkl-{thread}t"
                                for cell in ("small", "large") for thread in (1, 4)),
                         sorted(arg for call in production for arg in call["argv"]
                                if arg.startswith("--job-name=")))

    def test_skip_suite_rejects_unknown_id_and_empty_selection(self):
        fixture = Fixture(self)
        for skip, error in (("unknown", "invalid choice"),
                            ("colmat-kernels", "leaves no suites selected")):
            with self.subTest(skip=skip):
                done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                                      "--skip-suite", skip, "--dry-run")
                self.assertEqual(2, done.returncode, done.stderr)
                self.assertIn(error, done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_leftover_estimate_reports_each_thread_count_and_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            header = "row,total_ms,status\n"
            for index, name in enumerate(("run0-linalg-large-4t", "run1-linalg-large-4t",
                                          "run0-gemm-large-8t")):
                path = Path(tmp) / f"{name}.csv"
                path.write_text(header + "colmat,19950,ok\nfaer,,skipped\n")
                os.utime(path, (1000 + 600 * index, 1000 + 600 * index))
            done = run_cmd([sys.executable, str(ROOT / "scripts/evo2/estimate_leftover.py"), tmp],
                           ROOT)
        self.assertEqual(0, done.returncode, done.stderr)
        # One row is 0.25 s priming + 5 x 19.95 s = 100 s; aa=3 repeats make 300 s, and the
        # job limit is 3600 + 2 x 300 rounded up to 300 s.
        self.assertIn("| 4 | linalg-large | 2/3 | 0 | 00:05:00 | 01:10:00 | 00:30:00 |",
                      done.stdout)
        self.assertIn("| 8 | gemm-large | 1/3 | 0 | 00:05:00 | 01:10:00 | 00:30:00 |",
                      done.stdout)

    def _install_fake_scontrol_and_poison_sacct(self, fixture, *, config_stdout, config_rc=0,
                                                job_responses=None, create_smoke_run_on_poll=None,
                                                partition_stdout=None, partition_rc=0):
        """Install fake scontrol + call-logging sacct into `fixture` and wire profile.json."""
        scontrol = fixture.bin / "fake-scontrol"
        cfg_file = fixture.state / "scontrol_config.json"
        cfg_file.write_text(json.dumps({
            "config_stdout": config_stdout,
            "config_rc": config_rc,
            "job_responses": job_responses or [],
            "create_smoke_run_on_poll": create_smoke_run_on_poll,
            "partition_stdout": partition_stdout,
            "partition_rc": partition_rc,
        }))
        scontrol.write_text(textwrap.dedent(f"""\
            #!{sys.executable}
            import json, os, pathlib, sys
            state = pathlib.Path(os.environ["TEST_STATE_DIR"])
            cfg = json.loads((state / "scontrol_config.json").read_text())
            args = sys.argv[1:]
            with (state / "scontrol_calls.jsonl").open("a") as handle:
                handle.write(json.dumps({{"argv": args}}) + "\\n")
            if args[:2] == ["show", "config"]:
                sys.stdout.write(cfg["config_stdout"])
                sys.exit(int(cfg["config_rc"]))
            if args[:2] == ["show", "partition"] and len(args) == 3:
                part_out = cfg.get("partition_stdout")
                if part_out is None:
                    part_out = f"PartitionName={{args[2]}} MaxTime=12:00:00 State=UP\\n"
                sys.stdout.write(part_out)
                sys.exit(int(cfg.get("partition_rc", 0)))
            if args[:3] == ["show", "job", "-o"] and len(args) == 4:
                job_id = args[3]
                poll_file = state / "scontrol_job_polls"
                poll = int(poll_file.read_text()) if poll_file.exists() else 0
                poll_file.write_text(str(poll + 1))
                create = cfg.get("create_smoke_run_on_poll")
                if create and poll == int(create["poll"]):
                    run_dir = pathlib.Path(create["run_dir"])
                    run_dir.mkdir(parents=True, exist_ok=True)
                    (run_dir / "run.yaml").write_text("fake reused smoke manifest\\n")
                responses = cfg["job_responses"]
                entry = responses[min(poll, len(responses) - 1)] if responses else {{}}
                stdout = entry.get("stdout", "").replace("{{job_id}}", job_id)
                stderr = entry.get("stderr", "").replace("{{job_id}}", job_id)
                if stdout:
                    sys.stdout.write(stdout)
                if stderr:
                    sys.stderr.write(stderr)
                sys.exit(int(entry.get("rc", 0)))
            print(f"unexpected scontrol argv: {{args!r}}", file=sys.stderr)
            sys.exit(2)
        """))
        scontrol.chmod(0o755)

        poison_sacct = fixture.bin / "poison-sacct"
        poison_sacct.write_text(textwrap.dedent(f"""\
            #!{sys.executable}
            import json, os, pathlib, sys
            state = pathlib.Path(os.environ["TEST_STATE_DIR"])
            with (state / "sacct_calls.jsonl").open("a") as handle:
                handle.write(json.dumps({{"argv": sys.argv[1:]}}) + "\\n")
            if os.environ.get("TEST_ALLOW_SACCT") == "1":
                args = sys.argv[1:]
                job_id = args[args.index("-j") + 1] if "-j" in args else ""
                print(f"{{job_id}}|COMPLETED|0:0")
                sys.exit(0)
            print("Slurm accounting storage is disabled", file=sys.stderr)
            sys.exit(1)
        """))
        poison_sacct.chmod(0o755)

        profile = json.loads(fixture.profile.read_text())
        profile["slurm"]["scontrol_command"] = [str(scontrol)]
        profile["slurm"]["accounting_command"] = [str(poison_sacct)]
        fixture.profile.write_text(json.dumps(profile))

    def _jsonl(self, path):
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]

    def test_scontrol_fallback_when_accounting_storage_disabled_never_calls_sacct(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        self._install_fake_scontrol_and_poison_sacct(
            fixture,
            config_stdout=(
                "Configuration data as of 2026-12-23T09:31:42\n"
                "AccountingStorageType   = (null)\n"
                "MinJobAge               = 86400 sec\n"
            ),
            job_responses=[
                {"rc": 0, "stdout": "JobId={job_id} JobName=colmat-evo2-smoke-small-mkl "
                                    "JobState=PENDING Reason=Priority ExitCode=0:0 Partition=bench\n"},
                {"rc": 0, "stdout": "JobId={job_id} JobName=colmat-evo2-smoke-small-mkl "
                                    "JobState=RUNNING Reason=None ExitCode=0:0 Partition=bench\n"},
                {"rc": 0, "stdout": "JobId={job_id} JobName=colmat-evo2-smoke-small-mkl "
                                    "JobState=COMPLETED Reason=None ExitCode=0:0 Partition=bench\n"},
            ],
        )
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual([], self._jsonl(fixture.state / "sacct_calls.jsonl"))
        scontrol_calls = [c["argv"] for c in self._jsonl(fixture.state / "scontrol_calls.jsonl")]
        self.assertEqual(["show", "config"], scontrol_calls[0])
        self.assertEqual(["show", "partition", "bench"], scontrol_calls[1])
        self.assertEqual(
            [["show", "job", "-o", "500"]] * 3
            + [["show", "job", "-o", "501"], ["show", "job", "-o", "502"]],
            scontrol_calls[2:],
        )
        self.assertEqual(3, len(fixture.sbatch_calls()))
        self.assertEqual(1, len(fixture.validator_calls()))
        self.assertTrue(done.stdout.startswith("smoke_job_id=500\n"))

    def test_scontrol_fallback_fails_closed_on_bad_or_absent_output(self):
        cases = [
            ("failed_state",
             [{"rc": 0, "stdout": "JobId={job_id} JobState=FAILED ExitCode=1:0\n"}],
             "ended in state 'FAILED'"),
            ("completed_nonzero_exit",
             [{"rc": 0, "stdout": "JobId={job_id} JobState=COMPLETED ExitCode=1:0\n"}],
             "non-zero exit code '1:0'"),
            ("completed_signal_exit",
             [{"rc": 0, "stdout": "JobId={job_id} JobState=COMPLETED ExitCode=0:9\n"}],
             "non-zero exit code '0:9'"),
            ("absent_purged_job",
             [{"rc": 1, "stderr": "slurm_load_jobs error: Invalid job id specified\n"}],
             "scontrol show job failed"),
            ("empty_output",
             [{"rc": 0, "stdout": "\n"}],
             "no parseable row"),
            ("mismatched_job_id",
             [{"rc": 0, "stdout": "JobId=9999 JobState=COMPLETED ExitCode=0:0\n"}],
             "no parseable row"),
            ("missing_job_state",
             [{"rc": 0, "stdout": "JobId={job_id} ExitCode=0:0\n"}],
             "missing JobState"),
            ("missing_exit_code",
             [{"rc": 0, "stdout": "JobId={job_id} JobState=COMPLETED\n"}],
             "invalid or missing ExitCode"),
            ("malformed_exit_code",
             [{"rc": 0, "stdout": "JobId={job_id} JobState=COMPLETED ExitCode=bad\n"}],
             "invalid or missing ExitCode"),
        ]
        for label, responses, expected_err in cases:
            with self.subTest(case=label):
                fixture = Fixture(self)
                fixture.create_checkouts(("small", "mkl"))
                self._install_fake_scontrol_and_poison_sacct(
                    fixture,
                    config_stdout="AccountingStorageType = (null)\n",
                    job_responses=responses,
                )
                done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
                self.assertEqual(5, done.returncode, done.stderr)
                self.assertIn(expected_err, done.stderr)
                self.assertEqual([], self._jsonl(fixture.state / "sacct_calls.jsonl"))
                calls = fixture.sbatch_calls()
                self.assertEqual(1, len(calls), calls)
                self.assertTrue(calls[0]["smoke"])
                self.assertEqual([], fixture.validator_calls())

    def test_scontrol_show_config_error_fails_closed_before_smoke_sbatch(self):
        for label, config_stdout, config_rc, expected in (
            ("rc_nonzero", "", 1, "scontrol show config failed"),
            ("missing_key", "ClusterName = evo2\n", 0, "did not declare AccountingStorageType"),
        ):
            with self.subTest(case=label):
                fixture = Fixture(self)
                fixture.create_checkouts(("small", "mkl"))
                self._install_fake_scontrol_and_poison_sacct(
                    fixture, config_stdout=config_stdout, config_rc=config_rc,
                )
                done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
                self.assertEqual(5, done.returncode, done.stderr)
                self.assertIn(expected, done.stderr)
                self.assertEqual([], fixture.sbatch_calls())
                self.assertEqual([], self._jsonl(fixture.state / "sacct_calls.jsonl"))

    def test_scontrol_accounting_enabled_uses_sacct_not_scontrol_show_job(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        fixture.env["TEST_ALLOW_SACCT"] = "1"
        self._install_fake_scontrol_and_poison_sacct(
            fixture,
            config_stdout="AccountingStorageType   = accounting_storage/slurmdbd\n",
        )
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(0, done.returncode, done.stderr)
        scontrol_calls = [c["argv"] for c in self._jsonl(fixture.state / "scontrol_calls.jsonl")]
        self.assertEqual([["show", "config"], ["show", "partition", "bench"]], scontrol_calls)
        sacct_calls = self._jsonl(fixture.state / "sacct_calls.jsonl")
        self.assertEqual(
            ["500", "501", "502"],
            [c["argv"][c["argv"].index("-j") + 1] for c in sacct_calls],
        )
        self.assertEqual(3, len(fixture.sbatch_calls()))

    def test_reuse_smoke_job_skips_duplicate_sbatch_and_judges_via_scontrol(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        smoke_run_dir = (fixture.repo / "work" / "small-mkl" / "data" / "results"
                         / PROFILE_NAME / "colmat-kernels" / "20261223T000000Z-smoke-j1482")
        self._install_fake_scontrol_and_poison_sacct(
            fixture,
            config_stdout="AccountingStorageType = (null)\n",
            job_responses=[
                {"rc": 0, "stdout": "JobId={job_id} JobState=PENDING ExitCode=0:0\n"},
                {"rc": 0, "stdout": "JobId={job_id} JobState=COMPLETED ExitCode=0:0\n"},
            ],
            create_smoke_run_on_poll={"poll": 1, "run_dir": str(smoke_run_dir)},
        )
        dry = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(0, dry.returncode, dry.stderr)
        done = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl",
                              "--smoke-job", "1482")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual([], self._jsonl(fixture.state / "sacct_calls.jsonl"))
        calls = fixture.sbatch_calls()
        self.assertEqual(2, len(calls), calls)
        self.assertFalse(any(c["smoke"] for c in calls))
        self.assertEqual(1, len(fixture.validator_calls()))
        self.assertTrue(done.stdout.startswith("smoke_job_id=1482\n"))
        self.assertIn("reusing smoke", done.stderr)

    def test_reused_smoke_ignores_fresh_manifest_from_another_job(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        parent = (fixture.repo / "work" / "small-mkl" / "data" / "results"
                  / PROFILE_NAME / "colmat-kernels")
        match = parent / "20261223T000000Z-smoke-j1482" / "run.yaml"
        match.parent.mkdir(parents=True)
        match.write_text("matching smoke manifest\n")
        self._install_fake_scontrol_and_poison_sacct(
            fixture, config_stdout="AccountingStorageType = (null)\n",
            job_responses=[{"stdout": "JobId={job_id} JobState=COMPLETED ExitCode=0:0\n"}],
            create_smoke_run_on_poll={"poll": 0, "run_dir": str(parent / "newer-smoke-j1501")},
        )
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl",
                                            "--smoke-job", "1482")
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertEqual(str(match), fixture.validator_calls()[0]["argv"][0])

    def test_submit_evo2_fails_closed_when_scontrol_unavailable_zero_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        profile["slurm"].pop("scontrol_command", None)
        fixture.profile.write_text(json.dumps(profile))
        no_scontrol_bin = fixture.root / "bin-no-scontrol"
        no_scontrol_bin.mkdir()
        for tool in ("bash", "env", "git", "sh"):
            src = shutil.which(tool)
            if src:
                (no_scontrol_bin / tool).symlink_to(src)
        fixture.env["PATH"] = f"{fixture.bin}{os.pathsep}{no_scontrol_bin}"
        fixture.env.pop("SCONTROL_BIN", None)
        self.assertIsNone(shutil.which("scontrol", path=fixture.env["PATH"]))
        done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
        self.assertEqual(preflight_core.EXIT_WALLTIME, done.returncode, done.stderr)
        self.assertIn("--partition-time-limit", done.stderr)
        self.assertEqual([], fixture.sbatch_calls())

    def test_submit_evo2_fails_closed_when_partition_query_fails_or_over_limit_zero_sbatch(self):
        cases = (
            ("scontrol_partition_rc_1", "", 1, "scontrol show partition bench failed"),
            ("partition_limit_exceeded", "PartitionName=bench MaxTime=00:30:00 State=UP\n", 0, "00:30:00"),
        )
        for label, part_out, part_rc, expected in cases:
            with self.subTest(case=label):
                fixture = Fixture(self)
                fixture.create_checkouts(("small", "mkl"))
                self._install_fake_scontrol_and_poison_sacct(
                    fixture,
                    config_stdout="AccountingStorageType = (null)\n",
                    partition_stdout=part_out,
                    partition_rc=part_rc,
                )
                done = fixture.submit_after_dry_run("--suite", "colmat-kernels", "--vendor", "mkl")
                self.assertEqual(preflight_core.EXIT_WALLTIME, done.returncode, done.stderr)
                self.assertIn(expected, done.stderr)
                self.assertEqual([], fixture.sbatch_calls())

    def test_submit_evo2_fails_closed_when_partition_missing_from_base_args_zero_sbatch(self):
        fixture = Fixture(self)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        profile["sbatch"]["base_args"] = [
            a for a in BASE_ARGS if not a.startswith("--partition=")
        ]
        fixture.profile.write_text(json.dumps(profile))
        dry = fixture.submit("--suite", "colmat-kernels", "--vendor", "mkl", "--dry-run")
        self.assertEqual(preflight_core.EXIT_USAGE, dry.returncode, dry.stderr)
        self.assertIn("target partition", dry.stderr)
        self.assertEqual([], fixture.sbatch_calls())


FIVE_THREAD_ROWS = (
    (1, "0", "8-15"),
    (2, "0-1", "8-15"),
    (4, "0-3", "12-15"),
    (8, "0-7", "12-15"),
    (16, "0-15", ""),
)


class FakeSlurmScheduler:
    """Offline fake Slurm cluster (sbatch + scontrol/sacct) with real afterany/afterok semantics."""

    def __init__(
        self,
        fixture,
        *,
        partition_max_time="12:00:00",
        refuse_job_names=(),
        auto_advance=True,
        backend="scontrol",
        job_outcomes=None,
    ):
        self.fixture = fixture
        self.backend = backend
        self.state_file = fixture.state / "fake_slurm.json"
        self.state_file.write_text(json.dumps({
            "next_id": 600,
            "partition_max_time": partition_max_time,
            "refuse_job_names": list(refuse_job_names),
            "auto_advance": bool(auto_advance),
            "backend": backend,
            "job_outcomes": dict(job_outcomes or {}),
            "started_order": [],
            "finished_order": [],
            "queued_while_running": [],
            "submission_snapshots": [],
            "jobs": {},
        }))
        self._install_wrappers()

    def _install_wrappers(self):
        state_dir_literal = repr(str(self.fixture.state))
        helper_src = textwrap.dedent("""\
            def _write_fake_row(job, outcome):
                chdir = job["chdir"]
                profile = job["profile"]
                suite = job["suite"]
                vendor = job["vendor"]
                threads = job["threads"]
                job_id = job["id"]
                mode = outcome.get("row_mode", "ok")
                run_dir = (
                    pathlib.Path(chdir) / "data" / "results" / profile / suite
                    / f"20260101T000000Z-prod-j{job_id}"
                )
                run_dir.mkdir(parents=True, exist_ok=True)
                if mode == "corrupt_yaml":
                    (run_dir / "run.yaml").write_text("::: [not valid yaml\\n")
                    return False
                if mode == "no_result_files":
                    (run_dir / "run.yaml").write_text(json.dumps({
                        "target_profile": profile,
                        "suite_id": suite,
                        "vendor": {"name": vendor},
                        "threads": {"counts": [int(threads)]},
                        "result_files": [],
                    }) + "\\n")
                    return False
                manifest = {
                    "target_profile": profile,
                    "suite_id": suite,
                    "vendor": {"name": vendor},
                    "threads": {"counts": [int(threads)]},
                    "result_files": ["run0-cells.csv"],
                }
                if mode == "failed_cells":
                    manifest["failed_cells"] = ["gemm-small/gemm/32x32x32"]
                (run_dir / "run.yaml").write_text(json.dumps(manifest) + "\\n")
                if mode == "missing_csv":
                    return False
                header = (
                    "regime,family,dtype,order,m,n,k,batch,row,threads,total_ms,"
                    "per_item_us,status,note,samples_ms\\n"
                )
                if mode == "empty_csv":
                    (run_dir / "run0-cells.csv").write_text(header)
                    return False
                if mode == "wrong_threads":
                    wrong_t = "99" if str(threads) != "99" else "98"
                    (run_dir / "run0-cells.csv").write_text(
                        header
                        + f"gemm-small,gemm,f64,c,32,32,32,1,colmat,{wrong_t},1.0,1000,ok,,[1]\\n"
                    )
                    return False
                row_status = "failed" if mode == "failed_row" else "ok"
                (run_dir / "run0-cells.csv").write_text(
                    header
                    + f"gemm-small,gemm,f64,c,32,32,32,1,colmat,{threads},1.0,1000,{row_status},,[1]\\n"
                )
                return True

            def _dep_ready(data, job):
                if job["reason"] == "DependencyNeverSatisfied":
                    return False
                dep = job.get("dependency")
                if not dep:
                    return True
                kind, _, target = dep.partition(":")
                pred = data["jobs"].get(target)
                if pred is None or pred.get("purged"):
                    if kind == "afterany":
                        return True
                    job["reason"] = "DependencyNeverSatisfied"
                    return False
                pred_state = pred["state"]
                if pred_state in {"PENDING", "RUNNING"}:
                    return False
                if kind == "afterany":
                    return True
                if kind == "afterok":
                    if pred_state == "COMPLETED" and pred["exit_code"] == "0:0":
                        return True
                    job["reason"] = "DependencyNeverSatisfied"
                    return False
                return False

            def _queued_ids(data):
                return [
                    jid for jid in sorted(data["jobs"], key=int)
                    if not data["jobs"][jid]["smoke"]
                    and not data["jobs"][jid]["purged"]
                    and data["jobs"][jid]["state"] == "PENDING"
                    and data["jobs"][jid]["reason"] != "DependencyNeverSatisfied"
                ]

            def _advance_for_poll(data, queried_id):
                if not data.get("auto_advance"):
                    return
                qjob = data["jobs"].get(queried_id)
                if not qjob or qjob.get("smoke"):
                    return
                outcome = data["job_outcomes"].get(qjob["job_name"], {})
                if qjob["state"] == "PENDING" and outcome.get("hold_after_successor") and any(
                    j["dependency"] == "afterany:" + queried_id for j in data["jobs"].values()
                ):
                    if not qjob.get("temporary_hold_seen"):
                        qjob["temporary_hold_seen"] = True
                        qjob["reason"] = "DependencyNeverSatisfied"
                        return
                    if not outcome.get("temporary_hold"):
                        return
                    qjob["reason"] = "None"
                running_ids = [
                    jid for jid in sorted(data["jobs"], key=int)
                    if not data["jobs"][jid]["smoke"] and data["jobs"][jid]["state"] == "RUNNING"
                ]
                if running_ids:
                    rid = running_ids[0]
                    if queried_id != rid:
                        return
                    rjob = data["jobs"][rid]
                    outcome = data.get("job_outcomes", {}).get(rjob["job_name"], {})
                    state = outcome.get("state", "COMPLETED")
                    exit_code = outcome.get("exit_code", "0:0")
                    write_row = outcome.get("write_row", state == "COMPLETED")
                    rjob["state"] = state
                    rjob["exit_code"] = exit_code
                    rjob["reason"] = "None"
                    rjob["produced_row"] = _write_fake_row(rjob, outcome) if write_row else False
                    if outcome.get("purge"):
                        rjob["purged"] = True
                    data.setdefault("finished_order", []).append(rid)
                    return
                for jid in sorted(data["jobs"], key=int):
                    cand = data["jobs"][jid]
                    if cand["smoke"] or cand["state"] != "PENDING":
                        continue
                    if not _dep_ready(data, cand):
                        continue
                    outcome = data.get("job_outcomes", {}).get(cand["job_name"], {})
                    if outcome.get("cancel_while_pending"):
                        cand["state"] = outcome.get("state", "CANCELLED")
                        cand["exit_code"] = outcome.get("exit_code", "0:0")
                        cand["reason"] = "None"
                        cand["produced_row"] = False
                        if outcome.get("purge"):
                            cand["purged"] = True
                        data.setdefault("finished_order", []).append(jid)
                        return
                    cand["state"] = "RUNNING"
                    cand["reason"] = "None"
                    data.setdefault("started_order", []).append(jid)
                    data.setdefault("queued_while_running", []).append(len(_queued_ids(data)))
                    return
        """)

        sbatch = self.fixture.bin / "fake-slurm-sbatch"
        sbatch.write_text(textwrap.dedent(f"""\
            #!{sys.executable}
            import json, os, pathlib, sys
            state_dir = pathlib.Path(os.environ.get("TEST_STATE_DIR", {state_dir_literal}))
            sf = state_dir / "fake_slurm.json"
            data = json.loads(sf.read_text())
            argv = sys.argv[1:]
            cwd = os.getcwd()
            job_name = next((a.split("=", 1)[1] for a in argv if a.startswith("--job-name=")), "")
            inherited_dep = os.environ.get("SBATCH_DEPENDENCY")
            dep = next((a.split("=", 1)[1] for a in argv if a.startswith("--dependency=")), inherited_dep)
            walltime = next((a.split("=", 1)[1] for a in argv if a.startswith("--time=")), "")
            chdir = next((a.split("=", 1)[1] for a in argv if a.startswith("--chdir=")), cwd)
            is_smoke = "-smoke-" in job_name
            if job_name in data.get("refuse_job_names", []):
                print(f"sbatch: error: Batch job submission failed for {{job_name}}", file=sys.stderr)
                sys.exit(1)
            job_id = str(data["next_id"])
            data["next_id"] += 1
            script_idx = argv.index("scripts/evo2/run.sbatch")
            cell = argv[script_idx + 1]
            vendor = argv[script_idx + 2]
            suite = {{"small": "colmat-kernels", "large": "colmat-kernels-large"}}.get(
                cell, os.environ.get("TEST_SUITE", "colmat-kernels")
            )
            threads = argv[argv.index("--threads") + 1] if "--threads" in argv else "1"
            profile = os.environ.get("TEST_PROFILE", {PROFILE_NAME!r})
            job_rec = {{
                "id": job_id,
                "job_name": job_name,
                "dependency": dep,
                "walltime": walltime,
                "cwd": cwd,
                "chdir": chdir,
                "cell": cell,
                "vendor": vendor,
                "suite": suite,
                "threads": threads,
                "profile": profile,
                "argv": argv,
                "smoke": is_smoke,
                "state": "COMPLETED" if is_smoke else "PENDING",
                "exit_code": "0:0",
                "reason": "None" if is_smoke else ("Dependency" if dep else "Priority"),
                "produced_row": True if is_smoke else False,
                "purged": False,
            }}
            if data["job_outcomes"].get(job_name, {{}}).get("held"):
                job_rec["reason"] = "DependencyNeverSatisfied"
            data["jobs"][job_id] = job_rec
            if not is_smoke:
                jobs = [j for j in data["jobs"].values() if not j["smoke"]]
                data["submission_snapshots"].append([
                    sum(j["state"] == "RUNNING" for j in jobs),
                    sum(j["state"] == "PENDING" and j["reason"] != "DependencyNeverSatisfied"
                        for j in jobs),
                ])
            sf.write_text(json.dumps(data))
            with (state_dir / "sbatch_calls.jsonl").open("a") as handle:
                handle.write(json.dumps({{
                    "id": job_id,
                    "argv": argv,
                    "cwd": cwd,
                    "smoke": is_smoke,
                    "job_name": job_name,
                    "dependency": dep,
                    "inherited_dependency": inherited_dep,
                    "python": os.environ.get("EVO2_PYTHON"),
                    "estimate": os.environ.get("EVO2_WALLTIME_ESTIMATE"),
                    "observer_env": os.environ.get("EVO2_RECORDER_TASKSET"),
                }}) + "\\n")
            if is_smoke:
                run_dir = (pathlib.Path(chdir) / "data" / "results" / profile / suite /
                           f"20260101T000000Z-smoke-j{{job_id}}")
                run_dir.mkdir(parents=True, exist_ok=True)
                (run_dir / "run.yaml").write_text("fake smoke manifest\\n")
            print(job_id)
        """))
        sbatch.chmod(0o755)

        scontrol = self.fixture.bin / "fake-slurm-scontrol"
        scontrol.write_text(
            f"#!{sys.executable}\n"
            "import json, os, pathlib, sys\n"
            + helper_src
            + textwrap.dedent(f"""\
            state_dir = pathlib.Path(os.environ.get("TEST_STATE_DIR", {state_dir_literal}))
            sf = state_dir / "fake_slurm.json"
            data = json.loads(sf.read_text())
            args = sys.argv[1:]
            with (state_dir / "scontrol_calls.jsonl").open("a") as handle:
                handle.write(json.dumps({{"argv": args}}) + "\\n")
            if args[:2] == ["show", "config"]:
                if data.get("backend") == "sacct":
                    print("AccountingStorageType   = accounting_storage/slurmdbd")
                else:
                    print("AccountingStorageType   = (null)")
                sys.exit(0)
            if args[:2] == ["show", "partition"] and len(args) == 3:
                print(f"PartitionName={{args[2]}} MaxTime={{data['partition_max_time']}} State=UP")
                sys.exit(0)
            if args[:3] == ["show", "job", "-o"] and len(args) == 4:
                job_id = args[3]
                if data.get("backend") != "sacct":
                    _advance_for_poll(data, job_id)
                elif data["jobs"].get(job_id, {{}}).get("temporary_hold_seen"):
                    outcome = data["job_outcomes"].get(data["jobs"][job_id]["job_name"], {{}})
                    if outcome.get("temporary_hold"):
                        data["jobs"][job_id]["reason"] = "None"
                sf.write_text(json.dumps(data))
                job = data["jobs"].get(job_id)
                if not job or job.get("purged"):
                    print("slurm_load_jobs error: Invalid job id specified", file=sys.stderr)
                    sys.exit(1)
                print(
                    f"JobId={{job_id}} JobName={{job['job_name']}} "
                    f"JobState={{job['state']}} Reason={{job['reason']}} "
                    f"ExitCode={{job['exit_code']}} Partition=bench"
                )
                sys.exit(0)
            print(f"unexpected scontrol argv: {{args!r}}", file=sys.stderr)
            sys.exit(2)
            """)
        )
        scontrol.chmod(0o755)

        sacct = self.fixture.bin / "fake-slurm-sacct"
        sacct.write_text(
            f"#!{sys.executable}\n"
            "import json, os, pathlib, sys\n"
            + helper_src
            + textwrap.dedent(f"""\
            state_dir = pathlib.Path(os.environ.get("TEST_STATE_DIR", {state_dir_literal}))
            sf = state_dir / "fake_slurm.json"
            data = json.loads(sf.read_text())
            args = sys.argv[1:]
            with (state_dir / "sacct_calls.jsonl").open("a") as handle:
                handle.write(json.dumps({{"argv": args}}) + "\\n")
            if data.get("backend") != "sacct":
                print("Slurm accounting storage is disabled", file=sys.stderr)
                sys.exit(1)
            job_id = args[args.index("-j") + 1] if "-j" in args else ""
            job = data["jobs"].get(job_id)
            if job:
                misses = data["job_outcomes"].get(job["job_name"], {{}}).get("accounting_misses", 0)
                if job.get("accounting_missed", 0) < misses:
                    job["accounting_missed"] = job.get("accounting_missed", 0) + 1
                    sf.write_text(json.dumps(data))
                    sys.exit(0)
            _advance_for_poll(data, job_id)
            sf.write_text(json.dumps(data))
            if not job or job.get("purged"):
                sys.exit(0)
            fmt = [arg for arg in args if arg.startswith("--format=")][-1]
            reason = "|" + job["reason"] if ",Reason" in fmt else ""
            print(f"{{job_id}}|{{job['state']}}|{{job['exit_code']}}{{reason}}")
            sys.exit(0)
            """)
        )
        sacct.chmod(0o755)

        scancel = self.fixture.bin / "fake-slurm-scancel"
        scancel.write_text(f"#!{sys.executable}\n" + textwrap.dedent(f"""\
            import json, pathlib, sys
            sf = pathlib.Path({state_dir_literal}) / "fake_slurm.json"
            data = json.loads(sf.read_text())
            state_filter, job_id = sys.argv[1:]
            assert state_filter == "--state=PENDING"
            job = data["jobs"][job_id]
            assert job["state"] == "PENDING" and job["reason"] == "DependencyNeverSatisfied"
            outcome = data["job_outcomes"].get(job["job_name"], {{}})
            if outcome.get("cancel_race"):
                job.update(state="FAILED", reason="None", exit_code="1:0")
                sf.write_text(json.dumps(data))
                print("scancel: error: Invalid job id specified", file=sys.stderr)
                sys.exit(1)
            job["state"] = "CANCELLED"
            sf.write_text(json.dumps(data))
            """))
        scancel.chmod(0o755)

        profile = json.loads(self.fixture.profile.read_text())
        profile["sbatch"]["program"] = [str(sbatch)]
        profile["slurm"]["scontrol_command"] = [str(scontrol)]
        profile["slurm"]["accounting_command"] = [str(sacct)]
        profile["slurm"]["scancel_command"] = [str(scancel)]
        self.fixture.profile.write_text(json.dumps(profile))

    def load(self):
        return json.loads(self.state_file.read_text())

    def save(self, data):
        self.state_file.write_text(json.dumps(data))

    def scontrol_calls(self):
        path = self.fixture.state / "scontrol_calls.jsonl"
        if not path.exists():
            return []
        return [json.loads(line)["argv"] for line in path.read_text().splitlines() if line.strip()]

    def sacct_calls(self):
        path = self.fixture.state / "sacct_calls.jsonl"
        if not path.exists():
            return []
        return [json.loads(line)["argv"] for line in path.read_text().splitlines() if line.strip()]

    def _dependency_ready(self, data, job):
        dep = job.get("dependency")
        if not dep:
            return True
        kind, _, target = dep.partition(":")
        pred = data["jobs"].get(target)
        if pred is None or pred.get("purged"):
            if kind == "afterany":
                return True
            job["reason"] = "DependencyNeverSatisfied"
            return False
        pred_state = pred["state"]
        if pred_state in {"PENDING", "RUNNING"}:
            return False
        if kind == "afterany":
            return True
        if kind == "afterok":
            if pred_state == "COMPLETED" and pred["exit_code"] == "0:0":
                return True
            job["reason"] = "DependencyNeverSatisfied"
            return False
        return False

    def start_next_eligible(self):
        data = self.load()
        if any(not j["smoke"] and j["state"] == "RUNNING" for j in data["jobs"].values()):
            return None
        for job_id in sorted(data["jobs"], key=int):
            job = data["jobs"][job_id]
            if job["smoke"] or job["state"] != "PENDING":
                continue
            if self._dependency_ready(data, job):
                job["state"] = "RUNNING"
                job["reason"] = "None"
                self.save(data)
                return job_id
        self.save(data)
        return None

    def finish_job(self, job_id, *, state="COMPLETED", exit_code="0:0",
                   produced_row=True, purge=False):
        data = self.load()
        job = data["jobs"][str(job_id)]
        job["state"] = state
        job["exit_code"] = exit_code
        job["reason"] = "None"
        job["produced_row"] = produced_row
        if purge:
            job["purged"] = True
        self.save(data)

    def purge_job(self, job_id):
        data = self.load()
        data["jobs"][str(job_id)]["purged"] = True
        self.save(data)

    def queued_production_ids(self):
        data = self.load()
        return [
            jid for jid in sorted(data["jobs"], key=int)
            if not data["jobs"][jid]["smoke"]
            and not data["jobs"][jid]["purged"]
            and data["jobs"][jid]["state"] == "PENDING"
            and data["jobs"][jid]["reason"] != "DependencyNeverSatisfied"
        ]

    def row_checker(self):
        def _check(cell):
            jid = cell.get("job_id")
            if not jid:
                return False
            job = self.load()["jobs"].get(str(jid))
            if not job:
                return False
            return bool(job.get("produced_row"))
        return _check


class SubmitEvo2ChainResilienceTest(unittest.TestCase):
    """Fake-Slurm tests for issue #369: afterany, 'not run', invalid-cell isolation, >=2 queued."""

    def _assert_afterany_only(self, calls):
        for call in calls:
            deps = [a for a in call["argv"] if a.startswith("--dependency=")]
            for dep in deps:
                self.assertTrue(dep.startswith("--dependency=afterany:"), dep)
                self.assertNotIn("afterok", dep)

    def test_five_cell_chain_dry_run_refused_middle_cell_marks_not_run_and_finishes_rest(self):
        fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
        fixture.create_checkouts(("small", "mkl"))
        scheduler = FakeSlurmScheduler(fixture)
        run_record = fixture.root / "chain-run-record.json"

        dry = fixture.submit(
            "--suite", "colmat-kernels", "--vendor", "mkl",
            "--run-record", str(run_record), "--dry-run",
        )
        self.assertEqual(0, dry.returncode, dry.stderr)
        receipt = fixture.root / "receipt"
        lines = receipt.read_text().splitlines()
        self.assertEqual(5, len(lines))
        # Refuse middle cell #3 (4t) by removing its dry-run receipt line.
        receipt.write_text("".join(line + "\n" for i, line in enumerate(lines) if i != 2))

        done = fixture.submit(
            "--suite", "colmat-kernels", "--vendor", "mkl",
            "--run-record", str(run_record),
        )
        self.assertEqual(0, done.returncode, done.stderr)
        calls = fixture.sbatch_calls()
        self._assert_afterany_only(calls)
        smoke, *production = calls
        self.assertTrue(smoke["smoke"])
        self.assertEqual(4, len(production))
        self.assertEqual(
            ["1", "2", "8", "16"],
            [c["argv"][c["argv"].index("--threads") + 1] for c in production],
        )
        # Cell #4 (8t) chains afterany on cell #2 (2t), skipping invalid middle cell #3 (4t).
        self.assertIsNone(production[0]["dependency"])
        self.assertEqual(f"afterany:{production[0]['id']}", production[1]["dependency"])
        self.assertEqual(f"afterany:{production[1]['id']}", production[2]["dependency"])
        self.assertEqual(f"afterany:{production[2]['id']}", production[3]["dependency"])
        self.assertIn("not_run_cell=colmat-kernels:mkl:4t", done.stdout.splitlines())

        final = json.loads(run_record.read_text())
        self.assertEqual("afterany", final["dependency_kind"])
        self.assertEqual(5, final["summary"]["total"])
        self.assertEqual(4, final["summary"]["completed"])
        self.assertEqual(1, final["summary"]["not_run"])
        self.assertEqual(0, final["summary"]["failed"])
        self.assertEqual(0, final["summary"]["queued"])
        self.assertEqual(
            {
                "colmat-kernels:mkl:1t": "completed",
                "colmat-kernels:mkl:2t": "completed",
                "colmat-kernels:mkl:4t": "not run",
                "colmat-kernels:mkl:8t": "completed",
                "colmat-kernels:mkl:16t": "completed",
            },
            {c["cell_id"]: c["status"] for c in final["cells"]},
        )
        by_id = {c["cell_id"]: c for c in final["cells"]}
        self.assertEqual("REFUSED", by_id["colmat-kernels:mkl:4t"]["slurm_state"])
        self.assertIn("dry-run receipt", by_id["colmat-kernels:mkl:4t"]["reason"])
        for cid in ("colmat-kernels:mkl:1t", "colmat-kernels:mkl:2t",
                    "colmat-kernels:mkl:8t", "colmat-kernels:mkl:16t"):
            self.assertEqual("COMPLETED", by_id[cid]["slurm_state"])
            self.assertTrue(by_id[cid]["produced_row"])
        sched_state = scheduler.load()
        self.assertEqual([c["id"] for c in production], sched_state["started_order"])
        self.assertEqual([c["id"] for c in production], sched_state["finished_order"])
        # While jobs #1 and #2 ran, >=2 valid cells remained queued behind them.
        self.assertEqual([1, 1, 1, 0], sched_state["queued_while_running"])
        self.assertIn([1, 2], sched_state["submission_snapshots"])
        self.assertEqual([], scheduler.sacct_calls())

    def test_five_cell_chain_over_partition_time_and_sbatch_refused_middle_cell(self):
        # Subtest 1: cell #3 (4t) exceeds partition TimeLimit (02:00:00) while 1t,2t,8t,16t fit.
        with self.subTest(case="wrong_partition_time"):
            fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
            fixture.create_checkouts(("small", "mkl"))
            # Inflate only 4t timing so 4t needs > 02:00:00 while 1t, 2t, 8t, 16t need ~01:05:00.
            csv_path = (fixture.repo / "history" / PROFILE_NAME / "colmat-kernels" /
                        "20260101T000000Z-mkl" / "run0-cells.csv")
            updated_rows = []
            for line in csv_path.read_text().splitlines():
                parts = line.split(",")
                if len(parts) > 10 and parts[9] == "4":
                    parts[10] = "15000.0"
                updated_rows.append(",".join(parts))
            csv_path.write_text("\n".join(updated_rows) + "\n")
            scheduler = FakeSlurmScheduler(fixture, partition_max_time="02:00:00")
            run_record = fixture.root / "over-time-record.json"

            dry = fixture.submit(
                "--suite", "colmat-kernels", "--vendor", "mkl",
                "--run-record", str(run_record), "--dry-run",
            )
            self.assertEqual(0, dry.returncode, dry.stderr)
            done = fixture.submit(
                "--suite", "colmat-kernels", "--vendor", "mkl",
                "--run-record", str(run_record),
            )
            self.assertEqual(0, done.returncode, done.stderr)
            calls = fixture.sbatch_calls()
            self._assert_afterany_only(calls)
            production = calls[1:]
            self.assertEqual(4, len(production))
            final = json.loads(run_record.read_text())
            by_id = {c["cell_id"]: c for c in final["cells"]}
            self.assertEqual("not run", by_id["colmat-kernels:mkl:4t"]["status"])
            self.assertIn("02:00:00", by_id["colmat-kernels:mkl:4t"]["reason"])
            self.assertEqual(4, final["summary"]["completed"])
            self.assertEqual(1, final["summary"]["not_run"])
            self.assertEqual(0, final["summary"]["failed"])
            self.assertEqual([1, 1, 1, 0], scheduler.load()["queued_while_running"])

        # Subtest 2: sbatch refuses middle cell #3 (4t) at submit time.
        with self.subTest(case="sbatch_refused"):
            fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
            fixture.create_checkouts(("small", "mkl"))
            scheduler = FakeSlurmScheduler(
                fixture, refuse_job_names=["colmat-evo2-small-mkl-4t"],
            )
            run_record = fixture.root / "sbatch-refused-record.json"
            done = fixture.submit_after_dry_run(
                "--suite", "colmat-kernels", "--vendor", "mkl",
                "--run-record", str(run_record),
            )
            self.assertEqual(0, done.returncode, done.stderr)
            calls = fixture.sbatch_calls()
            self._assert_afterany_only(calls)
            production = calls[1:]
            self.assertEqual(4, len(production))
            self.assertEqual(f"afterany:{production[1]['id']}", production[2]["dependency"])
            final = json.loads(run_record.read_text())
            by_id = {c["cell_id"]: c for c in final["cells"]}
            self.assertEqual("not run", by_id["colmat-kernels:mkl:4t"]["status"])
            self.assertEqual("REFUSED", by_id["colmat-kernels:mkl:4t"]["slurm_state"])
            self.assertEqual(4, final["summary"]["completed"])
            self.assertEqual(1, final["summary"]["not_run"])
            self.assertEqual(0, final["summary"]["failed"])
            self.assertEqual([1, 1, 1, 0], scheduler.load()["queued_while_running"])

        # Subtest 3: missing checkout for middle vendor does not hold unrelated vendors.
        with self.subTest(case="missing_checkout_unrelated_vendor"):
            fixture = Fixture(self)
            fixture.create_checkouts(("small", "mkl"), ("small", "aocl"))
            # Deliberately omit ("small", "openblas") checkout.
            scheduler = FakeSlurmScheduler(fixture)
            run_record = fixture.root / "missing-checkout-record.json"
            dry = fixture.submit(
                "--suite", "colmat-kernels", "--vendor", "mkl,openblas,aocl",
                "--run-record", str(run_record), "--dry-run",
            )
            # Dry run reports the invalid checkout but still records valid receipts for mkl & aocl.
            self.assertEqual(preflight_core.EXIT_USAGE, dry.returncode, dry.stderr)
            self.assertEqual([], fixture.sbatch_calls())

            done = fixture.submit(
                "--suite", "colmat-kernels", "--vendor", "mkl,openblas,aocl",
                "--run-record", str(run_record),
            )
            self.assertEqual(0, done.returncode, done.stderr)
            calls = fixture.sbatch_calls()
            self._assert_afterany_only(calls)
            production = calls[1:]
            self.assertEqual(4, len(production))
            self.assertEqual(
                [("mkl", "1"), ("mkl", "4"), ("aocl", "1"), ("aocl", "4")],
                [(c["argv"][c["argv"].index("small") + 1],
                  c["argv"][c["argv"].index("--threads") + 1]) for c in production],
            )
            self.assertEqual(f"afterany:{production[1]['id']}", production[2]["dependency"])
            final = json.loads(run_record.read_text())
            by_id = {c["cell_id"]: c for c in final["cells"]}
            self.assertEqual("not run", by_id["colmat-kernels:openblas:1t"]["status"])
            self.assertEqual("not run", by_id["colmat-kernels:openblas:4t"]["status"])
            self.assertEqual("completed", by_id["colmat-kernels:mkl:1t"]["status"])
            self.assertEqual("completed", by_id["colmat-kernels:mkl:4t"]["status"])
            self.assertEqual("completed", by_id["colmat-kernels:aocl:1t"]["status"])
            self.assertEqual("completed", by_id["colmat-kernels:aocl:4t"]["status"])
            self.assertEqual(0, final["summary"]["failed"])
            self.assertEqual([1, 1, 1, 0], scheduler.load()["queued_while_running"])

    def test_five_cell_chain_middle_cell_cancelled_missing_or_no_row_in_fake_slurm(self):
        cases = (
            ("cancelled", {"cancel_while_pending": True, "state": "CANCELLED", "exit_code": "0:0"},
             "CANCELLED", "not run", False, 1, 0),
            ("missing_purged", {"state": "CANCELLED", "exit_code": "0:0", "write_row": False, "purge": True},
             "MISSING", "not run", False, 1, 0),
            ("failed_no_row", {"state": "FAILED", "exit_code": "1:0", "write_row": False},
             "FAILED", "not run", False, 1, 0),
            ("completed_no_run_yaml", {"state": "COMPLETED", "exit_code": "0:0", "write_row": False},
             "COMPLETED", "not run", False, 1, 0),
            ("completed_empty_csv", {"state": "COMPLETED", "exit_code": "0:0", "write_row": True, "row_mode": "empty_csv"},
             "COMPLETED", "not run", False, 1, 0),
            ("completed_missing_csv", {"state": "COMPLETED", "exit_code": "0:0", "write_row": True, "row_mode": "missing_csv"},
             "COMPLETED", "not run", False, 1, 0),
            ("completed_wrong_threads_csv", {"state": "COMPLETED", "exit_code": "0:0", "write_row": True, "row_mode": "wrong_threads"},
             "COMPLETED", "not run", False, 1, 0),
            ("completed_failed_row", {"state": "COMPLETED", "exit_code": "0:0", "write_row": True, "row_mode": "failed_row"},
             "COMPLETED", "failed", True, 0, 1),
        )
        for label, middle_outcome, exp_slurm, exp_status, exp_row, exp_not_run, exp_failed in cases:
            with self.subTest(case=label):
                fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
                fixture.create_checkouts(("small", "mkl"))
                scheduler = FakeSlurmScheduler(
                    fixture,
                    backend="scontrol",
                    job_outcomes={"colmat-evo2-small-mkl-4t": middle_outcome},
                )
                run_record = fixture.root / f"{label}-record.json"
                done = fixture.submit_after_dry_run(
                    "--suite", "colmat-kernels", "--vendor", "mkl",
                    "--run-record", str(run_record),
                )
                # Live CLI reconciles every submitted job, writes the terminal run record,
                # and exits non-zero (EXIT_PRODUCTION) because middle cell #3 ended abnormal.
                self.assertEqual(preflight_core.EXIT_PRODUCTION, done.returncode, done.stderr)
                self.assertIn("colmat-kernels:mkl:4t", done.stderr)
                self.assertIn(str(run_record), done.stderr)
                self.assertEqual("", done.stdout)
                self.assertEqual([], scheduler.sacct_calls())

                calls = fixture.sbatch_calls()
                self._assert_afterany_only(calls)
                production = calls[1:]
                self.assertEqual(5, len(production))
                prod_ids = [c["id"] for c in production]
                # All 5 jobs reached finished_order (cells #4 and #5 ran via afterany despite #3).
                self.assertEqual(prod_ids, scheduler.load()["finished_order"])

                final = json.loads(run_record.read_text())
                self.assertEqual(
                    {
                        "colmat-kernels:mkl:1t": "completed",
                        "colmat-kernels:mkl:2t": "completed",
                        "colmat-kernels:mkl:4t": exp_status,
                        "colmat-kernels:mkl:8t": "completed",
                        "colmat-kernels:mkl:16t": "completed",
                    },
                    {c["cell_id"]: c["status"] for c in final["cells"]},
                )
                by_id = {c["cell_id"]: c for c in final["cells"]}
                self.assertEqual(exp_slurm, by_id["colmat-kernels:mkl:4t"]["slurm_state"])
                self.assertEqual(exp_row, by_id["colmat-kernels:mkl:4t"]["produced_row"])
                self.assertEqual(prod_ids[2], by_id["colmat-kernels:mkl:4t"]["job_id"])
                for cid in ("colmat-kernels:mkl:1t", "colmat-kernels:mkl:2t",
                            "colmat-kernels:mkl:8t", "colmat-kernels:mkl:16t"):
                    self.assertTrue(by_id[cid]["produced_row"])
                    self.assertEqual("COMPLETED", by_id[cid]["slurm_state"])
                self.assertEqual(exp_failed, final["summary"]["failed"])
                self.assertEqual(exp_not_run, final["summary"]["not_run"])
                self.assertEqual(4, final["summary"]["completed"])
                self.assertEqual(5, final["summary"]["total"])
                self.assertEqual(5, final["summary"]["submitted"])

    def test_live_reconciliation_via_sacct_backend_never_calls_scontrol_show_job(self):
        cases = (
            ("all_completed", {}, preflight_core.EXIT_OK, "completed", "COMPLETED", True, 5, 0, 0),
            ("middle_failed_no_row",
             {"colmat-evo2-small-mkl-4t": {"state": "FAILED", "exit_code": "1:0", "write_row": False}},
             preflight_core.EXIT_PRODUCTION, "not run", "FAILED", False, 4, 1, 0),
            ("middle_completed_no_row",
             {"colmat-evo2-small-mkl-4t": {"state": "COMPLETED", "exit_code": "0:0", "write_row": False}},
             preflight_core.EXIT_PRODUCTION, "not run", "COMPLETED", False, 4, 1, 0),
            ("middle_cancelled",
             {"colmat-evo2-small-mkl-4t": {"cancel_while_pending": True, "state": "CANCELLED", "exit_code": "0:0"}},
             preflight_core.EXIT_PRODUCTION, "not run", "CANCELLED", False, 4, 1, 0),
        )
        for label, outcomes, exp_rc, exp_4t_status, exp_4t_slurm, exp_4t_row, exp_comp, exp_nr, exp_fail in cases:
            with self.subTest(case=label):
                fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
                fixture.create_checkouts(("small", "mkl"))
                scheduler = FakeSlurmScheduler(
                    fixture, backend="sacct", job_outcomes=outcomes,
                )
                run_record = fixture.root / f"sacct-{label}.json"
                done = fixture.submit_after_dry_run(
                    "--suite", "colmat-kernels", "--vendor", "mkl",
                    "--run-record", str(run_record),
                )
                self.assertEqual(exp_rc, done.returncode, done.stderr)
                # scontrol show job is never invoked when accounting storage is enabled.
                scontrol_calls = scheduler.scontrol_calls()
                self.assertEqual([["show", "config"], ["show", "partition", "bench"]], scontrol_calls)
                self.assertGreater(len(scheduler.sacct_calls()), 5)

                calls = fixture.sbatch_calls()
                self._assert_afterany_only(calls)
                prod_ids = [c["id"] for c in calls[1:]]
                self.assertEqual(prod_ids, scheduler.load()["finished_order"])

                final = json.loads(run_record.read_text())
                by_id = {c["cell_id"]: c for c in final["cells"]}
                self.assertEqual(exp_4t_status, by_id["colmat-kernels:mkl:4t"]["status"])
                self.assertEqual(exp_4t_slurm, by_id["colmat-kernels:mkl:4t"]["slurm_state"])
                self.assertEqual(exp_4t_row, by_id["colmat-kernels:mkl:4t"]["produced_row"])
                self.assertEqual(exp_comp, final["summary"]["completed"])
                self.assertEqual(exp_nr, final["summary"]["not_run"])
                self.assertEqual(exp_fail, final["summary"]["failed"])
                self.assertEqual(5, final["summary"]["total"])
                if exp_rc == preflight_core.EXIT_OK:
                    self.assertEqual(
                        f"smoke_job_id={calls[0]['id']}\n"
                        + "".join(f"production_job_id={jid}\n" for jid in prod_ids),
                        done.stdout,
                    )
                else:
                    self.assertEqual("", done.stdout)
                    self.assertIn("colmat-kernels:mkl:4t", done.stderr)

    def test_inspect_job_record_row_exact_cases(self):
        with tempfile.TemporaryDirectory(prefix="evo2-row-inspect-") as tmp:
            rdir = Path(tmp).resolve() / "results"
            rdir.mkdir()

            # 1. Missing directory / no run.yaml -> (False, False, None).
            self.assertEqual(
                (False, False, None),
                preflight_core.inspect_job_record_row(
                    rdir, "701", expected_suite="colmat-kernels",
                    expected_vendor="mkl", expected_threads="4",
                ),
            )

            # 2. Valid run.yaml + ok CSV row for 4t -> (True, False, path).
            d701 = rdir / "20261225T000000Z-evo2-small-mkl-j701"
            d701.mkdir()
            (d701 / "run.yaml").write_text(json.dumps({
                "suite_id": "colmat-kernels",
                "vendor": {"name": "mkl"},
                "threads": {"counts": [4]},
                "result_files": ["run0-cells.csv"],
            }))
            (d701 / "run0-cells.csv").write_text(
                "regime,family,threads,status\n"
                "gemm-small,gemm,4,ok\n"
            )
            self.assertEqual(
                (True, False, d701 / "run.yaml"),
                preflight_core.inspect_job_record_row(
                    rdir, "701", expected_suite="colmat-kernels",
                    expected_vendor="mkl", expected_threads="4",
                ),
            )
            # Pre-existing run.yaml in `before` is ignored.
            self.assertEqual(
                (False, False, None),
                preflight_core.inspect_job_record_row(
                    rdir, "701", expected_suite="colmat-kernels",
                    expected_vendor="mkl", expected_threads="4",
                    before={str((d701 / "run.yaml").resolve())},
                ),
            )
            # Wrong thread expectation -> (False, False, path).
            self.assertEqual(
                (False, False, d701 / "run.yaml"),
                preflight_core.inspect_job_record_row(
                    rdir, "701", expected_suite="colmat-kernels",
                    expected_vendor="mkl", expected_threads="8",
                ),
            )

            # 3. Header-only CSV (no data rows) -> (False, False, path).
            d702 = rdir / "20261225T000000Z-evo2-small-mkl-j702"
            d702.mkdir()
            (d702 / "run.yaml").write_text(json.dumps({
                "suite_id": "colmat-kernels",
                "vendor": {"name": "mkl"},
                "threads": {"counts": [4]},
                "result_files": ["run0-cells.csv"],
            }))
            (d702 / "run0-cells.csv").write_text("regime,family,threads,status\n")
            self.assertEqual(
                (False, False, d702 / "run.yaml"),
                preflight_core.inspect_job_record_row(
                    rdir, "702", expected_suite="colmat-kernels",
                    expected_vendor="mkl", expected_threads="4",
                ),
            )

            # 4. Failed CSV row -> (True, True, path).
            d703 = rdir / "20261225T000000Z-evo2-small-mkl-j703"
            d703.mkdir()
            (d703 / "run.yaml").write_text(json.dumps({
                "suite_id": "colmat-kernels",
                "vendor": {"name": "mkl"},
                "threads": {"counts": [4]},
                "result_files": ["run0-cells.csv"],
            }))
            (d703 / "run0-cells.csv").write_text(
                "regime,family,threads,status\n"
                "gemm-small,gemm,4,failed\n"
            )
            self.assertEqual(
                (True, True, d703 / "run.yaml"),
                preflight_core.inspect_job_record_row(
                    rdir, "703", expected_suite="colmat-kernels",
                    expected_vendor="mkl", expected_threads="4",
                ),
            )

            # 5. Ambiguous duplicate -j704 directories -> (False, False, None).
            for prefix in ("a", "b"):
                dup = rdir / f"{prefix}-j704"
                dup.mkdir()
                (dup / "run.yaml").write_text(json.dumps({"result_files": ["run0-cells.csv"]}))
                (dup / "run0-cells.csv").write_text("threads,status\n4,ok\n")
            self.assertEqual(
                (False, False, None),
                preflight_core.inspect_job_record_row(rdir, "704", expected_threads="4"),
            )

            # 6. Path traversal in result_files is ignored -> (False, False, path).
            d705 = rdir / "20261225T000000Z-evo2-small-mkl-j705"
            d705.mkdir()
            (d705 / "run.yaml").write_text(json.dumps({
                "suite_id": "colmat-kernels",
                "vendor": {"name": "mkl"},
                "threads": {"counts": [4]},
                "result_files": ["run0-../20261225T000000Z-evo2-small-mkl-j701/run0-cells.csv"],
            }))
            self.assertEqual(
                (False, False, d705 / "run.yaml"),
                preflight_core.inspect_job_record_row(
                    rdir, "705", expected_suite="colmat-kernels",
                    expected_vendor="mkl", expected_threads="4",
                ),
            )

    def test_five_cell_overnight_top_up_keeps_at_least_two_valid_cells_queued_past_invalid_middle(self):
        fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
        fixture.create_checkouts(("small", "mkl"))
        scheduler = FakeSlurmScheduler(fixture, auto_advance=False)
        profile = json.loads(fixture.profile.read_text())
        checkout = str(fixture.repo / "work" / "small-mkl")
        run_record = fixture.root / "topup-record.json"

        planned_jobs = {}
        cells = []
        for threads in ("1", "2", "4", "8", "16"):
            job = {
                "suite": "colmat-kernels",
                "vendor": "mkl",
                "cell": "small",
                "threads": threads,
                "regimes": "linalg-small,gemm-small",
                "walltime": "01:05:00",
                "extra": ["--threads", threads, "--regimes", "linalg-small,gemm-small", "--no-publish"],
                "env": {"EVO2_PYTHON": str(fixture.toolkit_ok)},
                "named": {
                    "cell": "small",
                    "vendor": "mkl",
                    "suite": "colmat-kernels",
                    "checkout": checkout,
                    "script": "scripts/evo2/run.sbatch",
                    "walltime": "01:05:00",
                    "job_name": f"colmat-evo2-small-mkl-{threads}t",
                },
            }
            cid = preflight_core.production_cell_id(job)
            planned_jobs[cid] = job
            cells.append(preflight_core.make_cell_record(job, status=preflight_core.CELL_STATUS_UNSUBMITTED))

        def validate_cell(job):
            if job["threads"] == "4":
                preflight_core.fail(preflight_core.EXIT_USAGE, "middle cell 4t dry run refused")

        record = preflight_core.build_chain_record(cells, smoke_job_id="599", min_queued=2)

        # Tick 0: initial top-up queues 1t and 2t (2 valid cells queued).
        record = preflight_core.top_up_chain(
            profile, record, planned_jobs, min_queued=2,
            row_checker=scheduler.row_checker(), record_path=run_record,
            validator_fn=validate_cell,
        )
        self.assertTrue(record["summary"]["queue_depth_ok"])
        self.assertEqual(2, record["summary"]["queued"])
        self.assertEqual(2, len(scheduler.queued_production_ids()))

        # Tick 1: 1t starts running -> top-up hits invalid 4t, marks it "not run", and
        # immediately queues 8t chained afterany:2t so >=2 valid cells stay queued!
        j1 = scheduler.start_next_eligible()
        self.assertIsNotNone(j1)
        record = preflight_core.top_up_chain(
            profile, record, planned_jobs, min_queued=2,
            row_checker=scheduler.row_checker(), record_path=run_record,
            validator_fn=validate_cell,
        )
        self.assertTrue(record["summary"]["queue_depth_ok"])
        self.assertEqual(2, record["summary"]["queued"])
        self.assertEqual(2, len(scheduler.queued_production_ids()))
        by_id = {c["cell_id"]: c for c in record["cells"]}
        self.assertEqual("not run", by_id["colmat-kernels:mkl:4t"]["status"])
        self.assertEqual(f"afterany:{by_id['colmat-kernels:mkl:2t']['job_id']}",
                         by_id["colmat-kernels:mkl:8t"]["dependency"])

        # Tick 2: 1t finishes (and is later purged past MinJobAge); 2t starts running ->
        # top-up queues 16t chained afterany:8t so 2 valid cells (8t, 16t) stay queued!
        scheduler.finish_job(j1, state="COMPLETED", exit_code="0:0", produced_row=True)
        j2 = scheduler.start_next_eligible()
        record = preflight_core.top_up_chain(
            profile, record, planned_jobs, min_queued=2,
            row_checker=scheduler.row_checker(), record_path=run_record,
            validator_fn=validate_cell,
        )
        self.assertTrue(record["summary"]["queue_depth_ok"])
        self.assertEqual(2, record["summary"]["queued"])
        self.assertEqual(0, record["summary"]["unsubmitted"])

        # Purge completed 1t and finish 2t, 8t, 16t.
        scheduler.purge_job(j1)
        scheduler.finish_job(j2, state="COMPLETED", exit_code="0:0", produced_row=True)
        j4 = scheduler.start_next_eligible()
        scheduler.finish_job(j4, state="COMPLETED", exit_code="0:0", produced_row=True)
        j5 = scheduler.start_next_eligible()
        scheduler.finish_job(j5, state="COMPLETED", exit_code="0:0", produced_row=True)

        final = preflight_core.reconcile_chain_record(
            profile, record, row_checker=scheduler.row_checker(), record_path=run_record,
        )
        self._assert_afterany_only(fixture.sbatch_calls())
        self.assertEqual(
            {
                "colmat-kernels:mkl:1t": "completed",
                "colmat-kernels:mkl:2t": "completed",
                "colmat-kernels:mkl:4t": "not run",
                "colmat-kernels:mkl:8t": "completed",
                "colmat-kernels:mkl:16t": "completed",
            },
            {c["cell_id"]: c["status"] for c in final["cells"]},
        )
        self.assertEqual(0, final["summary"]["failed"])
        self.assertEqual(1, final["summary"]["not_run"])
        self.assertEqual(4, final["summary"]["completed"])

    def test_afterok_dependency_is_refused_and_underfilled_overnight_queue_fails_closed(self):
        fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
        fixture.create_checkouts(("small", "mkl"))
        profile = json.loads(fixture.profile.read_text())
        named = {
            "cell": "small",
            "vendor": "mkl",
            "suite": "colmat-kernels",
            "checkout": str(fixture.repo / "work" / "small-mkl"),
            "walltime": "01:00:00",
            "script": "scripts/evo2/run.sbatch",
            "job_name": "colmat-evo2-small-mkl-2t",
        }
        for forbidden in ("afterok:501", "afterany:501,afterok:502", "afterany:501?afterok:502"):
            with self.subTest(dependency=forbidden):
                with self.assertRaises(preflight_core.PreflightError) as raised:
                    preflight_core.build_sbatch_argv(
                        profile, {**named, "dependency": forbidden}, ["--threads", "2"],
                    )
                self.assertEqual(preflight_core.EXIT_USAGE, raised.exception.code)
                self.assertIn("afterok", raised.exception.message)

        # Forbidden afterok in profile base_args is also refused.
        bad_profile = json.loads(fixture.profile.read_text())
        bad_profile["sbatch"]["base_args"].append("--dependency=afterok:501")
        with self.assertRaises(preflight_core.PreflightError) as raised:
            preflight_core.build_sbatch_argv(bad_profile, named, ["--threads", "2"])
        self.assertEqual(preflight_core.EXIT_USAGE, raised.exception.code)
        self.assertIn("afterok", raised.exception.message)

        # The reason alone does not prove a pending job will never run.
        for reason in ("DependencyNeverSatisfied", "(DependencyNeverSatisfied)"):
            status, detail = preflight_core.classify_cell_status(
                "PENDING", "0:0", slurm_reason=reason,
            )
            self.assertEqual("queued", status)
            self.assertIsNone(detail)

        # If sbatch refuses 4 of 5 cells leaving only 1 valid queued cell (< 2), fail closed
        # with EXIT_SUBMIT while still preserving all 5 cells in the run record.
        FakeSlurmScheduler(
            fixture,
            job_outcomes={"colmat-evo2-small-mkl-1t": {"state": "FAILED", "exit_code": "1:0"}},
            refuse_job_names=[
                "colmat-evo2-small-mkl-2t",
                "colmat-evo2-small-mkl-4t",
                "colmat-evo2-small-mkl-8t",
                "colmat-evo2-small-mkl-16t",
            ],
        )
        run_record = fixture.root / "underfilled-record.json"
        done = fixture.submit_after_dry_run(
            "--suite", "colmat-kernels", "--vendor", "mkl",
            "--run-record", str(run_record),
        )
        self.assertEqual(preflight_core.EXIT_SUBMIT, done.returncode, done.stderr)
        self.assertIn("at least 2 valid queued cells", done.stderr)
        record = json.loads(run_record.read_text())
        self.assertEqual(5, record["summary"]["total"])
        self.assertEqual(0, record["summary"]["queued"])
        self.assertEqual(5, record["summary"]["not_run"])
        accepted, = [cell for cell in record["cells"] if cell["job_id"]]
        self.assertEqual("FAILED", accepted["slurm_state"])
        self.assertFalse(accepted["produced_row"])
        self.assertEqual(0, record["summary"]["failed"])
        self.assertEqual(2, record["summary"]["required_queued"])
        self.assertFalse(record["summary"]["queue_depth_ok"])

    def test_live_accounting_repolls_multiple_empty_responses(self):
        fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
        fixture.create_checkouts(("small", "mkl"))
        scheduler = FakeSlurmScheduler(
            fixture, backend="sacct",
            job_outcomes={"colmat-evo2-small-mkl-1t": {"accounting_misses": 3}},
        )
        path = fixture.root / "accounting-lag-record.json"
        done = fixture.submit_after_dry_run(
            "--suite", "colmat-kernels", "--vendor", "mkl", "--run-record", str(path),
        )
        self.assertEqual(0, done.returncode, done.stderr)
        cells = json.loads(path.read_text())["cells"]
        self.assertEqual(3, scheduler.load()["jobs"][cells[0]["job_id"]]["accounting_missed"])
        self.assertEqual(["completed"] * 5, [cell["status"] for cell in cells])

    def test_persistent_accounting_miss_expires_only_after_grace(self):
        cell = {"cell_id": "test", "job_id": "1", "status": "queued", "slurm_state": "PENDING"}
        now = 0
        queried_at = []

        def query(*args, **kwargs):
            queried_at.append(now)
            return "ACCOUNTING_PENDING", None, "no accounting row"

        def sleep(seconds):
            nonlocal now
            now += seconds

        with (
            mock.patch.object(preflight_core, "query_job_state", side_effect=query),
            mock.patch.object(preflight_core, "_live_job_state", return_value=("MISSING", None, None)) as live,
            mock.patch.object(preflight_core.time, "monotonic", side_effect=lambda: now),
            mock.patch.object(preflight_core.time, "sleep", side_effect=sleep),
        ):
            record = preflight_core.wait_and_reconcile_chain(
                {}, {"cells": [cell]}, backend=(False, None), poll_interval_sec=20,
            )
        self.assertEqual([0, 20, 40, 60], queried_at)
        live.assert_called_once_with({}, "1")
        self.assertEqual("not run", record["cells"][0]["status"])

    def test_live_job_survives_accounting_grace_via_ssh_squeue(self):
        cell = {"cell_id": "test", "job_id": "1", "status": "queued", "slurm_state": "PENDING"}
        profile = {"sbatch": {"program": ["ssh", "cluster", "sbatch"]}}
        seen = []

        def command(argv, **kwargs):
            self.assertEqual(["ssh", "cluster"], argv[:2])
            if argv[2] == "scontrol":
                self.assertEqual(["show", "job", "-o", "1"], argv[3:])
                return subprocess.CompletedProcess(argv, 1, "", "controller unavailable")
            self.assertEqual(["squeue", "-h", "-j", "1", "-o", "%i,%T,%r"], argv[2:])
            return subprocess.CompletedProcess(argv, 0, "1,RUNNING,None\n", "")

        def accounting(*args, **kwargs):
            if len(seen) == 2:
                return "COMPLETED", "0:0", None
            return None, None, None

        def sleep(seconds):
            seen.append(seconds)

        with (
            mock.patch.object(preflight_core, "accounting_status", side_effect=accounting),
            mock.patch.object(preflight_core.subprocess, "run", side_effect=command) as live,
            mock.patch.object(preflight_core.time, "monotonic", side_effect=lambda: sum(seen)),
            mock.patch.object(preflight_core.time, "sleep", side_effect=sleep),
        ):
            record = preflight_core.wait_and_reconcile_chain(
                profile, {"cells": [cell]}, backend=(False, None), poll_interval_sec=60,
            )
        self.assertEqual(2, live.call_count)
        self.assertEqual("completed", record["cells"][0]["status"])
        self.assertEqual("1", record["cells"][0]["job_id"])

    def test_live_accounting_cancels_late_hold_to_release_successor(self):
        self._check_late_hold("CANCELLED")

    def test_live_accounting_cancel_race_requeries_actual_terminal_state(self):
        self._check_late_hold("FAILED", cancel_race=True)

    def _check_late_hold(self, expected_state, **outcome):
        fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
        fixture.create_checkouts(("small", "mkl"))
        scheduler = FakeSlurmScheduler(
            fixture, backend="sacct",
            job_outcomes={"colmat-evo2-small-mkl-1t": {"hold_after_successor": True, **outcome}},
        )
        path = fixture.root / "persistent-hold-record.json"
        done = fixture.submit_after_dry_run(
            "--suite", "colmat-kernels", "--vendor", "mkl", "--run-record", str(path),
        )
        self.assertEqual(preflight_core.EXIT_PRODUCTION, done.returncode, done.stderr)
        held, successor, *rest = json.loads(path.read_text())["cells"]
        self.assertEqual(f"afterany:{held['job_id']}", successor["dependency"])
        self.assertEqual(expected_state, scheduler.load()["jobs"][held["job_id"]]["state"])
        self.assertEqual(expected_state, held["slurm_state"])
        self.assertEqual("not run", held["status"])
        if expected_state == "CANCELLED":
            self.assertIn("DependencyNeverSatisfied", held["reason"])
        self.assertTrue(all(cell["status"] == "completed" for cell in [successor, *rest]))

    def test_live_accounting_leaves_temporary_hold_queued_with_successor(self):
        fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
        fixture.create_checkouts(("small", "mkl"))
        scheduler = FakeSlurmScheduler(
            fixture, backend="sacct",
            job_outcomes={"colmat-evo2-small-mkl-1t": {"hold_after_successor": True, "temporary_hold": True}},
        )
        path = fixture.root / "late-hold-record.json"
        done = fixture.submit_after_dry_run(
            "--suite", "colmat-kernels", "--vendor", "mkl", "--run-record", str(path),
        )
        self.assertEqual(0, done.returncode, done.stderr)
        held, successor, *rest = json.loads(path.read_text())["cells"]
        self.assertEqual(f"afterany:{held['job_id']}", successor["dependency"])
        job = scheduler.load()["jobs"][held["job_id"]]
        self.assertTrue(job["temporary_hold_seen"])
        self.assertEqual("COMPLETED", job["state"])
        self.assertTrue(all(cell["status"] == "completed" for cell in [held, successor, *rest]))

    def test_live_accounting_hold_and_inherited_dependency(self):
        fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
        fixture.create_checkouts(("small", "mkl"))
        fixture.env["SBATCH_DEPENDENCY"] = "afterok:42"
        FakeSlurmScheduler(
            fixture, backend="sacct",
            job_outcomes={
                "colmat-evo2-small-mkl-1t": {"state": "FAILED", "exit_code": "1:0"},
                "colmat-evo2-small-mkl-2t": {"held": True},
            },
        )
        path = fixture.root / "accounting-record.json"
        done = fixture.submit_after_dry_run(
            "--suite", "colmat-kernels", "--vendor", "mkl", "--run-record", str(path),
        )
        self.assertEqual(preflight_core.EXIT_PRODUCTION, done.returncode, done.stderr)
        calls = fixture.sbatch_calls()
        self.assertEqual(6, len(calls))
        self.assertTrue(all(c["inherited_dependency"] is None for c in calls))
        self.assertIsNone(calls[0]["dependency"])
        self.assertIsNone(calls[1]["dependency"])
        cells = json.loads(path.read_text())["cells"]
        held = cells[1]
        self.assertEqual(f"afterany:{cells[0]['job_id']}", held["dependency"])
        self.assertEqual("FAILED", cells[0]["slurm_state"])
        self.assertEqual("CANCELLED", held["slurm_state"])
        self.assertEqual("not run", held["status"])
        self.assertIn("DependencyNeverSatisfied", held["reason"])
        self.assertTrue(all(cell["status"] == "completed" for cell in cells[2:]))

    def test_five_cell_top_up_replenishes_after_queued_cell_cancelled_and_invalid_middle(self):
        fixture = Fixture(self, thread_rows=FIVE_THREAD_ROWS)
        fixture.create_checkouts(("small", "mkl"))
        scheduler = FakeSlurmScheduler(fixture, auto_advance=False)
        profile = json.loads(fixture.profile.read_text())
        checkout = str(fixture.repo / "work" / "small-mkl")
        run_record = fixture.root / "cancel-replenish-record.json"

        planned_jobs = {}
        cells = []
        for threads in ("1", "2", "4", "8", "16"):
            job = {
                "suite": "colmat-kernels",
                "vendor": "mkl",
                "cell": "small",
                "threads": threads,
                "regimes": "linalg-small,gemm-small",
                "walltime": "01:05:00",
                "extra": ["--threads", threads, "--regimes", "linalg-small,gemm-small", "--no-publish"],
                "env": {"EVO2_PYTHON": str(fixture.toolkit_ok)},
                "named": {
                    "cell": "small",
                    "vendor": "mkl",
                    "suite": "colmat-kernels",
                    "checkout": checkout,
                    "script": "scripts/evo2/run.sbatch",
                    "walltime": "01:05:00",
                    "job_name": f"colmat-evo2-small-mkl-{threads}t",
                },
            }
            cid = preflight_core.production_cell_id(job)
            planned_jobs[cid] = job
            cells.append(preflight_core.make_cell_record(job, status=preflight_core.CELL_STATUS_UNSUBMITTED))

        def validate_cell(job):
            if job["threads"] == "4":
                preflight_core.fail(preflight_core.EXIT_USAGE, "middle cell 4t invalid")

        record = preflight_core.build_chain_record(cells, smoke_job_id="599", min_queued=2)
        record = preflight_core.top_up_chain(
            profile, record, planned_jobs, min_queued=2,
            row_checker=scheduler.row_checker(), record_path=run_record,
            validator_fn=validate_cell,
        )
        # 1t starts running, and queued 2t gets cancelled before running.
        j1 = scheduler.start_next_eligible()
        by_id = {c["cell_id"]: c for c in record["cells"]}
        j2 = by_id["colmat-kernels:mkl:2t"]["job_id"]
        scheduler.finish_job(j2, state="CANCELLED", exit_code="0:0", produced_row=False)

        # Top-up sees 0 queued while 1t runs, skips invalid 4t ("not run"), and queues 8t + 16t
        # chained afterany on the still-running j1 so >=2 valid cells stay queued overnight.
        record = preflight_core.top_up_chain(
            profile, record, planned_jobs, min_queued=2,
            row_checker=scheduler.row_checker(), record_path=run_record,
            validator_fn=validate_cell,
        )
        self.assertTrue(record["summary"]["queue_depth_ok"])
        self.assertEqual(2, record["summary"]["queued"])
        self.assertEqual(2, len(scheduler.queued_production_ids()))
        by_id = {c["cell_id"]: c for c in record["cells"]}
        self.assertEqual("not run", by_id["colmat-kernels:mkl:2t"]["status"])
        self.assertEqual("not run", by_id["colmat-kernels:mkl:4t"]["status"])
        self.assertEqual(f"afterany:{j1}", by_id["colmat-kernels:mkl:8t"]["dependency"])
        self.assertEqual(
            f"afterany:{by_id['colmat-kernels:mkl:8t']['job_id']}",
            by_id["colmat-kernels:mkl:16t"]["dependency"],
        )

        # Finish 1t, 8t, 16t and verify final reconciled run record.
        scheduler.finish_job(j1, state="COMPLETED", exit_code="0:0", produced_row=True)
        j4 = scheduler.start_next_eligible()
        scheduler.finish_job(j4, state="COMPLETED", exit_code="0:0", produced_row=True)
        j5 = scheduler.start_next_eligible()
        scheduler.finish_job(j5, state="COMPLETED", exit_code="0:0", produced_row=True)
        final = preflight_core.reconcile_chain_record(
            profile, record, row_checker=scheduler.row_checker(), record_path=run_record,
        )
        self._assert_afterany_only(fixture.sbatch_calls())
        self.assertEqual(
            {
                "colmat-kernels:mkl:1t": "completed",
                "colmat-kernels:mkl:2t": "not run",
                "colmat-kernels:mkl:4t": "not run",
                "colmat-kernels:mkl:8t": "completed",
                "colmat-kernels:mkl:16t": "completed",
            },
            {c["cell_id"]: c["status"] for c in final["cells"]},
        )
        self.assertEqual(0, final["summary"]["failed"])
        self.assertEqual(2, final["summary"]["not_run"])
        self.assertEqual(3, final["summary"]["completed"])


if __name__ == "__main__":
    unittest.main()

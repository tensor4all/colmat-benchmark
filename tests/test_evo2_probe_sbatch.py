"""Offline hermetic tests for scripts/evo2/probe.sbatch (#269, #271)."""
import json
import os
from pathlib import Path
import shutil
import site
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
EVO2_DIR = ROOT / "scripts" / "evo2"
COMMON_SH = EVO2_DIR / "common.sh"
PROBE_SBATCH = EVO2_DIR / "probe.sbatch"

EVO2_CPUINFO = (
    "processor\t: 0\n"
    "vendor_id\t: AuthenticAMD\n"
    "model name\t: AMD Ryzen AI MAX+ 395 w/ Radeon 8060S\n"
)


def _parse_cpu_list(spec: str) -> list[int]:
    cpus: list[int] = []
    for part in spec.split(","):
        if "-" in part:
            lo, hi = part.split("-")
            cpus.extend(range(int(lo), int(hi) + 1))
        else:
            cpus.append(int(part))
    return cpus


def make_synthetic_evo2_host(
    root: Path,
    *,
    cpuinfo: str = EVO2_CPUINFO,
    online: str = "0-15",
    smt_active: str = "0",
    whole_boost: str = "1",
    per_cpu_boost: dict[int, str] | None = None,
    cur_freq: dict[int, str] | None = None,
    max_freq: dict[int, str] | None = None,
    governor: dict[int, str] | None = None,
    allowed_cpus: str = "0-15",
) -> Path:
    proc = root / "proc"
    (proc / "self").mkdir(parents=True, exist_ok=True)
    (proc / "cpuinfo").write_text(cpuinfo, encoding="utf-8")
    (proc / "self" / "status").write_text(
        f"Name:\tbash\nPid:\t1234\nCpus_allowed_list:\t{allowed_cpus}\n",
        encoding="utf-8",
    )

    cpu_dir = root / "sys" / "devices" / "system" / "cpu"
    (cpu_dir / "cpufreq").mkdir(parents=True, exist_ok=True)
    (cpu_dir / "online").write_text(online + "\n", encoding="utf-8")
    (cpu_dir / "smt").mkdir(parents=True, exist_ok=True)
    (cpu_dir / "smt" / "active").write_text(smt_active + "\n", encoding="utf-8")
    (cpu_dir / "cpufreq" / "boost").write_text(whole_boost + "\n", encoding="utf-8")

    cpus = _parse_cpu_list(online)
    per_cpu_boost = per_cpu_boost if per_cpu_boost is not None else {c: "0" for c in cpus}
    cur_freq = cur_freq if cur_freq is not None else {c: "2994000" for c in cpus}
    max_freq = max_freq if max_freq is not None else {c: "3000000" for c in cpus}
    governor = governor if governor is not None else {c: "performance" for c in cpus}

    for c in cpus:
        cf = cpu_dir / f"cpu{c}" / "cpufreq"
        cf.mkdir(parents=True, exist_ok=True)
        if c in per_cpu_boost:
            (cf / "boost").write_text(per_cpu_boost[c] + "\n", encoding="utf-8")
        if c in cur_freq:
            (cf / "scaling_cur_freq").write_text(cur_freq[c] + "\n", encoding="utf-8")
        if c in max_freq:
            (cf / "scaling_max_freq").write_text(max_freq[c] + "\n", encoding="utf-8")
        if c in governor:
            (cf / "scaling_governor").write_text(governor[c] + "\n", encoding="utf-8")
    return root


def make_fake_probe_checkout(checkout: Path, state_dir: Path) -> Path:
    scripts = checkout / "scripts"
    evo2_dst = scripts / "evo2"
    probes_dir = checkout / "benchmarks" / "probes"
    tuning_dir = checkout / "benchmarks" / "tuning"
    bench_scripts = checkout / "benchmarks" / "scripts"
    for d in (evo2_dst, probes_dir, tuning_dir, bench_scripts):
        d.mkdir(parents=True, exist_ok=True)

    shutil.copy2(COMMON_SH, evo2_dst / "common.sh")
    shutil.copy2(PROBE_SBATCH, evo2_dst / "probe.sbatch")
    for name in ("profiles.yaml", "campaign.yaml"):
        shutil.copy2(ROOT / "benchmarks" / name, checkout / "benchmarks" / name)
    (scripts / "probe_grid.py").write_text(
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "with (state / 'validate_calls.jsonl').open('a') as f:\n"
        "    f.write(json.dumps({'tool': 'probe_grid.py', 'argv': sys.argv[1:]}) + '\\n')\n",
        encoding="utf-8",
    )
    (scripts / "probe_record.py").write_text(
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "with (state / 'validate_calls.jsonl').open('a') as f:\n"
        "    f.write(json.dumps({'tool': 'probe_record.py', 'argv': sys.argv[1:]}) + '\\n')\n",
        encoding="utf-8",
    )

    # Copy real T2 (pending) and T3 (wired) grids.
    shutil.copy2(ROOT / "benchmarks" / "probes" / "T2-team-decomposition.yaml", probes_dir / "T2-team-decomposition.yaml")
    shutil.copy2(ROOT / "benchmarks" / "probes" / "T3-width-choice.yaml", probes_dir / "T3-width-choice.yaml")
    shutil.copy2(ROOT / "benchmarks" / "tuning" / "gemm-f64.yaml", tuning_dir / "gemm-f64.yaml")

    # Create wired mock grids for T1 (idle_gate: required) and T1c (idle_gate: skip).
    (probes_dir / "T1-team-sync.yaml").write_text(
        "schema: colmat-probe-grid/1\n"
        "schema_version: 1\n"
        "id: T1-team-sync\n"
        "class: T1\n"
        "probe: team-sync-overhead\n"
        "idle_gate: required\n"
        "producer:\n"
        "  status: wired\n"
        "  entrypoint: scripts/probe_t1.py\n",
        encoding="utf-8",
    )
    (probes_dir / "T1c-team-contention.yaml").write_text(
        "schema: colmat-probe-grid/1\n"
        "schema_version: 1\n"
        "id: T1c-team-contention\n"
        "class: T1c\n"
        "probe: team-sync-contention\n"
        "idle_gate: skip\n"
        "producer:\n"
        "  status: wired\n"
        "  entrypoint: scripts/probe_t1c.py\n",
        encoding="utf-8",
    )

    # Stub idle_cpus.py
    (bench_scripts / "idle_cpus.py").write_text(
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "with (state / 'idle_calls.jsonl').open('a') as f:\n"
        "    f.write(json.dumps({'argv': sys.argv[1:]}) + '\\n')\n"
        "if sys.argv[1] == 'who':\n"
        "    print('foreign (1) [999/999: stress]', file=sys.stderr)\n"
        "    sys.exit(0)\n"
        "if sys.argv[1] == 'check':\n"
        "    rc = int(os.environ.get('TEST_IDLE_RC', '0'))\n"
        "    if rc == 1:\n"
        "        print('cpu0 busy=0.500', file=sys.stderr)\n"
        "    sys.exit(rc)\n"
        "sys.exit(2)\n",
        encoding="utf-8",
    )

    # Shared stub producer script recording invocation + optional host mutation.
    stub_body = (
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "info = {\n"
        "    'script': pathlib.Path(sys.argv[0]).name,\n"
        "    'argv': sys.argv[1:],\n"
        "    'PINNED_PLACEMENT': os.environ.get('PINNED_PLACEMENT'),\n"
        "    'RUSTFLAGS': os.environ.get('RUSTFLAGS'),\n"
        "    'CARGO_BUILD_JOBS': os.environ.get('CARGO_BUILD_JOBS'),\n"
        "}\n"
        "(state / 'producer.json').write_text(json.dumps(info))\n"
        "mutate = os.environ.get('TEST_MUTATE_DURING_PROBE', '')\n"
        "if mutate:\n"
        "    rel, val = mutate.split('=', 1)\n"
        "    (pathlib.Path(os.environ['EVO2_HOST_ROOT']) / rel).write_text(val + '\\n')\n"
        "emit = os.environ.get('TEST_EMIT_FILE', '')\n"
        "if emit and '--out' in sys.argv:\n"
        "    out_dir = pathlib.Path(sys.argv[sys.argv.index('--out') + 1])\n"
        "    (out_dir / emit).write_text('{}\\n', encoding='utf-8')\n"
        "sys.exit(int(os.environ.get('TEST_PRODUCER_RC', '0')))\n"
    )
    for name in ("tune_sweep.py", "probe_t1.py", "probe_t1c.py"):
        p = scripts / name
        p.write_text(stub_body, encoding="utf-8")
        p.chmod(0o755)
    return checkout


class TestEvo2ProbeSbatch(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="test-evo2-probe-"))
        self.host_root = make_synthetic_evo2_host(self.tmp / "host")
        self.state_dir = self.tmp / "state"
        self.state_dir.mkdir()
        self.checkout = make_fake_probe_checkout(self.tmp / "checkout", self.state_dir)
        self.work_root = self.tmp / "work" / "colmat-probes-evo2"

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _run_probe(self, args: list[str], extra_env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
        env = {
            "PATH": os.environ.get("PATH", "/usr/bin:/bin"),
            "HOME": str(self.tmp),
            "PYTHONUSERBASE": site.getuserbase(),
            "SLURM_JOB_ID": "42420",
            "SLURM_JOB_PARTITION": "perf",
            "SLURM_TIMELIMIT": "00:30:00",
            "EVO2_HOST_ROOT": str(self.host_root),
            "EVO2_CHECKOUT": str(self.checkout),
            "EVO2_PROBE_WORK_ROOT": str(self.work_root),
            "EVO2_PYTHON": sys.executable,
            "EVO2_DISABLE_SQUEUE": "1",
            "EVO2_SKIP_POST_VALIDATE": "1",
            "PINNED_RETRIES": "1",
            "PINNED_WAIT": "0",
            "TEST_STATE_DIR": str(self.state_dir),
        }
        if extra_env:
            for k, v in extra_env.items():
                if v is None:
                    env.pop(k, None)
                else:
                    env[k] = v
        return subprocess.run(
            ["bash", str(self.checkout / "scripts" / "evo2" / "probe.sbatch"), *args],
            cwd=str(self.checkout),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_bash_syntax_ok(self) -> None:
        res = subprocess.run(["bash", "-n", str(PROBE_SBATCH)], capture_output=True, text=True, check=False)
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_refuses_outside_slurm(self) -> None:
        res = self._run_probe(["T3-width-choice"], extra_env={"SLURM_JOB_ID": None})
        self.assertEqual(res.returncode, 2)
        self.assertIn("SLURM_JOB_ID", res.stderr)

    def test_refuses_multiple_grids_or_zero_grids(self) -> None:
        res0 = self._run_probe([])
        self.assertEqual(res0.returncode, 2)
        res2 = self._run_probe(["T3-width-choice", "T1-team-sync"])
        self.assertEqual(res2.returncode, 2)
        self.assertIn("one probe grid per Slurm job", res2.stderr)

    def test_refuses_perf_walltime_above_60m(self) -> None:
        res = self._run_probe(["T3-width-choice"], extra_env={"SLURM_TIMELIMIT": "01:00:01"})
        self.assertEqual(res.returncode, 2)
        self.assertIn("60m", res.stderr)

    def test_refuses_pending_grid(self) -> None:
        res = self._run_probe(["T2-team-decomposition"])
        self.assertEqual(res.returncode, 2)
        self.assertIn("producer.status='pending'", res.stderr)

    def test_refuses_slot_directory_output(self) -> None:
        res = self._run_probe(
            ["--out-dir", "/home/shinaoka/projects/workers/minisforum-w2/bad-out", "T3-width-choice"]
        )
        self.assertEqual(res.returncode, 2)
        self.assertIn("worker slot directory", res.stderr)

        # Symlink pointing inside a worker slot directory must also be refused.
        slot_target = self.tmp / "projects" / "workers" / "minisforum-w2" / "target-out"
        slot_target.mkdir(parents=True, exist_ok=True)
        link_out = self.tmp / "work" / "sneaky-link"
        link_out.parent.mkdir(parents=True, exist_ok=True)
        link_out.symlink_to(slot_target)
        res_link = self._run_probe(["--out-dir", str(link_out / "sub"), "T3-width-choice"])
        self.assertEqual(res_link.returncode, 2)
        self.assertIn("worker slot directory", res_link.stderr)

    def test_refuses_non_python_entrypoint(self) -> None:
        sh_dir = self.checkout / "driver-bench"
        sh_dir.mkdir(parents=True, exist_ok=True)
        (sh_dir / "run.sh").write_text("#!/usr/bin/env bash\nexit 0\n", encoding="utf-8")
        (self.checkout / "benchmarks" / "probes" / "V-driver-validation.yaml").write_text(
            "schema: colmat-probe-grid/1\n"
            "schema_version: 1\n"
            "id: V-driver-validation\n"
            "class: V\n"
            "probe: driver-bench\n"
            "idle_gate: required\n"
            "producer:\n"
            "  status: wired\n"
            "  entrypoint: driver-bench/run.sh\n",
            encoding="utf-8",
        )
        res = self._run_probe(["V-driver-validation"])
        self.assertEqual(res.returncode, 2)
        self.assertIn("non-Python entrypoint", res.stderr)

    def test_refuses_safety_bypass_and_native_flags_after_dashdash(self) -> None:
        for bad in (["--allow-boost"], ["--unpinned"], ["--target-cpu=native"], ["--target-cpu", "native"], ["--slurm-job-id", "99"]):
            res = self._run_probe(["T3-width-choice", "--", *bad])
            self.assertEqual(res.returncode, 2, f"expected refusal for {bad}, got {res.returncode}: {res.stderr}")

    def test_power_state_boost_and_governor_guards(self) -> None:
        # Boost=1 on one CPU must fail closed via 2-arg evo2_check_power_state.
        (self.host_root / "sys/devices/system/cpu/cpu3/cpufreq/boost").write_text("1\n", encoding="utf-8")
        res = self._run_probe(["T3-width-choice"])
        self.assertEqual(res.returncode, 2)
        self.assertIn("boost must be 0", res.stderr)

        # Restore boost=0, break governor on cpu0.
        (self.host_root / "sys/devices/system/cpu/cpu3/cpufreq/boost").write_text("0\n", encoding="utf-8")
        (self.host_root / "sys/devices/system/cpu/cpu0/cpufreq/scaling_governor").write_text("powersave\n", encoding="utf-8")
        res2 = self._run_probe(["T3-width-choice"])
        self.assertEqual(res2.returncode, 2)
        self.assertIn("scaling_governor", res2.stderr)

    def test_idle_gate_required_exits_75_when_busy(self) -> None:
        res = self._run_probe(["T1-team-sync"], extra_env={"TEST_IDLE_RC": "1"})
        self.assertEqual(res.returncode, 75, res.stderr)
        self.assertFalse((self.state_dir / "producer.json").exists())

    def test_idle_gate_skip_for_t1c_runs_without_idle_check(self) -> None:
        res = self._run_probe(["T1c-team-contention"], extra_env={"TEST_IDLE_RC": "1"})
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertFalse((self.state_dir / "idle_calls.jsonl").exists())
        info = json.loads((self.state_dir / "producer.json").read_text(encoding="utf-8"))
        self.assertEqual(info["script"], "probe_t1c.py")
        self.assertIn("--slurm-job-id", info["argv"])
        self.assertIn("42420", info["argv"])
        self.assertEqual(info["PINNED_PLACEMENT"], "allocated")

    def test_t3_width_choice_end_to_end_and_cpu_mhz_snapshots(self) -> None:
        res = self._run_probe(
            ["T3-width-choice", "--", "--sets", "2"],
            extra_env={"RUSTFLAGS": "-C target-cpu=native"},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        info = json.loads((self.state_dir / "producer.json").read_text(encoding="utf-8"))
        self.assertEqual(info["script"], "tune_sweep.py")
        self.assertIsNone(info["RUSTFLAGS"])
        self.assertIn("--profile", info["argv"])
        self.assertIn("evo2-zen5-16c-smt-off", info["argv"])
        self.assertIn("--sets", info["argv"])

        out_dir = self.work_root / "T3-width-choice-job-42420"
        pre = json.loads((out_dir / "evo2_cpu_freq_pre.json").read_text(encoding="utf-8"))
        post = json.loads((out_dir / "evo2_cpu_freq_post.json").read_text(encoding="utf-8"))
        self.assertEqual(pre["phase"], "pre-probe")
        self.assertEqual(post["phase"], "post")
        self.assertAlmostEqual(pre["cur_mhz_min"], 2994.0)
        self.assertAlmostEqual(pre["max_mhz_min"], 3000.0)
        self.assertEqual(len(pre["allocated_cpus"]), 16)

    def test_post_probe_power_drift_fails_closed(self) -> None:
        res = self._run_probe(
            ["T1-team-sync"],
            extra_env={
                "TEST_MUTATE_DURING_PROBE": "sys/devices/system/cpu/cpu0/cpufreq/scaling_governor=powersave"
            },
        )
        self.assertEqual(res.returncode, 2)
        self.assertIn("post-measurement power drift", res.stderr)

    def test_refuses_relative_out_dir_inside_worker_slot_checkout(self) -> None:
        slot_checkout = make_fake_probe_checkout(
            self.tmp / "projects" / "workers" / "minisforum-w2" / "colmat-benchmark",
            self.state_dir,
        )
        res = self._run_probe(
            ["--out-dir", "relative-bad-out", "T3-width-choice"],
            extra_env={"EVO2_CHECKOUT": str(slot_checkout)},
        )
        self.assertEqual(res.returncode, 2)
        self.assertIn("worker slot directory", res.stderr)

    def test_post_validate_invokes_validators_and_refuses_missing_records(self) -> None:
        # Missing records without --dry-run must fail closed.
        res_empty = self._run_probe(
            ["T1-team-sync"],
            extra_env={"EVO2_SKIP_POST_VALIDATE": "0"},
        )
        self.assertEqual(res_empty.returncode, 2)
        self.assertIn("wrote neither records.jsonl nor samples.jsonl", res_empty.stderr)

        # --dry-run skips post-validation cleanly.
        res_dry = self._run_probe(
            ["T1-team-sync", "--", "--dry-run"],
            extra_env={"EVO2_SKIP_POST_VALIDATE": "0"},
        )
        self.assertEqual(res_dry.returncode, 0, res_dry.stderr)

        # Native records.jsonl triggers probe_record.py validate + probe_grid.py check-records.
        res_rec = self._run_probe(
            ["T1-team-sync"],
            extra_env={"EVO2_SKIP_POST_VALIDATE": "0", "TEST_EMIT_FILE": "records.jsonl"},
        )
        self.assertEqual(res_rec.returncode, 0, res_rec.stderr)
        calls = [
            json.loads(line)
            for line in (self.state_dir / "validate_calls.jsonl").read_text(encoding="utf-8").splitlines()
        ]
        self.assertEqual([c["tool"] for c in calls], ["probe_record.py", "probe_grid.py"])
        self.assertIn("validate", calls[0]["argv"])
        self.assertIn("check-records", calls[1]["argv"])

        # Legacy samples.jsonl (T3 tune_sweep) passes explicit --class T3 to both validators.
        (self.state_dir / "validate_calls.jsonl").unlink()
        res_samp = self._run_probe(
            ["T3-width-choice"],
            extra_env={"EVO2_SKIP_POST_VALIDATE": "0", "TEST_EMIT_FILE": "samples.jsonl"},
        )
        self.assertEqual(res_samp.returncode, 0, res_samp.stderr)
        calls_t3 = [
            json.loads(line)
            for line in (self.state_dir / "validate_calls.jsonl").read_text(encoding="utf-8").splitlines()
        ]
        self.assertEqual([c["tool"] for c in calls_t3], ["probe_record.py", "probe_grid.py"])
        self.assertIn("--class", calls_t3[0]["argv"])
        self.assertIn("T3", calls_t3[0]["argv"])
        self.assertIn("--class", calls_t3[1]["argv"])
        self.assertIn("T3", calls_t3[1]["argv"])


if __name__ == "__main__":
    unittest.main()

"""Offline tests for scripts/evo2/{run.sbatch,perf.sbatch,common.sh}.

Everything runs against a synthetic filesystem root (EVO2_HOST_ROOT), fake Slurm environment
variables, and stub build/recorder/idle-gate scripts inside a temporary directory. No live host
sysfs, Slurm daemon, SSH connection, or network is touched.
"""
import csv
import importlib.util
import json
import os
import re
from pathlib import Path
import shutil
import site
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parents[1]
EVO2_DIR = ROOT / "scripts" / "evo2"
RUN_SBATCH = EVO2_DIR / "run.sbatch"
PERF_SBATCH = EVO2_DIR / "perf.sbatch"
PROBE_SBATCH = EVO2_DIR / "probe.sbatch"
P100_SBATCH = EVO2_DIR / "p100.sbatch"
SVD_THIN_271_SBATCH = EVO2_DIR / "svd_thin_271.sbatch"
COMMON_SH = EVO2_DIR / "common.sh"
P269_T1_SBATCH = EVO2_DIR / "p269" / "t1.sbatch"

EVO2_CPUINFO = (
    "processor\t: 0\n"
    "vendor_id\t: AuthenticAMD\n"
    "model name\t: AMD Ryzen AI MAX+ 395 w/ Radeon 8060S\n"
)


def parse_cpu_list(spec: str) -> list[int]:
    cpus: list[int] = []
    for part in spec.split(","):
        if "-" in part:
            lo, hi = part.split("-")
            cpus.extend(range(int(lo), int(hi) + 1))
        else:
            cpus.append(int(part))
    return cpus


def make_synthetic_host(
    root: Path,
    *,
    cpuinfo: str | None = EVO2_CPUINFO,
    online: str | None = "0-15",
    smt_active: str | None = "0",
    whole_boost: str | None = "1",
    per_cpu_boost: dict[int, str | None] | None = None,
    max_freq: dict[int, str | None] | None = None,
    governor: dict[int, str | None] | None = None,
    allowed_cpus: str | None = "0-15",
) -> Path:
    """Create a synthetic /proc and /sys tree under `root`."""
    proc = root / "proc"
    (proc / "self").mkdir(parents=True, exist_ok=True)
    if cpuinfo is not None:
        (proc / "cpuinfo").write_text(cpuinfo)
    if allowed_cpus is not None:
        (proc / "self" / "status").write_text(
            f"Name:\tbash\nPid:\t1234\nCpus_allowed_list:\t{allowed_cpus}\n"
        )

    cpu_dir = root / "sys" / "devices" / "system" / "cpu"
    (cpu_dir / "cpufreq").mkdir(parents=True, exist_ok=True)
    if online is not None:
        (cpu_dir / "online").write_text(online + "\n")
        cpus = parse_cpu_list(online)
    else:
        cpus = []

    if smt_active is not None:
        (cpu_dir / "smt").mkdir(parents=True, exist_ok=True)
        (cpu_dir / "smt" / "active").write_text(smt_active + "\n")

    if whole_boost is not None:
        (cpu_dir / "cpufreq" / "boost").write_text(whole_boost + "\n")

    if per_cpu_boost is None:
        per_cpu_boost = {c: "0" for c in cpus}
    if max_freq is None:
        max_freq = {c: "3000000" for c in cpus}
    if governor is None:
        governor = {c: "performance" for c in cpus}

    for c in cpus:
        cf = cpu_dir / f"cpu{c}" / "cpufreq"
        cf.mkdir(parents=True, exist_ok=True)
        if c in per_cpu_boost and per_cpu_boost[c] is not None:
            (cf / "boost").write_text(per_cpu_boost[c] + "\n")
        if c in max_freq and max_freq[c] is not None:
            (cf / "scaling_max_freq").write_text(max_freq[c] + "\n")
        if c in governor and governor[c] is not None:
            (cf / "scaling_governor").write_text(governor[c] + "\n")

    return root


def make_fake_checkout(
    checkout: Path,
    state_dir: Path,
    *,
    aocl_ok: bool = True,
    record_rc: int = 0,
    mutate_during_record: str = "",
    placement: str | None = None,
) -> Path:
    """Create a minimal per-cell checkout with stub scripts that record their invocations."""
    scripts = checkout / "scripts"
    bench_scripts = checkout / "benchmarks" / "scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    bench_scripts.mkdir(parents=True, exist_ok=True)
    (checkout / "extern" / "colmat").mkdir(parents=True, exist_ok=True)
    (checkout / "extern" / "upstream-faer").mkdir(parents=True, exist_ok=True)

    # Copy real evo2 scripts into checkout so spool / --chdir lookup works too.
    evo2_dst = scripts / "evo2"
    evo2_dst.mkdir(parents=True, exist_ok=True)
    for src in (COMMON_SH, RUN_SBATCH, PERF_SBATCH):
        shutil.copy2(src, evo2_dst / src.name)

    # The wrapper reads the job's placement and declared CPU sets from the profile/suite
    # declarations (the toolkit descriptor resolves bare names against the toolkit package),
    # so the checkout needs the campaign's own descriptor and suite files.
    for name in ("profiles.yaml", "campaign.yaml"):
        shutil.copy2(ROOT / "benchmarks" / name, checkout / "benchmarks" / name)
    shutil.copytree(ROOT / "benchmarks" / "suites", checkout / "benchmarks" / "suites", dirs_exist_ok=True)
    if placement is not None:
        # Rewrite the inline `evo2-zen5-16c-smt-off` declaration (the first `placement:` in the file)
        # to a different value, or drop it so the descriptor-default (`allocated`) applies.
        profiles = checkout / "benchmarks" / "profiles.yaml"
        text = profiles.read_text()
        old = "    placement: allocated\n"
        assert old in text, "profiles.yaml no longer declares evo2-zen5-16c-smt-off inline"
        profiles.write_text(text.replace(old, f"    placement: {placement}\n" if placement else "", 1))

    # Stub idle_cpus.py
    idle_stub = bench_scripts / "idle_cpus.py"
    idle_stub.write_text(
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "log = state / 'idle_calls.jsonl'\n"
        "with log.open('a') as f:\n"
        "    f.write(json.dumps({'argv': sys.argv[1:]}) + '\\n')\n"
        "cmd = sys.argv[1]\n"
        "if cmd == 'who':\n"
        "    print(f'idle_cpus: running on cpus {sys.argv[2]}: own tree (0) []; foreign (1) [999/999: stress]', file=sys.stderr)\n"
        "    sys.exit(0)\n"
        "if cmd == 'check':\n"
        "    rc = int(os.environ.get('TEST_IDLE_RC', '0'))\n"
        "    if rc == 1:\n"
        "        print('cpu0 busy=0.500', file=sys.stderr)\n"
        "    sys.exit(rc)\n"
        "sys.exit(2)\n"
    )

    # Stub resolve_aocl_root.sh
    aocl_stub = scripts / "resolve_aocl_root.sh"
    if aocl_ok:
        aocl_stub.write_text("#!/usr/bin/env bash\necho /opt/AMD/aocl/5.0.0/gcc\n")
    else:
        aocl_stub.write_text("#!/usr/bin/env bash\necho 'no AOCL install' >&2\nexit 1\n")
    aocl_stub.chmod(0o755)

    # Stub build_for_faer_rev.sh
    build_stub = scripts / "build_for_faer_rev.sh"
    build_stub.write_text(
        f"#!{sys.executable}\n"
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "info = {\n"
        "    'argv': sys.argv[1:],\n"
        "    'cwd': os.getcwd(),\n"
        "    'CARGO_BUILD_JOBS': os.environ.get('CARGO_BUILD_JOBS'),\n"
        "    'BENCH_VENDOR': os.environ.get('BENCH_VENDOR'),\n"
        "    'BENCH_BUILD_PROFILE': os.environ.get('BENCH_BUILD_PROFILE'),\n"
        "    'FBENCH_FORK_EXTRA_FEATURES': os.environ.get('FBENCH_FORK_EXTRA_FEATURES'),\n"
        "    'FBENCH_OPENBLAS_SYSTEM': os.environ.get('FBENCH_OPENBLAS_SYSTEM'),\n"
        "    'FBENCH_TARGET_CPU': os.environ.get('FBENCH_TARGET_CPU'),\n"
        "    'FBENCH_TARGET_FEATURES': os.environ.get('FBENCH_TARGET_FEATURES'),\n"
        "    'RUSTFLAGS': os.environ.get('RUSTFLAGS'),\n"
        "    'CARGO_ENCODED_RUSTFLAGS': os.environ.get('CARGO_ENCODED_RUSTFLAGS'),\n"
        "    'AOCL_ROOT': os.environ.get('AOCL_ROOT'),\n"
        "    'PINNED_PLACEMENT': os.environ.get('PINNED_PLACEMENT'),\n"
        "    'PINNED_EVIDENCE_DIR': os.environ.get('PINNED_EVIDENCE_DIR'),\n"
        "}\n"
        "(state / 'build.json').write_text(json.dumps(info))\n"
        "mutate = os.environ.get('TEST_MUTATE_DURING_BUILD', '')\n"
        "if mutate:\n"
        "    rel, val = mutate.split('=', 1)\n"
        "    target = pathlib.Path(os.environ['EVO2_HOST_ROOT']) / rel\n"
        "    target.write_text(val + '\\n')\n"
        "sys.exit(int(os.environ.get('TEST_BUILD_RC', '0')))\n"
    )
    build_stub.chmod(0o755)

    # Stub record_run.py
    record_stub = scripts / "record_run.py"
    record_stub.write_text(
        "import json, os, pathlib, sys\n"
        "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
        "info = {\n"
        "    'argv': sys.argv[1:],\n"
        "    'cwd': os.getcwd(),\n"
        "    'PINNED_PLACEMENT': os.environ.get('PINNED_PLACEMENT'),\n"
        "    'PINNED_EVIDENCE_DIR': os.environ.get('PINNED_EVIDENCE_DIR'),\n"
        "    'PINNED_RETRIES': os.environ.get('PINNED_RETRIES'),\n"
        "    'PINNED_WAIT': os.environ.get('PINNED_WAIT'),\n"
        "    'CARGO_BUILD_JOBS': os.environ.get('CARGO_BUILD_JOBS'),\n"
        "    'BENCH_BUILD_PROFILE': os.environ.get('BENCH_BUILD_PROFILE'),\n"
        "    'FBENCH_FORK_EXTRA_FEATURES': os.environ.get('FBENCH_FORK_EXTRA_FEATURES'),\n"
        "    'FBENCH_OPENBLAS_SYSTEM': os.environ.get('FBENCH_OPENBLAS_SYSTEM'),\n"
        "    'FBENCH_TARGET_CPU': os.environ.get('FBENCH_TARGET_CPU'),\n"
        "    'FBENCH_TARGET_FEATURES': os.environ.get('FBENCH_TARGET_FEATURES'),\n"
        "    'RUSTFLAGS': os.environ.get('RUSTFLAGS'),\n"
        "    'CARGO_ENCODED_RUSTFLAGS': os.environ.get('CARGO_ENCODED_RUSTFLAGS'),\n"
        "    'AOCL_ROOT': os.environ.get('AOCL_ROOT'),\n"
        "}\n"
        "(state / 'record.json').write_text(json.dumps(info))\n"
        "mutate = os.environ.get('TEST_MUTATE_DURING_RECORD', '')\n"
        "if mutate:\n"
        "    rel, val = mutate.split('=', 1)\n"
        "    target = pathlib.Path(os.environ['EVO2_HOST_ROOT']) / rel\n"
        "    target.write_text(val + '\\n')\n"
        "stage = pathlib.Path(os.environ['EVO2_STAGE_DATA_DIR'])\n"
        "run = stage / sys.argv[1] / sys.argv[2] / 'test-run'\n"
        "run.mkdir(parents=True)\n"
        "(run / 'run.yaml').touch()\n"
        "(run / 'report.md').touch()\n"
        "if not os.environ.get('TEST_UNVALIDATED'):\n"
        "    (run / '.evo2-validated').touch()\n"
        f"sys.exit({record_rc})\n"
    )
    return checkout


def make_fake_bin(
    bindir: Path,
    *,
    nproc_val: str = "16",
    scontrol_timelimit: str | None = None,
    scontrol_rc: int = 0,
) -> Path:
    """Create stub `nproc`, a trap `taskset` that fails if ever invoked, and (optionally) `scontrol`."""
    bindir.mkdir(parents=True, exist_ok=True)
    nproc = bindir / "nproc"
    nproc.write_text(f"#!/usr/bin/env bash\necho {nproc_val}\n")
    nproc.chmod(0o755)

    taskset = bindir / "taskset"
    taskset.write_text(
        "#!/usr/bin/env bash\n"
        "echo 'FATAL: taskset must not be invoked by evo2 Slurm scripts' >&2\n"
        "exit 99\n"
    )
    taskset.chmod(0o755)

    # Stub `srun` simulating Slurm's default lowest-free-CPU binding (`--cpus-per-task=N` -> 0..N-1)
    # unless TEST_SRUN_ALLOWED overrides it (either a plain list or `N:list;...` per thread count).
    srun = bindir / "srun"
    srun.write_text(
        f"#!{sys.executable}\n"
        "import json, os, pathlib, subprocess, sys, tempfile\n"
        "argv = sys.argv[1:]\n"
        "cpus = None\n"
        "i = 0\n"
        "while i < len(argv) and argv[i].startswith('-'):\n"
        "    tok = argv[i]\n"
        "    if tok.startswith('--cpus-per-task='):\n"
        "        cpus = int(tok.split('=', 1)[1])\n"
        "    elif tok == '--cpus-per-task' and i + 1 < len(argv):\n"
        "        cpus = int(argv[i + 1])\n"
        "        i += 1\n"
        "    i += 1\n"
        "cmd = argv[i:]\n"
        "state = os.environ.get('TEST_STATE_DIR')\n"
        "if state:\n"
        "    with (pathlib.Path(state) / 'srun_calls.jsonl').open('a') as f:\n"
        "        f.write(json.dumps({'argv': argv, 'cpus': cpus}) + '\\n')\n"
        "if os.environ.get('TEST_SRUN_FAIL') == '1':\n"
        "    print('srun: error: simulated step failure', file=sys.stderr)\n"
        "    sys.exit(1)\n"
        "override = os.environ.get('TEST_SRUN_ALLOWED', '')\n"
        "bound = None\n"
        "if override:\n"
        "    if ':' in override:\n"
        "        mapping = dict(part.split(':', 1) for part in override.split(';') if ':' in part)\n"
        "        bound = mapping.get(str(cpus))\n"
        "    else:\n"
        "        bound = override\n"
        "if bound is None:\n"
        "    bound = '0' if cpus == 1 else f'0-{cpus - 1}'\n"
        "if cmd and cmd[-1].endswith('/proc/self/status'):\n"
        "    with tempfile.NamedTemporaryFile('w', delete=False) as tf:\n"
        "        tf.write(f'Name:\\tbash\\nCpus_allowed_list:\\t{bound}\\n')\n"
        "        status_tmp = tf.name\n"
        "    try:\n"
        "        rc = subprocess.call([*cmd[:-1], status_tmp])\n"
        "    finally:\n"
        "        os.unlink(status_tmp)\n"
        "    sys.exit(rc)\n"
        "sys.exit(subprocess.call(cmd))\n"
    )
    srun.chmod(0o755)

    if scontrol_timelimit is not None or scontrol_rc:
        # `scontrol show job -o <jobid>` prints one line of Key=Value pairs; only TimeLimit is read.
        # The arguments are asserted (every test that installs this stub runs as job 4242), so a
        # wrapper that queries the scheduler for anything but the job's own record fails loudly.
        scontrol = bindir / "scontrol"
        scontrol.write_text(
            "#!/usr/bin/env bash\n"
            "if [[ $# -ne 4 || $1 != show || $2 != job || $3 != -o || $4 != 4242 ]]; then\n"
            "    echo \"FATAL: unexpected scontrol arguments: $*\" >&2\n"
            "    exit 98\n"
            "fi\n"
            f"if [[ {scontrol_rc} -ne 0 ]]; then\n"
            "    echo 'slurm_load_jobs error: Invalid job id specified' >&2\n"
            f"    exit {scontrol_rc}\n"
            "fi\n"
            "echo 'JobId=4242 JobName=slurm_script "
            f"TimeLimit={scontrol_timelimit} "
            "UserId=evo(1000) Command=/home/evo/slurm_script'\n"
        )
        scontrol.chmod(0o755)
    return bindir


class Evo2SbatchOfflineTest(unittest.TestCase):
    def _run_sbatch(
        self,
        script: Path,
        args: list[str],
        *,
        host_kw: dict | None = None,
        env_overrides: dict[str, str | None] | None = None,
        cell_key: str = "small-mkl",
        nproc_val: str = "16",
        aocl_ok: bool = True,
        record_rc: int = 0,
        mutate_during_record: str = "",
        from_spool: bool = False,
        scontrol_timelimit: str | None = None,
        scontrol_rc: int = 0,
        placement: str | None = None,
    ) -> tuple[subprocess.CompletedProcess, Path, Path]:
        tmp = tempfile.TemporaryDirectory(prefix="evo2-sbatch-test-")
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)

        host_root = make_synthetic_host(root / "host", **(host_kw or {}))
        work_root = root / "work"
        state_dir = root / "state"
        state_dir.mkdir()
        checkout = make_fake_checkout(
            work_root / cell_key,
            state_dir,
            aocl_ok=aocl_ok,
            record_rc=record_rc,
            mutate_during_record=mutate_during_record,
            placement=placement,
        )
        if script == P269_T1_SBATCH:
            p269_dir = checkout / "scripts" / "evo2" / "p269"
            p269_dir.mkdir()
            shutil.copy2(script.with_name("observed_row.py"), p269_dir)
            shutil.copy2(ROOT / "scripts" / "cpu_sets.py", checkout / "scripts")
            grid = Path("benchmarks/probes/T1-team-sync.yaml")
            (checkout / grid).parent.mkdir()
            shutil.copy2(ROOT / grid, checkout / grid)
            # A successful producer that leaves no placement evidence.
            (checkout / "scripts" / "probe_t1.py").write_text("raise SystemExit(0)\n")
        bindir = make_fake_bin(
            root / "bin",
            nproc_val=nproc_val,
            scontrol_timelimit=scontrol_timelimit,
            scontrol_rc=scontrol_rc,
        )

        # Build a clean environment with no leaked SLURM_*, PINNED_*, BENCHMARK_*, FBENCH_*, EVO2_*
        clean_prefixes = ("SLURM_", "PINNED_", "BENCHMARK_", "FBENCH_", "EVO2_", "CARGO_BUILD_JOBS")
        env = {k: v for k, v in os.environ.items() if not k.startswith(clean_prefixes)}
        env.update(
            {
                "PATH": f"{bindir}:{os.environ.get('PATH', '/usr/bin:/bin')}",
                "EVO2_HOST_ROOT": str(host_root),
                "EVO2_WORK_ROOT": str(work_root),
                "EVO2_PYTHON": sys.executable,
                "EVO2_DISABLE_SQUEUE": "1",
                "PINNED_IDLE_SECONDS": "0",
                "PINNED_WAIT": "0",
                "TEST_STATE_DIR": str(state_dir),
                "SLURM_JOB_ID": "4242",
                "SLURM_JOB_PARTITION": "perf" if script == PERF_SBATCH else "bench",
            }
        )
        if script == P269_T1_SBATCH:
            env["P269_OUT_ROOT"] = str(state_dir / "out")
        if script == PERF_SBATCH:
            env["SLURM_TIMELIMIT"] = "00:30:00"
        if mutate_during_record:
            env["TEST_MUTATE_DURING_RECORD"] = mutate_during_record

        for key, val in (env_overrides or {}).items():
            if val is None:
                env.pop(key, None)
            else:
                env[key] = val

        target_script = script
        cwd = checkout
        if from_spool:
            spool = root / "var-spool-slurmd" / "job4242"
            spool.mkdir(parents=True)
            target_script = spool / "slurm_script"
            shutil.copy2(script, target_script)

        result = subprocess.run(
            ["bash", str(target_script), *args],
            cwd=cwd,
            env=env,
            text=True,
            capture_output=True,
        )
        return result, state_dir, checkout

    def test_p269_t1_fails_unverified_placement_but_keeps_rows(self):
        result, state, _ = self._run_sbatch(P269_T1_SBATCH, [])
        self.assertEqual(result.stdout.count("rc=0 wall="), 5, result.stdout + result.stderr)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        with (state / "out" / "t1" / "row-labels.tsv").open() as labels:
            rows = list(csv.DictReader(labels, delimiter="\t"))
        self.assertEqual([row["width"] for row in rows], ["1", "2", "4", "8", "16"])
        self.assertEqual([(row["verdict"], row["rc"]) for row in rows], [("unverified", "1")] * 5)

    # ---- Syntax & SBATCH headers ----

    def test_shell_syntax_passes_bash_n(self):
        for path in (COMMON_SH, RUN_SBATCH, PERF_SBATCH, PROBE_SBATCH, P100_SBATCH, SVD_THIN_271_SBATCH):
            with self.subTest(script=path.name):
                res = subprocess.run(["bash", "-n", str(path)], text=True, capture_output=True)
                self.assertEqual(res.returncode, 0, res.stderr)

    def test_sbatch_headers_match_partition_policy(self):
        bench_lines = [l.strip() for l in RUN_SBATCH.read_text().splitlines() if l.startswith("#SBATCH")]
        self.assertEqual(
            bench_lines,
            [
                "#SBATCH -p bench",
                "#SBATCH -N 1",
                "#SBATCH -n 1",
                "#SBATCH -c 16",
                "#SBATCH --exclusive",
                "#SBATCH -t 12:00:00",
            ],
        )
        perf_lines = [l.strip() for l in PERF_SBATCH.read_text().splitlines() if l.startswith("#SBATCH")]
        self.assertEqual(
            perf_lines,
            [
                "#SBATCH -p perf",
                "#SBATCH -N 1",
                "#SBATCH -n 1",
                "#SBATCH -c 16",
                "#SBATCH --exclusive",
                "#SBATCH -t 00:30:00",
            ],
        )

    # ---- Outside Slurm -> exit 2 ----

    def test_outside_slurm_exits_2(self):
        for script in (RUN_SBATCH, PERF_SBATCH):
            with self.subTest(script=script.name):
                res, state, _ = self._run_sbatch(
                    script, ["small", "mkl"], env_overrides={"SLURM_JOB_ID": None}
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("SLURM_JOB_ID is unset", res.stderr)
                self.assertFalse((state / "build.json").exists())
                self.assertFalse((state / "record.json").exists())

    def test_invalid_slurm_job_id_exits_2(self):
        for bad_id in ("../escape", "123;id", "123 456", "a/b"):
            with self.subTest(job_id=bad_id):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH, ["small", "mkl"], env_overrides={"SLURM_JOB_ID": bad_id}
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("invalid characters", res.stderr)
                self.assertFalse((state / "build.json").exists())

    def test_missing_common_sh_exits_2(self):
        for script in (RUN_SBATCH, PERF_SBATCH):
            with self.subTest(script=script.name), tempfile.TemporaryDirectory(prefix="evo2-missing-common-") as tmp:
                root = Path(tmp)
                spool = root / "spool"
                empty_cwd = root / "empty"
                spool.mkdir()
                empty_cwd.mkdir()
                target = spool / "slurm_script"
                shutil.copy2(script, target)
                clean = {k: v for k, v in os.environ.items() if not k.startswith(("SLURM_", "EVO2_"))}
                clean["SLURM_JOB_ID"] = "4242"
                res = subprocess.run(
                    ["bash", str(target), "small", "mkl"],
                    cwd=empty_cwd,
                    env=clean,
                    text=True,
                    capture_output=True,
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("cannot locate scripts/evo2/common.sh", res.stderr)

    # ---- Single-cell enforcement (2-cell / multi-vendor rejection -> exit 2) ----

    def test_multi_cell_and_invalid_args_exit_2(self):
        bad_cases = [
            [],
            ["small"],
            ["small", "large", "mkl"],
            ["small", "mkl", "large"],
            ["small", "mkl", "openblas"],
            ["small,large", "mkl"],
            ["all", "mkl"],
            ["small", "mkl,openblas"],
            ["small", "all"],
            ["medium", "mkl"],
            ["small", "blis"],
            ["small", "mkl", "--", "--vendor", "openblas"],
            ["small", "mkl", "--", "--vendor=aocl"],
            ["small", "mkl", "--", "--checkout", "/tmp/other"],
            ["small", "mkl", "--", "--checkout=/tmp/other"],
            ["small", "mkl", "--", "--upstream", "/tmp/other"],
            ["small", "mkl", "--", "--upstream=/tmp/other"],
            ["small", "mkl", "--", "colmat-kernels-large"],
            ["small", "mkl", "--", "--no-publish", "large"],
        ]
        for args in bad_cases:
            with self.subTest(args=args):
                res, state, _ = self._run_sbatch(RUN_SBATCH, args)
                self.assertEqual(res.returncode, 2, f"args={args} stderr={res.stderr}")
                self.assertFalse((state / "build.json").exists())
                self.assertFalse((state / "record.json").exists())

    # ---- Host CPU check -> exit 2 ----

    def test_host_cpu_matches_the_uppercase_model_name_the_live_host_prints(self):
        # Step p62.1 (2026-12-16): the live evo2's /proc/cpuinfo model name is `AMD RYZEN AI MAX+ 395`
        # (the brand string the kernel prints there is upper-case), so a case-sensitive match refused
        # a correct node with exit 2.
        uppercase = "processor\t: 0\nvendor_id\t: AuthenticAMD\n" \
                    "model name\t: AMD RYZEN AI MAX+ 395 w/ Radeon 8060S\n"
        res, state, _ = self._run_sbatch(RUN_SBATCH, ["small", "mkl"], host_kw={"cpuinfo": uppercase})
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertTrue((state / "record.json").exists())

    def test_wrong_or_missing_cpuinfo_exits_2(self):
        for label, cpuinfo in (
            ("evo-hx470", "model name\t: AMD Ryzen AI 9 HX 470\n"),
            ("epyc-7702p", "model name\t: AMD EPYC 7702P 64-Core Processor\n"),
            ("missing", None),
        ):
            with self.subTest(label=label):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH, ["small", "mkl"], host_kw={"cpuinfo": cpuinfo}
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertFalse((state / "build.json").exists())

    # ---- Boost check (matches pinned campaign_toolkit.hostinfo.boost_decision) ----

    def test_boost_decision_cases(self):
        # 1. evo2 amd-pstate-epp: whole-host=1, all per-CPU=0 -> PASS
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "1", "per_cpu_boost": {c: "0" for c in range(16)}},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("decided_by=per_cpu", res.stdout)

        # 2. whole-host=0, no per-CPU -> PASS
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "0", "per_cpu_boost": {}},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("decided_by=whole_host", res.stdout)

        # 3. whole-host=1, no per-CPU -> FAIL (exit 2)
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "1", "per_cpu_boost": {}},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("decided_by=whole_host", res.stderr)

        # 4. whole-host=0, all per-CPU present, cpu7=1 -> FAIL (exit 2; per-CPU decides)
        per_cpu = {c: "0" for c in range(16)}
        per_cpu[7] = "1"
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "0", "per_cpu_boost": per_cpu},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("cpu7=1", res.stderr)

        # 5. whole-host=1, partial per-CPU (cpu15 missing, 0-14 are 0) -> FAIL (falls back to whole-host=1)
        partial = {c: "0" for c in range(15)}
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "1", "per_cpu_boost": partial},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("decided_by=whole_host", res.stderr)

        # 6. whole-host=0, partial per-CPU (cpu15 missing, 0-14 are 0) -> PASS (falls back to whole-host=0)
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": "0", "per_cpu_boost": partial},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("decided_by=whole_host", res.stdout)

        # 7. neither whole-host nor per-CPU -> FAIL (exit 2)
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"whole_boost": None, "per_cpu_boost": {}},
        )
        self.assertEqual(res.returncode, 2, res.stderr)

    def test_fbench_allow_boost_is_refused(self):
        res, _, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], env_overrides={"FBENCH_ALLOW_BOOST": "1"}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("FBENCH_ALLOW_BOOST", res.stderr)

    # ---- scaling_max_freq & scaling_governor pre/post checks -> exit 2 ----

    def test_pre_freq_and_governor_failures_exit_2(self):
        bad_freq = {c: "3000000" for c in range(16)}
        bad_freq[12] = "5100000"
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], host_kw={"max_freq": bad_freq}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("scaling_max_freq", res.stderr)
        self.assertIn("cpu12=5100000", res.stderr)
        self.assertFalse((state / "build.json").exists())

        missing_freq = {c: "3000000" for c in range(15)}
        res, _, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], host_kw={"max_freq": missing_freq}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("cpu15=<missing>", res.stderr)

        bad_gov = {c: "performance" for c in range(16)}
        bad_gov[4] = "powersave"
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], host_kw={"governor": bad_gov}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("scaling_governor", res.stderr)
        self.assertIn("cpu4=powersave", res.stderr)
        self.assertFalse((state / "build.json").exists())

    def test_post_measurement_drift_in_freq_governor_or_boost_exits_2(self):
        drift_cases = [
            ("freq", "sys/devices/system/cpu/cpu3/cpufreq/scaling_max_freq=5100000", "power check (post)"),
            ("governor", "sys/devices/system/cpu/cpu5/cpufreq/scaling_governor=schedutil", "power check (post)"),
            ("boost", "sys/devices/system/cpu/cpu2/cpufreq/boost=1", "power check (post)"),
        ]
        for label, mutation, expected_msg in drift_cases:
            with self.subTest(drift=label):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH,
                    ["small", "mkl"],
                    mutate_during_record=mutation,
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn(expected_msg, res.stderr)
                self.assertIn("staged output automatically discarded without promotion", res.stderr)
                self.assertTrue((state / "record.json").exists(), "post-check runs after record_run.py")

    def test_pre_record_power_drift_during_build_stops_before_record_run(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            env_overrides={
                "TEST_MUTATE_DURING_BUILD": "sys/devices/system/cpu/cpu3/cpufreq/scaling_max_freq=5100000"
            },
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("power check (pre-record)", res.stderr)
        self.assertTrue((state / "build.json").exists())
        self.assertFalse((state / "record.json").exists())

    def test_malformed_cpu_lists_exit_2_never_75(self):
        for label, host_kw in (
            ("online-malformed", {"online": "0-15,foo", "per_cpu_boost": {}, "max_freq": {}, "governor": {}}),
            ("online-reversed-range", {"online": "5-3", "per_cpu_boost": {}, "max_freq": {}, "governor": {}}),
            ("allowed-malformed", {"allowed_cpus": "0-15,foo"}),
            ("allowed-reversed-range", {"allowed_cpus": "7-2"}),
        ):
            with self.subTest(case=label):
                # For online-malformed, write the malformed text directly after creating a valid base host.
                if label.startswith("online-"):
                    tmp = tempfile.TemporaryDirectory(prefix="evo2-bad-online-")
                    self.addCleanup(tmp.cleanup)
                    root = Path(tmp.name)
                    host_root = make_synthetic_host(root / "host")
                    (host_root / "sys/devices/system/cpu/online").write_text(host_kw["online"] + "\n")
                    res, state, _ = self._run_sbatch(
                        RUN_SBATCH, ["small", "mkl"], env_overrides={"EVO2_HOST_ROOT": str(host_root)}
                    )
                else:
                    res, state, _ = self._run_sbatch(RUN_SBATCH, ["small", "mkl"], host_kw=host_kw)
                self.assertEqual(res.returncode, 2, f"{label}: {res.stderr}")
                self.assertFalse((state / "idle_calls.jsonl").exists())
                self.assertFalse((state / "build.json").exists())

    def test_idle_gate_unexpected_exit_code_exits_2_not_75(self):
        for bad_rc in ("2", "3"):
            with self.subTest(idle_rc=bad_rc):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH,
                    ["small", "mkl"],
                    env_overrides={"TEST_IDLE_RC": bad_rc, "PINNED_RETRIES": "1"},
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn(f"unexpected status {bad_rc}", res.stderr)
                self.assertFalse((state / "build.json").exists())

    def test_real_idle_cpus_cli_contract_exit_0_1_3(self):
        """Verify the real benchmarks/scripts/idle_cpus.py exit contract (0=idle, 1=busy, 3=no /proc/stat)."""
        import contextlib
        import io

        sys.path.insert(0, str(ROOT / "benchmarks" / "scripts"))
        import idle_cpus  # noqa: E402

        with tempfile.TemporaryDirectory(prefix="evo2-real-idle-") as tmp:
            root = Path(tmp)
            # Exit 3: missing /proc/stat (non-Linux / unreadable procfs)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                rc3 = idle_cpus.main(["check", "0-1", "--seconds", "0"], root=root, sleep=lambda _: None)
            self.assertEqual(rc3, 3, err.getvalue())

            # Exit 0: idle synthetic /proc/stat
            (root / "proc").mkdir()
            stat_idle = "cpu 0 0 0 0 0 0 0 0 0 0\ncpu0 0 0 0 100 0 0 0 0 0 0\ncpu1 0 0 0 100 0 0 0 0 0 0\n"
            stat_idle_after = "cpu 0 0 0 0 0 0 0 0 0 0\ncpu0 0 0 0 200 0 0 0 0 0 0\ncpu1 0 0 0 200 0 0 0 0 0 0\n"
            (root / "proc" / "stat").write_text(stat_idle)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                rc0 = idle_cpus.main(
                    ["check", "0-1", "--seconds", "0", "--max-busy", "0.05"],
                    root=root,
                    sleep=lambda _: (root / "proc" / "stat").write_text(stat_idle_after),
                )
            self.assertEqual(rc0, 0, err.getvalue())

            # Exit 1: busy synthetic /proc/stat (50% busy on cpu1)
            stat_busy_after = "cpu 0 0 0 0 0 0 0 0 0 0\ncpu0 0 0 0 200 0 0 0 0 0 0\ncpu1 50 0 0 150 0 0 0 0 0 0\n"
            (root / "proc" / "stat").write_text(stat_idle)
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                rc1 = idle_cpus.main(
                    ["check", "0-1", "--seconds", "0", "--max-busy", "0.05"],
                    root=root,
                    sleep=lambda _: (root / "proc" / "stat").write_text(stat_busy_after),
                )
            self.assertEqual(rc1, 1, err.getvalue())

    # ---- Idle gate: busy -> exit 75, BENCHMARK_ALLOW_BUSY_HOST=1 -> exit 2 ----

    def test_busy_host_exits_75_and_checks_allocated_cpus(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            host_kw={"allowed_cpus": "0-7,16-23"},
            env_overrides={"TEST_IDLE_RC": "1", "PINNED_RETRIES": "2"},
        )
        self.assertEqual(res.returncode, 75, res.stderr)
        self.assertIn("exit 75", res.stderr)
        self.assertIn("stress", res.stderr)
        self.assertFalse((state / "build.json").exists())
        self.assertFalse((state / "record.json").exists())
        calls = [json.loads(l)["argv"] for l in (state / "idle_calls.jsonl").read_text().splitlines()]
        # 2 check attempts + 1 who diagnostic, all against Cpus_allowed_list
        self.assertEqual([c[0] for c in calls], ["check", "check", "who"])
        self.assertTrue(all(c[1] == "0-7,16-23" for c in calls), calls)

    def test_benchmark_allow_busy_host_is_refused_with_exit_2(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            env_overrides={"BENCHMARK_ALLOW_BUSY_HOST": "1"},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("BENCHMARK_ALLOW_BUSY_HOST", res.stderr)
        self.assertFalse((state / "build.json").exists())

    # ---- perf partition 30-minute ceiling ----

    def test_perf_walltime_above_30m_or_missing_exits_2(self):
        bad_envs = [
            ("timelimit-31m", {"SLURM_TIMELIMIT": "31"}),
            ("timelimit-30m01s", {"SLURM_TIMELIMIT": "00:30:01"}),
            ("timelimit-1h", {"SLURM_TIMELIMIT": "01:00:00"}),
            ("timelimit-1d", {"SLURM_TIMELIMIT": "1-00:00:00"}),
            ("timelimit-unlimited", {"SLURM_TIMELIMIT": "UNLIMITED"}),
            ("start-end-1801s", {"SLURM_TIMELIMIT": None, "SLURM_JOB_START_TIME": "1000", "SLURM_JOB_END_TIME": "2801"}),
            ("start-only-no-timelimit", {"SLURM_TIMELIMIT": None, "SLURM_JOB_START_TIME": "1000"}),
            ("no-walltime-at-all", {"SLURM_TIMELIMIT": None}),
            ("wrong-partition-bench", {"SLURM_JOB_PARTITION": "bench"}),
        ]
        for label, ov in bad_envs:
            with self.subTest(case=label):
                res, state, _ = self._run_sbatch(PERF_SBATCH, ["small", "mkl"], env_overrides=ov)
                self.assertEqual(res.returncode, 2, f"{label}: {res.stderr}")
                self.assertFalse((state / "build.json").exists())

        # CLI --time > 30m rejected too
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["--time", "00:45:00", "small", "mkl"]
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertFalse((state / "build.json").exists())

        # run.sbatch submitted to perf partition also enforces 30m cap
        res, _, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            env_overrides={"SLURM_JOB_PARTITION": "perf", "SLURM_TIMELIMIT": "01:00:00"},
        )
        self.assertEqual(res.returncode, 2, res.stderr)

    def test_perf_walltime_at_or_below_30m_succeeds(self):
        # The last case has no SLURM_TIMELIMIT and no scheduler record (the fake scontrol fails), so
        # only SLURM_JOB_START_TIME/END_TIME can supply the limit; a host whose own scontrol answers
        # is simulated too, hence the explicit failing stub rather than a bare PATH lookup.
        good_cases = [
            (PERF_SBATCH, ["small", "mkl"], {"SLURM_TIMELIMIT": "00:30:00"}, {}),
            (PERF_SBATCH, ["small", "mkl"], {"SLURM_TIMELIMIT": "30"}, {}),
            (PERF_SBATCH, ["small", "mkl"], {"SLURM_TIMELIMIT": "00:30:00", "SLURM_JOB_START_TIME": "1000"}, {}),
            (PERF_SBATCH, ["small", "mkl"], {"SLURM_TIMELIMIT": None, "SLURM_JOB_START_TIME": "1000", "SLURM_JOB_END_TIME": "2800"}, {"scontrol_rc": 1}),
            (RUN_SBATCH, ["small", "mkl"], {"SLURM_JOB_PARTITION": "perf", "SLURM_TIMELIMIT": "00:25:00"}, {}),
        ]
        for script, args, ov, kw in good_cases:
            with self.subTest(script=script.name, ov=ov):
                res, state, _ = self._run_sbatch(script, args, env_overrides=ov, **kw)
                self.assertEqual(res.returncode, 0, res.stderr)
                rec = json.loads((state / "record.json").read_text())
                self.assertEqual(rec["PINNED_PLACEMENT"], "allocated")
                self.assertEqual(rec["PINNED_RETRIES"], "3")

    def test_perf_reads_the_time_limit_from_the_scheduler_job_record(self):
        # Slurm does not export SLURM_TIMELIMIT to the batch environment, so the template takes the
        # allocation's own TimeLimit from scontrol: an over-30m `sbatch --time` (which overrides the
        # template's `#SBATCH -t`) is then refused, and a within-limit one is accepted.
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"],
            env_overrides={"SLURM_TIMELIMIT": None}, scontrol_timelimit="00:45:00",
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("SLURM_TIMELIMIT='00:45:00'", res.stderr)
        self.assertFalse((state / "build.json").exists())

        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"],
            env_overrides={"SLURM_TIMELIMIT": None}, scontrol_timelimit="00:20:00",
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("evo2 walltime: SLURM_TIMELIMIT=00:20:00 (from scontrol job 4242)", res.stdout)
        self.assertTrue((state / "record.json").exists())

    def test_perf_falls_back_when_scontrol_fails(self):
        # A non-zero scontrol (no such job, slurmctld error) must not end the job with a bare exit 1:
        # the existing fail-closed chain still decides. With START/END present the job runs.
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"],
            env_overrides={
                "SLURM_TIMELIMIT": None,
                "SLURM_JOB_START_TIME": "1000",
                "SLURM_JOB_END_TIME": "2800",
            },
            scontrol_rc=1,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertNotIn("evo2 walltime:", res.stdout)
        self.assertTrue((state / "record.json").exists())

        # With no other source at all, the chain's own refusal (exit 2, an explanatory message) is
        # what the job gets — never the empty-stderr exit 1 the unguarded command substitution gave.
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"],
            env_overrides={"SLURM_TIMELIMIT": None},
            scontrol_rc=1,
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("cannot verify walltime", res.stderr)
        self.assertFalse((state / "build.json").exists())

    def test_perf_enforces_host_power_and_idle_gates(self):
        # Wrong host CPU -> exit 2
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"], host_kw={"cpuinfo": "model name\t: AMD EPYC 7702P\n"}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Boost on (whole-host=1, no per-CPU) -> exit 2
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"], host_kw={"whole_boost": "1", "per_cpu_boost": {}}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Busy host -> exit 75
        res, state, _ = self._run_sbatch(
            PERF_SBATCH, ["small", "mkl"], env_overrides={"TEST_IDLE_RC": "1", "PINNED_RETRIES": "1"}
        )
        self.assertEqual(res.returncode, 75, res.stderr)
        self.assertFalse((state / "build.json").exists())

    def test_uninferable_profile_exits_2(self):
        for label, host_kw in (
            ("8-cpus", {"online": "0-7", "smt_active": "0", "allowed_cpus": "0-7"}),
            ("16-cpus-smt-on", {"online": "0-15", "smt_active": "1", "allowed_cpus": "0-15"}),
        ):
            with self.subTest(case=label):
                res, state, _ = self._run_sbatch(RUN_SBATCH, ["small", "mkl"], host_kw=host_kw)
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("cannot infer evo2 profile", res.stderr)
                self.assertFalse((state / "build.json").exists())

    def test_evo2_profile_override_validation(self):
        # Unknown profile name -> exit 2 before build
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], env_overrides={"EVO2_PROFILE": "bogus-profile"}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("not a declared evo2 profile", res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Declared profile that disagrees with host topology (32-CPU SMT-on on 16-CPU SMT-off host) -> exit 2
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], env_overrides={"EVO2_PROFILE": "evo2-zen5-16c"}
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("disagrees with host topology", res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Matching declared profile -> succeeds
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "mkl"], env_overrides={"EVO2_PROFILE": "evo2-zen5-16c-smt-off"}
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertTrue((state / "record.json").exists())

    def test_ambient_pinned_placement_contradicting_the_profile_is_refused(self):
        # `evo2-zen5-16c-smt-off` declares `placement: allocated` (#246); the wrapper reads that
        # value and refuses an ambient one that disagrees, exactly as record_run.apply_placement
        # does.
        for script in (RUN_SBATCH, PERF_SBATCH):
            with self.subTest(script=script.name):
                res, state, _ = self._run_sbatch(
                    script, ["small", "mkl"], env_overrides={"PINNED_PLACEMENT": "declared"}
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("PINNED_PLACEMENT=declared is refused", res.stderr)
                self.assertIn("declares placement: allocated", res.stderr)
                self.assertFalse((state / "build.json").exists())

            with self.subTest(script=script.name, ambient="allocated"):
                res, state, _ = self._run_sbatch(
                    script, ["small", "mkl"], env_overrides={"PINNED_PLACEMENT": "allocated"}
                )
                self.assertEqual(res.returncode, 0, res.stderr)
                self.assertIn("evo2 placement: profile=evo2-zen5-16c-smt-off placement=allocated",
                              res.stdout)
                self.assertEqual(json.loads((state / "record.json").read_text())["PINNED_PLACEMENT"],
                                 "allocated")

    def test_allocated_or_defaulted_placement_refuses_an_ambient_declared(self):
        # The same refusal for the `allocated` branch: an explicit `placement: allocated` and an
        # omitted one (which resolves to the descriptor default, `allocated`).
        for declaration in ("allocated", ""):
            with self.subTest(declaration=declaration or "<omitted>"):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH, ["small", "mkl"],
                    env_overrides={"PINNED_PLACEMENT": "declared"},
                    placement=declaration,
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("PINNED_PLACEMENT=declared is refused", res.stderr)
                self.assertIn("declares placement: allocated", res.stderr)
                self.assertFalse((state / "build.json").exists())

    def test_unknown_profile_placement_is_refused(self):
        # `campaign_toolkit.allocation.PLACEMENTS` is the vocabulary; a typo in profiles.yaml must
        # stop the job before the build, not only later in record_run.py.
        res, state, _ = self._run_sbatch(RUN_SBATCH, ["small", "mkl"], placement="declard")
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("declares placement 'declard'", res.stderr)
        self.assertIn("campaign_toolkit.allocation.PLACEMENTS", res.stderr)
        self.assertFalse((state / "build.json").exists())
        self.assertFalse((state / "record.json").exists())

    def _make_wrapper_env(
        self,
        *,
        placement: str | None = None,
        need_gnu_realpath: bool = False,
    ) -> tuple[Path, Path, Path, dict[str, str]]:
        """Build a synthetic evo2 host, checkout, and clean Slurm perf env for auxiliary sbatch wrappers."""
        tmp = tempfile.TemporaryDirectory(prefix="evo2-aux-sbatch-test-")
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        host_root = make_synthetic_host(root / "host")
        state_dir = root / "state"
        state_dir.mkdir()
        checkout = make_fake_checkout(root / "checkout", state_dir, placement=placement)
        bindir = make_fake_bin(root / "bin")
        if need_gnu_realpath:
            chk = subprocess.run(["realpath", "-m", "--", "/"], capture_output=True)
            if chk.returncode != 0:
                rp = bindir / "realpath"
                rp.write_text(
                    f"#!{sys.executable}\n"
                    "import os, sys\n"
                    "args = [a for a in sys.argv[1:] if a not in ('-m', '--')]\n"
                    "for a in args:\n"
                    "    print(os.path.realpath(a))\n"
                )
                rp.chmod(0o755)
        clean_prefixes = ("SLURM_", "PINNED_", "BENCHMARK_", "FBENCH_", "EVO2_", "CARGO_BUILD_JOBS")
        env = {k: v for k, v in os.environ.items() if not k.startswith(clean_prefixes)}
        env.update(
            {
                "PATH": f"{bindir}:{os.environ.get('PATH', '/usr/bin:/bin')}",
                "HOME": str(root / "home"),
                "PYTHONUSERBASE": site.getuserbase(),
                "EVO2_HOST_ROOT": str(host_root),
                "EVO2_ROOT": str(host_root),
                "EVO2_SCRIPTS_DIR": str(checkout / "scripts" / "evo2"),
                "EVO2_CHECKOUT": str(checkout),
                "EVO2_PYTHON": sys.executable,
                "EVO2_DISABLE_SQUEUE": "1",
                "EVO2_SKIP_POST_VALIDATE": "1",
                "PINNED_IDLE_SECONDS": "0",
                "PINNED_RETRIES": "1",
                "PINNED_WAIT": "0",
                "TEST_STATE_DIR": str(state_dir),
                "SLURM_JOB_ID": "4242",
                "SLURM_JOB_PARTITION": "perf",
                "SLURM_TIMELIMIT": "00:30:00",
            }
        )
        return root, state_dir, checkout, env

    def test_probe_sbatch_resolves_placement_from_profile_and_refuses_contradiction(self):
        # Step p62.4: both probe.sbatch entry paths must read placement via evo2_resolve_placement,
        # never hardcode PINNED_PLACEMENT=allocated, and refuse a contradicting ambient value.
        stub_body = (
            "import json, os, pathlib\n"
            "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
            "(state / 'probe_env.json').write_text("
            "json.dumps({'PINNED_PLACEMENT': os.environ.get('PINNED_PLACEMENT')}))\n"
        )
        for profile_placement, bad_ambient in (("allocated", "declared"), ("declared", "allocated")):
            for mode in ("grid", "legacy"):
                with self.subTest(profile_placement=profile_placement, mode=mode):
                    root, state, checkout, env = self._make_wrapper_env(
                        placement=profile_placement, need_gnu_realpath=(mode == "legacy")
                    )
                    (checkout / "benchmarks" / "probes").mkdir(parents=True, exist_ok=True)
                    (checkout / "scripts" / "probe_t1c.py").write_text(stub_body)
                    (checkout / "benchmarks" / "probes" / "T1c-team-contention.yaml").write_text(
                        "schema: colmat-probe-grid/1\n"
                        "schema_version: 1\n"
                        "id: T1c-team-contention\n"
                        "class: T1c\n"
                        "probe: team-sync-contention\n"
                        "idle_gate: skip\n"
                        "producer:\n"
                        "  status: wired\n"
                        "  entrypoint: scripts/probe_t1c.py\n"
                    )
                    env["EVO2_PROBE_WORK_ROOT"] = str(root / "work" / "probes")
                    if mode == "grid":
                        argv = ["bash", str(PROBE_SBATCH), "T1c-team-contention"]
                    else:
                        argv = [
                            "bash", str(PROBE_SBATCH),
                            "scripts/probe_t1c.py",
                            "benchmarks/probes/T1c-team-contention.yaml",
                            str(root / "work" / "legacy-out"),
                        ]

                    res = subprocess.run(argv, cwd=checkout, env=env, text=True, capture_output=True)
                    self.assertEqual(res.returncode, 0, res.stderr)
                    self.assertIn(
                        f"evo2 placement: profile=evo2-zen5-16c-smt-off placement={profile_placement}",
                        res.stdout,
                    )
                    got = json.loads((state / "probe_env.json").read_text())["PINNED_PLACEMENT"]
                    self.assertEqual(got, profile_placement)
                    if profile_placement == "allocated":
                        self.assertNotEqual(got, "declared")

                    (state / "probe_env.json").unlink()
                    bad_env = {**env, "PINNED_PLACEMENT": bad_ambient}
                    bad = subprocess.run(argv, cwd=checkout, env=bad_env, text=True, capture_output=True)
                    self.assertEqual(bad.returncode, 2, bad.stderr)
                    self.assertIn(f"PINNED_PLACEMENT={bad_ambient} is refused", bad.stderr)
                    self.assertIn(f"declares placement: {profile_placement}", bad.stderr)
                    self.assertFalse((state / "probe_env.json").exists())

    def test_p100_sbatch_resolves_placement_from_profile_and_refuses_contradiction(self):
        # Step p62.4: p100.sbatch must resolve placement from the profile (not hardcode declared),
        # so against an `allocated` profile it never emits `declared` and refuses ambient `declared`.
        _, state, checkout, env = self._make_wrapper_env(placement="allocated")
        p100_dir = checkout / "scripts" / "p100"
        p100_dir.mkdir(parents=True, exist_ok=True)
        (p100_dir / "measure.py").write_text(
            "import json, os, pathlib\n"
            "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
            "(state / 'p100_env.json').write_text("
            "json.dumps({'PINNED_PLACEMENT': os.environ.get('PINNED_PLACEMENT')}))\n"
        )

        res = subprocess.run(["bash", str(P100_SBATCH)], cwd=checkout, env=env, text=True, capture_output=True)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("evo2 placement: profile=evo2-zen5-16c-smt-off placement=allocated", res.stdout)
        got = json.loads((state / "p100_env.json").read_text())["PINNED_PLACEMENT"]
        self.assertEqual(got, "allocated")
        self.assertNotEqual(got, "declared")

        (state / "p100_env.json").unlink()
        bad = subprocess.run(
            ["bash", str(P100_SBATCH)],
            cwd=checkout,
            env={**env, "PINNED_PLACEMENT": "declared"},
            text=True,
            capture_output=True,
        )
        self.assertEqual(bad.returncode, 2, bad.stderr)
        self.assertIn("PINNED_PLACEMENT=declared is refused", bad.stderr)
        self.assertIn("declares placement: allocated", bad.stderr)
        self.assertFalse((state / "p100_env.json").exists())

    def test_svd_thin_271_sbatch_resolves_placement_from_profile_and_refuses_contradiction(self):
        # Step p62.4: svd_thin_271.sbatch must resolve placement from the profile (not hardcode
        # declared), so against an `allocated` profile it never emits `declared` and refuses ambient `declared`.
        _, state, checkout, env = self._make_wrapper_env(placement="allocated")
        env["SVD271_HARNESS_DIR"] = str(checkout)
        (checkout / "scripts" / "svd_thin_271.py").write_text(
            "import json, os, pathlib\n"
            "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
            "(state / 'svd_env.json').write_text("
            "json.dumps({'PINNED_PLACEMENT': os.environ.get('PINNED_PLACEMENT')}))\n"
        )

        res = subprocess.run(
            ["bash", str(SVD_THIN_271_SBATCH), "cell", "A-f64-n32-1t"],
            cwd=checkout,
            env=env,
            text=True,
            capture_output=True,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("evo2 placement: profile=evo2-zen5-16c-smt-off placement=allocated", res.stdout)
        got = json.loads((state / "svd_env.json").read_text())["PINNED_PLACEMENT"]
        self.assertEqual(got, "allocated")
        self.assertNotEqual(got, "declared")

        (state / "svd_env.json").unlink()
        bad = subprocess.run(
            ["bash", str(SVD_THIN_271_SBATCH), "cell", "A-f64-n32-1t"],
            cwd=checkout,
            env={**env, "PINNED_PLACEMENT": "declared"},
            text=True,
            capture_output=True,
        )
        self.assertEqual(bad.returncode, 2, bad.stderr)
        self.assertIn("PINNED_PLACEMENT=declared is refused", bad.stderr)
        self.assertIn("declares placement: allocated", bad.stderr)
        self.assertFalse((state / "svd_env.json").exists())

    def test_bench_cli_time_validation(self):
        for bad_time in ("not-a-duration", "UNLIMITED", "0"):
            with self.subTest(bad_time=bad_time):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH, ["--time", bad_time, "small", "mkl"]
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                self.assertIn("invalid --time", res.stderr)
                self.assertFalse((state / "build.json").exists())

        res, _, _ = self._run_sbatch(RUN_SBATCH, ["--time", "06:00:00", "small", "mkl"])
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_ambient_build_env_vars_are_cleared_before_build_and_record(self):
        dirty_env = {
            "BENCH_BUILD_PROFILE": "debug",
            "FBENCH_FORK_EXTRA_FEATURES": "x86-v4",
            "FBENCH_OPENBLAS_SYSTEM": "/tmp/fake-openblas.so",
            "FBENCH_TARGET_CPU": "znver5",
            "FBENCH_TARGET_FEATURES": "+avx512f",
            "RUSTFLAGS": "-C target-cpu=native",
            "CARGO_ENCODED_RUSTFLAGS": "-C\x1ftarget-cpu=native",
        }
        res, state, _ = self._run_sbatch(RUN_SBATCH, ["small", "mkl"], env_overrides=dirty_env)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn("evo2 build env: cleared ambient variables:", res.stdout)
        build = json.loads((state / "build.json").read_text())
        rec = json.loads((state / "record.json").read_text())
        for key in dirty_env:
            self.assertIsNone(build[key], f"build saw leaked {key}={build[key]!r}")
            self.assertIsNone(rec[key], f"record saw leaked {key}={rec[key]!r}")

    def test_non_cell_named_pwd_fallback_is_refused_without_explicit_checkout(self):
        # A shared checkout whose basename does not end in <cell>-<vendor> must be refused
        # unless EVO2_CHECKOUT is explicitly set.
        empty_home = tempfile.TemporaryDirectory(prefix="evo2-empty-home-")
        self.addCleanup(empty_home.cleanup)
        res, state, checkout = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            cell_key="shared-repo",
            env_overrides={"EVO2_WORK_ROOT": None, "HOME": empty_home.name},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("per-cell checkout not found", res.stderr)
        self.assertFalse((state / "build.json").exists())

        # Explicit EVO2_CHECKOUT allows any valid checkout path.
        res_ok, state_ok, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            cell_key="shared-repo",
            env_overrides={
                "EVO2_WORK_ROOT": None,
                "HOME": empty_home.name,
                # Isolate checkout discovery without hiding user-installed Python dependencies.
                "PYTHONUSERBASE": site.getuserbase(),
                "EVO2_CHECKOUT": str(checkout),
            },
        )
        self.assertEqual(res_ok.returncode, 0, res_ok.stderr)
        self.assertTrue((state_ok / "record.json").exists())

    # ---- Happy paths: placement, nproc, evidence dir, per-cell checkout, AOCL, spool ----

    def test_happy_path_small_mkl_from_slurm_spool(self):
        # The fake scontrol succeeds and reports the template's own `#SBATCH -t`: reading the job's
        # time limit must still leave stdout line 1 as the documented `evo2 job init: ...` line.
        res, state, checkout = self._run_sbatch(
            RUN_SBATCH,
            ["small", "mkl"],
            cell_key="small-mkl",
            nproc_val="16",
            from_spool=True,
            scontrol_timelimit="12:00:00",
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        first_line = res.stdout.splitlines()[0]
        for token in (
            "evo2 job init: common_sh=",
            "scripts/evo2/common.sh",
            "EVO2_SCRIPTS_DIR=",
            "EVO2_HOST_ROOT=",
            "EVO2_IDLE_CPUS_SCRIPT=",
            "EVO2_IDLE_RETRIES=",
            "EVO2_PROFILE=",
            "EVO2_TIME_LIMIT=",
            "EVO2_DISABLE_SQUEUE=1",
            "EVO2_PYTHON=",
            "EVO2_BUILD_TIMEOUT=",
            "EVO2_CHECKOUT=",
            "EVO2_WORK_ROOT=",
            "EVO2_EVIDENCE_ROOT=",
            "EVO2_FORK_CHECKOUT=",
            "EVO2_UPSTREAM_CHECKOUT=",
        ):
            self.assertIn(token, first_line, f"missing {token!r} in init line: {first_line}")
        self.assertIn("evo2 power check (pre): ok", res.stdout)
        self.assertIn("evo2 power check (pre-record): ok", res.stdout)
        self.assertIn("evo2 power check (post): ok", res.stdout)
        self.assertIn("evo2 walltime: SLURM_TIMELIMIT=12:00:00 (from scontrol job 4242)", res.stdout)

        build = json.loads((state / "build.json").read_text())
        self.assertEqual(build["CARGO_BUILD_JOBS"], "16")
        self.assertEqual(build["BENCH_VENDOR"], "mkl")
        self.assertEqual(build["PINNED_PLACEMENT"], "allocated")
        self.assertTrue(build["PINNED_EVIDENCE_DIR"].endswith("/4242"))
        self.assertTrue(Path(build["PINNED_EVIDENCE_DIR"]).is_dir())
        self.assertEqual(Path(build["cwd"]).resolve(), checkout.resolve())

        rec = json.loads((state / "record.json").read_text())
        self.assertEqual(rec["PINNED_PLACEMENT"], "allocated")
        self.assertEqual(rec["PINNED_RETRIES"], "8")
        self.assertEqual(rec["argv"][:4], ["evo2-zen5-16c-smt-off", "colmat-kernels", "--vendor", "mkl"])
        self.assertIn("--reps", rec["argv"])
        self.assertIn("--aa", rec["argv"])
        self.assertIn("--prime-ms", rec["argv"])

    def test_happy_path_large_aocl_resolves_aocl_root_and_uses_large_retries(self):
        res, state, checkout = self._run_sbatch(
            RUN_SBATCH,
            ["large", "aocl"],
            cell_key="large-aocl",
            nproc_val="32",
            host_kw={"online": "0-31", "smt_active": "1", "allowed_cpus": "0-31"},
            env_overrides={"PINNED_WAIT": None},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        build = json.loads((state / "build.json").read_text())
        self.assertEqual(build["CARGO_BUILD_JOBS"], "32")
        self.assertEqual(build["BENCH_VENDOR"], "aocl")
        self.assertEqual(build["AOCL_ROOT"], "/opt/AMD/aocl/5.0.0/gcc")

        rec = json.loads((state / "record.json").read_text())
        self.assertEqual(rec["AOCL_ROOT"], "/opt/AMD/aocl/5.0.0/gcc")
        self.assertEqual(rec["PINNED_RETRIES"], "40")
        self.assertEqual(rec["PINNED_WAIT"], "60")
        self.assertEqual(rec["argv"][:4], ["evo2-zen5-16c", "colmat-kernels-large", "--vendor", "aocl"])
        self.assertEqual(Path(rec["cwd"]).resolve(), checkout.resolve())

    def test_aocl_missing_fails_closed_with_exit_2(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH, ["small", "aocl"], cell_key="small-aocl", aocl_ok=False
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("failed to resolve AOCL_ROOT", res.stderr)
        self.assertFalse((state / "build.json").exists())

    def test_perf_passthrough_flags_do_not_duplicate_label(self):
        res, state, _ = self._run_sbatch(
            PERF_SBATCH,
            ["small", "openblas", "--", "--no-publish", "--shapes", "64,32", "--label", "perf-loop"],
            cell_key="small-openblas",
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        rec = json.loads((state / "record.json").read_text())
        self.assertEqual(rec["argv"].count("--label"), 1)
        self.assertIn("perf-loop", rec["argv"])
        self.assertIn("--no-publish", rec["argv"])

    def test_boost_rule_agrees_with_pinned_hostinfo_boost_decision(self):
        """Cross-check our bash boost gate against pinned campaign_toolkit.hostinfo.boost_decision."""
        from campaign_toolkit import hostinfo

        self.assertTrue(
            hasattr(hostinfo, "boost_decision"),
            "pinned campaign_toolkit.hostinfo must expose boost_decision (requirements.txt @0a2ff1b)",
        )

        matrix = [
            ("evo2-epp", "1", {c: "0" for c in range(16)}),
            ("whole-off-no-percpu", "0", {}),
            ("whole-on-no-percpu", "1", {}),
            ("percpu-one-on", "0", {**{c: "0" for c in range(16)}, 3: "1"}),
            ("partial-percpu-whole-on", "1", {c: "0" for c in range(15)}),
            ("partial-percpu-whole-off", "0", {c: "0" for c in range(15)}),
        ]
        for label, whole, per_cpu in matrix:
            with self.subTest(case=label), tempfile.TemporaryDirectory() as tmp:
                host = make_synthetic_host(Path(tmp), whole_boost=whole, per_cpu_boost=per_cpu)
                toolkit_disabled = hostinfo.boost_decision(hostinfo.power_state(str(host)))["disabled"]
                res, _, _ = self._run_sbatch(
                    RUN_SBATCH,
                    ["small", "mkl"],
                    host_kw={"whole_boost": whole, "per_cpu_boost": per_cpu},
                )
                bash_disabled = res.returncode == 0
                self.assertEqual(
                    bash_disabled,
                    bool(toolkit_disabled),
                    f"{label}: bash={bash_disabled} toolkit={toolkit_disabled} stderr={res.stderr}",
                )

    # ---- Pre-measure CPU affinity and binding verification ----

    def test_pre_measure_cpu_binding_aborts_on_1t_declared_8_vs_bound_0(self):
        # Exact job 1014 regression: 1T declared `8` while Slurm `srun -c 1 --exact` bound `0`.
        with tempfile.TemporaryDirectory(prefix="evo2-job1014-test-") as tmp:
            root = Path(tmp)
            host_root = make_synthetic_host(root / "host")
            state = root / "state"
            state.mkdir()
            checkout = make_fake_checkout(root / "work" / "small-openblas", state)
            suite = checkout / "benchmarks" / "suites" / "colmat-kernels.yaml"
            suite.write_text(
                suite.read_text().replace(
                    'evo2-zen5-16c-smt-off: ["0", "0-3", "0-7", "0-15"]',
                    'evo2-zen5-16c-smt-off: ["8", "0-3", "0-7", "0-15"]',
                    1,
                )
            )
            bindir = make_fake_bin(root / "bin")
            clean_prefixes = ("SLURM_", "PINNED_", "BENCHMARK_", "FBENCH_", "EVO2_", "CARGO_BUILD_JOBS")
            env = {k: v for k, v in os.environ.items() if not k.startswith(clean_prefixes)}
            env.update(
                {
                    "PATH": f"{bindir}:{os.environ.get('PATH', '/usr/bin:/bin')}",
                    "HOME": str(root / "home"),
                    "PYTHONUSERBASE": site.getuserbase(),
                    "EVO2_HOST_ROOT": str(host_root),
                    "EVO2_SCRIPTS_DIR": str(checkout / "scripts" / "evo2"),
                    "EVO2_WORK_ROOT": str(root / "work"),
                    "EVO2_PYTHON": sys.executable,
                    "EVO2_DISABLE_SQUEUE": "1",
                    "PINNED_IDLE_SECONDS": "0",
                    "PINNED_RETRIES": "1",
                    "PINNED_WAIT": "0",
                    "TEST_STATE_DIR": str(state),
                    "SLURM_JOB_ID": "1014",
                    "SLURM_JOB_PARTITION": "bench",
                    "SLURM_CPUS_PER_TASK": "16",
                }
            )
            res = subprocess.run(
                ["bash", str(RUN_SBATCH), "small", "openblas"],
                cwd=checkout,
                env=env,
                text=True,
                capture_output=True,
            )
            self.assertEqual(res.returncode, 2, res.stderr)
            self.assertIn("pre-measure CPU affinity mismatch", res.stderr)
            self.assertIn("declared '8' (1 CPUs) but bound Cpus_allowed_list is '0' (1 CPUs)", res.stderr)
            self.assertFalse((state / "build.json").exists())
            self.assertFalse((state / "record.json").exists())

    def test_pre_measure_cpu_binding_aborts_on_8t_bound_to_single_cpu(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "openblas"],
            cell_key="small-openblas",
            env_overrides={"TEST_SRUN_ALLOWED": "8:0", "SLURM_CPUS_PER_TASK": "16"},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("pre-measure CPU affinity mismatch", res.stderr)
        self.assertIn("8T, placement=allocated", res.stderr)
        self.assertIn("declared '0-7' (8 CPUs) but bound Cpus_allowed_list is '0' (1 CPUs)", res.stderr)
        self.assertFalse((state / "record.json").exists())

    def test_pre_measure_cpu_binding_catches_drift_right_before_record_run(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "openblas"],
            cell_key="small-openblas",
            env_overrides={
                "SLURM_CPUS_PER_TASK": "16",
                "TEST_MUTATE_DURING_BUILD": "proc/self/status=Name:\tbash\nCpus_allowed_list:\t0\n",
            },
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("CPU affinity mismatch (pre-record): SLURM_CPUS_PER_TASK=16", res.stderr)
        self.assertTrue((state / "build.json").exists())
        self.assertFalse((state / "record.json").exists())

    def test_pre_measure_cpu_binding_aborts_when_slurm_cpus_per_task_disagrees(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "openblas"],
            cell_key="small-openblas",
            host_kw={"allowed_cpus": "0"},
            env_overrides={"SLURM_CPUS_PER_TASK": "8"},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn(
            "CPU affinity mismatch (pre): SLURM_CPUS_PER_TASK=8 but /proc/self/status Cpus_allowed_list is '0' (1 CPUs)",
            res.stderr,
        )
        self.assertFalse((state / "build.json").exists())
        self.assertFalse((state / "record.json").exists())

    def test_pre_measure_cpu_binding_never_silently_passes_on_srun_failure(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "openblas"],
            cell_key="small-openblas",
            env_overrides={"TEST_SRUN_FAIL": "1"},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("srun --ntasks=1 --cpus-per-task=1 --exact failed", res.stderr)
        self.assertFalse((state / "record.json").exists())

    def test_pre_measure_cpu_binding_checks_declared_placement_subset(self):
        res, state, _ = self._run_sbatch(
            RUN_SBATCH,
            ["small", "openblas"],
            cell_key="small-openblas",
            placement="declared",
            host_kw={"allowed_cpus": "0-3"},
        )
        self.assertEqual(res.returncode, 2, res.stderr)
        self.assertIn("pre-measure CPU affinity mismatch (pre-build, 8T, placement=declared)", res.stderr)
        self.assertIn("outside Cpus_allowed_list '0-3'", res.stderr)
        self.assertFalse((state / "record.json").exists())

    def test_pre_measure_cpu_binding_honors_threads_filter_and_logs_verified_rows(self):
        res, state, _ = self._run_sbatch(
            PERF_SBATCH,
            ["small", "openblas", "--", "--no-publish", "--threads", "1,8"],
            cell_key="small-openblas",
            env_overrides={"SLURM_CPUS_PER_TASK": "16"},
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIn(
            "evo2 cpu binding check (pre-record): ok placement=allocated batch=0-15 rows=1T:0 8T:0-7",
            res.stdout,
        )
        self.assertTrue((state / "record.json").exists())

    def test_missing_or_unreadable_cpus_allowed_list_emits_single_error_and_skips_build_and_record(self):
        cases = [
            ("missing-status-file", "missing", "cannot read {status} to determine allocated CPUs (Cpus_allowed_list)"),
            ("absent-field", "absent", "Cpus_allowed_list not found in {status}"),
        ]
        if os.geteuid() != 0:
            cases.append(
                ("unreadable-status-file", "unreadable", "cannot read {status} to determine allocated CPUs (Cpus_allowed_list)")
            )

        for label, mode, expected_tmpl in cases:
            with self.subTest(case=label):
                tmp = tempfile.TemporaryDirectory(prefix=f"evo2-cpus-{label}-")
                self.addCleanup(tmp.cleanup)
                host_root = make_synthetic_host(Path(tmp.name) / "host", allowed_cpus=None)
                status_file = host_root / "proc" / "self" / "status"
                if mode == "absent":
                    status_file.write_text("Name:\tbash\nPid:\t1234\n")
                elif mode == "unreadable":
                    status_file.write_text("Name:\tbash\nPid:\t1234\nCpus_allowed_list:\t0-15\n")
                    status_file.chmod(0o000)
                    self.addCleanup(lambda p=status_file: p.chmod(0o600) if p.exists() else None)

                res, state, _ = self._run_sbatch(
                    RUN_SBATCH,
                    ["small", "openblas"],
                    cell_key="small-openblas",
                    env_overrides={
                        "EVO2_HOST_ROOT": str(host_root),
                        "SLURM_CPUS_PER_TASK": "16",
                    },
                )
                self.assertEqual(res.returncode, 2, res.stderr)
                error_lines = [line for line in res.stderr.splitlines() if line.startswith("ERROR")]
                self.assertEqual(
                    error_lines,
                    [f"ERROR: {expected_tmpl.format(status=status_file)}"],
                    f"{label}: stderr={res.stderr!r}",
                )
                self.assertFalse((state / "build.json").exists())
                self.assertFalse((state / "record.json").exists())

    def _run_two_step_pinned_sbatch(
        self,
        *,
        step2_bound: str,
        with_output_root: bool,
        mutate_during_record: str = "",
        step2_status_missing: bool = False,
        pass_no_publish: bool = True,
        publish_flag: str = "--no-publish",
    ) -> tuple[subprocess.CompletedProcess, Path, Path, Path | None]:
        """Run RUN_SBATCH end-to-end with real pinned.sh across two measurement steps (1T then 4T)."""
        tmp = tempfile.TemporaryDirectory(prefix="evo2-stage-promote-")
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)

        host_root = make_synthetic_host(root / "host")
        state_dir = root / "state"
        state_dir.mkdir()
        checkout = make_fake_checkout(root / "work" / "small-openblas", state_dir)
        shutil.copy2(ROOT / "benchmarks" / "scripts" / "pinned.sh", checkout / "benchmarks" / "scripts" / "pinned.sh")
        (checkout / "benchmarks" / "scripts" / "pinned.sh").chmod(0o755)
        (checkout / "scripts" / "publish_report.py").write_text(
            "import json, os, pathlib, sys\n"
            "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
            "(state / 'publish_report.json').write_text(json.dumps({'argv': sys.argv[1:]}))\n"
        )

        output_root = (root / "out") if with_output_root else None
        run_name = "20261222T143000Z-step-test"

        # Two-step recorder invoking the real benchmarks/scripts/pinned.sh for 1T ("0") then 4T ("0-3"),
        # mirroring campaign_toolkit.record_run @ ec01be2a + scripts/record_run.py (#163):
        # rc 74/75 aborts the run without writing run.yaml; other non-zero (rc 76) records a failed cell
        # and keeps the run (returning 1 after writing run.yaml, without publishing).
        (checkout / "scripts" / "record_run.py").write_text(
            "import json, os, pathlib, re, subprocess, sys, yaml\n"
            "state = pathlib.Path(os.environ['TEST_STATE_DIR'])\n"
            "checkout = pathlib.Path.cwd().resolve()\n"
            "stage_root = pathlib.Path(os.environ['EVO2_STAGE_DATA_DIR']).resolve()\n"
            "profile, suite = sys.argv[1], sys.argv[2]\n"
            "(state / 'recorder_argv.json').write_text(json.dumps(sys.argv[1:]))\n"
            f"run_dir = stage_root / profile / suite / {run_name!r}\n"
            "run_dir.mkdir(parents=True, exist_ok=True)\n"
            "pinned = checkout / 'benchmarks' / 'scripts' / 'pinned.sh'\n"
            "out_root_env = os.environ.get('EVO2_OUTPUT_ROOT')\n"
            "results_roots = [checkout / 'data' / 'results']\n"
            "if out_root_env:\n"
            "    results_roots.append(pathlib.Path(out_root_env) / os.environ['SLURM_JOB_ID'] / 'data' / 'results')\n"
            "steps = []\n"
            "result_files = []\n"
            "failed_cells = []\n"
            "for idx, (cpus, fname) in enumerate([('0', 'run0-gemm-1t.csv'), ('0-3', 'run0-gemm-4t.csv')], 1):\n"
            "    csv_path = run_dir / fname\n"
            "    env = dict(os.environ, PINNED_CSV=str(csv_path), PINNED_RETRIES='1', PINNED_WAIT='0', PINNED_IDLE_SECONDS='0')\n"
            "    cmd = [\n"
            "        str(pinned), cpus, '--',\n"
            "        sys.executable, '-c',\n"
            "        'import pathlib, sys; pathlib.Path(sys.argv[1]).write_text(f\"family,step,ms\\\\ngemm,{sys.argv[2]},1.0\\\\n\")',\n"
            "        str(csv_path), str(idx),\n"
            "    ]\n"
            "    r = subprocess.run(cmd, env=env, text=True, capture_output=True)\n"
            "    leaked = [str(p) for rr in results_roots if rr.exists() for p in sorted(rr.rglob('*.csv'))]\n"
            "    steps.append({\n"
            "        'step': idx,\n"
            "        'cpus': cpus,\n"
            "        'rc': r.returncode,\n"
            "        'stderr': r.stderr,\n"
            "        'staged_csv_exists': csv_path.exists(),\n"
            "        'staged_csv': str(csv_path),\n"
            "        'leaked_results_csvs': leaked,\n"
            "    })\n"
            "    if r.returncode in (74, 75):\n"
            "        (state / 'steps.json').write_text(json.dumps({'stage_root': str(stage_root), 'steps': steps}))\n"
            "        print(r.stderr, file=sys.stderr, end='')\n"
            "        sys.exit(f'ERROR: run refused (exit {r.returncode}) on step {idx}')\n"
            "    if r.returncode != 0:\n"
            "        print(r.stderr, file=sys.stderr, end='')\n"
            "        m = re.findall(r'cell failed: status=(\\d+) .*?archive=(.+)$', r.stderr or '', re.M)\n"
            "        status = int(m[-1][0]) if m else r.returncode\n"
            "        archive = pathlib.Path(m[-1][1].strip()).name if m else f'{fname}.failed'\n"
            "        failed_cells.append({'cell': fname[:-4], 'status': status, 'kind': 'exit', 'archive': archive})\n"
            "        continue\n"
            "    result_files.append(fname)\n"
            "(state / 'steps.json').write_text(json.dumps({'stage_root': str(stage_root), 'steps': steps}))\n"
            "if failed_cells and not result_files:\n"
            "    sys.exit('ERROR: all timing cells failed')\n"
            "manifest = {'result_files': result_files}\n"
            "if failed_cells:\n"
            "    manifest['failed_cells'] = failed_cells\n"
            "(run_dir / 'run.yaml').write_text(yaml.safe_dump(manifest, sort_keys=False))\n"
            "(run_dir / '.evo2-validated').touch()\n"
            "(run_dir / 'report.md').write_text('# stub report\\n')\n"
            "mutate = os.environ.get('TEST_MUTATE_DURING_RECORD', '')\n"
            "if mutate:\n"
            "    rel, val = mutate.split('=', 1)\n"
            "    (pathlib.Path(os.environ['EVO2_HOST_ROOT']) / rel).write_text(val + '\\n')\n"
            "if failed_cells:\n"
            "    print(f'ERROR: {run_dir} recorded {len(failed_cells)} failed timing cell(s); the run is kept and is not published:', file=sys.stderr)\n"
            "    sys.exit(1)\n"
            "sys.exit(0)\n"
        )

        # Fake bin with an srun shim that returns valid bindings for pre-build/pre-record probes
        # and substitutes a synthetic status path into the guard of real pinned.sh measurement steps
        # (`1T` -> `0`, `4T` -> `step2_bound` or a missing path when `step2_status_missing=True`).
        bindir = make_fake_bin(root / "bin")
        (bindir / "srun").write_text(
            f"#!{sys.executable}\n"
            "import os, shlex, subprocess, sys, tempfile\n"
            "argv = sys.argv[1:]\n"
            "cpus = None\n"
            "i = 0\n"
            "while i < len(argv) and argv[i].startswith('-'):\n"
            "    tok = argv[i]\n"
            "    if tok.startswith('--cpus-per-task='):\n"
            "        cpus = int(tok.split('=', 1)[1])\n"
            "    elif tok == '--cpus-per-task' and i + 1 < len(argv):\n"
            "        cpus = int(argv[i + 1])\n"
            "        i += 1\n"
            "    i += 1\n"
            "cmd = argv[i:]\n"
            "if cmd and cmd[-1].endswith('/proc/self/status'):\n"
            "    bound = '0' if cpus == 1 else f'0-{cpus - 1}'\n"
            "    with tempfile.NamedTemporaryFile('w', delete=False) as tf:\n"
            "        tf.write(f'Name:\\tbash\\nCpus_allowed_list:\\t{bound}\\n')\n"
            "        status_tmp = tf.name\n"
            "    try:\n"
            "        sys.exit(subprocess.call([*cmd[:-1], status_tmp]))\n"
            "    finally:\n"
            "        os.unlink(status_tmp)\n"
            f"step2_missing = {step2_status_missing!r}\n"
            "line = 'status_file=/proc/self/status\\n'\n"
            "assert sum(a.count(line) for a in cmd) == 1, 'guard status_file line not found'\n"
            "if cpus != 1 and step2_missing:\n"
            "    missing = '/nonexistent/evo2-test-missing-proc-status'\n"
            "    cmd = [a.replace(line, f'status_file={shlex.quote(missing)}\\n') for a in cmd]\n"
            "    sys.exit(subprocess.call(cmd))\n"
            f"step_bound = '0' if cpus == 1 else {step2_bound!r}\n"
            "with tempfile.NamedTemporaryFile('w', delete=False) as tf:\n"
            "    tf.write(f'Name:\\tbash\\nCpus_allowed_list:\\t{step_bound}\\n')\n"
            "    step_status = tf.name\n"
            "try:\n"
            "    cmd = [a.replace(line, f'status_file={shlex.quote(step_status)}\\n') for a in cmd]\n"
            "    sys.exit(subprocess.call(cmd))\n"
            "finally:\n"
            "    os.unlink(step_status)\n"
        )
        (bindir / "srun").chmod(0o755)

        clean_prefixes = ("SLURM_", "PINNED_", "BENCHMARK_", "FBENCH_", "EVO2_", "CARGO_BUILD_JOBS")
        env = {k: v for k, v in os.environ.items() if not k.startswith(clean_prefixes)}
        env.update(
            {
                "PATH": f"{bindir}:{os.environ.get('PATH', '/usr/bin:/bin')}",
                "SLURM_JOB_ID": "4242",
                "SLURM_JOB_PARTITION": "bench",
                "SLURM_CPUS_PER_TASK": "16",
                "EVO2_HOST_ROOT": str(host_root),
                "EVO2_CHECKOUT": str(checkout),
                "EVO2_PYTHON": sys.executable,
                "EVO2_DISABLE_SQUEUE": "1",
                "TEST_STATE_DIR": str(state_dir),
            }
        )
        if output_root is not None:
            env["EVO2_OUTPUT_ROOT"] = str(output_root)
        if mutate_during_record:
            env["TEST_MUTATE_DURING_RECORD"] = mutate_during_record

        extra = [publish_flag, "--threads", "1,4"] if pass_no_publish else ["--threads", "1,4"]
        res = subprocess.run(
            ["bash", str(RUN_SBATCH), "small", "openblas", "--", *extra],
            env=env,
            cwd=str(checkout),
            text=True,
            capture_output=True,
            timeout=30,
        )
        return res, state_dir, checkout, output_root

    def test_abbreviated_publication_opt_out_is_expanded_and_never_publishes(self):
        for flag, full in (
            ("--no-publish", "--no-publish"),
            ("--no-pub", "--no-publish"),
            ("--no-publis", "--no-publish"),
            ("--n", "--no-publish"),
            ("--allow-local", "--allow-local-commits"),
        ):
            with self.subTest(flag=flag):
                res, state, _, _ = self._run_two_step_pinned_sbatch(
                    step2_bound="0-3", with_output_root=False, publish_flag=flag
                )
                self.assertEqual(res.returncode, 0, res.stderr)
                argv = json.loads((state / "recorder_argv.json").read_text())
                self.assertIn(full, argv)
                if flag != full:
                    self.assertNotIn(flag, argv)
                self.assertFalse((state / "publish_report.json").exists(), f"{flag} run was published")

    def test_abbreviated_allow_sub_frozen_is_expanded_and_still_publishes(self):
        # Not a publication opt-out: a sub-frozen run publishes, marked `sub-frozen` (#151).
        res, state, _, _ = self._run_two_step_pinned_sbatch(
            step2_bound="0-3", with_output_root=False, publish_flag="--allow-s"
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        argv = json.loads((state / "recorder_argv.json").read_text())
        self.assertIn("--allow-sub-frozen", argv)
        self.assertNotIn("--allow-s", argv)
        self.assertTrue((state / "publish_report.json").exists(), "sub-frozen run was not published")

    def test_ambiguous_or_abbreviated_forbidden_option_is_refused_before_recording(self):
        for flag, message in (
            ("--a", "ambiguous option '--a'"),
            ("--p", "ambiguous option '--p'"),
            # Ambiguous only because of the flags the shim adds to the recorder's parser.
            ("--allow", "ambiguous option '--allow'"),
            ("--t", "ambiguous option '--t'"),
            ("--vend=mkl", "cannot pass --vendor after '--'"),
            ("--check=/x", "cannot pass --checkout=/x after '--'"),
        ):
            with self.subTest(flag=flag):
                res, state, _, _ = self._run_two_step_pinned_sbatch(
                    step2_bound="0-3", with_output_root=False, publish_flag=flag
                )
                self.assertNotEqual(res.returncode, 0, res.stdout)
                self.assertIn(message, res.stderr)
                self.assertFalse((state / "recorder_argv.json").exists())
                self.assertFalse((state / "publish_report.json").exists())

    def test_quiet_cell_staging_modes_are_refused_before_build(self):
        cases = (
            (["--", "--bench-ram"], {}, "--bench-ram is refused"),
            (["--", "--bench"], {}, "--bench-ram is refused"),
            ([], {"CAMPAIGN_BENCH_RAM": "1"}, "CAMPAIGN_BENCH_RAM=1 is refused"),
            ([], {"CAMPAIGN_QUIET_CELL": " True "}, "CAMPAIGN_QUIET_CELL=True is refused"),
        )
        for extra, env, message in cases:
            with self.subTest(extra=extra, env=env):
                res, state, _ = self._run_sbatch(
                    RUN_SBATCH, ["small", "mkl", *extra], env_overrides=env
                )
                self.assertEqual(res.returncode, 2, res.stdout + res.stderr)
                self.assertIn(message, res.stderr)
                self.assertNotIn("build: rc=", res.stdout)
                self.assertFalse((state / "recorder_argv.json").exists())

    def test_wrapper_option_table_matches_pinned_recorder_parser(self):
        spec = importlib.util.find_spec("campaign_toolkit")
        if spec is None:
            self.skipTest("campaign_toolkit is not installed")
        source = (Path(spec.origin).parent / "record_run.py").read_text()
        parsed = set(re.findall(r"""ap\.add_argument\(\s*['"](--[a-z-]+)['"]""", source))
        shim = (ROOT / "scripts" / "record_run.py").read_text()
        shim_flags = set(re.findall(r'^    \(\("(--[a-z-]+)",\)', shim, re.M))
        shim_flags.add(re.search(r'^SUB_FROZEN = "(--[a-z-]+)"', shim, re.M).group(1))
        common = (ROOT / "scripts" / "evo2" / "common.sh").read_text()
        table = re.search(r"^EVO2_RECORDER_LONG_OPTS=\((.*?)\)", common, re.M | re.S).group(1).split()
        self.assertEqual(set(table), parsed | shim_flags | {"--help"})

    def test_later_step_affinity_mismatch_records_failed_cell_and_keeps_run(self):
        # Consistent with #163: an affinity mismatch on step 2 archives that cell as failed
        # (pinned.sh exit 76) rather than aborting the run (exit 74), record_run.py writes run.yaml
        # with failed_cells and exits 1, and common.sh promotes and keeps the run (without
        # publishing) so step 1's measured CSV and step 2's failure archive are preserved.
        for label, with_output_root, pass_no_publish in (
            ("with-output-root", True, True),
            ("without-output-root", False, True),
            ("publish-enabled-skipped-on-failed-cells", True, False),
        ):
            with self.subTest(case=label):
                res, state, checkout, output_root = self._run_two_step_pinned_sbatch(
                    step2_bound="0",
                    with_output_root=with_output_root,
                    pass_no_publish=pass_no_publish,
                )
                self.assertEqual(res.returncode, 1, res.stderr)
                self.assertIn(
                    "ERROR: pinned.sh: measurement step CPU affinity mismatch (allocated): declared '0-3'",
                    res.stderr,
                )
                self.assertIn("pinned.sh: cell failed: status=77 kind=exit", res.stderr)
                self.assertIn("the run is kept and is not published", res.stderr)
                self.assertIn("evo2 output promoted (kept on record_run rc=1; not published):", res.stdout)

                info = json.loads((state / "steps.json").read_text())
                stage_root = Path(info["stage_root"])
                checkout_results = checkout / "data" / "results"
                self.assertFalse(stage_root.is_relative_to(checkout_results))
                if output_root is not None:
                    self.assertFalse(stage_root.is_relative_to(output_root / "4242" / "data" / "results"))

                self.assertEqual(len(info["steps"]), 2)
                step1, step2 = info["steps"]
                self.assertEqual(step1["rc"], 0)
                self.assertTrue(step1["staged_csv_exists"])
                self.assertEqual(step1["leaked_results_csvs"], [])
                self.assertEqual(step2["rc"], 76)
                self.assertFalse(step2["staged_csv_exists"])
                self.assertEqual(step2["leaked_results_csvs"], [])

                rel_run = Path("evo2-zen5-16c-smt-off/colmat-kernels/20261222T143000Z-step-test")
                targets = [checkout_results / rel_run]
                if output_root is not None:
                    targets.append(output_root / "4242" / "data" / "results" / rel_run)
                for target_dir in targets:
                    self.assertEqual(
                        sorted(p.name for p in target_dir.glob("*.csv")),
                        ["run0-gemm-1t.csv"],
                    )
                    manifest = yaml.safe_load((target_dir / "run.yaml").read_text())
                    self.assertEqual(manifest["result_files"], ["run0-gemm-1t.csv"])
                    self.assertEqual(len(manifest["failed_cells"]), 1)
                    self.assertEqual(manifest["failed_cells"][0]["cell"], "run0-gemm-4t")
                    self.assertEqual(manifest["failed_cells"][0]["status"], 77)
                    archives = list(target_dir.glob("run0-gemm-4t.csv.failed.*"))
                    self.assertEqual(len(archives), 1)
                self.assertFalse((state / "publish_report.json").exists(), "failed-cell run must not be published")
                self.assertFalse(stage_root.exists(), f"staging dir {stage_root} was not cleaned up")

    def test_partial_run_staged_outside_results_discarded_on_genuine_run_refusal(self):
        # Genuine run refusal / protocol failure (e.g. unreadable /proc/self/status -> pinned.sh
        # exit 74): record_run.py aborts without writing run.yaml, and common.sh discards the
        # staged directory so zero CSVs reach either results tree.
        for label, with_output_root in (("with-output-root", True), ("without-output-root", False)):
            with self.subTest(case=label):
                res, state, checkout, output_root = self._run_two_step_pinned_sbatch(
                    step2_bound="0-3",
                    with_output_root=with_output_root,
                    step2_status_missing=True,
                )
                self.assertEqual(res.returncode, 1, res.stderr)
                self.assertIn("cannot read /nonexistent/evo2-test-missing-proc-status", res.stderr)
                self.assertIn("nothing promoted to results tree", res.stderr)

                info = json.loads((state / "steps.json").read_text())
                stage_root = Path(info["stage_root"])
                checkout_results = checkout / "data" / "results"
                self.assertEqual([s["rc"] for s in info["steps"]], [0, 74])
                self.assertTrue(info["steps"][0]["staged_csv_exists"])
                self.assertFalse(info["steps"][1]["staged_csv_exists"])
                self.assertEqual(
                    list(checkout_results.rglob("*.csv")) if checkout_results.exists() else [],
                    [],
                )
                if output_root is not None:
                    out_results = output_root / "4242" / "data" / "results"
                    self.assertFalse(out_results.exists(), f"refused run reached {out_results}")
                    self.assertEqual(list(output_root.rglob("*.csv")), [])
                self.assertFalse(stage_root.exists(), f"staging dir {stage_root} was not cleaned up")

    def test_staged_run_promoted_per_job_only_on_recorder_and_post_power_success(self):
        # 1. Both steps pass and post-power check passes -> both CSVs promoted per job, and
        # publish_report.py runs when --no-publish is omitted (confirming the negative assertion
        # in the failed-cell test is non-vacuous).
        res, state, checkout, output_root = self._run_two_step_pinned_sbatch(
            step2_bound="0-3",
            with_output_root=True,
            pass_no_publish=False,
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        info = json.loads((state / "steps.json").read_text())
        self.assertEqual([s["rc"] for s in info["steps"]], [0, 0])
        self.assertEqual(info["steps"][0]["leaked_results_csvs"], [], "must not promote per step")
        self.assertEqual(info["steps"][1]["leaked_results_csvs"], [], "must not promote before job completes")

        rel_run = Path("evo2-zen5-16c-smt-off/colmat-kernels/20261222T143000Z-step-test")
        checkout_run = checkout / "data" / "results" / rel_run
        output_run = output_root / "4242" / "data" / "results" / rel_run
        for target_dir in (checkout_run, output_run):
            self.assertEqual(
                sorted(p.name for p in target_dir.glob("*.csv")),
                ["run0-gemm-1t.csv", "run0-gemm-4t.csv"],
            )
        pub_info = json.loads((state / "publish_report.json").read_text())
        self.assertEqual(pub_info["argv"], [str(checkout_run)])
        self.assertFalse(Path(info["stage_root"]).exists())

        # 2. Both steps pass, but post-measurement power drifts -> exit 2 and zero CSVs promoted.
        res_drift, state_drift, checkout_drift, output_drift = self._run_two_step_pinned_sbatch(
            step2_bound="0-3",
            with_output_root=True,
            mutate_during_record="sys/devices/system/cpu/cpu2/cpufreq/boost=1",
        )
        self.assertEqual(res_drift.returncode, 2, res_drift.stderr)
        self.assertIn("power check (post)", res_drift.stderr)
        drift_results = checkout_drift / "data" / "results"
        self.assertEqual(list(drift_results.rglob("*.csv")) if drift_results.exists() else [], [])
        self.assertEqual(list(output_drift.rglob("*.csv")), [])
        self.assertFalse(Path(json.loads((state_drift / "steps.json").read_text())["stage_root"]).exists())

        # 3. Failed-cell run with post-measurement power drift -> power drift still discards everything (exit 2).
        res_fc_drift, state_fc_drift, checkout_fc_drift, output_fc_drift = self._run_two_step_pinned_sbatch(
            step2_bound="0",
            with_output_root=True,
            mutate_during_record="sys/devices/system/cpu/cpu2/cpufreq/boost=1",
        )
        self.assertEqual(res_fc_drift.returncode, 2, res_fc_drift.stderr)
        self.assertIn("power check (post)", res_fc_drift.stderr)
        fc_drift_results = checkout_fc_drift / "data" / "results"
        self.assertEqual(list(fc_drift_results.rglob("*.csv")) if fc_drift_results.exists() else [], [])
        self.assertEqual(list(output_fc_drift.rglob("*.csv")), [])
        self.assertFalse(Path(json.loads((state_fc_drift / "steps.json").read_text())["stage_root"]).exists())

    def test_record_run_shim_stage_data_dir_keeps_outputs_outside_results_tree(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        try:
            import record_run as shim
        finally:
            sys.path.pop(0)
        from campaign_toolkit import descriptor, record_run as toolkit_rr

        tmp = tempfile.TemporaryDirectory(prefix="evo2-shim-stage-")
        self.addCleanup(tmp.cleanup)
        stage_dir = Path(tmp.name) / "stage"

        descriptor.set_root(ROOT)
        with self.assertRaises(SystemExit) as cm:
            with shim._stage_data_dir(ROOT / "data" / "results" / "nested", ROOT):
                pass
        self.assertIn("must be outside results tree", str(cm.exception))

        def fake_module(module, args, **kwargs):
            self.assertEqual(module, "validate_run")
            return mock.Mock(returncode=int(Path(args[0]).parent.name == "unvalidated-run"))

        with mock.patch.object(descriptor, "run_module", side_effect=fake_module), \
                shim._stage_data_dir(stage_dir, ROOT) as staged_root:
            d = descriptor.set_root(ROOT)
            self.assertEqual(d.data_dir, staged_root)
            self.assertEqual(toolkit_rr.recorder_output_paths(d), ["data/results", "result"])
            validated_dir = staged_root / "validated-run"
            validated_dir.mkdir(parents=True)
            (validated_dir / "run.yaml").write_text("schema_version: 1\n")
            unvalidated_dir = staged_root / "unvalidated-run"
            unvalidated_dir.mkdir(parents=True)
            (unvalidated_dir / "run.yaml").write_text("schema_version: 1\n")
            for run_dir in (validated_dir, unvalidated_dir):
                descriptor.run_module("validate_run", [str(run_dir / "run.yaml")], root=ROOT)
            deferred_report = toolkit_rr.subprocess.run(
                [sys.executable, "-m", "campaign_toolkit.report_run", "--run-dir", str(validated_dir)],
                check=True,
            )
            self.assertEqual(deferred_report.returncode, 0)
            deferred_pub = descriptor.run_module("publish_report", [str(validated_dir)], root=ROOT)
            self.assertEqual(deferred_pub.returncode, 0)

        self.assertTrue((stage_dir / "validated-run" / ".evo2-validated").exists())
        self.assertTrue((stage_dir / "unvalidated-run" / "run.yaml").exists())
        self.assertFalse((stage_dir / "unvalidated-run" / ".evo2-validated").exists())
        self.assertEqual(descriptor.set_root(ROOT).data_dir, (ROOT / "data" / "results").resolve())


if __name__ == "__main__":
    unittest.main()

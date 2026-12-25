#!/usr/bin/env python3
"""Run one (dtype, n) timing cell on evo2 under Slurm --exclusive with active-only MHz sampling."""
from __future__ import annotations

import csv
import json
import os
import platform
import statistics
import subprocess
import sys
import threading
import time
from pathlib import Path

COLMAT_SHA = "54ab1f080431b31f670b0c3ee62e0d9bdc46dee3"
OBSERVER_CPUS = tuple(range(8, 16))
ALL_CPUS = tuple(range(16))
FREQ_FLOOR_KHZ = 2850000
FREQ_INTERVAL_S = 0.25
FREQ_POLL_S = 0.025
IDLE_WINDOW_S = 3.0
IDLE_MAX_BUSY = 0.05
TOL = 5e-10


def expand_cpu_list(spec: str) -> list[int]:
    cpus: list[int] = []
    for part in spec.strip().split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            lo, hi = part.split("-", 1)
            cpus.extend(range(int(lo), int(hi) + 1))
        else:
            cpus.append(int(part))
    return sorted(set(cpus))


def read_cpu_freq_khz(cpu: int) -> int | None:
    p = Path(f"/sys/devices/system/cpu/cpu{cpu}/cpufreq/scaling_cur_freq")
    try:
        return int(p.read_text().strip())
    except OSError:
        return None


class ActiveMHzSampler:
    """Samples scaling_cur_freq ONLY while ACTIVE_START_MARKER exists and ACTIVE_END_MARKER does not."""

    def __init__(
        self,
        start_marker: Path,
        end_marker: Path,
        affinity_file: Path,
        observer_cpus: tuple[int, ...] = OBSERVER_CPUS,
        interval_s: float = FREQ_INTERVAL_S,
        poll_s: float = FREQ_POLL_S,
    ) -> None:
        self.start_marker = start_marker
        self.end_marker = end_marker
        self.affinity_file = affinity_file
        self.observer_cpus = observer_cpus
        self.interval_s = interval_s
        self.poll_s = poll_s
        self.samples: list[tuple[float, dict[int, int]]] = []
        self.active_cpus: list[int] = []
        self._stop = threading.Event()
        self._ready = threading.Event()
        self._thread: threading.Thread | None = None

    def _run(self) -> None:
        os.sched_setaffinity(0, set(self.observer_cpus))
        self._ready.set()
        # Wait for start_marker (created AFTER 2.5s priming, when active timing begins).
        while not self._stop.is_set():
            if self.end_marker.exists():
                return
            if self.start_marker.exists() and self.affinity_file.exists():
                spec = self.affinity_file.read_text().strip()
                if spec:
                    self.active_cpus = expand_cpu_list(spec)
                    break
            self._stop.wait(self.poll_s)

        if self._stop.is_set() or not self.active_cpus:
            return

        while not self._stop.is_set() and not self.end_marker.exists():
            ts = time.time()
            reading: dict[int, int] = {}
            for c in self.active_cpus:
                v = read_cpu_freq_khz(c)
                if v is not None:
                    reading[c] = v
            # Re-check end_marker AFTER reading sysfs so any sample racing with exit is discarded.
            if self.end_marker.exists() or self._stop.is_set():
                break
            if reading:
                self.samples.append((ts, reading))
            deadline = time.monotonic() + self.interval_s
            while not self._stop.is_set() and not self.end_marker.exists():
                rem = deadline - time.monotonic()
                if rem <= 0:
                    break
                self._stop.wait(min(rem, self.poll_s))

    def start(self) -> None:
        self._thread = threading.Thread(target=self._run, name="active-mhz-sampler", daemon=True)
        self._thread.start()
        self._ready.wait(timeout=5.0)

    def stop(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=5.0)


def run_idle_check(idle_script: Path, cpus: str) -> tuple[bool, str]:
    cmd = [
        sys.executable,
        str(idle_script),
        "check",
        cpus,
        "--seconds",
        str(IDLE_WINDOW_S),
        "--max-busy",
        str(IDLE_MAX_BUSY),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    out = (proc.stdout + "\n" + proc.stderr).strip()
    if proc.returncode == 0:
        return True, out
    if proc.returncode == 1:
        return False, out
    raise RuntimeError(f"idle_cpus.py unexpected exit {proc.returncode}: {out}")


def write_freq_csv(path: Path, samples: list[tuple[float, dict[int, int]]], cpus: list[int]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["timestamp_epoch"] + [f"cpu{c}_khz" for c in cpus])
        for ts, reading in samples:
            writer.writerow([f"{ts:.6f}"] + [reading.get(c, "") for c in cpus])


def summarise_freq(samples: list[tuple[float, dict[int, int]]]) -> dict:
    vals = [khz for _, reading in samples for khz in reading.values()]
    if not vals:
        return {
            "freq_mhz_min": None,
            "freq_mhz_median": None,
            "freq_mhz_mean": None,
            "freq_mhz_max": None,
            "freq_sample_count": 0,
            "freq_reading_count": 0,
            "freq_below_2850_count": 0,
        }
    return {
        "freq_mhz_min": round(min(vals) / 1000.0, 3),
        "freq_mhz_median": round(statistics.median(vals) / 1000.0, 3),
        "freq_mhz_mean": round(statistics.fmean(vals) / 1000.0, 3),
        "freq_mhz_max": round(max(vals) / 1000.0, 3),
        "freq_sample_count": len(samples),
        "freq_reading_count": len(vals),
        "freq_below_2850_count": sum(1 for v in vals if v < FREQ_FLOOR_KHZ),
    }


def main() -> int:
    if len(sys.argv) != 5:
        raise SystemExit("usage: run_cell.py WORK_ROOT IDLE_CPUS_PY DTYPE N")
    root = Path(sys.argv[1]).resolve()
    idle_script = Path(sys.argv[2]).resolve()
    dtype = sys.argv[3]
    n = int(sys.argv[4])

    # Enforce correctness-first even with afterany job chaining.
    stamp = root / "correctness-passed.stamp"
    if not stamp.exists():
        print(f"ERROR: {stamp} missing — correctness job did not pass; refusing to time", file=sys.stderr)
        return 2

    job_id = os.environ.get("SLURM_JOB_ID", "")
    if not job_id:
        print("ERROR: SLURM_JOB_ID not set; refusing to run outside Slurm", file=sys.stderr)
        return 2

    host = platform.node()
    nproc = os.cpu_count() or 0
    if nproc != 16:
        print(f"ERROR: expected nproc=16 on evo2, got {nproc}", file=sys.stderr)
        return 2

    # Pin this observer/orchestrator process to L3 domain 1 (CPUs 8-15).
    os.sched_setaffinity(0, set(OBSERVER_CPUS))

    bin_dir = root / "bin"
    mat_path = str(root / "matrices" / f"n{n}-{dtype}.bin")
    results_dir = root / "results"
    freq_dir = results_dir / "freq"
    marker_dir = root / "markers" / f"job-{job_id}-{dtype}-{n}"
    results_dir.mkdir(parents=True, exist_ok=True)
    freq_dir.mkdir(parents=True, exist_ok=True)
    marker_dir.mkdir(parents=True, exist_ok=True)

    out_jsonl = results_dir / f"cell-{dtype}-{n}.jsonl"
    if out_jsonl.exists():
        out_jsonl.unlink()

    base_env = os.environ.copy()
    base_env["PRIME_MS"] = "2500"
    base_env["SAMPLE_MS"] = "500"

    env_1t = base_env.copy()
    env_1t.update(
        {
            "OPENBLAS_NUM_THREADS": "1",
            "OMP_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1",
            "RAYON_NUM_THREADS": "1",
        }
    )

    env_team = base_env.copy()
    for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
        env_team.pop(k, None)

    arms = [
        ("fortran-pfapack", "1T", 1, "0", [str(bin_dir / "fortran-runner"), mat_path, str(n), dtype, "1"], env_1t, None),
        ("mvmc-rs", "1T", 1, "0", [str(bin_dir / "pfaffian-mvmc-probe"), mat_path, str(n), dtype, "1"], env_1t, None),
        ("colmat-default", "Seq", 1, "0", [str(bin_dir / "pfaffian-colmat-probe-default"), mat_path, str(n), dtype, "0"], env_1t, ("pulp::x86::v3::V3", 4, 2)),
        ("colmat-x86-v4", "Seq", 1, "0", [str(bin_dir / "pfaffian-colmat-probe-x86v4"), mat_path, str(n), dtype, "0"], env_1t, ("pulp::x86::v4::V4", 8, 4)),
        ("colmat-default", "Team4", 4, "0-3", [str(bin_dir / "pfaffian-colmat-probe-default"), mat_path, str(n), dtype, "4"], env_team, ("pulp::x86::v3::V3", 4, 2)),
        ("colmat-x86-v4", "Team4", 4, "0-3", [str(bin_dir / "pfaffian-colmat-probe-x86v4"), mat_path, str(n), dtype, "4"], env_team, ("pulp::x86::v4::V4", 8, 4)),
        ("colmat-default", "Team8", 8, "0-7", [str(bin_dir / "pfaffian-colmat-probe-default"), mat_path, str(n), dtype, "8"], env_team, ("pulp::x86::v3::V3", 4, 2)),
        ("colmat-x86-v4", "Team8", 8, "0-7", [str(bin_dir / "pfaffian-colmat-probe-x86v4"), mat_path, str(n), dtype, "8"], env_team, ("pulp::x86::v4::V4", 8, 4)),
    ]

    ref_pf: tuple[float, float] | None = None
    any_error = False

    for impl, wlabel, threads, expected_cpus, inner_cmd, arm_env, expected_simd in arms:
        tag = f"{dtype}-{n}-{impl}-{wlabel}"
        start_marker = marker_dir / f"{tag}.start"
        end_marker = marker_dir / f"{tag}.end"
        affinity_file = marker_dir / f"{tag}.affinity"
        for p in (start_marker, end_marker, affinity_file):
            if p.exists():
                p.unlink()

        pre_ok, pre_msg = run_idle_check(idle_script, expected_cpus)
        if not pre_ok:
            print(f"ERROR: pre-run idle gate busy for {tag}: {pre_msg}", file=sys.stderr)
            return 75

        run_env = arm_env.copy()
        run_env["ACTIVE_START_MARKER"] = str(start_marker)
        run_env["ACTIVE_END_MARKER"] = str(end_marker)
        run_env["AFFINITY_OUT"] = str(affinity_file)

        srun_cmd = [
            "srun",
            "--ntasks=1",
            f"--cpus-per-task={threads}",
            "--exact",
            *inner_cmd,
        ]

        sampler = ActiveMHzSampler(start_marker, end_marker, affinity_file)
        sampler.start()
        try:
            proc = subprocess.run(
                srun_cmd,
                env=run_env,
                capture_output=True,
                text=True,
                preexec_fn=lambda: os.sched_setaffinity(0, set(ALL_CPUS)),
            )
        finally:
            sampler.stop()

        post_ok, post_msg = run_idle_check(idle_script, expected_cpus)

        if proc.returncode != 0:
            print(
                f"ERROR: {tag} failed (rc={proc.returncode})\nstdout:\n{proc.stdout}\nstderr:\n{proc.stderr}",
                file=sys.stderr,
            )
            return proc.returncode

        lines = [ln.strip() for ln in proc.stdout.splitlines() if ln.strip()]
        rec = json.loads(lines[-1])

        freq_csv = freq_dir / f"{tag}.csv"
        write_freq_csv(freq_csv, sampler.samples, sampler.active_cpus)
        fstats = summarise_freq(sampler.samples)

        cpus_allowed = str(rec.get("cpus_allowed", "")).strip()
        affinity_ok = cpus_allowed == expected_cpus

        pf = (float(rec["pf_re"]), float(rec["pf_im"]))
        if impl == "fortran-pfapack":
            ref_pf = pf
            diff = 0.0
            match_fortran = True
        else:
            assert ref_pf is not None
            diff = max(abs(pf[0] - ref_pf[0]), abs(pf[1] - ref_pf[1]))
            scale = max(abs(pf[0]), abs(pf[1]), abs(ref_pf[0]), abs(ref_pf[1]), 1e-300)
            match_fortran = diff <= TOL * scale

        simd_ok = True
        if expected_simd is not None:
            simd_ok = (
                rec.get("runtime_lane") == expected_simd[0]
                and rec.get("f64_lanes") == expected_simd[1]
                and rec.get("c64_lanes") == expected_simd[2]
            )

        row = {
            "colmat_sha": COLMAT_SHA,
            "job_id": job_id,
            "host": host,
            "nproc": nproc,
            "profile": "evo2-zen5-16c-smt-off",
            "placement": "allocated",
            "dtype": dtype,
            "n": n,
            "implementation": impl,
            "width_label": wlabel,
            "threads": threads,
            "expected_cpus": expected_cpus,
            "cpus_allowed": cpus_allowed,
            "affinity_ok": affinity_ok,
            "pre_idle_ok": pre_ok,
            "post_idle_ok": post_ok,
            "simd_ok": simd_ok,
            "match_fortran": match_fortran,
            "max_abs_diff": diff,
            "runtime_lane": rec.get("runtime_lane", ""),
            "f64_lanes": rec.get("f64_lanes", 0),
            "c64_lanes": rec.get("c64_lanes", 0),
            "blas_threads": rec.get("blas_threads"),
            "median_seconds": rec["median_seconds"],
            "q25_seconds": rec["q25_seconds"],
            "q75_seconds": rec["q75_seconds"],
            "samples_seconds": rec["samples_seconds"],
            "batch_iterations": rec["batch_iterations"],
            "pf_re": rec["pf_re"],
            "pf_im": rec["pf_im"],
            "freq_cpus": ",".join(str(c) for c in sampler.active_cpus),
            "freq_csv": freq_csv.name,
            **fstats,
        }
        with out_jsonl.open("a") as fh:
            fh.write(json.dumps(row) + "\n")

        print(
            f"[job {job_id}] {tag:34s} med={row['median_seconds']*1e3:9.4f} ms "
            f"MHz(med/min)={row['freq_mhz_median']}/{row['freq_mhz_min']} (n={row['freq_sample_count']}) "
            f"cpus={cpus_allowed} aff={affinity_ok} idle={pre_ok}/{post_ok} match={match_fortran}",
            flush=True,
        )

        if not (affinity_ok and post_ok and simd_ok and match_fortran and fstats["freq_sample_count"] >= 5):
            print(
                f"ERROR: validation failed for {tag}: aff={affinity_ok} post_idle={post_ok} "
                f"simd={simd_ok} match={match_fortran} freq_n={fstats['freq_sample_count']} post_msg={post_msg}",
                file=sys.stderr,
            )
            any_error = True

    return 1 if any_error else 0


if __name__ == "__main__":
    raise SystemExit(main())

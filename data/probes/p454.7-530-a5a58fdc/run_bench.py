#!/usr/bin/env python3
"""Run colmat-rs#530 keyaki benchmark (BEFORE vs AFTER, ABBA interleaved, short first)."""

import argparse
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

BEFORE_SHA = "1e5771e63b0e86a581743ff19c12836ff6454781"
AFTER_SHA = "a5a58fdc059143cc5fc64716150ed733facbaa65"


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_text_or(path: str, default: str = "") -> str:
    try:
        return Path(path).read_text().strip()
    except OSError:
        return default


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sample_freq_mhz() -> dict:
    freqs = []
    for p in sorted(Path("/sys/devices/system/cpu").glob("cpu[0-9]*/cpufreq/scaling_cur_freq")):
        try:
            freqs.append(int(p.read_text().strip()) / 1000.0)
        except (OSError, ValueError):
            pass
    if not freqs:
        return {"min_mhz": None, "max_mhz": None, "median_mhz": None}
    freqs.sort()
    return {
        "min_mhz": round(freqs[0], 1),
        "max_mhz": round(freqs[-1], 1),
        "median_mhz": round(freqs[len(freqs) // 2], 1),
    }


def capture_env(base: Path) -> dict:
    rustc = subprocess.check_output(["rustc", "--version"], text=True).strip()
    lscpu = subprocess.check_output(["lscpu"], text=True)
    return {
        "timestamp_utc": now_iso(),
        "hostname": platform.node(),
        "uname": platform.platform(),
        "slurm_job_id": os.environ.get("SLURM_JOB_ID", ""),
        "rustc": rustc,
        "boost": read_text_or("/sys/devices/system/cpu/cpufreq/boost"),
        "governor": read_text_or("/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor"),
        "thp": read_text_or("/sys/kernel/mm/transparent_hugepage/enabled"),
        "loadavg": read_text_or("/proc/loadavg"),
        "freq_mhz": sample_freq_mhz(),
        "before_sha": BEFORE_SHA,
        "after_sha": AFTER_SHA,
        "lscpu": lscpu,
    }


def build_binaries(base: Path) -> tuple[Path, Path, dict]:
    target_root = base / "target"
    env = os.environ.copy()
    env.setdefault("CARGO_BUILD_JOBS", "32")

    bins = {}
    hashes = {}
    for label in ("before", "after"):
        manifest = base / "harness" / label / "Cargo.toml"
        tdir = target_root / label
        t0 = time.monotonic()
        print(f"[{now_iso()}] Building bench-{label} (target={tdir})...", flush=True)
        subprocess.run(
            [
                "cargo",
                "build",
                "--release",
                "--manifest-path",
                str(manifest),
                "--target-dir",
                str(tdir),
            ],
            env=env,
            check=True,
        )
        bin_path = tdir / "release" / f"bench-{label}"
        dt = time.monotonic() - t0
        h = sha256_file(bin_path)
        print(f"[{now_iso()}] Built bench-{label} in {dt:.1f}s sha256={h[:16]}...", flush=True)
        bins[label] = bin_path
        hashes[label] = h
    return bins["before"], bins["after"], hashes


def cell_policy(n: int, mode: str) -> dict:
    if mode == "dry":
        return {"min_prime_ms": 150, "min_warmup": 2, "min_measure_ms": 200, "min_reps": 3, "max_reps": 11}
    if n <= 256:
        return {"min_prime_ms": 150, "min_warmup": 2, "min_measure_ms": 250, "min_reps": 5, "max_reps": 31}
    if n == 512:
        return {"min_prime_ms": 150, "min_warmup": 2, "min_measure_ms": 250, "min_reps": 5, "max_reps": 11}
    if n == 1024:
        return {"min_prime_ms": 150, "min_warmup": 1, "min_measure_ms": 250, "min_reps": 3, "max_reps": 7}
    if n == 2048:
        return {"min_prime_ms": 150, "min_warmup": 1, "min_measure_ms": 250, "min_reps": 3, "max_reps": 5}
    # n == 4096
    return {"min_prime_ms": 150, "min_warmup": 1, "min_measure_ms": 250, "min_reps": 2, "max_reps": 3}


def build_schedule(mode: str) -> list[tuple[str, int, str, int]]:
    """Return list of (phase, n, dtype, threads) in short-first order."""
    if mode == "dry":
        return [("dry", 256, "c64", 8)]

    sched: list[tuple[str, int, str, int]] = []
    # Phase 1: short first — n = 64..256 at 8T
    for n in (64, 128, 256):
        for dtype in ("f64", "c64"):
            sched.append(("phase1-short-8t", n, dtype, 8))
    # Phase 2: n = 64..256 at 32T, 60T
    for n in (64, 128, 256):
        for threads in (32, 60):
            for dtype in ("f64", "c64"):
                sched.append(("phase2-short-32-60t", n, dtype, threads))
    # Phase 3: medium — n = 512, 1024, 2048 at 8T, 32T, 60T
    for n in (512, 1024, 2048):
        for threads in (8, 32, 60):
            for dtype in ("f64", "c64"):
                sched.append(("phase3-medium", n, dtype, threads))
    # Phase 4: large — n = 4096 at 8T, 32T, 60T (fastest threads first: 60T, 32T, then 8T)
    for threads in (60, 32, 8):
        for dtype in ("f64", "c64"):
            sched.append(("phase4-n4096", 4096, dtype, threads))
    return sched


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("dry", "full"), required=True)
    args = ap.parse_args()

    base = Path(__file__).resolve().parent
    out_dir = base / "results"
    out_dir.mkdir(parents=True, exist_ok=True)

    env_info = capture_env(base)
    if env_info["boost"] != "0" or env_info["governor"] != "performance":
        print(
            f"ERROR: keyaki power state invalid: boost={env_info['boost']!r} governor={env_info['governor']!r}",
            file=sys.stderr,
        )
        sys.exit(3)

    bin_before, bin_after, bin_hashes = build_binaries(base)
    env_info["binary_sha256"] = bin_hashes
    env_info["mode"] = args.mode
    (out_dir / "provenance.json").write_text(json.dumps(env_info, indent=2) + "\n")

    jsonl_path = out_dir / "raw_rows.jsonl"
    tsv_path = out_dir / "raw_rows.tsv"
    tsv_header = [
        "phase",
        "rev",
        "sha",
        "op",
        "dtype",
        "n",
        "threads",
        "round",
        "slot",
        "cpus_allowed",
        "freq_med_mhz",
        "boost",
        "governor",
        "scratch_bytes",
        "block_size",
        "warmup_count",
        "rep_count",
        "median_us",
        "min_us",
        "max_us",
        "residual",
        "residual_kind",
        "residual_aux",
        "residual_aux_kind",
    ]

    sched = build_schedule(args.mode)
    order_slots = [("before", 1, "A1"), ("after", 1, "B1"), ("after", 2, "B2"), ("before", 2, "A2")]

    # Strip ambient thread-count variables so the harness controls threads explicitly.
    clean_env = os.environ.copy()
    for var in ("RAYON_NUM_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        clean_env.pop(var, None)

    t_start = time.monotonic()
    with jsonl_path.open("w") as jf, tsv_path.open("w") as tf:
        tf.write("\t".join(tsv_header) + "\n")
        tf.flush()

        for idx, (phase, n, dtype, threads) in enumerate(sched, 1):
            pol = cell_policy(n, args.mode)
            t_cell = time.monotonic()
            print(
                f"[{now_iso()}] ({idx}/{len(sched)}) {phase}: n={n} dtype={dtype} T={threads} (ABBA)",
                flush=True,
            )
            for rev, rnd, slot in order_slots:
                bin_path = bin_before if rev == "before" else bin_after
                cmd = [
                    str(bin_path),
                    "--n",
                    str(n),
                    "--dtype",
                    dtype,
                    "--threads",
                    str(threads),
                    "--min-prime-ms",
                    str(pol["min_prime_ms"]),
                    "--min-warmup",
                    str(pol["min_warmup"]),
                    "--min-measure-ms",
                    str(pol["min_measure_ms"]),
                    "--min-reps",
                    str(pol["min_reps"]),
                    "--max-reps",
                    str(pol["max_reps"]),
                    "--round",
                    str(rnd),
                    "--slot",
                    slot,
                ]
                proc = subprocess.run(cmd, env=clean_env, check=True, text=True, capture_output=True)
                freq = sample_freq_mhz()
                boost = read_text_or("/sys/devices/system/cpu/cpufreq/boost")
                gov = read_text_or("/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor")
                for line in proc.stdout.splitlines():
                    line = line.strip()
                    if not line:
                        continue
                    rec = json.loads(line)
                    rec["phase"] = phase
                    rec["freq_mhz"] = freq
                    rec["boost"] = boost
                    rec["governor"] = gov
                    jf.write(json.dumps(rec) + "\n")
                    row = [
                        phase,
                        rec["rev"],
                        rec["sha"],
                        rec["op"],
                        rec["dtype"],
                        str(rec["n"]),
                        str(rec["threads"]),
                        str(rec["round"]),
                        rec["slot"],
                        rec["cpus_allowed"],
                        str(freq["median_mhz"]),
                        boost,
                        gov,
                        str(rec["scratch_bytes"]),
                        str(rec["block_size"]),
                        str(rec["warmup_count"]),
                        str(rec["rep_count"]),
                        f"{rec['median_us']:.3f}",
                        f"{rec['min_us']:.3f}",
                        f"{rec['max_us']:.3f}",
                        f"{rec['residual']:.6e}",
                        rec["residual_kind"],
                        f"{rec['residual_aux']:.6e}",
                        rec["residual_aux_kind"],
                    ]
                    tf.write("\t".join(row) + "\n")
                jf.flush()
                tf.flush()
            print(
                f"[{now_iso()}]   done n={n} {dtype} {threads}T in {time.monotonic() - t_cell:.1f}s "
                f"(elapsed {(time.monotonic() - t_start)/60.0:.2f} min)",
                flush=True,
            )

    print(
        f"[{now_iso()}] ALL DONE ({len(sched)} cells) in {(time.monotonic() - t_start)/60.0:.2f} min",
        flush=True,
    )


if __name__ == "__main__":
    main()

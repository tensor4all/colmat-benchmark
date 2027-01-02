#!/usr/bin/env python3
"""p467.1 driver: three-arm keyaki verification for tensor4all/colmat-rs#532 (#40).

Runs fbench (householder_apply, block + sequence variants, rows colmat/faer/lapack-openblas)
for interleaved baseline (column-only 6a3d1a0b), main (row-split 1e5771e6), and branch
(PR #532 4f3bd8da) binaries, sampling CPU MHz from sysfs during each timed invocation and
flushing TSV/JSONL rows after every invocation.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import statistics
import subprocess
import time
from pathlib import Path

UNSET_THREAD_VARS = (
    "OPENBLAS_NUM_THREADS",
    "OMP_NUM_THREADS",
    "RAYON_NUM_THREADS",
    "MKL_NUM_THREADS",
    "MKL_DOMAIN_NUM_THREADS",
    "MKL_INTERFACE_LAYER",
    "MKL_THREADING_LAYER",
    "MKL_DYNAMIC",
    "BLIS_NUM_THREADS",
    "FLA_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
)

TSV_HEADER = [
    "colmat_sha",
    "arm",
    "baseline_sha",
    "main_sha",
    "branch_sha",
    "upstream_faer_sha",
    "harness_sha",
    "host",
    "nproc_all",
    "nproc_alloc",
    "job_id",
    "order",
    "threads",
    "pin_cpus",
    "observer_pin",
    "shape",
    "dtype",
    "family",
    "variant",
    "backend",
    "round",
    "position",
    "status",
    "total_ms",
    "samples_ms",
    "rayon_threads",
    "vendor_threads",
    "vendor_live_threads",
    "mhz_min",
    "mhz_median",
    "mhz_max",
    "note",
]

SHAPES = ["4096x96", "4096x256", "16384x256"]
DTYPES = ["f64", "c64"]


def ts() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def parse_cpus(spec: str) -> list[int]:
    out: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            lo, hi = part.split("-", 1)
            out.extend(range(int(lo), int(hi) + 1))
        else:
            out.append(int(part))
    return out


def parse_cells(spec: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for item in spec.split(","):
        item = item.strip()
        if not item:
            continue
        if ":" not in item:
            raise ValueError(f"invalid --cells entry '{item}', expected shape:dtype")
        shape, dtype = item.split(":", 1)
        out.append((shape.strip(), dtype.strip()))
    if not out:
        raise ValueError("--cells parsed to empty list")
    return out


def read_mhz(cpus: list[int]) -> list[float]:
    vals: list[float] = []
    for cpu in cpus:
        path = f"/sys/devices/system/cpu/cpu{cpu}/cpufreq/scaling_cur_freq"
        try:
            vals.append(int(Path(path).read_text().strip()) / 1000.0)
        except (OSError, ValueError):
            continue
    return vals


def clean_env(order: str, profile: str) -> dict[str, str]:
    env = dict(os.environ)
    for key in UNSET_THREAD_VARS:
        env.pop(key, None)
    env["FBENCH_ORDER"] = order
    env["FBENCH_PROFILE"] = profile
    return env


def run_fbench_pinned(
    bin_path: Path,
    cpus: str,
    threads: int,
    shape: str,
    dtype: str,
    order: str,
    profile: str,
    reps: int,
    prime_ms: int,
    csv_out: Path,
    timeout: float = 900.0,
) -> tuple[list[dict[str, str]], float, float, float, float]:
    cpus_list = parse_cpus(cpus)
    csv_out.parent.mkdir(parents=True, exist_ok=True)
    if csv_out.exists():
        csv_out.unlink()

    cmd = [
        "taskset",
        "-c",
        cpus,
        str(bin_path),
        "run",
        "--threads",
        str(threads),
        "--n",
        shape,
        "--dtype",
        dtype,
        "--family",
        "householder_apply",
        "--regime",
        "linalg-tall",
        "--rows",
        "colmat,faer,lapack-openblas",
        "--reps",
        str(reps),
        "--prime-ms",
        str(prime_ms),
        "--statistic",
        "median",
        "--csv",
        str(csv_out),
    ]
    env = clean_env(order, profile)
    mhz_samples: list[float] = []
    t0 = time.monotonic()
    proc = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    mhz_samples.extend(read_mhz(cpus_list))
    while proc.poll() is None:
        if time.monotonic() - t0 > timeout:
            proc.kill()
            out, err = proc.communicate()
            raise RuntimeError(f"timeout after {timeout}s: {' '.join(cmd)}\nstderr:\n{err}")
        mhz_samples.extend(read_mhz(cpus_list))
        time.sleep(0.05)
    out, err = proc.communicate()
    elapsed = time.monotonic() - t0
    mhz_samples.extend(read_mhz(cpus_list))
    mhz_samples = [v for v in mhz_samples if v > 0]
    if mhz_samples:
        mhz_min = min(mhz_samples)
        mhz_med = statistics.median(mhz_samples)
        mhz_max = max(mhz_samples)
    else:
        mhz_min = mhz_med = mhz_max = float("nan")

    if proc.returncode != 0:
        raise RuntimeError(
            f"fbench failed rc={proc.returncode}: {' '.join(cmd)}\nstdout:\n{out}\nstderr:\n{err}"
        )
    if not csv_out.exists():
        raise RuntimeError(f"fbench did not write {csv_out}\nstdout:\n{out}\nstderr:\n{err}")

    with csv_out.open(newline="") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise RuntimeError(f"fbench wrote 0 rows to {csv_out}")
    return rows, mhz_min, mhz_med, mhz_max, elapsed


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-dir", required=True)
    ap.add_argument("--mode", choices=("dryrun", "cells"), required=True)
    ap.add_argument("--order", choices=("f",), default="f")
    ap.add_argument("--threads", type=int, required=True)
    ap.add_argument("--cpus", required=True)
    ap.add_argument("--observer", default="")
    ap.add_argument("--job-id", required=True)
    ap.add_argument("--host", required=True)
    ap.add_argument("--nproc-all", type=int, required=True)
    ap.add_argument("--nproc-alloc", type=int, required=True)
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--reps", type=int, default=5)
    ap.add_argument("--prime-ms", type=int, default=250)
    ap.add_argument("--cells", default="", help="Optional comma-separated shape:dtype pairs")
    ap.add_argument("--out-tsv", required=True)
    ap.add_argument("--out-jsonl", required=True)
    args = ap.parse_args()

    work_dir = Path(args.work_dir)
    manifest = json.loads((work_dir / "manifest.json").read_text())
    pins = manifest["pins"]
    profile = manifest["profile_label"]

    base_sha = pins["colmat_baseline"]
    main_sha = pins["colmat_main"]
    branch_sha = pins["colmat_branch"]
    faer_sha = pins["upstream_faer"]
    harness_sha = pins["harness_colmat_benchmark"]

    bins = {
        "baseline": (work_dir / "bin" / "fbench-baseline", base_sha),
        "main": (work_dir / "bin" / "fbench-main", main_sha),
        "branch": (work_dir / "bin" / "fbench-branch", branch_sha),
    }
    for arm, (p, _sha) in bins.items():
        if not p.exists():
            raise FileNotFoundError(f"missing binary for {arm}: {p}")

    out_tsv = Path(args.out_tsv)
    out_jsonl = Path(args.out_jsonl)
    out_tsv.parent.mkdir(parents=True, exist_ok=True)
    out_jsonl.parent.mkdir(parents=True, exist_ok=True)
    for p in (out_tsv, out_jsonl):
        if p.exists():
            p.unlink()
    with out_tsv.open("w") as fh:
        fh.write("\t".join(TSV_HEADER) + "\n")

    if args.mode == "dryrun":
        cells = [("4096x256", "f64")]
        rounds = 1
    elif args.cells:
        cells = parse_cells(args.cells)
        rounds = args.rounds
    else:
        cells = [(s, d) for d in DTYPES for s in SHAPES]
        rounds = args.rounds

    raw_dir = work_dir / "results" / "raw" / f"order_{args.order}_t{args.threads}_j{args.job_id}"
    total_rows = 0

    for shape, dtype in cells:
        for round_i in range(1, rounds + 1):
            # Interleaved 3-arm rounds: (baseline, main, branch) / (branch, main, baseline) / (baseline, main, branch)
            arm_order = (
                ("baseline", "main", "branch")
                if (round_i % 2 == 1)
                else ("branch", "main", "baseline")
            )
            for pos_i, arm in enumerate(arm_order, start=1):
                bin_path, arm_sha = bins[arm]
                csv_out = raw_dir / f"{shape}_{dtype}_{args.order}_t{args.threads}_r{round_i}_p{pos_i}_{arm}.csv"
                rows, mhz_min, mhz_med, mhz_max, elapsed = run_fbench_pinned(
                    bin_path=bin_path,
                    cpus=args.cpus,
                    threads=args.threads,
                    shape=shape,
                    dtype=dtype,
                    order=args.order,
                    profile=profile,
                    reps=args.reps,
                    prime_ms=args.prime_ms,
                    csv_out=csv_out,
                )
                with out_tsv.open("a") as fh, out_jsonl.open("a") as jh:
                    for r in rows:
                        status = r["status"]
                        backend = r["row"]
                        if status == "failed":
                            raise RuntimeError(f"failed cell in {csv_out}: {r}")
                        if status == "ok":
                            got_rayon = int(r["rayon_threads"])
                            if got_rayon != args.threads:
                                raise RuntimeError(
                                    f"rayon_threads mismatch in {csv_out}: got {got_rayon}, expected {args.threads}"
                                )
                            if backend == "lapack-openblas":
                                got_vt = int(r["vendor_threads"]) if r["vendor_threads"] else -1
                                if got_vt != args.threads:
                                    raise RuntimeError(
                                        f"vendor_threads mismatch in {csv_out}: got {got_vt}, expected {args.threads}"
                                    )
                        note_val = r["note"]
                        variant = note_val if status == "ok" else ""
                        rec = {
                            "colmat_sha": arm_sha,
                            "arm": arm,
                            "baseline_sha": base_sha,
                            "main_sha": main_sha,
                            "branch_sha": branch_sha,
                            "upstream_faer_sha": faer_sha,
                            "harness_sha": harness_sha,
                            "host": args.host,
                            "nproc_all": args.nproc_all,
                            "nproc_alloc": args.nproc_alloc,
                            "job_id": args.job_id,
                            "order": r["order"],
                            "threads": int(r["threads"]),
                            "pin_cpus": args.cpus,
                            "observer_pin": args.observer or "none",
                            "shape": f"{r['m']}x{r['n']}",
                            "dtype": r["dtype"],
                            "family": r["family"],
                            "variant": variant,
                            "backend": backend,
                            "round": round_i,
                            "position": pos_i,
                            "status": status,
                            "total_ms": r["total_ms"],
                            "samples_ms": r["samples_ms"],
                            "rayon_threads": r["rayon_threads"],
                            "vendor_threads": r["vendor_threads"],
                            "vendor_live_threads": r["vendor_live_threads"],
                            "mhz_min": f"{mhz_min:.3f}",
                            "mhz_median": f"{mhz_med:.3f}",
                            "mhz_max": f"{mhz_max:.3f}",
                            "note": note_val,
                        }
                        fh.write("\t".join(str(rec[h]) for h in TSV_HEADER) + "\n")
                        jh.write(json.dumps(rec) + "\n")
                        total_rows += 1
                print(
                    f"[{ts()}] order={args.order} t={args.threads} {shape} {dtype} r={round_i}/{rounds} "
                    f"arm={arm} wall={elapsed:.2f}s mhz={mhz_med:.1f} ({mhz_min:.1f}-{mhz_max:.1f})",
                    flush=True,
                )

    print(
        f"[{ts()}] DRIVER_OK mode={args.mode} order={args.order} threads={args.threads} rows={total_rows}",
        flush=True,
    )


if __name__ == "__main__":
    main()

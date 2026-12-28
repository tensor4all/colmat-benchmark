#!/usr/bin/env python3
"""In-job runner for p281.2 colmat-rs#438 x86-64 kernel timing cells.

Runs the prebuilt Rust probe pinned to the measured CPU while the existing
`FreqSampler` (scripts/p100/measure.py) samples that CPU. Writes one final TSV
per cell under <work-dir>/results/ with the full 40-hex colmat pin as the first
column, the sbatch job id, host, nproc, threads, per-row ns/row for both kernels,
and the in-cell MHz samples and frequency-guard verdict.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import pathlib
import socket
import subprocess
import sys

DEFAULT_M_LIST = "64,128,256,257,341,342,455,456,512,513,682,683,1024,1025,1638,4096"

FINAL_COLUMNS = [
    "colmat_sha",
    "cell_id",
    "dtype",
    "k",
    "n",
    "m",
    "volume",
    "volume_gate",
    "sbatch_job_id",
    "host",
    "nproc",
    "threads",
    "cpus_measured",
    "cpus_observer",
    "nano_ns_per_row",
    "nano_ns_per_call",
    "general_ns_per_row",
    "general_ns_per_call",
    "nano_over_general",
    "nano_median_ns_per_row",
    "general_median_ns_per_row",
    "nano_loops",
    "general_loops",
    "verify_ok",
    "isa",
    "harness_rev",
    "binary_sha256",
    "mhz_min",
    "mhz_median",
    "mhz_max",
    "freq_source",
    "active_samples",
    "idle_samples",
    "freq_verdict",
    "freq_guard",
    "status",
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--harness", required=True)
    ap.add_argument("--work-dir", required=True)
    ap.add_argument("--probe-bin", required=True)
    ap.add_argument("--cell-id", required=True)
    ap.add_argument("--dtype", required=True, choices=["f64", "c64"])
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--pin", required=True)
    ap.add_argument("--m-list", default=DEFAULT_M_LIST)
    ap.add_argument("--loops", type=int, default=9)
    ap.add_argument("--min-loop-ms", type=int, default=5)
    ap.add_argument("--prime-ms", type=int, default=250)
    ap.add_argument("--cpus-measured", default="0")
    ap.add_argument("--cpus-observer", default="8-15")
    ap.add_argument("--out-dir", default="")
    ap.add_argument("--binary-sha", default="")
    ap.add_argument("--harness-rev", default="")
    args = ap.parse_args()

    harness = pathlib.Path(args.harness)
    work_dir = pathlib.Path(args.work_dir)
    results_dir = pathlib.Path(args.out_dir) if args.out_dir else work_dir / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    for suffix in (".tsv", ".raw.tsv", ".meta.json"):
        existing = results_dir / f"{args.cell_id}{suffix}"
        if existing.exists():
            raise SystemExit(f"refusing to overwrite existing cell artifact {existing}")

    sys.path.insert(0, str(harness / "scripts"))
    from p100 import measure as p100_measure  # noqa: E402

    measured_cpus = p100_measure.parse_cpus(args.cpus_measured)
    if len(measured_cpus) != 1:
        raise SystemExit(f"exactly one measured CPU expected, got {args.cpus_measured!r}")
    measured_cpu = measured_cpus[0]
    observer_cpus = p100_measure.parse_cpus(args.cpus_observer)

    allocated_nproc = len(os.sched_getaffinity(0))
    os.sched_setaffinity(0, set(observer_cpus))

    cmd = [
        "taskset",
        "-c",
        str(measured_cpu),
        args.probe_bin,
        "--dtype",
        args.dtype,
        "--k",
        str(args.k),
        "--n",
        str(args.n),
        "--m-list",
        args.m_list,
        "--loops",
        str(args.loops),
        "--min-loop-ms",
        str(args.min_loop_ms),
        "--prime-ms",
        str(args.prime_ms),
    ]

    fs = p100_measure.FreqSampler([measured_cpu], interval=0.05)
    with fs:
        fs.begin_attempt()
        proc = subprocess.run(cmd, capture_output=True, text=True)
        fs.end_attempt()
        if proc.returncode == 0:
            fs.accept_attempt()
        else:
            fs.discard_attempt()
    stats = fs.stats()

    raw_path = results_dir / f"{args.cell_id}.raw.tsv"
    raw_path.write_text(proc.stdout, encoding="utf-8")
    if proc.returncode != 0:
        (results_dir / f"{args.cell_id}.stderr.txt").write_text(proc.stderr, encoding="utf-8")
        sys.stderr.write(proc.stderr)
        return proc.returncode

    freq_verdict = stats.get("freq_verdict", "UNMEASURED")
    freq_guard = "PASS" if freq_verdict == "PASS" else "FAIL"
    mhz_min = "" if stats.get("mhz_min") is None else stats["mhz_min"]
    mhz_median = "" if stats.get("mhz_median") is None else stats["mhz_median"]
    mhz_max = "" if stats.get("mhz_max") is None else stats["mhz_max"]

    rows_in = list(csv.DictReader(proc.stdout.splitlines(), delimiter="\t"))
    if not rows_in:
        sys.stderr.write("p281 runner: probe emitted no rows\n")
        return 1

    out_rows = []
    all_verify = True
    for raw in rows_in:
        verify_ok = raw["verify_ok"] == "1"
        all_verify = all_verify and verify_ok
        status = "ok"
        if not verify_ok:
            status = "verify_fail"
        elif freq_guard != "PASS":
            status = "freq_guard_fail"
        out_rows.append(
            {
                "colmat_sha": args.pin,
                "cell_id": args.cell_id,
                "dtype": raw["dtype"],
                "k": raw["k"],
                "n": raw["n"],
                "m": raw["m"],
                "volume": raw["volume"],
                "volume_gate": raw["volume_gate"],
                "sbatch_job_id": os.environ.get("SLURM_JOB_ID", ""),
                "host": socket.gethostname(),
                "nproc": allocated_nproc,
                "threads": 1,
                "cpus_measured": measured_cpu,
                "cpus_observer": args.cpus_observer,
                "nano_ns_per_row": raw["nano_ns_per_row"],
                "nano_ns_per_call": raw["nano_ns_per_call"],
                "general_ns_per_row": raw["general_ns_per_row"],
                "general_ns_per_call": raw["general_ns_per_call"],
                "nano_over_general": raw["nano_over_general"],
                "nano_median_ns_per_row": raw["nano_median_ns_per_row"],
                "general_median_ns_per_row": raw["general_median_ns_per_row"],
                "nano_loops": args.loops,
                "general_loops": args.loops,
                "verify_ok": "True" if verify_ok else "False",
                "isa": raw["isa"],
                "harness_rev": args.harness_rev,
                "binary_sha256": args.binary_sha,
                "mhz_min": mhz_min,
                "mhz_median": mhz_median,
                "mhz_max": mhz_max,
                "freq_source": stats.get("freq_source", ""),
                "active_samples": stats.get("active_samples", 0),
                "idle_samples": stats.get("idle_samples", 0),
                "freq_verdict": freq_verdict,
                "freq_guard": freq_guard,
                "status": status,
            }
        )

    out_path = results_dir / f"{args.cell_id}.tsv"
    with out_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=FINAL_COLUMNS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(out_rows)

    meta = {
        "colmat_sha": args.pin,
        "cell_id": args.cell_id,
        "dtype": args.dtype,
        "k": args.k,
        "n": args.n,
        "m_list": args.m_list,
        "loops": args.loops,
        "min_loop_ms": args.min_loop_ms,
        "prime_ms": args.prime_ms,
        "harness_rev": args.harness_rev,
        "binary_sha256": args.binary_sha,
        "sbatch_job_id": os.environ.get("SLURM_JOB_ID", ""),
        "host": socket.gethostname(),
        "nproc": allocated_nproc,
        "threads": 1,
        "cpus_measured": measured_cpu,
        "cpus_observer": args.cpus_observer,
        "probe_command": cmd,
        "freq": stats,
        "rows": len(out_rows),
        "all_verify_ok": all_verify,
        "freq_guard": freq_guard,
    }
    (results_dir / f"{args.cell_id}.meta.json").write_text(
        json.dumps(meta, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )

    print(
        f"p281 cell={args.cell_id} job={os.environ.get('SLURM_JOB_ID', '')} "
        f"rows={len(out_rows)} mhz_median={mhz_median} mhz_min={mhz_min} "
        f"active_samples={stats.get('active_samples', 0)} idle_samples={stats.get('idle_samples', 0)} "
        f"freq_source={stats.get('freq_source', '')} guard={freq_guard}"
    )
    if freq_guard != "PASS" or not all_verify:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

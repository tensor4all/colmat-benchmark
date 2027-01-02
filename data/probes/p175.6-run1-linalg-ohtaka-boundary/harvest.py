#!/usr/bin/env python3
"""Derive rows.tsv and jobs.tsv for the p175.6 run1 linalg-ohtaka-boundary cells.

Reads the four archived timing CSVs from the p175.3 evidence archive and writes
one row per timing row to rows.tsv and one row per job/cell to jobs.tsv.
"""
import csv
import hashlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parents[2]
ARCHIVE = REPO / "data/probes/p175.3-ohtaka-2026-12-23"
RUN_DIR = ARCHIVE / "20261218T211203Z-p31-cpu2-large-mkl-run2"

COLMAT_SHA = "7b9ad9af145a9ee61eff22def10fdc9453562398"
UPSTREAM_SHA = "0539947ffb757a739d7e703a7d2fa0c792a909c1"
HARNESS_SHA = "unverified"
BINARY = "7b9ad9af145a-mkl"
SUITE = "faer-kernels-ohtaka-large"

# job id, host, threads, rows ok, rows fail, walltime seconds, node-hours
CELLS = [
    ("3275663", "c18u03n2", 16, 56, 0, 1493, 0.415),
    ("3275664", "c18u05n1", 32, 56, 0, 1049, 0.291),
    ("3275665", "c18u04n4", 64, 56, 0, 1149, 0.319),
    ("3275666", "c18u02n4", 128, 56, 0, 2075, 0.576),
]

ROW_COLS = [
    "colmat_sha", "upstream_faer_sha", "harness_sha", "binary", "job_id", "host",
    "nproc", "mhz", "suite", "regime", "cell_id", "threads", "family", "dtype",
    "order", "m", "n", "k", "batch", "backend", "variant", "measurement_status",
    "median_ms", "per_item_us", "samples_ms", "rayon_threads", "vendor_threads",
    "profile", "source_csv", "source_sha256",
]

JOB_COLS = [
    "job_id", "host", "nproc", "mhz", "threads", "state", "exit_code",
    "rows_ok", "rows_fail", "walltime_s", "node_h", "binary", "revision",
    "upstream_faer_sha", "harness_sha", "source_csv",
]


def sha256(path):
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def main():
    rows = []
    jobs = []
    for job_id, host, threads, rows_ok, rows_fail, walltime_s, node_h in CELLS:
        csv_path = RUN_DIR / f"run1-linalg-ohtaka-boundary-{threads}t.csv"
        source_rel = str(csv_path.relative_to(REPO))
        source_sha = sha256(csv_path)
        jobs.append({
            "job_id": job_id,
            "host": host,
            "nproc": "unverified",
            "mhz": "unverified",
            "threads": threads,
            "state": "COMPLETED",
            "exit_code": "0:0",
            "rows_ok": rows_ok,
            "rows_fail": rows_fail,
            "walltime_s": walltime_s,
            "node_h": f"{node_h:.3f}",
            "binary": BINARY,
            "revision": COLMAT_SHA,
            "upstream_faer_sha": UPSTREAM_SHA,
            "harness_sha": HARNESS_SHA,
            "source_csv": source_rel,
        })
        with csv_path.open(newline="") as fh:
            for r in csv.DictReader(fh):
                rows.append({
                    "colmat_sha": COLMAT_SHA,
                    "upstream_faer_sha": UPSTREAM_SHA,
                    "harness_sha": HARNESS_SHA,
                    "binary": BINARY,
                    "job_id": job_id,
                    "host": host,
                    "nproc": "unverified",
                    "mhz": "unverified",
                    "suite": SUITE,
                    "regime": r["regime"],
                    "cell_id": f"run1-linalg-ohtaka-boundary-{threads}t",
                    "threads": int(r["threads"]),
                    "family": r["family"],
                    "dtype": r["dtype"],
                    "order": r["order"],
                    "m": r["m"],
                    "n": r["n"],
                    "k": r["k"],
                    "batch": r["batch"],
                    "backend": r["row"],
                    "variant": r["note"],
                    "measurement_status": r["status"],
                    "median_ms": r["total_ms"],
                    "per_item_us": r["per_item_us"],
                    "samples_ms": r["samples_ms"],
                    "rayon_threads": r["rayon_threads"],
                    "vendor_threads": r["vendor_threads"],
                    "profile": r["profile"],
                    "source_csv": source_rel,
                    "source_sha256": source_sha,
                })

    rows.sort(key=lambda r: (
        r["threads"], r["family"], int(r["n"]), r["backend"], r["variant"]
    ))
    with (ROOT / "rows.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=ROW_COLS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    with (ROOT / "jobs.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=JOB_COLS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(jobs)


if __name__ == "__main__":
    main()

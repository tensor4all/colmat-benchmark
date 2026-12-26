#!/usr/bin/env python3
"""Validate one finished p276.2 chunk and write its provenance record."""
from __future__ import annotations

import csv
import json
import pathlib
import re
import subprocess
import sys

import yaml

ROOT = pathlib.Path("/home/shinaoka/work/tenferro-bench-weekly/p276.2")
SHA40 = re.compile(r"^[0-9a-f]{40}$")


def parse_cpu_list(spec: str) -> list[int]:
    out: list[int] = []
    for part in str(spec).replace(" ", "").split(","):
        if not part:
            continue
        if "-" in part:
            lo, hi = part.split("-", 1)
            out.extend(range(int(lo), int(hi) + 1))
        else:
            out.append(int(part))
    return sorted(set(out))


def main() -> int:
    checkout = pathlib.Path(sys.argv[1])
    job_id = sys.argv[2]
    cell = sys.argv[3]
    vendor = sys.argv[4]
    threads_arg = sys.argv[5]
    label = sys.argv[6]

    receipt = checkout / "target" / "evo2-completion" / job_id
    if not receipt.is_file():
        sys.exit(f"ERROR: missing completion receipt {receipt}")
    runs = [line.split("=", 1)[1] for line in receipt.read_text().splitlines()
            if line.startswith("run=")]
    if len(runs) != 1:
        sys.exit(f"ERROR: expected one run= in {receipt}, got {runs}")
    run_yaml = checkout / runs[0]
    run_dir = run_yaml.parent

    from campaign_toolkit import descriptor, validate_run

    descriptor.set_root(checkout)
    errors = validate_run.validate(str(run_yaml))
    if errors:
        for err in errors:
            print(f"VALIDATE ERROR: {err}", file=sys.stderr)
        return 6

    manifest = yaml.safe_load(run_yaml.read_text())
    if manifest.get("failed_cells"):
        sys.exit(f"ERROR: failed_cells present: {manifest['failed_cells']}")
    alloc = (manifest.get("threads") or {}).get("allocation") or {}
    if alloc.get("ok") is not True:
        sys.exit(f"ERROR: threads.allocation.ok is not true: {alloc}")
    freq = (manifest.get("threads") or {}).get("frequency") or {}
    if freq and freq.get("ok") is not True:
        sys.exit(f"ERROR: threads.frequency.ok is not true: {freq}")

    counts = [int(x) for x in manifest["threads"]["counts"]]
    if counts != [int(threads_arg)]:
        sys.exit(f"ERROR: manifest threads.counts={counts} does not match requested {threads_arg}")
    cpu_sets = {int(k): parse_cpu_list(v) for k, v in manifest["threads"]["cpu_sets"].items()}

    guards = sorted(run_dir.glob("*.guard"))
    if not guards:
        sys.exit("ERROR: no guard logs in run dir")
    vendor_seen = {t: [] for t in counts}
    worker_seen = {t: [] for t in counts}
    for guard in guards:
        for line in guard.read_text(errors="replace").splitlines():
            m = re.match(r"^CELL child threads=(\d+) (.*)$", line)
            if not m:
                continue
            t = int(m.group(1))
            rest = m.group(2)
            if t not in vendor_seen:
                continue
            if "rayon=0 " in rest and "vendor_workers=" in rest:
                if not re.search(r"vendor=Some\(" + str(t) + r"\)", rest):
                    sys.exit(f"ERROR: vendor line wrong vendor count for {t}T: {line}")
                wm = re.search(r"vendor_workers=(\S+)", rest)
                if not wm:
                    sys.exit(f"ERROR: missing vendor_workers in {line}")
                pairs = wm.group(1).split("|")
                cpus = []
                for pair in pairs:
                    if ":" not in pair:
                        sys.exit(f"ERROR: bad vendor_workers entry {pair!r} in {line}")
                    tid, cpu = pair.rsplit(":", 1)
                    cpus.append(int(cpu))
                if len(cpus) != t or sorted(cpus) != cpu_sets[t]:
                    sys.exit(f"ERROR: vendor workers for {t}T are {sorted(cpus)}, declared {cpu_sets[t]} ({line})")
                vendor_seen[t].append(sorted(cpus))
            elif "workers=" in rest:
                wm = re.search(r"workers=(\S+)", rest)
                if not wm:
                    sys.exit(f"ERROR: missing workers in {line}")
                masks = wm.group(1).split("|")
                cpus = []
                for mask in masks:
                    parsed = parse_cpu_list(mask)
                    if len(parsed) != 1:
                        sys.exit(f"ERROR: worker mask {mask!r} is not one CPU ({line})")
                    cpus.extend(parsed)
                if len(cpus) != t or sorted(cpus) != cpu_sets[t]:
                    sys.exit(f"ERROR: rayon/team workers for {t}T are {sorted(cpus)}, declared {cpu_sets[t]} ({line})")
                worker_seen[t].append(sorted(cpus))
    for t in counts:
        if not vendor_seen[t]:
            sys.exit(f"ERROR: no verified vendor child placement line for {t}T")
        if not worker_seen[t]:
            sys.exit(f"ERROR: no verified colmat/faer worker placement line for {t}T")

    ok_rows = skip_rows = other_rows = 0
    for csv_path in sorted(run_dir.glob("run*.csv")):
        if csv_path.name.endswith(".freq.csv"):
            continue
        with csv_path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                st = (row.get("status") or "").strip().lower()
                if st == "ok":
                    ok_rows += 1
                elif st == "skipped":
                    skip_rows += 1
                else:
                    other_rows += 1
                if st == "ok" and row.get("row") == f"lapack-{vendor}":
                    live = (row.get("vendor_live_threads") or "").strip()
                    if not live.isdigit() or not 1 <= int(live) <= int(threads_arg):
                        sys.exit(f"ERROR: vendor row {csv_path.name} has vendor_live_threads="
                                 f"{live!r}, expected 1..{threads_arg}")
    if ok_rows == 0 or other_rows:
        sys.exit(f"ERROR: unexpected CSV statuses ok={ok_rows} skipped={skip_rows} other={other_rows}")

    lib_commit = str((manifest.get("library") or {}).get("commit") or "")
    harness_commit = str((manifest.get("harness") or {}).get("commit") or "")
    head = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
    if not SHA40.match(lib_commit):
        sys.exit(f"ERROR: library.commit is not 40 hex: {lib_commit!r}")
    if not SHA40.match(harness_commit):
        sys.exit(f"ERROR: harness.commit is not 40 hex: {harness_commit!r}")
    if head != harness_commit:
        sys.exit(f"ERROR: harness commit {harness_commit} != checkout HEAD {head}")

    remote_check_path = ROOT / "records" / "remote-check.json"
    if not remote_check_path.is_file():
        sys.exit(f"ERROR: missing once-per-checkout remote check {remote_check_path}")
    remote_check = json.loads(remote_check_path.read_text())
    if remote_check.get("ok") is not True or not remote_check.get("checked_at"):
        sys.exit(f"ERROR: remote check is not ok/timestamped: {remote_check.get('checked_at')!r}")
    recorded_sources = remote_check.get("sources") or {}
    snapshot_sources = {}
    for name, directory in (
        ("library", checkout / "extern" / "colmat"),
        ("harness", checkout),
        ("upstream", checkout / "extern" / "upstream-faer"),
        ("toolkit", ROOT / "toolkit"),
    ):
        real = str(directory.resolve())
        entry = recorded_sources.get(real)
        if not isinstance(entry, dict) or entry.get("ok") is not True or not entry.get("verified_at"):
            sys.exit(f"ERROR: remote check missing/not ok for {name} {real}")
        head = subprocess.check_output(["git", "-C", real, "rev-parse", "HEAD"], text=True).strip()
        if entry.get("commit") != head:
            sys.exit(f"ERROR: remote check {name} commit {entry.get('commit')} != HEAD {head}")
        snapshot_sources[real] = {k: entry.get(k) for k in
                                  ("name", "identity", "directory", "commit", "remote",
                                   "verified_at", "ok", "refs")}
    remote_snapshot = {
        "checked_at": remote_check["checked_at"],
        "retry_seconds": remote_check.get("retry_seconds"),
        "ok": True,
        "sources": snapshot_sources,
    }

    host = str((manifest.get("host") or {}).get("hostname") or "")
    if host != "EVO-X2":
        sys.exit(f"ERROR: host is {host!r}, expected EVO-X2")
    nproc_all = int(subprocess.check_output(["nproc", "--all"], text=True).strip())

    fkhz = (freq.get("freq_khz") or {}) if isinstance(freq, dict) else {}
    if fkhz.get("median") is not None:
        min_khz = float(fkhz.get("min"))
        median_khz = float(fkhz.get("median"))
        mean_khz = float(fkhz.get("mean"))
    else:
        khz = int(pathlib.Path("/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq").read_text().strip())
        min_khz = median_khz = mean_khz = float(khz)
    measured_mhz = round(median_khz / 1000.0, 1)
    placement_text = (
        "one worker per CPU, rayon=0 (vendor child verified with vendor_workers one CPU per worker; "
        "colmat/faer workers verified one CPU per worker); declared CPU sets: "
        + ", ".join(f"{t}T {manifest['threads']['cpu_sets'][str(t)]}" for t in counts)
    )

    record = {
        "measurement_revision": lib_commit,
        "harness_revision": harness_commit,
        "host": host,
        "nproc_all": nproc_all,
        "measured_mhz": measured_mhz,
        "thread_placement_verified": placement_text,
        "slurm_job_id": str(job_id),
        "cell": cell,
        "suite": manifest.get("suite_id"),
        "vendor": vendor,
        "thread_budgets": counts,
        "measured_mhz_min": round(min_khz / 1000.0, 1),
        "measured_mhz_median": measured_mhz,
        "measured_mhz_mean": round(mean_khz / 1000.0, 1),
        "vendor_workers_by_thread": {str(t): vendor_seen[t][0] for t in counts},
        "worker_workers_by_thread": {str(t): worker_seen[t][0] for t in counts},
        "ok_rows": ok_rows,
        "skipped_rows": skip_rows,
        "run_dir": str(run_dir),
        "run_yaml": str(run_yaml),
        "label": label,
        "remote_check": remote_snapshot,
        "validated": True,
    }
    rec_dir = ROOT / "records" / "chunks"
    rec_dir.mkdir(parents=True, exist_ok=True)
    out = rec_dir / f"{label}.json"
    out.write_text(json.dumps(record, indent=2) + "\n")
    print("RECORD " + json.dumps(record, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Harvest p465.1 four-arm run directories into rows.tsv and case-ratios.tsv.

Usage (on the host where ~/work/p465.1-colmat531/results lives):
    python3 harvest.py --work-root "$HOME/work/p465.1-colmat531" \
        --out data/probes/p465.1-colmat531

The harvest is strict: a missing run.yaml field, a library/upstream/harness/toolkit
revision that does not match the probe pins, a dirty checkout, a non-empty
failed_cells list, a missing arm/round, a non-ok timing row, zero frequency samples,
or a sampled CPU set that differs from the declared set is an error (non-zero exit),
never a silently dropped row or a zero default. A timing CSV with no
`<csv>.affinity` sidecar is recorded as `not_sampled` in the rows (distinct from
`ok` and from a mismatch); a sampled set that differs is an error. Frequency
samples below the profile floor are counted into the rows (per arm and total).
"""
import argparse
import csv
import math
import re
import statistics
import sys
from pathlib import Path

import yaml

DEFAULT_ARMS = ("a", "b", "c", "d")
ARM_SHA = {
    "a": "7b9ad9af145a9ee61eff22def10fdc9453562398",
    "b": "17e016a12fdee72c7e118c154890317147587075",
    "c": "ab8af9df84e730a7fffcbe39fb53e5db096a528d",
    "d": "d7a2df872abf0ea47468b1122e4ddd1b87609f47",
}
EXPECTED_UPSTREAM = "0539947ffb757a739d7e703a7d2fa0c792a909c1"
EXPECTED_HARNESS = "8237bb8201f196ad799a0f0598a8930057ef8da7"
EXPECTED_TOOLKIT = "764e66540baf6577ccf2da340e620173637961b9"
EXPECTED_ROUNDS = 3


def rows_cols(arms):
    cols = ["cell", "job_id", "host", "nproc"]
    for arm in arms:
        cols += [f"{arm}_sha", f"{arm}_base_sha"]
    for field in ("runs", "samples", "mhz_median", "colmat_ms"):
        for arm in arms:
            cols.append(f"{arm}_{field}")
    for arm in arms:
        if "b" in arms and arm != "b":
            cols.append(f"{arm}_vs_b_pct")
        if "c" in arms and arm != "c":
            cols.append(f"{arm}_vs_c_pct")
    for arm in arms:
        cols.append(f"{arm}_faer_ms")
    for arm in arms:
        if "b" in arms and arm != "b":
            cols.append(f"{arm}_faer_vs_b_pct")
        if "c" in arms and arm != "c":
            cols.append(f"{arm}_faer_vs_c_pct")
    for arm in arms:
        cols.append(f"{arm}_cpu_set")
    for arm in arms:
        cols.append(f"{arm}_not_sampled")
    cols.append("affinity_status")
    for arm in arms:
        cols.append(f"{arm}_below_floor")
    cols += ["below_floor_total", "allocation_ok", "frequency_ok"]
    return cols


def case_cols(arms):
    cols = ["cell", "regime", "family", "dtype", "order", "m", "n", "k", "batch",
            "threads", "engine"]
    for arm in arms:
        cols.append(f"{arm}_ms")
    for arm in arms:
        if "b" in arms and arm != "b":
            cols.append(f"{arm}_vs_b_pct")
        if "c" in arms and arm != "c":
            cols.append(f"{arm}_vs_c_pct")
    return cols


def load_arms(work):
    path = work / "arms.tsv"
    if not path.is_file():
        return list(DEFAULT_ARMS), dict(ARM_SHA), {arm: ARM_SHA[arm] for arm in DEFAULT_ARMS}
    arms, shas, bases = [], {}, {}
    with path.open(newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        need = {"arm", "colmat_base", "commit", "active", "dependency_change", "compile_status"}
        if not reader.fieldnames or need - set(reader.fieldnames):
            fail(f"{path}: missing columns {sorted(need - set(reader.fieldnames or []))}")
        for row in reader:
            arm = require_nonempty_str(row.get("arm"), f"{path}: arm")
            if arm in shas:
                fail(f"{path}: duplicate arm {arm!r}")
            commit = require_nonempty_str(row.get("commit"), f"{path}: {arm} commit")
            base = require_nonempty_str(row.get("colmat_base"), f"{path}: {arm} colmat_base")
            for label, value in (("commit", commit), ("colmat_base", base)):
                if len(value) != 40 or any(ch not in "0123456789abcdef" for ch in value):
                    fail(f"{path}: {arm} {label} {value!r} is not a full 40-hex commit")
            active = row.get("active")
            if active not in ("yes", "no"):
                fail(f"{path}: {arm} active is {active!r}, expected yes or no")
            shas[arm] = commit
            bases[arm] = base
            if active == "yes":
                arms.append(arm)
    if not arms:
        fail(f"{path}: no active arms")
    return arms, shas, bases


def fail(message):
    raise SystemExit(f"ERROR: {message}")


def require(mapping, key, where):
    if not isinstance(mapping, dict) or key not in mapping:
        fail(f"{where}: missing '{key}'")
    return mapping[key]


def require_nonempty_str(value, where):
    if not isinstance(value, str) or not value.strip():
        fail(f"{where}: missing or empty value {value!r}")
    return value.strip()


def require_int(value, where, minimum=None):
    if not isinstance(value, int) or isinstance(value, bool):
        fail(f"{where}: expected an integer, got {value!r}")
    if minimum is not None and value < minimum:
        fail(f"{where}: expected >= {minimum}, got {value}")
    return value


def parse_cpu_list(text, where):
    cpus = set()
    if not isinstance(text, str) or not text.strip():
        fail(f"{where}: missing or empty CPU list {text!r}")
    for part in text.split(","):
        part = part.strip()
        if not part:
            fail(f"{where}: malformed CPU list {text!r}")
        if "-" in part:
            lo, sep, hi = part.partition("-")
            if not lo.isdigit() or not hi.isdigit() or int(lo) > int(hi):
                fail(f"{where}: malformed CPU range {part!r} in {text!r}")
            cpus.update(range(int(lo), int(hi) + 1))
        else:
            if not part.isdigit():
                fail(f"{where}: malformed CPU id {part!r} in {text!r}")
            cpus.add(int(part))
    return cpus


def format_cpu_list(cpus):
    values = sorted(cpus)
    if not values:
        return ""
    out = []
    start = prev = values[0]
    for cpu in values[1:]:
        if cpu == prev + 1:
            prev = cpu
            continue
        out.append(str(start) if start == prev else f"{start}-{prev}")
        start = prev = cpu
    out.append(str(start) if start == prev else f"{start}-{prev}")
    return ",".join(out)


def read_sidecar(csv_path):
    path = Path(str(csv_path) + ".affinity")
    if not path.is_file():
        return None
    fields = {}
    for line in path.read_text().splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    if "observed_cpus" not in fields:
        fail(f"{path}: missing observed_cpus")
    if "placement" not in fields:
        fail(f"{path}: missing placement")
    return fields


def read_meta(run_dir, arm, cell):
    path = run_dir / "run.yaml"
    if not path.is_file():
        fail(f"{run_dir}: run.yaml is missing")
    try:
        doc = yaml.safe_load(path.read_text())
    except yaml.YAMLError as exc:
        fail(f"{path}: invalid YAML ({exc})")
    if not isinstance(doc, dict):
        fail(f"{path}: run.yaml is not a mapping")

    host = require(doc, "host", str(path))
    hostname = require_nonempty_str(require(host, "hostname", f"{path}: host"), f"{path}: host.hostname")
    logical_cpus = require_int(require(host, "logical_cpus", f"{path}: host"),
                               f"{path}: host.logical_cpus", minimum=1)

    command = require_nonempty_str(require(doc, "command", str(path)), f"{path}: command")
    m = re.search(r"--job-id\s+(\S+)", command)
    if not m:
        fail(f"{path}: command has no --job-id")
    job_id = require_nonempty_str(m.group(1), f"{path}: --job-id")
    if not job_id.isdigit():
        fail(f"{path}: --job-id {job_id!r} is not numeric")

    library = require(doc, "library", str(path))
    commit = require_nonempty_str(require(library, "commit", f"{path}: library"),
                                  f"{path}: library.commit")
    if commit != ARM_SHA[arm]:
        fail(f"{path}: library.commit {commit} != arm {arm} pin {ARM_SHA[arm]}")
    dirty = require(library, "dirty", f"{path}: library")
    if dirty is not False:
        fail(f"{path}: library.dirty is {dirty!r}, expected false")

    upstream = require(doc, "upstream", str(path))
    up_commit = require_nonempty_str(require(upstream, "commit", f"{path}: upstream"),
                                     f"{path}: upstream.commit")
    if up_commit != EXPECTED_UPSTREAM:
        fail(f"{path}: upstream.commit {up_commit} != {EXPECTED_UPSTREAM}")
    if require(upstream, "dirty", f"{path}: upstream") is not False:
        fail(f"{path}: upstream.dirty is not false")

    harness = require(doc, "harness", str(path))
    harness_commit = require_nonempty_str(require(harness, "commit", f"{path}: harness"),
                                          f"{path}: harness.commit")
    if harness_commit != EXPECTED_HARNESS:
        fail(f"{path}: harness.commit {harness_commit} != {EXPECTED_HARNESS}")
    if require(harness, "dirty", f"{path}: harness") is not False:
        fail(f"{path}: harness.dirty is not false")

    toolkit = require(doc, "toolkit", str(path))
    toolkit_commit = require_nonempty_str(require(toolkit, "commit", f"{path}: toolkit"),
                                          f"{path}: toolkit.commit")
    if toolkit_commit != EXPECTED_TOOLKIT:
        fail(f"{path}: toolkit.commit {toolkit_commit} != {EXPECTED_TOOLKIT}")
    if require(toolkit, "dirty", f"{path}: toolkit") is not False:
        fail(f"{path}: toolkit.dirty is not false")

    failed_cells = doc.get("failed_cells", [])
    if not isinstance(failed_cells, list):
        fail(f"{path}: failed_cells is not a list: {failed_cells!r}")
    if failed_cells:
        fail(f"{path}: recorded failed_cells: {failed_cells}")

    threads = require(doc, "threads", str(path))
    allocation = require(threads, "allocation", f"{path}: threads")
    frequency = require(threads, "frequency", f"{path}: threads")
    allocation_ok = require(allocation, "ok", f"{path}: threads.allocation")
    if not isinstance(allocation_ok, bool):
        fail(f"{path}: threads.allocation.ok is not a bool: {allocation_ok!r}")
    frequency_ok = require(frequency, "ok", f"{path}: threads.frequency")
    if not isinstance(frequency_ok, bool):
        fail(f"{path}: threads.frequency.ok is not a bool: {frequency_ok!r}")
    required_placement = require_nonempty_str(
        require(allocation, "required_placement", f"{path}: threads.allocation"),
        f"{path}: threads.allocation.required_placement")
    if required_placement not in ("allocated", "declared"):
        fail(f"{path}: unknown required_placement {required_placement!r}")
    cpu_sets = require(threads, "cpu_sets", f"{path}: threads")
    if not isinstance(cpu_sets, dict) or not cpu_sets:
        fail(f"{path}: threads.cpu_sets is missing or empty")

    run_spec = require(doc, "run_spec", str(path))
    aa = require_int(require(run_spec, "aa", f"{path}: run_spec"), f"{path}: run_spec.aa", minimum=1)
    engines = require(run_spec, "engines", f"{path}: run_spec")
    if not isinstance(engines, list) or not engines or not all(isinstance(e, str) and e for e in engines):
        fail(f"{path}: run_spec.engines is missing or empty")
    cells = require(run_spec, "cells", f"{path}: run_spec")
    if not isinstance(cells, list) or not cells:
        fail(f"{path}: run_spec.cells is missing or empty")
    thread_keys = sorted({str(require(c, "threads", f"{path}: run_spec.cells[]")) for c in cells})
    if len(thread_keys) != 1:
        fail(f"{path}: selected cells span multiple thread counts {thread_keys}; harvest expects one row")
    thread_key = thread_keys[0]
    if thread_key not in cpu_sets:
        fail(f"{path}: threads.cpu_sets has no {thread_key!r} row")
    declared = require_nonempty_str(cpu_sets[thread_key], f"{path}: threads.cpu_sets[{thread_key}]")
    declared_set = parse_cpu_list(declared, f"{path}: threads.cpu_sets[{thread_key}]")

    floor_khz = require_int(require(frequency, "min_freq_khz", f"{path}: threads.frequency"),
                            f"{path}: threads.frequency.min_freq_khz", minimum=1)
    manifest_below = require_int(
        require(frequency, "below_floor_count", f"{path}: threads.frequency"),
        f"{path}: threads.frequency.below_floor_count", minimum=0)
    freq_rows = require(frequency, "rows", f"{path}: threads.frequency")
    if not isinstance(freq_rows, dict) or thread_key not in freq_rows:
        fail(f"{path}: threads.frequency.rows has no {thread_key!r} row")
    row_below = require_int(
        require(freq_rows[thread_key], "below_floor_count",
                f"{path}: threads.frequency.rows[{thread_key}]"),
        f"{path}: threads.frequency.rows[{thread_key}].below_floor_count", minimum=0)
    if row_below != manifest_below:
        fail(f"{path}: frequency.below_floor_count {manifest_below} != row count {row_below}")

    return {
        "path": path,
        "host": hostname,
        "nproc": logical_cpus,
        "job_id": job_id,
        "allocation_ok": allocation_ok,
        "frequency_ok": frequency_ok,
        "required_placement": required_placement,
        "thread_key": thread_key,
        "declared": declared,
        "declared_set": declared_set,
        "floor_khz": floor_khz,
        "manifest_below": manifest_below,
        "aa": aa,
        "engines": list(engines),
    }


def timing_csvs(run_dir):
    return sorted(f for f in run_dir.glob("run[0-9]*-*.csv") if not f.name.endswith(".freq.csv"))


def read_samples(run_dir, meta):
    """One invocation directory holds --aa process sets (run0, run1, ...). Return one
    (engine sums, case sums) pair per process set; refuse missing or non-ok samples."""
    files = timing_csvs(run_dir)
    if not files:
        fail(f"{run_dir}: no run[0-9]*-*.csv timing CSV")
    groups = {}
    for f in files:
        m = re.match(r"run(\d+)-", f.name)
        if not m:
            fail(f"{f}: unexpected timing CSV name")
        rnd = int(m.group(1))
        if rnd in groups:
            fail(f"{run_dir}: duplicate process set run{rnd}")
        freq_file = f.with_name(f.stem + ".freq.csv")
        if not freq_file.is_file():
            fail(f"{run_dir}: missing frequency samples {freq_file.name}")
        engines, cases = {}, {}
        with f.open(newline="") as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                fail(f"{f}: empty CSV (no header)")
            needed = {"status", "row", "total_ms", "regime", "family", "dtype",
                      "order", "m", "n", "k", "batch", "threads"}
            missing = needed - set(reader.fieldnames)
            if missing:
                fail(f"{f}: missing CSV columns {sorted(missing)}")
            for row in reader:
                if row.get("status") != "ok":
                    fail(f"{f}: row status {row.get('status')!r} is not 'ok'")
                eng = require_nonempty_str(row.get("row"), f"{f}: row")
                raw_total = require_nonempty_str(row.get("total_ms"), f"{f}: total_ms")
                try:
                    total = float(raw_total)
                except ValueError:
                    fail(f"{f}: non-numeric total_ms {raw_total!r}")
                if not math.isfinite(total):
                    fail(f"{f}: non-finite total_ms {raw_total!r}")
                threads = require_nonempty_str(row.get("threads"), f"{f}: threads")
                engines[eng] = engines.get(eng, 0.0) + total
                key = (
                    row["regime"], row["family"], row["dtype"], row["order"],
                    row["m"], row["n"], row["k"], row["batch"],
                    threads, eng,
                )
                cases[key] = cases.get(key, 0.0) + total
        expected_engines = set(meta["engines"])
        if set(engines) != expected_engines:
            fail(f"{f}: engines {sorted(engines)} != run_spec engines {sorted(expected_engines)}")
        groups[rnd] = (engines, cases)
    if sorted(groups) != list(range(meta["aa"])):
        fail(f"{run_dir}: process sets {sorted(groups)} != expected aa={meta['aa']} (0..{meta['aa'] - 1})")
    return [groups[k] for k in sorted(groups)]


def run_dirs_for(arm_root):
    if not arm_root.is_dir():
        return []
    out = []
    for d in sorted(arm_root.glob("*")):
        if (d / "run.yaml").exists():
            out.append(d)
    return out


def read_freq_values(run_dir, floor_khz):
    files = sorted(run_dir.glob("run[0-9]*-*.freq.csv"))
    if not files:
        fail(f"{run_dir}: no run[0-9]*-*.freq.csv frequency files")
    all_vals, active_vals = [], []
    below = 0
    for f in files:
        count = 0
        sample_min = {}
        with f.open(newline="") as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames or "freq_khz" not in reader.fieldnames:
                fail(f"{f}: missing freq_khz column")
            if "sample" not in reader.fieldnames or "timestamp_unix" not in reader.fieldnames:
                fail(f"{f}: missing sample/timestamp_unix columns")
            for row in reader:
                raw = row.get("freq_khz")
                if raw is None or not str(raw).strip():
                    fail(f"{f}: empty freq_khz sample")
                try:
                    v = int(raw)
                except ValueError:
                    fail(f"{f}: non-integer freq_khz {raw!r}")
                if v <= 0:
                    fail(f"{f}: non-positive freq_khz {v}")
                sample_key = (row.get("timestamp_unix"), row.get("sample"))
                if not sample_key[0] or not sample_key[1]:
                    fail(f"{f}: missing timestamp_unix/sample key")
                count += 1
                all_vals.append(v)
                if v != 2000000:
                    active_vals.append(v)
                prev = sample_min.get(sample_key)
                sample_min[sample_key] = v if prev is None else min(prev, v)
        if count == 0:
            fail(f"{f}: zero frequency samples")
        below += sum(1 for v in sample_min.values() if v < floor_khz)
    if not all_vals:
        fail(f"{run_dir}: zero frequency samples")
    if not active_vals:
        fail(f"{run_dir}: no active (non-2GHz-idle) frequency samples")
    return all_vals, active_vals, below


def mhz_stats(run_dirs, metas):
    active = []
    below_by_run = []
    for run_dir, meta in zip(run_dirs, metas):
        _all_vals, active_vals, below = read_freq_values(run_dir, meta["floor_khz"])
        active.extend(active_vals)
        if below != meta["manifest_below"]:
            fail(f"{run_dir}: {below} frequency samples below floor {meta['floor_khz']} kHz "
                 f"but run.yaml records below_floor_count={meta['manifest_below']}")
        below_by_run.append(below)
    return statistics.median(active) / 1000.0, sum(below_by_run)


def affinity_stats(run_dirs, metas):
    """Return (cpu_set_text, not_sampled_count). A sampled set that differs from the
    declared set, or a wrong placement, is an error; a missing sidecar is counted as
    `not_sampled` (distinct from ok and from mismatch)."""
    observed_sets = set()
    not_sampled = 0
    for run_dir, meta in zip(run_dirs, metas):
        files = timing_csvs(run_dir)
        if not files:
            fail(f"{run_dir}: no timing CSV for affinity check")
        for csv_path in files:
            fields = read_sidecar(csv_path)
            if fields is None:
                not_sampled += 1
                continue
            observed = require_nonempty_str(fields.get("observed_cpus"),
                                            f"{csv_path}.affinity: observed_cpus")
            placement = require_nonempty_str(fields.get("placement"),
                                             f"{csv_path}.affinity: placement")
            if placement not in ("allocated", "declared"):
                fail(f"{csv_path}.affinity: unknown placement {placement!r}")
            observed_set = parse_cpu_list(observed, f"{csv_path}.affinity: observed_cpus")
            if observed_set != meta["declared_set"]:
                fail(f"{csv_path}: sampled Cpus_allowed_list {observed} differs from declared "
                     f"{meta['declared']}")
            if placement != meta["required_placement"]:
                fail(f"{csv_path}: sampled placement {placement!r} != required "
                     f"{meta['required_placement']!r}")
            observed_sets.add(format_cpu_list(observed_set))
    if len(observed_sets) > 1:
        fail(f"{run_dir}: sampled cells ran on different CPU sets: {sorted(observed_sets)}")
    if not_sampled:
        return "not_sampled", not_sampled
    return next(iter(observed_sets), "not_sampled"), 0


def strict_median(vals, label):
    if not vals:
        fail(f"{label}: no samples")
    if any(v is None for v in vals):
        fail(f"{label}: missing sample(s) among {len(vals)} values")
    for v in vals:
        if not math.isfinite(v):
            fail(f"{label}: non-finite sample {v!r}")
    return statistics.median(vals)


def pct(base, val, label):
    if base is None or val is None:
        fail(f"{label}: missing value for percentage")
    if base == 0:
        fail(f"{label}: zero base for percentage")
    return 100.0 * (val - base) / base


def fmt_pct(v):
    s = f"{v:+.2f}"
    return "0.00" if s in ("+0.00", "-0.00") else s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-root", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    work = Path(args.work_root)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    global ARM_SHA
    arms, shas, bases = load_arms(work)
    ARM_SHA = shas

    cells = []
    with (work / "cells.tsv").open(newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            cell = require_nonempty_str(row.get("cell"), "cells.tsv: cell")
            if cell in cells:
                fail(f"cells.tsv: duplicate cell {cell!r}")
            cells.append(cell)
    if not cells:
        fail("cells.tsv: no cells")

    jobs_tsv = work / "jobs.tsv"
    if not jobs_tsv.is_file():
        fail(f"{jobs_tsv}: missing job-id table")
    job_ids = {}
    with jobs_tsv.open(newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        if not reader.fieldnames or "cell" not in reader.fieldnames or "sbatch_job_id" not in reader.fieldnames:
            fail(f"{jobs_tsv}: missing cell/sbatch_job_id columns")
        for row in reader:
            cell = require_nonempty_str(row.get("cell"), f"{jobs_tsv}: cell")
            jid = require_nonempty_str(row.get("sbatch_job_id"), f"{jobs_tsv}: sbatch_job_id")
            if not jid.isdigit():
                fail(f"{jobs_tsv}: sbatch_job_id {jid!r} for {cell} is not numeric")
            job_ids[cell] = jid
    for cell in cells:
        if cell not in job_ids:
            fail(f"{jobs_tsv}: no job id for cell {cell}")

    rows_out = []
    case_out = []
    for cell in cells:
        cell_root = work / "results" / cell
        arm_dirs = {arm: run_dirs_for(cell_root / arm) for arm in arms}
        missing = [arm for arm in arms if not arm_dirs[arm]]
        if missing:
            fail(f"missing results for {cell}: arms {missing}")
        bad_counts = {arm: len(arm_dirs[arm]) for arm in arms if len(arm_dirs[arm]) != EXPECTED_ROUNDS}
        if bad_counts:
            fail(f"{cell}: expected {EXPECTED_ROUNDS} arm-round run dirs per arm, got {bad_counts}")

        arm_meta = {arm: [read_meta(d, arm, cell) for d in arm_dirs[arm]] for arm in arms}
        all_meta = [m for arm in arms for m in arm_meta[arm]]
        hosts = sorted({m["host"] for m in all_meta})
        nprocs = sorted({m["nproc"] for m in all_meta})
        job_values = sorted({m["job_id"] for m in all_meta})
        if len(hosts) != 1:
            fail(f"{cell}: run.yaml hostname differs across arms/runs: {hosts}")
        if len(nprocs) != 1:
            fail(f"{cell}: run.yaml logical_cpus differs across arms/runs: {nprocs}")
        if job_values != [job_ids[cell]]:
            fail(f"{cell}: run.yaml --job-id values {job_values} != jobs.tsv {job_ids[cell]}")

        arm_eng = {arm: [] for arm in arms}
        arm_cases = {arm: [] for arm in arms}
        arm_mhz = {}
        arm_below = {}
        arm_cpu_set = {}
        arm_not_sampled = {}
        for arm in arms:
            for d, meta in zip(arm_dirs[arm], arm_meta[arm]):
                for eng, cases in read_samples(d, meta):
                    arm_eng[arm].append(eng)
                    arm_cases[arm].append(cases)
            arm_mhz[arm], arm_below[arm] = mhz_stats(arm_dirs[arm], arm_meta[arm])
            arm_cpu_set[arm], arm_not_sampled[arm] = affinity_stats(arm_dirs[arm], arm_meta[arm])

        def eng_median(arm, engine):
            return strict_median([e.get(engine) for e in arm_eng[arm]], f"{cell} arm {arm} {engine}")

        col = {arm: eng_median(arm, "colmat") for arm in arms}
        faer = {arm: eng_median(arm, "faer") for arm in arms}
        allocation_ok = all(m["allocation_ok"] for m in all_meta)
        frequency_ok = all(m["frequency_ok"] for m in all_meta)
        if not frequency_ok:
            fail(f"{cell}: run.yaml frequency.ok is false")
        total_not_sampled = sum(arm_not_sampled.values())
        if allocation_ok and total_not_sampled:
            fail(f"{cell}: run.yaml allocation.ok is true but {total_not_sampled} timing CSV(s) "
                 f"have no affinity sidecar (not sampled)")
        if not allocation_ok and total_not_sampled == 0:
            fail(f"{cell}: run.yaml allocation.ok is false but every sampled CPU set matches")
        affinity_status = "ok" if total_not_sampled == 0 else "not_sampled"
        below_total = sum(arm_below.values())
        row = {"cell": cell, "job_id": job_ids[cell],
               "host": hosts[0], "nproc": nprocs[0]}
        for arm in arms:
            row[f"{arm}_sha"] = shas[arm]
            row[f"{arm}_base_sha"] = bases[arm]
            row[f"{arm}_runs"] = len(arm_dirs[arm])
            row[f"{arm}_samples"] = len(arm_eng[arm])
            row[f"{arm}_mhz_median"] = f"{arm_mhz[arm]:.3f}"
            row[f"{arm}_colmat_ms"] = f"{col[arm]:.6f}"
        for arm in arms:
            if "b" in arms and arm != "b":
                row[f"{arm}_vs_b_pct"] = fmt_pct(pct(col["b"], col[arm], f"{cell} colmat {arm}/b"))
            if "c" in arms and arm != "c":
                row[f"{arm}_vs_c_pct"] = fmt_pct(pct(col["c"], col[arm], f"{cell} colmat {arm}/c"))
        for arm in arms:
            row[f"{arm}_faer_ms"] = f"{faer[arm]:.6f}"
        for arm in arms:
            if "b" in arms and arm != "b":
                row[f"{arm}_faer_vs_b_pct"] = fmt_pct(pct(faer["b"], faer[arm], f"{cell} faer {arm}/b"))
            if "c" in arms and arm != "c":
                row[f"{arm}_faer_vs_c_pct"] = fmt_pct(pct(faer["c"], faer[arm], f"{cell} faer {arm}/c"))
        for arm in arms:
            row[f"{arm}_cpu_set"] = arm_cpu_set[arm]
        for arm in arms:
            row[f"{arm}_not_sampled"] = arm_not_sampled[arm]
        row["affinity_status"] = affinity_status
        for arm in arms:
            row[f"{arm}_below_floor"] = arm_below[arm]
        row["below_floor_total"] = below_total
        row["allocation_ok"] = str(allocation_ok)
        row["frequency_ok"] = str(frequency_ok)
        rows_out.append(row)
        summary = " ".join(f"{arm}={col[arm]:.6f}" for arm in arms)
        ratios = []
        for arm in arms:
            if "b" in arms and arm != "b":
                ratios.append(f"{arm}/b {pct(col['b'], col[arm], f'{arm}/b'):+.2f}%")
            if "c" in arms and arm != "c":
                ratios.append(f"{arm}/c {pct(col['c'], col[arm], f'{arm}/c'):+.2f}%")
        print(
            f"{cell}: colmat {summary} ms ({', '.join(ratios)}); "
            f"affinity={affinity_status} below_floor={below_total}"
        )

        keys = set()
        for arm in arms:
            for cases in arm_cases[arm]:
                keys.update(cases)
        for key in sorted(keys):
            regime, family, dtype, order, m, n, k, batch, threads, engine = key
            med = {
                arm: strict_median([c.get(key) for c in arm_cases[arm]],
                                   f"{cell} arm {arm} case {key}")
                for arm in arms
            }
            case_row = {
                "cell": cell, "regime": regime, "family": family, "dtype": dtype,
                "order": order, "m": m, "n": n, "k": k, "batch": batch,
                "threads": threads, "engine": engine,
            }
            for arm in arms:
                case_row[f"{arm}_ms"] = f"{med[arm]:.6f}"
            for arm in arms:
                if "b" in arms and arm != "b":
                    case_row[f"{arm}_vs_b_pct"] = fmt_pct(
                        pct(med["b"], med[arm], f"{cell} case {arm}/b"))
                if "c" in arms and arm != "c":
                    case_row[f"{arm}_vs_c_pct"] = fmt_pct(
                        pct(med["c"], med[arm], f"{cell} case {arm}/c"))
            case_out.append(case_row)

    with (out / "rows.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=rows_cols(arms), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows_out)
    with (out / "case-ratios.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=case_cols(arms), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(case_out)
    print(f"wrote {len(rows_out)} rows and {len(case_out)} case ratios to {out}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Harvest p312.1 guard and target cells from evo2 into rows.tsv and per-cell summary."""
import csv
import json
import pathlib
import statistics
import subprocess
import sys
import yaml

W = pathlib.Path("/home/shinaoka/work/p312.1-colmat496")
H = W / "harness"
SUITE = "colmat-496-guards"
RESULTS = H / "data/results/evo2-zen5-16c-smt-off" / SUITE
JOBS = W / "jobs.tsv"
ROWS = W / "rows.tsv"
STATUS = W / "cell-status.tsv"
FAILED = W / "failed-cells.tsv"
SUMMARY = W / "summary.tsv"
CANDIDATE = "1a44443eeff3485e98c49ddc1d61b6178080bd6b"
BASELINE = "9ed2c94a669eeec703c35748b3cac72fa9327b68"


def job_state(jid):
    res = subprocess.run(["scontrol", "show", "job", str(jid), "-o"], text=True, capture_output=True)
    if res.returncode == 0:
        state = exitcode = runtime = ""
        for tok in res.stdout.split():
            if tok.startswith("JobState="):
                state = tok.split("=", 1)[1]
            elif tok.startswith("ExitCode="):
                exitcode = tok.split("=", 1)[1]
            elif tok.startswith("RunTime="):
                runtime = tok.split("=", 1)[1]
        if state:
            return state, exitcode, runtime
    res = subprocess.run(["sacct", "-j", str(jid), "--format=State,ExitCode,Elapsed", "-n", "-P"],
                         text=True, capture_output=True)
    if res.returncode == 0:
        line = next((l for l in res.stdout.splitlines() if l.strip() and "." not in l.split("|")[0]), "")
        if line:
            f = line.split("|")
            if len(f) >= 3:
                return f[0], f[1], f[2]
    return "UNKNOWN", "", ""


def find_run(arm, cell, jid):
    found = sorted(RESULTS.glob(f"*/*{arm}-{cell}-{jid}*/run.yaml"))
    return found[0] if len(found) == 1 else None


def guard_row(j, cell):
    cid, run, jid = j["cell_id"], j["run"], j["job_id"]
    family, shape, dtype, threads, regime = j["family"], j["shape"], j["dtype"], j["threads"], j["regime"]
    state, exitcode, runtime = job_state(jid)
    base = find_run("baseline", cell, jid)
    cand = find_run("candidate", cell, jid)
    comp_path = W / "logs" / f"{jid}.compare.json"
    notes = []
    if not base or not cand:
        notes.append(f"missing run dirs base={bool(base)} cand={bool(cand)}")
        return None, (cid, run, jid, state, exitcode, runtime, "no", "; ".join(notes))
    cand_yaml = yaml.safe_load(cand.read_text())
    host = (cand_yaml.get("host") or {}).get("hostname", "")
    nproc = (cand_yaml.get("host") or {}).get("logical_cpus", "")
    freq = ((cand_yaml.get("threads") or {}).get("frequency") or {})
    fk = freq.get("freq_khz") or {}
    mhz = f"{float(fk['median']) / 1000.0:.4f}" if fk.get("median") is not None else ""
    below = freq.get("frequency_below_floor", False)
    if not comp_path.exists():
        notes.append("no compare.json")
        return None, (cid, run, jid, state, exitcode, runtime, "no", "; ".join(notes))
    d = json.loads(comp_path.read_text())
    ident = d.get("identity_differences", [])
    controls = d.get("controls", [])
    deciding = [c for c in controls if c.get("decides")] or controls
    ctrl_ratio = statistics.median([c["ratio"] for c in deciding]) if deciding else float("nan")
    ctrl_ok = abs(ctrl_ratio - 1.0) <= 0.02
    matched = []
    for r in d.get("fork", []):
        c = r["cell"]
        if len(c) < 5:
            continue
        if (int(c[0]) == int(threads) and c[1] == family and c[2] == dtype
                and c[3] == "f" and c[4] == shape):
            matched.append((c[5] if len(c) > 5 else "", r))
    chosen = next((r for note_str, r in matched if note_str == ""), None)
    if chosen is None:
        notes.append(f"no primary fork row among {len(matched)} matched")
        return None, (cid, run, jid, state, exitcode, runtime, "partial", "; ".join(notes))
    row = [
        CANDIDATE, BASELINE, jid, cid, run, host, mhz, str(nproc), family, shape, dtype,
        threads, regime, "f", repr(chosen["baseline_fork_ms"]), repr(chosen["candidate_fork_ms"]),
        repr(chosen["rotation_averaged_ratio"]), repr(ctrl_ratio), str(ctrl_ok).lower(),
        str(below).lower(), json.dumps(ident), str(base.parent.name), str(cand.parent.name), "",
    ]
    return row, (cid, run, jid, state, exitcode, runtime, "yes", "; ".join(notes))


def target_row(j, cell):
    cid, run, jid = j["cell_id"], j["run"], j["job_id"]
    family, shape, dtype, threads, regime = j["family"], j["shape"], j["dtype"], j["threads"], j["regime"]
    state, exitcode, runtime = job_state(jid)
    p = W / "target-results" / f"{jid}.json"
    if not p.exists():
        return None, (cid, run, jid, state, exitcode, runtime, "no", "missing target result json")
    d = json.loads(p.read_text())
    row = [
        CANDIDATE, BASELINE, jid, cid, run, d.get("host", ""), repr(d.get("mhz")),
        str(d.get("nproc", "")), family, shape, dtype, threads, regime, "f",
        repr(d["baseline_median_ms"]), repr(d["candidate_median_ms"]),
        repr(d["candidate_over_baseline"]), "", "", str(d.get("frequency_below_floor", False)).lower(),
        "[]", "", "", "tlinalg-rs#143 driver",
    ]
    return row, (cid, run, jid, state, exitcode, runtime, "yes", "")


def main():
    jobs = list(csv.DictReader(JOBS.open(), delimiter="\t"))
    out = ["candidate_rev\tbaseline_rev\tjob_id\tcell_id\trun\thost\tmhz\tnproc\tfamily\tshape\tdtype\tthreads\tregime\torder\tbaseline_median_ms\tcandidate_median_ms\tcandidate_over_baseline\tfaer_control_ratio\tfaer_control_reproduces\tfrequency_below_floor\tidentity_differences\tbaseline_run\tcandidate_run\tnote"]
    status = ["cell_id\trun\tjob_id\tstate\texitcode\truntime\trow\tnote"]
    failed = ["cell_id\trun\tjob_id\tfamily\tshape\tdtype\tthreads\tregime\tstate\texitcode\tnote"]
    rows_by_cell = {}
    for j in jobs:
        cid, run, jid = j["cell_id"], j["run"], j["job_id"]
        family, shape, dtype, threads, regime = j["family"], j["shape"], j["dtype"], j["threads"], j["regime"]
        cell = f"{family}-{shape}-{dtype}-{threads}T-r{run}"
        if regime == "guards":
            row, st = guard_row(j, cell)
        else:
            row, st = target_row(j, cell)
        status.append("\t".join(st))
        if row is None:
            failed.append("\t".join([cid, run, jid, family, shape, dtype, threads, regime, st[3], st[4], st[7]]))
            continue
        out.append("\t".join(row))
        rows_by_cell.setdefault(cid, []).append((j, row))
    ROWS.write_text("\n".join(out) + "\n")
    STATUS.write_text("\n".join(status) + "\n")
    FAILED.write_text("\n".join(failed) + "\n")

    summary = ["cell_id\tfamily\tshape\tdtype\tthreads\tregime\trun1_job\trun1_ratio\trun2_job\trun2_ratio\tbaseline_median_ms\tcandidate_median_ms\tratio\tspread\tslower_beyond_spread_both\tclassification"]
    cells = list(csv.DictReader((W / "cells.tsv").open(), delimiter="\t"))
    for c in cells:
        cid = c["cell_id"]
        entries = rows_by_cell.get(cid, [])
        if len(entries) != 2:
            summary.append("\t".join([cid, c["family"], c["shape"], c["dtype"], c["threads"], c["regime"],
                                      "", "", "", "", "", "", "", "", "", f"missing ({len(entries)}/2 rows)"]))
            continue
        entries.sort(key=lambda e: int(e[0]["run"]))
        (j1, r1), (j2, r2) = entries
        ratio1 = float(r1[16])
        ratio2 = float(r2[16])
        b1, b2 = float(r1[14]), float(r2[14])
        c1, c2 = float(r1[15]), float(r2[15])
        bmed = statistics.median([b1, b2])
        cmed = statistics.median([c1, c2])
        ratio = statistics.median([ratio1, ratio2])
        spread = max(ratio1, ratio2) - min(ratio1, ratio2)
        revert = (min(ratio1, ratio2) - 1.0) > spread
        if revert:
            cls = "slower beyond spread in both runs"
        elif ratio <= 1.0:
            cls = "even or faster"
        else:
            cls = "slower but within spread"
        summary.append("\t".join([cid, c["family"], c["shape"], c["dtype"], c["threads"], c["regime"],
                                  j1["job_id"], f"{ratio1:.6f}", j2["job_id"], f"{ratio2:.6f}",
                                  f"{bmed:.6g}", f"{cmed:.6g}", f"{ratio:.6f}", f"{spread:.6f}",
                                  str(revert).lower(), cls]))
    SUMMARY.write_text("\n".join(summary) + "\n")
    print(f"wrote {ROWS} ({len(out)-1} rows), {STATUS} ({len(status)-1} jobs), "
          f"{FAILED} ({len(failed)-1} failed), {SUMMARY} ({len(summary)-1} cells)")


if __name__ == "__main__":
    main()

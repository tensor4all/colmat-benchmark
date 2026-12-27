#!/usr/bin/env python3
"""Full harvest of p248.1 merged-tree runs, including runs whose faer control gate refused."""
import csv
import json
import pathlib
import statistics
import sys
import yaml

W = pathlib.Path("/home/shinaoka/work/p248.1-colmat470/merged-4a5347fb")
H = W / "harness"
SUITE = "colmat-470-merged"
RESULTS = H / "data/results/evo2-zen5-16c-smt-off" / SUITE
JOBS = W / "jobs.tsv"
ROWS = W / "rows.tsv"
CANDIDATE = "4a5347fb7a30fb629a918afb8969e2ac08be2b80"
BASELINE = "9ed2c94a669eeec703c35748b3cac72fa9327b68"

sys.path.insert(0, str(W / "toolkit"))
from campaign_toolkit import candidate, descriptor  # noqa: E402

descriptor.set_root(H)


def find_run(arm, cell, jid):
    found = sorted(RESULTS.glob(f"*{arm}-{cell}-{jid}*/run.yaml"))
    return found[0] if len(found) == 1 else None


def main():
    jobs = list(csv.DictReader(JOBS.open(), delimiter="\t"))
    out = ["candidate_rev\tbaseline_rev\tjob_id\tcell_id\trun\thost\tmhz\tnproc\tfamily\tshape\tdtype\tthreads\tregime\torder\tbaseline_median_ms\tcandidate_median_ms\tcandidate_over_baseline\tfaer_control_median\tfaer_control_reproduces\tcompare_gate\tfrequency_below_floor\tidentity_differences\tbaseline_run\tcandidate_run\tsequence_baseline_ms\tsequence_candidate_ms\tsequence_ratio"]
    for j in jobs:
        cid = j["cell_id"]; run = j["run"]; jid = j["job_id"]
        family = j["family"]; shape = j["shape"]; dtype = j["dtype"]; threads = j["threads"]
        regime = j["regime"]
        cell = f"{family}-{shape}-{dtype}-{threads}T-r{run}"
        base = find_run("baseline", cell, jid)
        cand = find_run("merged", cell, jid)
        if not base or not cand:
            raise SystemExit(f"missing run dirs for {cell} job {jid}: {base} {cand}")
        base_dir, cand_dir = base.parent, cand.parent
        cand_yaml = yaml.safe_load(cand.read_text())
        host = (cand_yaml.get("host") or {}).get("hostname", "")
        nproc = (cand_yaml.get("host") or {}).get("logical_cpus", "")
        freq = ((cand_yaml.get("threads") or {}).get("frequency") or {})
        fk = freq.get("freq_khz") or {}
        mhz = f"{float(fk['median']) / 1000.0:.4f}" if fk.get("median") is not None else ""
        below = str(freq.get("frequency_below_floor", False)).lower()
        ident = candidate.identity_differences(base_dir, cand_dir)
        ctrl_ok, controls = candidate.control_check(base_dir, cand_dir, "faer")
        primary = [r for r in controls if r["cell"][-1] != "api-inclusive"]
        ctrl_median = statistics.median(r["ratio"] for r in primary) if primary else float("nan")
        ctrl_reproduces = abs(ctrl_median - 1.0) <= 0.02
        fork_rows = candidate.fork_comparison(base_dir, cand_dir, "colmat")
        chosen = None
        sequence = None
        for r in fork_rows:
            c = r["cell"]
            if int(c[0]) != int(threads) or c[1] != family or c[2] != dtype or c[3] != "f":
                continue
            note = c[5] if len(c) > 5 else ""
            if family == "householder_apply":
                if note.startswith("block("):
                    chosen = r
                elif note.startswith("sequence("):
                    sequence = r
            elif note == "":
                chosen = r
        if chosen is None:
            raise SystemExit(f"no primary fork row for {cell} job {jid}")
        accepted = (W / "logs" / f"{jid}.compare.json").exists()
        if accepted:
            gate = "accepted"
        elif not ctrl_reproduces:
            gate = "control_refused"
        elif ident:
            gate = "identity_refused"
        else:
            gate = "refused_other"
        seq_vals = ["", "", ""]
        if sequence is not None:
            seq_vals = [repr(sequence["baseline_fork_ms"]), repr(sequence["candidate_fork_ms"]),
                        repr(sequence["rotation_averaged_ratio"])]
        out.append("\t".join([
            CANDIDATE, BASELINE, jid, cid, run, host, mhz, str(nproc), family, shape, dtype,
            threads, regime, "f", repr(chosen["baseline_fork_ms"]), repr(chosen["candidate_fork_ms"]),
            repr(chosen["rotation_averaged_ratio"]), repr(ctrl_median), str(ctrl_reproduces).lower(),
            gate, below, json.dumps(ident), base_dir.name, cand_dir.name, *seq_vals]))
    ROWS.write_text("\n".join(out) + "\n")
    print(f"wrote {ROWS} ({len(out)-1} rows)")


if __name__ == "__main__":
    main()

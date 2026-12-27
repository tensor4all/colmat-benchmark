#!/usr/bin/env python3
"""Final harvest of p248.1 merged-tree runs, preferring an accepted repeat for refused cell-runs."""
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
CANDIDATE = "4a5347fb7a30fb629a918afb8969e2ac08be2b80"
BASELINE = "9ed2c94a669eeec703c35748b3cac72fa9327b68"

sys.path.insert(0, str(W / "toolkit"))
from campaign_toolkit import candidate, descriptor  # noqa: E402

descriptor.set_root(H)


def find_run(arm, cell, jid):
    found = sorted(RESULTS.glob(f"*{arm}-{cell}-{jid}*/run.yaml"))
    return found[0] if len(found) == 1 else None


def evaluate(j, source):
    cid = j["cell_id"]; run = j["run"]; jid = j["job_id"]
    family = j["family"]; shape = j["shape"]; dtype = j["dtype"]; threads = j["threads"]
    regime = j["regime"]
    cell = f"{family}-{shape}-{dtype}-{threads}T-r{run}"
    base = find_run("baseline", cell, jid)
    cand = find_run("merged", cell, jid)
    if not base or not cand:
        return {"source": source, "job": j, "ok": False, "reason": "missing run dirs",
                "base": base, "cand": cand}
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
        return {"source": source, "job": j, "ok": False, "reason": "no primary fork row",
                "base": base_dir, "cand": cand_dir}
    accepted = (W / "logs" / f"{jid}.compare.json").exists()
    if accepted:
        gate = "accepted"
    elif not ctrl_reproduces:
        gate = "control_refused"
    elif ident:
        gate = "identity_refused"
    else:
        gate = "refused_other"
    seq = ["", "", ""]
    if sequence is not None:
        seq = [repr(sequence["baseline_fork_ms"]), repr(sequence["candidate_fork_ms"]),
               repr(sequence["rotation_averaged_ratio"])]
    return {
        "source": source, "job": j, "ok": True, "accepted": accepted, "gate": gate,
        "host": host, "mhz": mhz, "nproc": str(nproc), "below": below, "ident": ident,
        "ctrl_median": ctrl_median, "ctrl_reproduces": ctrl_reproduces,
        "chosen": chosen, "seq": seq, "base_dir": base_dir.name, "cand_dir": cand_dir.name,
    }


def main():
    jobs = list(csv.DictReader((W / "jobs.tsv").open(), delimiter="\t"))
    if (W / "retry-jobs.tsv").exists():
        retries = list(csv.DictReader((W / "retry-jobs.tsv").open(), delimiter="\t"))
    else:
        retries = []
    by_key = {}
    for j in jobs:
        by_key.setdefault((j["cell_id"], j["run"]), []).append(("original", j))
    for j in retries:
        by_key.setdefault((j["cell_id"], j["run"]), []).append(("retry", j))

    attempts = []
    final = []
    for key in sorted(by_key, key=lambda k: (int(k[0]), int(k[1]))):
        evs = []
        for source, j in by_key[key]:
            ev = evaluate(j, source)
            evs.append(ev)
            attempts.append(ev)
        accepted = [e for e in evs if e.get("ok") and e.get("accepted")]
        if accepted:
            # prefer the original if it was accepted; otherwise the accepted retry
            chosen = next((e for e in accepted if e["source"] == "original"), accepted[0])
        else:
            chosen = evs[0]
        final.append((key, evs, chosen))

    # attempts.tsv: every attempt (original + retry)
    att_header = ["source", "cell_id", "run", "job_id", "family", "shape", "dtype", "threads",
                  "regime", "compare_gate", "faer_control_median", "faer_control_reproduces",
                  "identity_differences", "baseline_median_ms", "candidate_median_ms",
                  "candidate_over_baseline", "frequency_below_floor", "note"]
    att_lines = ["\t".join(att_header)]
    for e in attempts:
        j = e["job"]
        if not e.get("ok"):
            att_lines.append("\t".join([e["source"], j["cell_id"], j["run"], j["job_id"], j["family"],
                                        j["shape"], j["dtype"], j["threads"], j["regime"], "missing",
                                        "", "", "", "", "", "", "", e["reason"]]))
            continue
        att_lines.append("\t".join([
            e["source"], j["cell_id"], j["run"], j["job_id"], j["family"], j["shape"], j["dtype"],
            j["threads"], j["regime"], e["gate"], repr(e["ctrl_median"]),
            str(e["ctrl_reproduces"]).lower(), json.dumps(e["ident"]),
            repr(e["chosen"]["baseline_fork_ms"]), repr(e["chosen"]["candidate_fork_ms"]),
            repr(e["chosen"]["rotation_averaged_ratio"]), e["below"], ""]))
    (W / "attempts.tsv").write_text("\n".join(att_lines) + "\n")

    header = ["candidate_rev", "baseline_rev", "job_id", "cell_id", "run", "host", "mhz", "nproc",
              "family", "shape", "dtype", "threads", "regime", "order", "baseline_median_ms",
              "candidate_median_ms", "candidate_over_baseline", "faer_control_median",
              "faer_control_reproduces", "compare_gate", "frequency_below_floor",
              "identity_differences", "baseline_run", "candidate_run", "attempt_source",
              "original_job_id", "sequence_baseline_ms", "sequence_candidate_ms", "sequence_ratio"]
    lines = ["\t".join(header)]
    for key, evs, chosen in final:
        j = chosen["job"]
        if not chosen.get("ok"):
            continue
        orig = next((e for e in evs if e["source"] == "original"), None)
        lines.append("\t".join([
            CANDIDATE, BASELINE, j["job_id"], j["cell_id"], j["run"], chosen["host"], chosen["mhz"],
            chosen["nproc"], j["family"], j["shape"], j["dtype"], j["threads"], j["regime"], "f",
            repr(chosen["chosen"]["baseline_fork_ms"]), repr(chosen["chosen"]["candidate_fork_ms"]),
            repr(chosen["chosen"]["rotation_averaged_ratio"]), repr(chosen["ctrl_median"]),
            str(chosen["ctrl_reproduces"]).lower(), chosen["gate"], chosen["below"],
            json.dumps(chosen["ident"]), chosen["base_dir"], chosen["cand_dir"], chosen["source"],
            orig["job"]["job_id"] if orig else "", *chosen["seq"]]))
    (W / "rows.tsv").write_text("\n".join(lines) + "\n")
    print(f"wrote rows.tsv ({len(lines)-1} cells-runs) and attempts.tsv ({len(att_lines)-1} attempts)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import ast, csv, glob, json, pathlib, statistics, sys, yaml

W = pathlib.Path.home() / "work/p319.1-colmat501"
orig = list(csv.DictReader((W / "jobs-501.tsv").open(), delimiter="\t"))
rep = list(csv.DictReader((W / "jobs-501-repeats.tsv").open(), delimiter="\t"))
for r in rep:
    r["is_repeat"] = "true"
jobs = orig + rep

def jobcomp(jid):
    import re
    for line in open("/var/log/slurm/jobcomp.log"):
        m = re.search(r"JobId=(\d+).*?Name=(\S+).*?JobState=(\S+).*? ExitCode=(\S+)", line)
        if m and m.group(1) == jid:
            return {"state": m.group(3), "exit": m.group(4), "name": m.group(2)}
    return None

def manifest(d):
    y = yaml.safe_load((d / "run.yaml").read_text())
    return {
        "commit": y["library"]["commit"], "dirty": y["library"].get("dirty"),
        "host": y["host"]["hostname"], "nproc": y["host"]["logical_cpus"],
        "mhz": y["threads"]["frequency"]["freq_khz"]["median"] / 1000.0,
        "frequency_below_floor": y["threads"]["frequency"].get("frequency_below_floor"),
        "harness": y["harness"]["commit"], "upstream": y["upstream"]["commit"],
    }

def collect(d):
    res = {"block": [], "sequence": []}
    run_med = {"block": [], "sequence": []}
    for p in sorted(d.glob("run*-target-*t.csv")):
        if ".freq." in p.name:
            continue
        with p.open() as fh:
            for row in csv.DictReader(fh):
                if row.get("row") != "colmat" or row.get("status") != "ok":
                    continue
                note = row.get("note", "")
                variant = "block" if note.startswith("block(") else ("sequence" if note.startswith("sequence(") else note)
                if variant in res:
                    s = [float(x) for x in ast.literal_eval(row["samples_ms"])]
                    res[variant].extend(s)
                    run_med[variant].append(float(row["total_ms"]))
    return res, run_med

rows = []
for j in jobs:
    jid = j["job_id"]
    out_path = W / "logs" / f"{jid}.out"
    cmp_path = W / "logs" / f"{jid}.compare.json"
    runs = []
    if out_path.exists():
        runs = [ln.strip() for ln in out_path.read_text().splitlines() if ln.strip().endswith("run.yaml")]
    base_dir = next((pathlib.Path(r).parent for r in runs if "baseline-" in r), None)
    cand_dir = next((pathlib.Path(r).parent for r in runs if "colmat-rs-" in r), None)
    bm = manifest(base_dir) if base_dir and (base_dir/"run.yaml").exists() else None
    cm = manifest(cand_dir) if cand_dir and (cand_dir/"run.yaml").exists() else None
    bs, brm = collect(base_dir) if base_dir else ({"block":[],"sequence":[]},{"block":[],"sequence":[]})
    cs, crm = collect(cand_dir) if cand_dir else ({"block":[],"sequence":[]},{"block":[],"sequence":[]})
    cj = json.loads(cmp_path.read_text()) if cmp_path.exists() else None
    refused = None
    if cj is None and out_path.exists():
        txt = out_path.read_text()
        lines = [ln.strip() for ln in txt.splitlines() if "faer control over" in ln or "refused:" in ln]
        refused = " | ".join(lines)
    for variant in ("block", "sequence"):
        if not bs[variant] or not cs[variant]:
            continue
        def stats(xs):
            m = statistics.median(xs)
            mean = statistics.mean(xs)
            sd = statistics.stdev(xs) if len(xs) > 1 else 0.0
            return {"min": min(xs), "median": m, "max": max(xs), "mean": mean, "cv_pct": (sd/mean*100.0 if mean else 0.0), "n": len(xs)}
        bst = stats(bs[variant]); cst = stats(cs[variant])
        bmed = statistics.median(brm[variant]); cmed = statistics.median(crm[variant])
        ratio = cmed / bmed
        ctrl = None; ctrl_block = None; ctrl_seq = None
        if cj:
            ctrl = statistics.median(r["ratio"] for r in cj["controls"])
            for r in cj["controls"]:
                if r["cell"][-1].startswith("block"):
                    ctrl_block = r["ratio"]
                if r["cell"][-1].startswith("sequence"):
                    ctrl_seq = r["ratio"]
        rows.append({
            "candidate_rev": j["candidate_rev"], "baseline_rev": j["baseline_rev"],
            "job_id": jid, "is_repeat": j.get("is_repeat", "false"), "original_job_id": j.get("original_job_id", ""),
            "cell_id": j["cell_id"], "run": j["run"], "family": j["family"], "shape": j["shape"],
            "dtype": j["dtype"], "threads": j["threads"], "regime": j["regime"], "order": j["order"],
            "variant": variant, "status": "compared" if cj else "refused",
            "host": cm["host"] if cm else None, "nproc": cm["nproc"] if cm else None,
            "base_mhz": bm["mhz"] if bm else None, "head_mhz": cm["mhz"] if cm else None,
            "base_freq_below_floor": bm["frequency_below_floor"] if bm else None,
            "head_freq_below_floor": cm["frequency_below_floor"] if cm else None,
            "base_ms": bmed, "head_ms": cmed, "ratio": ratio,
            "base_min_ms": bst["min"], "base_med_ms": bst["median"], "base_max_ms": bst["max"], "base_cv_pct": bst["cv_pct"],
            "head_min_ms": cst["min"], "head_med_ms": cst["median"], "head_max_ms": cst["max"], "head_cv_pct": cst["cv_pct"],
            "base_samples": bst["n"], "head_samples": cst["n"],
            "faer_control_ratio": ctrl, "faer_control_block_ratio": ctrl_block, "faer_control_seq_ratio": ctrl_seq,
            "refusal": refused,
            "jobcomp": jobcomp(jid),
        })

# write per-run TSV
cols = ["candidate_rev","baseline_rev","job_id","is_repeat","original_job_id","cell_id","run","family","shape","dtype","threads","regime","order","variant","status","host","nproc","base_mhz","head_mhz","base_freq_below_floor","head_freq_below_floor","base_ms","head_ms","ratio","base_min_ms","base_med_ms","base_max_ms","base_cv_pct","head_min_ms","head_med_ms","head_max_ms","head_cv_pct","base_samples","head_samples","faer_control_ratio","faer_control_block_ratio","faer_control_seq_ratio","refusal"]
with (W/"rows-501.tsv").open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow(r)
(W/"rows-501.json").write_text(json.dumps(rows, indent=2)+"\n")

# per-cell summary for block variant: accepted runs only, and all raw runs
def summarize(variant, accepted_only):
    by = {}
    for r in rows:
        if r["variant"] != variant: continue
        if accepted_only and r["status"] != "compared": continue
        key = (r["cell_id"], r["family"], r["shape"], r["dtype"], r["threads"])
        by.setdefault(key, []).append(r)
    out = []
    for key, rs in sorted(by.items(), key=lambda kv: int(kv[0][0])):
        base_ms = [r["base_ms"] for r in rs]
        head_ms = [r["head_ms"] for r in rs]
        ratios = [r["ratio"] for r in rs]
        # pooled samples stats
        def pooled(field, stat):
            return [r[field] for r in rs]
        out.append({
            "cell_id": key[0], "family": key[1], "shape": key[2], "dtype": key[3], "threads": int(key[4]),
            "runs": [r["job_id"] for r in rs], "statuses": [r["status"] for r in rs],
            "base_ms": statistics.median(base_ms), "base_run_min": min(base_ms), "base_run_max": max(base_ms),
            "head_ms": statistics.median(head_ms), "head_run_min": min(head_ms), "head_run_max": max(head_ms),
            "ratio": statistics.median(ratios), "ratio_min": min(ratios), "ratio_max": max(ratios),
            "base_mhz": statistics.median([r["base_mhz"] for r in rs]),
            "head_mhz": statistics.median([r["head_mhz"] for r in rs]),
            "host": rs[0]["host"], "nproc": rs[0]["nproc"],
            "base_sample_min": min(r["base_min_ms"] for r in rs), "base_sample_max": max(r["base_max_ms"] for r in rs),
            "head_sample_min": min(r["head_min_ms"] for r in rs), "head_sample_max": max(r["head_max_ms"] for r in rs),
            "base_cv_pct": statistics.median([r["base_cv_pct"] for r in rs]),
            "head_cv_pct": statistics.median([r["head_cv_pct"] for r in rs]),
        })
    return out
accepted_block = summarize("block", True)
raw_block = summarize("block", False)
accepted_seq = summarize("sequence", True)
(W/"summary-501.json").write_text(json.dumps({"accepted_block": accepted_block, "raw_block": raw_block, "accepted_sequence": accepted_seq}, indent=2)+"\n")
print(json.dumps({"rows": len(rows), "accepted_block_cells": len(accepted_block), "raw_block_cells": len(raw_block)}, indent=2))

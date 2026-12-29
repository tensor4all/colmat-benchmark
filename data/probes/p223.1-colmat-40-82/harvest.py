#!/usr/bin/env python3
"""Harvest p223.1 recorded runs into rows.tsv and summary.tsv."""
import csv, glob, json, pathlib, statistics, yaml

ROOT = pathlib.Path(__file__).resolve().parent
RUNS = ROOT / "runs"
OUT_ROWS = ROOT / "rows.tsv"
OUT_SUMMARY = ROOT / "summary.tsv"
OUT_JSON = ROOT / "summary.json"

def parse_run(d):
    y = yaml.safe_load((d / "run.yaml").read_text())
    name = d.name
    arm = "baseline" if "-baseline-" in name else ("candidate" if "-candidate-" in name else "candidate")
    # job id from directory suffix -jNNNN
    job = name.rsplit("-j", 1)[-1]
    freq = y["threads"]["frequency"]
    alloc = y["threads"]["allocation"]
    freq_max_khz = freq["freq_khz"]["min"]
    for fp in sorted(d.glob("run*.freq.csv")):
        with fp.open(newline="") as fh:
            for fr in csv.DictReader(fh):
                try:
                    freq_max_khz = max(freq_max_khz, int(fr["freq_khz"]))
                except (KeyError, ValueError):
                    pass
    # collect rows across all run*.csv
    grouped = {}
    skipped = {}
    for p in sorted(d.glob("run*.csv")):
        if ".freq." in p.name:
            continue
        with p.open(newline="") as fh:
            for r in csv.DictReader(fh):
                key = (r["family"], r["order"], r.get("note", ""), r["row"],
                       r["m"], r["n"], r["dtype"], r["threads"])
                if r["status"] == "ok":
                    grouped.setdefault(key, []).append(float(r["total_ms"]))
                else:
                    skipped[key] = r["status"]
    out = []
    for key, vals in grouped.items():
        fam, order, note, backend, m, n, dtype, threads = key
        out.append({
            "issue": "40" if y["suite_id"].startswith("p223-40") else "82",
            "colmat_sha": y["library"]["commit"],
            "upstream_faer_sha": y["upstream"]["commit"],
            "harness_sha": y["harness"]["commit"],
            "toolkit_sha": y["toolkit"]["commit"],
            "suite": y["suite_id"],
            "cell_id": name.split("-p223")[0],
            "arm": arm,
            "job_id": job,
            "vendor_arm": y["vendor"].get("name", ""),
            "vendor_version": y["vendor"].get("version", ""),
            "host": y["host"]["hostname"],
            "nproc": y["host"]["logical_cpus"],
            "threads": int(threads),
            "shape": f"{m}x{n}" if m != n else str(m),
            "dtype": dtype,
            "order": order,
            "family": fam,
            "variant": note,
            "backend": backend,
            "status": "ok",
            "median_ms": f"{statistics.median(vals):.6f}",
            "min_ms": f"{min(vals):.6f}",
            "max_ms": f"{max(vals):.6f}",
            "aa_samples": len(vals),
            "mhz_min": f"{freq['freq_khz']['min']/1000.0:.3f}",
            "mhz_median": f"{freq['freq_khz']['median']/1000.0:.3f}",
            "mhz_max": f"{freq_max_khz/1000.0:.3f}",
            "freq_below_floor": freq.get("frequency_below_floor"),
            "allocation_ok": alloc.get("ok"),
            "run_dir": str(d.relative_to(ROOT)),
        })
    for key, status in skipped.items():
        fam, order, note, backend, m, n, dtype, threads = key
        out.append({
            "issue": "40" if y["suite_id"].startswith("p223-40") else "82",
            "colmat_sha": y["library"]["commit"],
            "upstream_faer_sha": y["upstream"]["commit"],
            "harness_sha": y["harness"]["commit"],
            "toolkit_sha": y["toolkit"]["commit"],
            "suite": y["suite_id"],
            "cell_id": name.split("-p223")[0],
            "arm": arm,
            "job_id": job,
            "vendor_arm": y["vendor"].get("name", ""),
            "vendor_version": y["vendor"].get("version", ""),
            "host": y["host"]["hostname"],
            "nproc": y["host"]["logical_cpus"],
            "threads": int(threads),
            "shape": f"{m}x{n}" if m != n else str(m),
            "dtype": dtype,
            "order": order,
            "family": fam,
            "variant": note,
            "backend": backend,
            "status": status,
            "median_ms": "", "min_ms": "", "max_ms": "", "aa_samples": 0,
            "mhz_min": "", "mhz_median": "", "mhz_max": "",
            "freq_below_floor": freq.get("frequency_below_floor"),
            "allocation_ok": alloc.get("ok"),
            "run_dir": str(d.relative_to(ROOT)),
        })
    return out

all_rows = []
for suite in ("p223-40-openblas", "p223-82-mkl", "p223-82-openblas"):
    for d in sorted((RUNS / suite).iterdir()):
        if d.is_dir() and (d / "run.yaml").exists():
            all_rows.extend(parse_run(d))

# sort deterministic: issue, shape, threads, order, family, variant, arm, backend
def sort_key(r):
    return (r["issue"], r["shape"], r["threads"], r["order"], r["family"], r["variant"], r["arm"], r["backend"])
all_rows.sort(key=sort_key)
cols = ["colmat_sha","issue","upstream_faer_sha","harness_sha","toolkit_sha","suite","cell_id","arm","job_id",
        "vendor_arm","vendor_version","host","nproc","threads","shape","dtype","order","family","variant",
        "backend","status","median_ms","min_ms","max_ms","aa_samples","mhz_min","mhz_median","mhz_max",
        "freq_below_floor","allocation_ok","run_dir"]
with OUT_ROWS.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore")
    w.writeheader(); w.writerows(all_rows)

# paired #40 summary: candidate / baseline per cell, family, variant, order, backend
by40 = {}
for r in all_rows:
    if r["issue"] != "40" or r["status"] != "ok":
        continue
    key = (r["shape"], r["threads"], r["order"], r["family"], r["variant"], r["backend"], r["arm"])
    by40.setdefault(key, []).append(r)
# Each cell has one run per arm; key drop arm
summary = []
cells40 = sorted({(r["shape"], r["threads"], r["order"], r["family"], r["variant"], r["backend"])
                  for r in all_rows if r["issue"] == "40" and r["status"] == "ok"})
for shape, threads, order, fam, var, backend in cells40:
    b = [r for r in all_rows if r["issue"]=="40" and r["status"]=="ok" and r["shape"]==shape and r["threads"]==threads and r["order"]==order and r["family"]==fam and r["variant"]==var and r["backend"]==backend and r["arm"]=="baseline"]
    c = [r for r in all_rows if r["issue"]=="40" and r["status"]=="ok" and r["shape"]==shape and r["threads"]==threads and r["order"]==order and r["family"]==fam and r["variant"]==var and r["backend"]==backend and r["arm"]=="candidate"]
    if len(b) == 1 and len(c) == 1:
        bm, cm = float(b[0]["median_ms"]), float(c[0]["median_ms"])
        summary.append({
            "issue": "40", "cell": f"{shape}-{threads}t-{order}", "vendor_arm": c[0]["vendor_arm"],
            "colmat_sha": c[0]["colmat_sha"], "baseline_sha": b[0]["colmat_sha"],
            "job_id": c[0]["job_id"], "host": c[0]["host"], "nproc": c[0]["nproc"],
            "threads": threads, "shape": shape, "dtype": c[0]["dtype"], "order": order,
            "family": fam, "variant": var, "backend": backend,
            "baseline_ms": f"{bm:.6f}", "candidate_ms": f"{cm:.6f}", "ratio": f"{cm/bm:.6f}",
            "baseline_mhz": b[0]["mhz_median"], "candidate_mhz": c[0]["mhz_median"],
            "baseline_run_dir": b[0]["run_dir"], "candidate_run_dir": c[0]["run_dir"],
        })
# #82 vendor ratios
for r in all_rows:
    if r["issue"] == "82" and r["status"] == "ok" and r["backend"] == "colmat":
        vendor_backend = "lapack-" + r["vendor_arm"]
        v = [x for x in all_rows if x["issue"]=="82" and x["status"]=="ok" and x["suite"]==r["suite"]
             and x["threads"]==r["threads"] and x["family"]==r["family"] and x["variant"]==r["variant"]
             and x["order"]==r["order"] and x["backend"]==vendor_backend]
        fa = [x for x in all_rows if x["issue"]=="82" and x["status"]=="ok" and x["suite"]==r["suite"]
              and x["threads"]==r["threads"] and x["family"]==r["family"] and x["variant"]==r["variant"]
              and x["order"]==r["order"] and x["backend"]=="faer"]
        if len(v) == 1:
            cm, vm = float(r["median_ms"]), float(v[0]["median_ms"])
            summary.append({
                "issue": "82", "cell": f"{r['shape']}-{r['threads']}t-{r['order']}-{r['vendor_arm']}",
                "vendor_arm": r["vendor_arm"], "colmat_sha": r["colmat_sha"], "baseline_sha": "",
                "job_id": r["job_id"], "host": r["host"], "nproc": r["nproc"],
                "threads": r["threads"], "shape": r["shape"], "dtype": r["dtype"], "order": r["order"],
                "family": r["family"], "variant": r["variant"], "backend": "colmat/" + vendor_backend,
                "baseline_ms": f"{vm:.6f}", "candidate_ms": f"{cm:.6f}", "ratio": f"{cm/vm:.6f}",
                "baseline_mhz": "", "candidate_mhz": r["mhz_median"],
                "baseline_run_dir": v[0]["run_dir"], "candidate_run_dir": r["run_dir"],
                "faer_ms": fa[0]["median_ms"] if len(fa)==1 else "",
            })
cols2 = ["colmat_sha","baseline_sha","issue","cell","vendor_arm","job_id","host","nproc","threads","shape",
         "dtype","order","family","variant","backend","baseline_ms","candidate_ms","ratio",
         "baseline_mhz","candidate_mhz","faer_ms","baseline_run_dir","candidate_run_dir"]
with OUT_SUMMARY.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols2, delimiter="\t", extrasaction="ignore")
    w.writeheader(); w.writerows(summary)
OUT_JSON.write_text(json.dumps({"rows": all_rows, "summary": summary}, indent=2) + "\n")
print(f"wrote {OUT_ROWS} ({len(all_rows)} rows), {OUT_SUMMARY} ({len(summary)} rows)")

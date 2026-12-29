#!/usr/bin/env python3
"""Harvest p348.1 colmat-rs#40 recorded runs into rows.tsv, summary.tsv and summary.json.

Rows from jobs whose candidate_compare was refused are kept with compare_status=refused
and the refusal text; summary.tsv uses only the accepted (compared) run pair per cell.
"""
import csv, json, pathlib, statistics, yaml

ROOT = pathlib.Path(__file__).resolve().parent
RUNS = ROOT / "runs"
COMPARE = ROOT / "compare"
LOGS = ROOT / "logs"
SUITE = "p348-40-openblas"
OUT_ROWS = ROOT / "rows.tsv"
OUT_SUMMARY = ROOT / "summary.tsv"
OUT_JSON = ROOT / "summary.json"


def compare_for(job):
    p = COMPARE / f"{job}.compare.json"
    if p.exists():
        return json.loads(p.read_text())
    return None


def refusal_text(job):
    p = LOGS / f"{job}.out"
    if not p.exists():
        return ""
    lines = []
    for line in p.read_text().splitlines():
        s = line.strip()
        if s.startswith("faer control over") or s.startswith("refused:") or s.startswith("colmat: "):
            lines.append(s)
    return " | ".join(lines)


def parse_run(d):
    y = yaml.safe_load((d / "run.yaml").read_text())
    name = d.name
    arm = "baseline" if "-baseline-" in name else ("candidate" if "-candidate-" in name else "candidate")
    job = name.rsplit("-j", 1)[-1]
    marker = "p348.1-40-"
    cell = name.split(marker, 1)[1].rsplit("-j", 1)[0] if marker in name else name
    if cell.startswith(arm + "-"):
        cell = cell[len(arm) + 1:]
    cmp_json = compare_for(job)
    compare_status = "compared" if cmp_json else "refused"
    refusal = "" if cmp_json else refusal_text(job)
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
            "issue": "40",
            "colmat_sha": y["library"]["commit"],
            "upstream_faer_sha": y["upstream"]["commit"],
            "harness_sha": y["harness"]["commit"],
            "toolkit_sha": y["toolkit"]["commit"],
            "suite": y["suite_id"],
            "cell_id": cell,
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
            "status": compare_status,
            "measurement_status": "ok",
            "median_ms": f"{statistics.median(vals):.6f}",
            "min_ms": f"{min(vals):.6f}",
            "max_ms": f"{max(vals):.6f}",
            "aa_samples": len(vals),
            "mhz_min": f"{freq['freq_khz']['min']/1000.0:.3f}",
            "mhz_median": f"{freq['freq_khz']['median']/1000.0:.3f}",
            "mhz_max": f"{freq_max_khz/1000.0:.3f}",
            "freq_below_floor": freq.get("frequency_below_floor"),
            "allocation_ok": alloc.get("ok"),
            "compare_status": compare_status,
            "refusal": refusal,
            "run_dir": str(d.relative_to(ROOT)),
        })
    for key, status in skipped.items():
        fam, order, note, backend, m, n, dtype, threads = key
        out.append({
            "issue": "40",
            "colmat_sha": y["library"]["commit"],
            "upstream_faer_sha": y["upstream"]["commit"],
            "harness_sha": y["harness"]["commit"],
            "toolkit_sha": y["toolkit"]["commit"],
            "suite": y["suite_id"],
            "cell_id": cell,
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
            "status": compare_status,
            "measurement_status": status,
            "median_ms": "", "min_ms": "", "max_ms": "", "aa_samples": 0,
            "mhz_min": "", "mhz_median": "", "mhz_max": "",
            "freq_below_floor": freq.get("frequency_below_floor"),
            "allocation_ok": alloc.get("ok"),
            "compare_status": compare_status,
            "refusal": refusal,
            "run_dir": str(d.relative_to(ROOT)),
        })
    return out


all_rows = []
suite_dir = RUNS / SUITE
if suite_dir.exists():
    for d in sorted(suite_dir.iterdir()):
        if d.is_dir() and (d / "run.yaml").exists():
            all_rows.extend(parse_run(d))


def sort_key(r):
    return (r["shape"], r["threads"], r["order"], r["family"],
            r["variant"], r["arm"], r["backend"], int(r["job_id"]))


all_rows.sort(key=sort_key)
cols = ["colmat_sha", "issue", "upstream_faer_sha", "harness_sha", "toolkit_sha", "suite",
        "cell_id", "arm", "job_id", "vendor_arm", "vendor_version", "host", "nproc", "threads",
        "shape", "dtype", "order", "family", "variant", "backend", "status",
        "measurement_status", "median_ms", "min_ms", "max_ms", "aa_samples", "mhz_min",
        "mhz_median", "mhz_max", "freq_below_floor", "allocation_ok", "compare_status",
        "refusal", "run_dir"]
with OUT_ROWS.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(all_rows)


def pick(shape, threads, backend, arm):
    return [r for r in all_rows if r["measurement_status"] == "ok" and r["compare_status"] == "compared"
            and r["shape"] == shape and r["threads"] == threads and r["order"] == "f"
            and r["family"] == "householder_apply" and r["variant"].startswith("block(")
            and r["backend"] == backend and r["arm"] == arm]


summary = []
cells = sorted({(r["shape"], r["threads"]) for r in all_rows if r["compare_status"] == "compared"})
for shape, threads in cells:
    b = pick(shape, threads, "colmat", "baseline")
    c = pick(shape, threads, "colmat", "candidate")
    bf = pick(shape, threads, "faer", "baseline")
    cf = pick(shape, threads, "faer", "candidate")
    bv = pick(shape, threads, "lapack-openblas", "baseline")
    cv = pick(shape, threads, "lapack-openblas", "candidate")
    if len(b) == 1 and len(c) == 1:
        bm, cm = float(b[0]["median_ms"]), float(c[0]["median_ms"])
        ctrl = compare_for(c[0]["job_id"])["controls"]
        ctrl_block = next((x for x in ctrl if x["cell"][-1].startswith("block(")), None)
        ctrl_seq = next((x for x in ctrl if x["cell"][-1].startswith("sequence(")), None)
        summary.append({
            "issue": "40",
            "cell": f"{shape}-{threads}t-f",
            "vendor_arm": c[0]["vendor_arm"],
            "colmat_sha": c[0]["colmat_sha"],
            "baseline_sha": b[0]["colmat_sha"],
            "job_id": c[0]["job_id"],
            "host": c[0]["host"],
            "nproc": c[0]["nproc"],
            "threads": threads,
            "shape": shape,
            "dtype": c[0]["dtype"],
            "order": "f",
            "family": "householder_apply",
            "variant": c[0]["variant"],
            "backend": "colmat",
            "baseline_ms": f"{bm:.6f}",
            "candidate_ms": f"{cm:.6f}",
            "ratio": f"{cm/bm:.6f}",
            "baseline_min_ms": b[0]["min_ms"],
            "baseline_max_ms": b[0]["max_ms"],
            "candidate_min_ms": c[0]["min_ms"],
            "candidate_max_ms": c[0]["max_ms"],
            "baseline_mhz": b[0]["mhz_median"],
            "candidate_mhz": c[0]["mhz_median"],
            "faer_baseline_ms": bf[0]["median_ms"] if len(bf) == 1 else "",
            "faer_candidate_ms": cf[0]["median_ms"] if len(cf) == 1 else "",
            "openblas_baseline_ms": bv[0]["median_ms"] if len(bv) == 1 else "",
            "openblas_candidate_ms": cv[0]["median_ms"] if len(cv) == 1 else "",
            "faer_control_block_ratio": f"{ctrl_block['ratio']:.6f}" if ctrl_block else "",
            "faer_control_seq_ratio": f"{ctrl_seq['ratio']:.6f}" if ctrl_seq else "",
            "baseline_run_dir": b[0]["run_dir"],
            "candidate_run_dir": c[0]["run_dir"],
        })
cols2 = ["colmat_sha", "baseline_sha", "issue", "cell", "vendor_arm", "job_id", "host",
         "nproc", "threads", "shape", "dtype", "order", "family", "variant", "backend",
         "baseline_ms", "candidate_ms", "ratio", "baseline_min_ms", "baseline_max_ms",
         "candidate_min_ms", "candidate_max_ms", "baseline_mhz", "candidate_mhz",
         "faer_baseline_ms", "faer_candidate_ms", "openblas_baseline_ms",
         "openblas_candidate_ms", "faer_control_block_ratio", "faer_control_seq_ratio",
         "baseline_run_dir", "candidate_run_dir"]
with OUT_SUMMARY.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols2, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(summary)
OUT_JSON.write_text(json.dumps({"rows": all_rows, "summary": summary}, indent=2) + "\n")
print(f"wrote {OUT_ROWS} ({len(all_rows)} rows), {OUT_SUMMARY} ({len(summary)} rows)")

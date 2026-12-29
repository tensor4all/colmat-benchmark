#!/usr/bin/env python3
"""Harvest p371.1 colmat-rs#518 recorded runs into rows.tsv, summary.tsv and summary.json."""
import csv, json, pathlib, statistics, yaml

ROOT = pathlib.Path(__file__).resolve().parent
RUNS = ROOT / "runs"
COMPARE = ROOT / "compare"
LOGS = ROOT / "logs"
JOBS = ROOT / "jobs.tsv"
OUT_ROWS = ROOT / "rows.tsv"
OUT_SUMMARY = ROOT / "summary.tsv"
OUT_JSON = ROOT / "summary.json"

SPECS = [
    ("householder_apply", "1024x64", "f64", "f"),
    ("qr", "1024x64", "f64", "f"),
    ("lu", "1024x64", "c64", "f"),
    ("lu", "64x1024", "f64", "f"),
    ("svd_values", "512", "c64", "f"),
    ("eigh", "64", "f64", "f"),
    ("qr_factor", "1024x64", "f64", "c"),
    ("qr", "1024x64", "f64", "c"),
    ("lu", "1024x64", "c64", "c"),
    ("lu", "64x1024", "f64", "c"),
    ("householder_apply", "1024x64", "f64", "c"),
    ("gemm", "64x64x64", "f64", "f"),
    ("gemm", "32x32x32", "c64", "f"),
]


def read_jobs():
    pairs = {}
    if not JOBS.exists():
        return pairs
    with JOBS.open(newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            cid = row.get("cell_id", "")
            if "-after-" not in cid:
                continue
            dep = row.get("dependency", "")
            before = None
            for part in dep.split(","):
                if part.startswith("afterany:"):
                    before = part.split(":", 1)[1]
            if before:
                pairs[row["job_id"]] = before
    return pairs


def compare_for(job):
    p = COMPARE / f"{job}.compare.json"
    if p.exists():
        return json.loads(p.read_text())
    return None


def refusal_text(job):
    p = LOGS / f"{job}.out"
    if not p.exists():
        p = LOGS / f"{job}.err"
    if not p.exists():
        return ""
    lines = []
    for line in p.read_text(errors="replace").splitlines():
        s = line.strip()
        if s.startswith("faer control over") or s.startswith("refused:") or s.startswith("colmat: "):
            lines.append(s)
    return " | ".join(lines)


def parse_run(d, pair_map):
    y = yaml.safe_load((d / "run.yaml").read_text())
    name = d.name
    if "-before-" in name:
        arm = "before"
    elif "-after-" in name:
        arm = "after"
    else:
        arm = "unknown"
    job = name.rsplit("-j", 1)[-1]
    marker = "p371.1-518-"
    cell = name.split(marker, 1)[1].rsplit("-j", 1)[0] if marker in name else name
    for prefix in ("before-", "after-"):
        if cell.startswith(prefix):
            cell = cell[len(prefix):]
    if arm == "after":
        after_job, before_job = job, pair_map.get(job, "")
    else:
        after_job = next((a for a, b in pair_map.items() if b == job), "")
        before_job = job
    cmp_json = compare_for(after_job) if after_job else None
    compare_status = "compared" if cmp_json else "refused"
    refusal = "" if cmp_json else refusal_text(after_job or job)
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
                       r["m"], r["n"], r.get("k", ""), r["dtype"], r["threads"])
                if r["status"] == "ok":
                    grouped.setdefault(key, []).append(float(r["total_ms"]))
                else:
                    skipped[key] = r["status"]
    out = []
    for key, vals in grouped.items():
        fam, order, note, backend, m, n, k, dtype, threads = key
        shape = f"{m}x{k}x{n}" if fam == "gemm" else (f"{m}x{n}" if m != n else str(m))
        out.append({
            "issue": "518",
            "colmat_sha": y["library"]["commit"],
            "upstream_faer_sha": y["upstream"]["commit"],
            "harness_sha": y["harness"]["commit"],
            "toolkit_sha": y["toolkit"]["commit"],
            "suite": y["suite_id"],
            "cell_id": cell,
            "arm": arm,
            "job_id": job,
            "before_job_id": before_job,
            "after_job_id": after_job,
            "host": y["host"]["hostname"],
            "nproc": y["host"]["logical_cpus"],
            "threads": int(threads),
            "shape": shape,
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
        fam, order, note, backend, m, n, k, dtype, threads = key
        shape = f"{m}x{k}x{n}" if fam == "gemm" else (f"{m}x{n}" if m != n else str(m))
        out.append({
            "issue": "518",
            "colmat_sha": y["library"]["commit"],
            "upstream_faer_sha": y["upstream"]["commit"],
            "harness_sha": y["harness"]["commit"],
            "toolkit_sha": y["toolkit"]["commit"],
            "suite": y["suite_id"],
            "cell_id": cell,
            "arm": arm,
            "job_id": job,
            "before_job_id": before_job,
            "after_job_id": after_job,
            "host": y["host"]["hostname"],
            "nproc": y["host"]["logical_cpus"],
            "threads": int(threads),
            "shape": shape,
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


pair_map = read_jobs()
all_rows = []
if RUNS.exists():
    for d in sorted(RUNS.iterdir()):
        if d.is_dir() and (d / "run.yaml").exists():
            all_rows.extend(parse_run(d, pair_map))


def primary_variant(fam, variant):
    if fam == "householder_apply":
        return "block" in variant
    return variant != "api-inclusive"


def pick(shape, dtype, order, family, threads, backend, arm):
    return [r for r in all_rows if r["measurement_status"] == "ok"
            and r["compare_status"] == "compared"
            and r["shape"] == shape and r["dtype"] == dtype and r["order"] == order
            and r["family"] == family and r["threads"] == threads
            and r["backend"] == backend and r["arm"] == arm
            and primary_variant(r["family"], r["variant"])]


summary = []
for family, shape, dtype, order in SPECS:
    for threads in (4, 16):
        b = pick(shape, dtype, order, family, threads, "colmat", "before")
        c = pick(shape, dtype, order, family, threads, "colmat", "after")
        bf = pick(shape, dtype, order, family, threads, "faer", "before")
        cf = pick(shape, dtype, order, family, threads, "faer", "after")
        if len(b) == 1 and len(c) == 1:
            bm, cm = float(b[0]["median_ms"]), float(c[0]["median_ms"])
            cmp_json = compare_for(c[0]["after_job_id"])
            ctrl = cmp_json["controls"][0] if cmp_json and cmp_json.get("controls") else None
            summary.append({
                "issue": "518",
                "cell": f"{family}-{dtype}-{order}-{shape}-{threads}t",
                "before_sha": b[0]["colmat_sha"],
                "after_sha": c[0]["colmat_sha"],
                "before_job_id": b[0]["job_id"],
                "after_job_id": c[0]["after_job_id"],
                "host": c[0]["host"],
                "nproc": c[0]["nproc"],
                "threads": threads,
                "shape": shape,
                "dtype": dtype,
                "order": order,
                "family": family,
                "variant": b[0]["variant"],
                "backend": "colmat",
                "before_ms": f"{bm:.6f}",
                "after_ms": f"{cm:.6f}",
                "ratio": f"{cm/bm:.6f}",
                "before_min_ms": b[0]["min_ms"],
                "before_max_ms": b[0]["max_ms"],
                "after_min_ms": c[0]["min_ms"],
                "after_max_ms": c[0]["max_ms"],
                "before_mhz": b[0]["mhz_median"],
                "after_mhz": c[0]["mhz_median"],
                "faer_before_ms": bf[0]["median_ms"] if len(bf) == 1 else "",
                "faer_after_ms": cf[0]["median_ms"] if len(cf) == 1 else "",
                "faer_control_ratio": f"{ctrl['ratio']:.6f}" if ctrl else "",
                "before_run_dir": b[0]["run_dir"],
                "after_run_dir": c[0]["run_dir"],
            })

rows_cols = ["colmat_sha", "issue", "upstream_faer_sha", "harness_sha", "toolkit_sha", "suite",
             "cell_id", "arm", "job_id", "before_job_id", "after_job_id", "host", "nproc", "threads",
             "shape", "dtype", "order", "family", "variant", "backend", "status",
             "measurement_status", "median_ms", "min_ms", "max_ms", "aa_samples", "mhz_min",
             "mhz_median", "mhz_max", "freq_below_floor", "allocation_ok", "compare_status",
             "refusal", "run_dir"]
with OUT_ROWS.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=rows_cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(all_rows)

sum_cols = ["before_sha", "after_sha", "issue", "cell", "before_job_id", "after_job_id", "host",
            "nproc", "threads", "shape", "dtype", "order", "family", "variant", "backend",
            "before_ms", "after_ms", "ratio", "before_min_ms", "before_max_ms",
            "after_min_ms", "after_max_ms", "before_mhz", "after_mhz",
            "faer_before_ms", "faer_after_ms", "faer_control_ratio",
            "before_run_dir", "after_run_dir"]
with OUT_SUMMARY.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=sum_cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(summary)
OUT_JSON.write_text(json.dumps({"rows": all_rows, "summary": summary}, indent=2) + "\n")
print(f"wrote {OUT_ROWS} ({len(all_rows)} rows), {OUT_SUMMARY} ({len(summary)} rows)")

#!/usr/bin/env python3
"""Harvest the p406.3 repeat of householder_apply-f64-f-1024x64-16t (colmat-rs#518).

Reads the recorded run directories under
harness/data/results/evo2-zen5-16c-smt-off/p371-518-f whose labels match
p406.3-518-(before|after)-f-16t-rN-jJOB under runs/p371-518-f, writes
rows.tsv, summary.tsv and summary.json beside this script.  Cell median is the median over all AA
samples of the six arm runs (18 samples per arm).
"""
import csv, json, pathlib, re, statistics, yaml

ROOT = pathlib.Path(__file__).resolve().parent
RUNS = ROOT / "runs" / "p371-518-f"
OUT_ROWS = ROOT / "rows.tsv"
OUT_SUMMARY = ROOT / "summary.tsv"
OUT_JSON = ROOT / "summary.json"

LABEL_RE = re.compile(r"p406\.3-518-(before|after)-f-16t-r([1-6])-j(\d+)")


def shape_of(fam, m, n, k):
    if fam == "gemm":
        return f"{m}x{k}x{n}"
    return f"{m}x{n}" if m != n else str(m)


def parse_run(d):
    m = LABEL_RE.search(d.name)
    if not m:
        return []
    y = yaml.safe_load((d / "run.yaml").read_text())
    arm, round_no, job = m.groups()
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
    grouped, skipped, rowfreq = {}, {}, {}
    for p in sorted(d.glob("run*.csv")):
        if ".freq." in p.name:
            continue
        with p.open(newline="") as fh:
            for r in csv.DictReader(fh):
                fam = r["family"]
                if fam != "householder_apply" or r["dtype"] != "f64" or r["order"] != "f":
                    continue
                if int(r["threads"]) != 16 or r["regime"] != "target":
                    continue
                shape = shape_of(fam, r["m"], r["n"], r.get("k", ""))
                if shape != "1024x64":
                    continue
                key = (r["regime"], fam, r["order"], r.get("note", ""), r["row"],
                       shape, r["dtype"], r["threads"])
                if r["status"] == "ok":
                    grouped.setdefault(key, []).append(float(r["total_ms"]))
                    try:
                        rowfreq[key] = (int(r.get("freq_min_khz") or 0),
                                        float(r.get("freq_mean_khz") or 0.0))
                    except ValueError:
                        pass
                else:
                    skipped[key] = r["status"]
    out = []
    common = {
        "issue": "518",
        "colmat_sha": y["library"]["commit"],
        "upstream_faer_sha": y["upstream"]["commit"],
        "harness_sha": y["harness"]["commit"],
        "toolkit_sha": y["toolkit"]["commit"],
        "suite": y["suite_id"],
        "order_letter": "f",
        "arm": arm,
        "round": int(round_no),
        "job_id": job,
        "host": y["host"]["hostname"],
        "nproc": y["host"]["logical_cpus"],
        "mhz_min": f"{freq['freq_khz']['min']/1000.0:.3f}",
        "mhz_median": f"{freq['freq_khz']['median']/1000.0:.3f}",
        "mhz_max": f"{freq_max_khz/1000.0:.3f}",
        "freq_below_floor": freq.get("frequency_below_floor"),
        "allocation_ok": alloc.get("ok"),
        "run_dir": str(d.relative_to(ROOT)),
    }
    for key, vals in grouped.items():
        regime, fam, order, note, backend, shape, dtype, th = key
        row = dict(common)
        rf = rowfreq.get(key, (0, 0.0))
        row.update({
            "cell_id": f"{fam}-{dtype}-{order}-{shape}-{th}t",
            "threads": int(th),
            "shape": shape,
            "dtype": dtype,
            "order": order,
            "family": fam,
            "variant": note,
            "backend": backend,
            "measurement_status": "ok",
            "median_ms": f"{statistics.median(vals):.6f}",
            "min_ms": f"{min(vals):.6f}",
            "max_ms": f"{max(vals):.6f}",
            "aa_samples": len(vals),
            "samples_ms": ";".join(f"{v:.6f}" for v in vals),
            "cell_freq_min_khz": rf[0],
            "cell_freq_mean_khz": f"{rf[1]:.1f}",
        })
        out.append(row)
    for key, status in skipped.items():
        regime, fam, order, note, backend, shape, dtype, th = key
        row = dict(common)
        row.update({
            "cell_id": f"{fam}-{dtype}-{order}-{shape}-{th}t",
            "threads": int(th), "shape": shape, "dtype": dtype, "order": order,
            "family": fam, "variant": note, "backend": backend,
            "measurement_status": status,
            "median_ms": "", "min_ms": "", "max_ms": "",
            "aa_samples": 0, "samples_ms": "",
            "cell_freq_min_khz": "", "cell_freq_mean_khz": "",
        })
        out.append(row)
    return out


all_rows = []
if RUNS.exists():
    for d in sorted(RUNS.iterdir()):
        if d.is_dir() and (d / "run.yaml").exists():
            all_rows.extend(parse_run(d))
all_rows.sort(key=lambda r: (r["arm"], r["round"], r["backend"], r["variant"]))

cols = ["colmat_sha", "issue", "upstream_faer_sha", "harness_sha", "toolkit_sha", "suite",
        "cell_id", "arm", "round", "job_id", "host", "nproc", "threads", "shape", "dtype",
        "order", "family", "variant", "backend", "measurement_status", "median_ms",
        "min_ms", "max_ms", "aa_samples", "samples_ms", "mhz_min", "mhz_median",
        "mhz_max", "freq_below_floor", "allocation_ok", "cell_freq_min_khz",
        "cell_freq_mean_khz", "run_dir"]
with OUT_ROWS.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(all_rows)


def primary_variant(fam, variant):
    return "block" in variant


def pick(backend, arm):
    return [r for r in all_rows if r["measurement_status"] == "ok"
            and r["cell_id"] == "householder_apply-f64-f-1024x64-16t"
            and r["backend"] == backend and r["arm"] == arm
            and primary_variant(r["family"], r["variant"])]


def samples_of(rows):
    vals = []
    for r in rows:
        vals.extend(float(x) for x in r["samples_ms"].split(";") if x)
    return vals


summary = []
b = pick("colmat", "before")
c = pick("colmat", "after")
if b and c:
    bvals, cvals = samples_of(b), samples_of(c)
    bm, cm = statistics.median(bvals), statistics.median(cvals)
    bf, cf = pick("faer", "before"), pick("faer", "after")
    bfv, cfv = samples_of(bf), samples_of(cf)
    bfm = statistics.median(bfv) if bfv else None
    cfm = statistics.median(cfv) if cfv else None
    summary.append({
        "issue": "518",
        "cell": "householder_apply-f64-f-1024x64-16t",
        "before_sha": b[0]["colmat_sha"],
        "after_sha": c[0]["colmat_sha"],
        "before_job_ids": ",".join(sorted({r["job_id"] for r in b}, key=int)),
        "after_job_ids": ",".join(sorted({r["job_id"] for r in c}, key=int)),
        "host": c[0]["host"],
        "nproc": c[0]["nproc"],
        "threads": 16,
        "shape": "1024x64",
        "dtype": "f64",
        "order": "f",
        "family": "householder_apply",
        "backend": "colmat",
        "before_ms": f"{bm:.6f}",
        "after_ms": f"{cm:.6f}",
        "ratio": f"{cm/bm:.6f}",
        "before_min_ms": f"{min(bvals):.6f}",
        "before_max_ms": f"{max(bvals):.6f}",
        "after_min_ms": f"{min(cvals):.6f}",
        "after_max_ms": f"{max(cvals):.6f}",
        "before_samples": len(bvals),
        "after_samples": len(cvals),
        "before_round_medians_ms": ";".join(
            f"{statistics.median(float(x) for x in r['samples_ms'].split(';') if x):.6f}"
            for r in sorted(b, key=lambda x: x["round"])),
        "after_round_medians_ms": ";".join(
            f"{statistics.median(float(x) for x in r['samples_ms'].split(';') if x):.6f}"
            for r in sorted(c, key=lambda x: x["round"])),
        "before_mhz": f"{statistics.median(float(r['mhz_median']) for r in b):.3f}",
        "after_mhz": f"{statistics.median(float(r['mhz_median']) for r in c):.3f}",
        "faer_before_ms": f"{bfm:.6f}" if bfm is not None else "",
        "faer_after_ms": f"{cfm:.6f}" if cfm is not None else "",
        "faer_ratio": f"{cfm/bfm:.6f}" if bfm and cfm else "",
        "before_run_dirs": ";".join(r["run_dir"] for r in sorted(b, key=lambda x: x["round"])),
        "after_run_dirs": ";".join(r["run_dir"] for r in sorted(c, key=lambda x: x["round"])),
    })

sum_cols = ["issue", "cell", "before_sha", "after_sha", "before_job_ids", "after_job_ids",
            "host", "nproc", "threads", "shape", "dtype", "order", "family", "backend",
            "before_ms", "after_ms", "ratio", "before_min_ms", "before_max_ms",
            "after_min_ms", "after_max_ms", "before_samples", "after_samples",
            "before_round_medians_ms", "after_round_medians_ms", "before_mhz", "after_mhz",
            "faer_before_ms", "faer_after_ms", "faer_ratio",
            "before_run_dirs", "after_run_dirs"]
with OUT_SUMMARY.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=sum_cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(summary)
OUT_JSON.write_text(json.dumps({"rows": all_rows, "summary": summary}, indent=2) + "\n")
print(f"wrote {OUT_ROWS} ({len(all_rows)} rows), {OUT_SUMMARY} ({len(summary)} cells)")

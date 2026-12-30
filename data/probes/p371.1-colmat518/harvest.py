#!/usr/bin/env python3
"""Harvest p371.1 colmat-rs#518 ABBA recorded runs into rows.tsv, summary.tsv and summary.json.

Each job (4T or 16T) runs all 13 probe cells in the same job, three before and
three after arm-rounds alternating B A A B B A.  Each arm-round has one
record_run for the F-order suite and one for the C-order suite; a run's samples
are its AA repeats (--aa 3).  The cell median is the median over all 9 AA
samples of the three runs of that arm.
"""
import csv, json, pathlib, re, statistics, yaml

ROOT = pathlib.Path(__file__).resolve().parent
RUNS = ROOT / "runs"
COMPARE = ROOT / "compare"
LOGS = ROOT / "logs"
OUT_ROWS = ROOT / "rows.tsv"
OUT_SUMMARY = ROOT / "summary.tsv"
OUT_JSON = ROOT / "summary.json"

SUITES = ("p371-518-f", "p371-518-c")
LABEL_RE = re.compile(r"p371\.1-518-(before|after)-([fc])-(\d+)t-r(\d+)-j(\d+)")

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


def shape_of(fam, m, n, k):
    if fam == "gemm":
        return f"{m}x{k}x{n}"
    return f"{m}x{n}" if m != n else str(m)


def parse_run(d):
    y = yaml.safe_load((d / "run.yaml").read_text())
    m = LABEL_RE.search(d.name)
    if not m:
        return []
    arm, letter, threads, round_no, job = m.groups()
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
    rowfreq = {}
    for p in sorted(d.glob("run*.csv")):
        if ".freq." in p.name:
            continue
        with p.open(newline="") as fh:
            for r in csv.DictReader(fh):
                fam = r["family"]
                shape = shape_of(fam, r["m"], r["n"], r.get("k", ""))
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
        "order_letter": letter,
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
            "threads": int(th),
            "shape": shape,
            "dtype": dtype,
            "order": order,
            "family": fam,
            "variant": note,
            "backend": backend,
            "measurement_status": status,
            "median_ms": "", "min_ms": "", "max_ms": "",
            "aa_samples": 0, "samples_ms": "",
            "cell_freq_min_khz": "", "cell_freq_mean_khz": "",
        })
        out.append(row)
    return out


def sort_key(r):
    return (r["threads"], r["family"], r["order"], r["shape"], r["dtype"],
            r["variant"], r["backend"], r["arm"], r["round"])


all_rows = []
for suite in SUITES:
    suite_dir = RUNS / suite
    if not suite_dir.exists():
        continue
    for d in sorted(suite_dir.iterdir()):
        if d.is_dir() and (d / "run.yaml").exists():
            all_rows.extend(parse_run(d))
all_rows.sort(key=sort_key)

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
    if fam == "householder_apply":
        return "block" in variant
    return variant != "api-inclusive"


def pick(shape, dtype, order, family, threads, backend, arm):
    return [r for r in all_rows if r["measurement_status"] == "ok"
            and r["shape"] == shape and r["dtype"] == dtype and r["order"] == order
            and r["family"] == family and r["threads"] == threads
            and r["backend"] == backend and r["arm"] == arm
            and primary_variant(r["family"], r["variant"])]


def samples_of(rows):
    vals = []
    for r in rows:
        vals.extend(float(x) for x in r["samples_ms"].split(";") if x)
    return vals


def compare_status(letter, rows, rounds):
    statuses = []
    for round in rounds:
        match = [r for r in rows if r["round"] == round]
        if not match:
            statuses.append("missing")
            continue
        p = COMPARE / f"{match[0]['job_id']}-{letter}-r{round}.compare.json"
        statuses.append("compared" if p.exists() else "missing")
    return ";".join(statuses)


summary = []
missing = []
for family, shape, dtype, order in SPECS:
    for threads in (4, 16):
        b = pick(shape, dtype, order, family, threads, "colmat", "before")
        c = pick(shape, dtype, order, family, threads, "colmat", "after")
        bf = pick(shape, dtype, order, family, threads, "faer", "before")
        cf = pick(shape, dtype, order, family, threads, "faer", "after")
        cell = f"{family}-{dtype}-{order}-{shape}-{threads}t"
        if not b or not c:
            missing.append(cell)
            continue
        bvals, cvals = samples_of(b), samples_of(c)
        bm, cm = statistics.median(bvals), statistics.median(cvals)
        bfvals, cfvals = samples_of(bf), samples_of(cf)
        bfm = statistics.median(bfvals) if bfvals else None
        cfm = statistics.median(cfvals) if cfvals else None
        brounds = [r["median_ms"] for r in sorted(b, key=lambda x: x["round"])]
        crounds = [r["median_ms"] for r in sorted(c, key=lambda x: x["round"])]
        bmhz = [float(r["mhz_median"]) for r in b]
        cmhz = [float(r["mhz_median"]) for r in c]
        letter = "f" if order == "f" else "c"
        summary.append({
            "issue": "518",
            "cell": cell,
            "before_sha": b[0]["colmat_sha"],
            "after_sha": c[0]["colmat_sha"],
            "before_job_id": ",".join(sorted({r["job_id"] for r in b})),
            "after_job_id": ",".join(sorted({r["job_id"] for r in c})),
            "host": c[0]["host"],
            "nproc": c[0]["nproc"],
            "threads": threads,
            "shape": shape,
            "dtype": dtype,
            "order": order,
            "family": family,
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
            "before_round_medians_ms": ";".join(brounds),
            "after_round_medians_ms": ";".join(crounds),
            "before_mhz": f"{statistics.median(bmhz):.3f}",
            "after_mhz": f"{statistics.median(cmhz):.3f}",
            "before_mhz_min": f"{min(bmhz):.3f}",
            "before_mhz_max": f"{max(bmhz):.3f}",
            "after_mhz_min": f"{min(cmhz):.3f}",
            "after_mhz_max": f"{max(cmhz):.3f}",
            "faer_before_ms": f"{bfm:.6f}" if bfm is not None else "",
            "faer_after_ms": f"{cfm:.6f}" if cfm is not None else "",
            "faer_ratio": f"{cfm/bfm:.6f}" if bfm and cfm else "",
            "compare_status": compare_status(letter, c, (1, 2, 3)),
            "before_run_dirs": ";".join(r["run_dir"] for r in sorted(b, key=lambda x: x["round"])),
            "after_run_dirs": ";".join(r["run_dir"] for r in sorted(c, key=lambda x: x["round"])),
        })

sum_cols = ["issue", "cell", "before_sha", "after_sha", "before_job_id", "after_job_id",
            "host", "nproc", "threads", "shape", "dtype", "order", "family", "backend",
            "before_ms", "after_ms", "ratio", "before_min_ms", "before_max_ms",
            "after_min_ms", "after_max_ms", "before_samples", "after_samples",
            "before_round_medians_ms", "after_round_medians_ms", "before_mhz", "after_mhz",
            "before_mhz_min", "before_mhz_max", "after_mhz_min", "after_mhz_max",
            "faer_before_ms", "faer_after_ms", "faer_ratio", "compare_status",
            "before_run_dirs", "after_run_dirs"]
with OUT_SUMMARY.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=sum_cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(summary)
OUT_JSON.write_text(json.dumps({"rows": all_rows, "summary": summary,
                                "missing": missing}, indent=2) + "\n")
print(f"wrote {OUT_ROWS} ({len(all_rows)} rows), {OUT_SUMMARY} ({len(summary)} cells); missing={missing}")

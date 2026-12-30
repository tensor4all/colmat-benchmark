#!/usr/bin/env python3
"""Harvest p370.1 colmat-rs#517 ABBA recorded runs into rows.tsv, summary.tsv and summary.json.

Each cell (shape, threads) has three before and three after runs from one job,
alternating B A A B B A.  A run's samples are its AA repeats (--aa 3); the cell
median is the median over all AA samples of the three runs of that arm.
"""
import csv, json, pathlib, re, statistics, yaml

ROOT = pathlib.Path(__file__).resolve().parent
RUNS = ROOT / "runs"
COMPARE = ROOT / "compare"
LOGS = ROOT / "logs"
SUITE = "p370-517-f"
OUT_ROWS = ROOT / "rows.tsv"
OUT_SUMMARY = ROOT / "summary.tsv"
OUT_JSON = ROOT / "summary.json"

LABEL_RE = re.compile(r"p370\.1-517-(before|after)-(\d+)-(\d+)t-r(\d+)-j(\d+)")


def parse_run(d):
    y = yaml.safe_load((d / "run.yaml").read_text())
    m = LABEL_RE.search(d.name)
    if not m:
        return []
    arm, shape, threads, round_no, job = m.groups()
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
    common = {
        "issue": "517",
        "colmat_sha": y["library"]["commit"],
        "upstream_faer_sha": y["upstream"]["commit"],
        "harness_sha": y["harness"]["commit"],
        "toolkit_sha": y["toolkit"]["commit"],
        "suite": y["suite_id"],
        "cell_id": f"{shape}-{threads}t",
        "arm": arm,
        "round": int(round_no),
        "job_id": job,
        "host": y["host"]["hostname"],
        "nproc": y["host"]["logical_cpus"],
        "threads": int(threads),
        "shape": shape,
        "mhz_min": f"{freq['freq_khz']['min']/1000.0:.3f}",
        "mhz_median": f"{freq['freq_khz']['median']/1000.0:.3f}",
        "mhz_max": f"{freq_max_khz/1000.0:.3f}",
        "freq_below_floor": freq.get("frequency_below_floor"),
        "allocation_ok": alloc.get("ok"),
        "run_dir": str(d.relative_to(ROOT)),
    }
    for key, vals in grouped.items():
        fam, order, note, backend, m_, n_, dtype, th = key
        row = dict(common)
        row.update({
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
        })
        out.append(row)
    for key, status in skipped.items():
        fam, order, note, backend, m_, n_, dtype, th = key
        row = dict(common)
        row.update({
            "dtype": dtype,
            "order": order,
            "family": fam,
            "variant": note,
            "backend": backend,
            "measurement_status": status,
            "median_ms": "", "min_ms": "", "max_ms": "", "aa_samples": 0,
            "samples_ms": "",
        })
        out.append(row)
    return out


def sort_key(r):
    return (int(r["shape"]), r["threads"], r["family"], r["variant"], r["backend"],
            r["arm"], r["round"])


all_rows = []
suite_dir = RUNS / SUITE
if suite_dir.exists():
    for d in sorted(suite_dir.iterdir()):
        if d.is_dir() and (d / "run.yaml").exists():
            all_rows.extend(parse_run(d))
all_rows.sort(key=sort_key)

cols = ["colmat_sha", "issue", "upstream_faer_sha", "harness_sha", "toolkit_sha", "suite",
        "cell_id", "arm", "round", "job_id", "host", "nproc", "threads", "shape", "dtype",
        "order", "family", "variant", "backend", "measurement_status", "median_ms",
        "min_ms", "max_ms", "aa_samples", "samples_ms", "mhz_min", "mhz_median",
        "mhz_max", "freq_below_floor", "allocation_ok", "run_dir"]
with OUT_ROWS.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(all_rows)


def pick(shape, threads, backend, arm):
    return [r for r in all_rows if r["measurement_status"] == "ok"
            and r["shape"] == shape and r["threads"] == threads
            and r["order"] == "f" and r["family"] == "triangular_solve"
            and r["backend"] == backend and r["arm"] == arm]


def samples_of(rows):
    vals = []
    for r in rows:
        vals.extend(float(x) for x in r["samples_ms"].split(";") if x)
    return vals


summary = []
cells = sorted({(r["shape"], r["threads"]) for r in all_rows},
               key=lambda x: (int(x[0]), x[1]))
for shape, threads in cells:
    b = pick(shape, threads, "colmat", "before")
    c = pick(shape, threads, "colmat", "after")
    bf = pick(shape, threads, "faer", "before")
    cf = pick(shape, threads, "faer", "after")
    if not b or not c:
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
    summary.append({
        "issue": "517",
        "cell": f"{shape}-{threads}t-f",
        "before_sha": b[0]["colmat_sha"],
        "after_sha": c[0]["colmat_sha"],
        "before_job_id": b[0]["job_id"],
        "after_job_id": c[0]["job_id"],
        "host": c[0]["host"],
        "nproc": c[0]["nproc"],
        "threads": threads,
        "shape": shape,
        "dtype": c[0]["dtype"],
        "order": "f",
        "family": "triangular_solve",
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
        "before_run_dirs": ";".join(r["run_dir"] for r in sorted(b, key=lambda x: x["round"])),
        "after_run_dirs": ";".join(r["run_dir"] for r in sorted(c, key=lambda x: x["round"])),
    })
cols2 = ["issue", "cell", "before_sha", "after_sha", "before_job_id", "after_job_id",
         "host", "nproc", "threads", "shape", "dtype", "order", "family", "backend",
         "before_ms", "after_ms", "ratio", "before_min_ms", "before_max_ms",
         "after_min_ms", "after_max_ms", "before_samples", "after_samples",
         "before_round_medians_ms", "after_round_medians_ms",
         "before_mhz", "after_mhz", "before_mhz_min", "before_mhz_max",
         "after_mhz_min", "after_mhz_max", "faer_before_ms", "faer_after_ms",
         "faer_ratio", "before_run_dirs", "after_run_dirs"]
with OUT_SUMMARY.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols2, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(summary)
OUT_JSON.write_text(json.dumps({"rows": all_rows, "summary": summary}, indent=2) + "\n")
print(f"wrote {OUT_ROWS} ({len(all_rows)} rows), {OUT_SUMMARY} ({len(summary)} rows)")

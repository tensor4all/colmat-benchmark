#!/usr/bin/env python3
"""Harvest p376.2 colmat-rs#519 ABBA runs into rows.tsv, stage-rows.tsv, summary.tsv/json.

Each cell (shape, threads) has three before and three after fbench runs from
one job, alternating B A A B B A; each fbench run contributes its three AA
samples (total_ms of run0..run2).  The cell whole-call median is the median
over all AA samples of the three runs of that arm.  Each ABBA item also has an
instrumented stage/digest probe run (5 samples); the cell stage totals are the
minimum over all probe samples of the three runs of that arm.
"""
import csv
import json
import pathlib
import re
import statistics
import yaml

ROOT = pathlib.Path(__file__).resolve().parent
RUNS = ROOT / "runs"
STAGE = ROOT / "stage"
SUITE = "p376-519-svd-thin"
OUT_ROWS = ROOT / "rows.tsv"
OUT_STAGE = ROOT / "stage-rows.tsv"
OUT_SUMMARY = ROOT / "summary.tsv"
OUT_JSON = ROOT / "summary.json"

LABEL_RE = re.compile(r"p376\.2-519-(before|after)-(\d+)-(\d+)t-r(\d+)-j(\d+)")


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
        "issue": "519",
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


def parse_stage_file(label, n, threads, arm, round_no, job):
    tsv = STAGE / f"{label}.tsv"
    freqf = STAGE / f"{label}.freq.csv"
    if not tsv.exists():
        return None
    samples = []
    input_digest = ""
    output_digest = ""
    for line in tsv.read_text().splitlines():
        f = line.split("\t")
        if f[0] == "SAMPLE":
            samples.append((float(f[4]), float(f[5]), float(f[6]), float(f[7])))
        elif f[0] == "DIGEST":
            input_digest, output_digest = f[3], f[4]
    if not samples:
        return None
    freqs = []
    if freqf.exists():
        with freqf.open(newline="") as fh:
            for r in csv.DictReader(fh):
                try:
                    v = int(r["freq_khz"])
                except (KeyError, ValueError):
                    continue
                if v > 0:
                    freqs.append(v)
    active = [v for v in freqs if v != 2000000]
    def fmt(x):
        return "" if x is None else f"{x:.3f}"
    return {
        "issue": "519",
        "suite": SUITE,
        "cell_id": f"{n}-{threads}t",
        "arm": arm,
        "round": round_no,
        "job_id": job,
        "host": "EVO-X2",
        "nproc": 16,
        "threads": threads,
        "shape": n,
        "dtype": "f64",
        "order": "f",
        "family": "svd_thin",
        "measurement_status": "ok",
        "samples": len(samples),
        "whole_median_ms": f"{statistics.median(s[0] for s in samples):.6f}",
        "whole_min_ms": f"{min(s[0] for s in samples):.6f}",
        "roots_min_ms": f"{min(s[1] for s in samples):.6f}",
        "weights_min_ms": f"{min(s[2] for s in samples):.6f}",
        "vectors_min_ms": f"{min(s[3] for s in samples):.6f}",
        "roots_max_ms": f"{max(s[1] for s in samples):.6f}",
        "weights_max_ms": f"{max(s[2] for s in samples):.6f}",
        "vectors_max_ms": f"{max(s[3] for s in samples):.6f}",
        "input_digest": input_digest,
        "output_digest": output_digest,
        "mhz_min": fmt(min(freqs) / 1000.0 if freqs else None),
        "mhz_median": fmt(statistics.median(freqs) / 1000.0 if freqs else None),
        "mhz_max": fmt(max(freqs) / 1000.0 if freqs else None),
        "mhz_active_median": fmt(statistics.median(active) / 1000.0 if active else None),
        "label": label,
    }


stage_rows = []
if STAGE.exists():
    for tsv in sorted(STAGE.glob("*.tsv")):
        m = LABEL_RE.search(tsv.stem)
        if not m:
            continue
        arm, shape, threads, round_no, job = m.groups()
        row = parse_stage_file(tsv.stem, int(shape), int(threads), arm, int(round_no), job)
        if row:
            stage_rows.append(row)
stage_rows.sort(key=lambda r: (int(r["shape"]), r["threads"], r["arm"], r["round"]))

stage_cols = ["issue", "suite", "cell_id", "arm", "round", "job_id", "host", "nproc",
              "threads", "shape", "dtype", "order", "family", "measurement_status",
              "samples", "whole_median_ms", "whole_min_ms", "roots_min_ms",
              "weights_min_ms", "vectors_min_ms", "roots_max_ms", "weights_max_ms",
              "vectors_max_ms", "input_digest", "output_digest", "mhz_min", "mhz_median",
              "mhz_max", "mhz_active_median", "label"]
with OUT_STAGE.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=stage_cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(stage_rows)


def pick(shape, threads, backend, arm):
    return [r for r in all_rows if r["measurement_status"] == "ok"
            and r["shape"] == shape and r["threads"] == threads
            and r["order"] == "f" and r["family"] == "svd_thin"
            and r["backend"] == backend and r["arm"] == arm]


def samples_of(rows):
    vals = []
    for r in rows:
        vals.extend(float(x) for x in r["samples_ms"].split(";") if x)
    return vals


def stage_of(shape, threads, arm):
    return [r for r in stage_rows if r["shape"] == str(shape)
            and r["threads"] == threads and r["arm"] == arm]


cells = sorted({(r["shape"], r["threads"]) for r in all_rows},
               key=lambda x: (int(x[0]), x[1]))
summary = []
for shape, threads in cells:
    b = pick(shape, threads, "colmat", "before")
    c = pick(shape, threads, "colmat", "after")
    if not b or not c:
        continue
    bvals, cvals = samples_of(b), samples_of(c)
    bm, cm = statistics.median(bvals), statistics.median(cvals)
    bf, cf = pick(shape, threads, "faer", "before"), pick(shape, threads, "faer", "after")
    bo, co = pick(shape, threads, "lapack-openblas", "before"), pick(shape, threads, "lapack-openblas", "after")
    bfvals, cfvals = samples_of(bf), samples_of(cf)
    bovals, covals = samples_of(bo), samples_of(co)
    sb, sa = stage_of(shape, threads, "before"), stage_of(shape, threads, "after")
    def stage_min(rows, key):
        if not rows:
            return None
        return min(float(r[key]) for r in rows)
    def stage_whole(rows):
        if not rows:
            return None
        return statistics.median(float(r["whole_median_ms"]) for r in rows)
    bdigs = sorted({r["output_digest"] for r in sb if r["output_digest"]})
    adigs = sorted({r["output_digest"] for r in sa if r["output_digest"]})
    digest_match = bool(bdigs and adigs and bdigs == adigs)
    rec = {
        "issue": "519",
        "cell": f"{shape}-{threads}t-f",
        "before_sha": b[0]["colmat_sha"],
        "after_sha": c[0]["colmat_sha"],
        "before_job_id": b[0]["job_id"],
        "after_job_id": c[0]["job_id"],
        "host": b[0]["host"],
        "nproc": b[0]["nproc"],
        "threads": threads,
        "shape": shape,
        "dtype": "f64",
        "order": "f",
        "family": "svd_thin",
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
        "before_round_medians_ms": ";".join(f"{statistics.median(samples_of([r])):.6f}" for r in sorted(b, key=lambda x: x["round"])),
        "after_round_medians_ms": ";".join(f"{statistics.median(samples_of([r])):.6f}" for r in sorted(c, key=lambda x: x["round"])),
        "before_mhz": b[0]["mhz_median"],
        "after_mhz": c[0]["mhz_median"],
        "before_mhz_min": min(r["mhz_min"] for r in b),
        "before_mhz_max": max(r["mhz_max"] for r in b),
        "after_mhz_min": min(r["mhz_min"] for r in c),
        "after_mhz_max": max(r["mhz_max"] for r in c),
        "faer_before_ms": f"{statistics.median(bfvals):.6f}" if bfvals else "",
        "faer_after_ms": f"{statistics.median(cfvals):.6f}" if cfvals else "",
        "faer_ratio": f"{statistics.median(cfvals)/statistics.median(bfvals):.6f}" if bfvals and cfvals else "",
        "openblas_before_ms": f"{statistics.median(bovals):.6f}" if bovals else "",
        "openblas_after_ms": f"{statistics.median(covals):.6f}" if covals else "",
        "openblas_ratio": f"{statistics.median(covals)/statistics.median(bovals):.6f}" if bovals and covals else "",
        "before_roots_min_ms": "" if stage_min(sb, "roots_min_ms") is None else f"{stage_min(sb, 'roots_min_ms'):.6f}",
        "after_roots_min_ms": "" if stage_min(sa, "roots_min_ms") is None else f"{stage_min(sa, 'roots_min_ms'):.6f}",
        "before_weights_min_ms": "" if stage_min(sb, "weights_min_ms") is None else f"{stage_min(sb, 'weights_min_ms'):.6f}",
        "after_weights_min_ms": "" if stage_min(sa, "weights_min_ms") is None else f"{stage_min(sa, 'weights_min_ms'):.6f}",
        "before_vectors_min_ms": "" if stage_min(sb, "vectors_min_ms") is None else f"{stage_min(sb, 'vectors_min_ms'):.6f}",
        "after_vectors_min_ms": "" if stage_min(sa, "vectors_min_ms") is None else f"{stage_min(sa, 'vectors_min_ms'):.6f}",
        "before_stage_whole_median_ms": "" if stage_whole(sb) is None else f"{stage_whole(sb):.6f}",
        "after_stage_whole_median_ms": "" if stage_whole(sa) is None else f"{stage_whole(sa):.6f}",
        "digest_before": ",".join(bdigs),
        "digest_after": ",".join(adigs),
        "digest_match": digest_match,
        "before_stage_samples": sum(int(r["samples"]) for r in sb),
        "after_stage_samples": sum(int(r["samples"]) for r in sa),
        "before_run_dirs": ";".join(r["run_dir"] for r in sorted(b, key=lambda x: x["round"])),
        "after_run_dirs": ";".join(r["run_dir"] for r in sorted(c, key=lambda x: x["round"])),
    }
    summary.append(rec)

sum_cols = ["issue", "cell", "before_sha", "after_sha", "before_job_id", "after_job_id",
            "host", "nproc", "threads", "shape", "dtype", "order", "family", "backend",
            "before_ms", "after_ms", "ratio", "before_min_ms", "before_max_ms",
            "after_min_ms", "after_max_ms", "before_samples", "after_samples",
            "before_round_medians_ms", "after_round_medians_ms", "before_mhz", "after_mhz",
            "before_mhz_min", "before_mhz_max", "after_mhz_min", "after_mhz_max",
            "faer_before_ms", "faer_after_ms", "faer_ratio", "openblas_before_ms",
            "openblas_after_ms", "openblas_ratio", "before_roots_min_ms",
            "after_roots_min_ms", "before_weights_min_ms", "after_weights_min_ms",
            "before_vectors_min_ms", "after_vectors_min_ms",
            "before_stage_whole_median_ms", "after_stage_whole_median_ms",
            "digest_before", "digest_after", "digest_match", "before_stage_samples",
            "after_stage_samples", "before_run_dirs", "after_run_dirs"]
with OUT_SUMMARY.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=sum_cols, delimiter="\t", extrasaction="ignore")
    w.writeheader()
    w.writerows(summary)

OUT_JSON.write_text(json.dumps({"rows": all_rows, "stage_rows": stage_rows,
                                "summary": summary}, indent=2) + "\n")

print(f"wrote {len(all_rows)} fbench rows, {len(stage_rows)} stage rows, {len(summary)} cells")
for rec in summary:
    print(f"{rec['shape']:>4} {rec['threads']:>2}T  whole {rec['before_ms']} -> {rec['after_ms']} ms "
          f"({rec['ratio']})  stages {rec['before_roots_min_ms']}/{rec['before_weights_min_ms']}/{rec['before_vectors_min_ms']} -> "
          f"{rec['after_roots_min_ms']}/{rec['after_weights_min_ms']}/{rec['after_vectors_min_ms']}  "
          f"digest_match={rec['digest_match']}")

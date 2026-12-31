#!/usr/bin/env python3
"""Harvest p378.1 colmat-rs#516 ABBA runs and short-LU probe records.

Reads the known suite directories under the evo2 harness results dir (or --root),
the probe JSONL file, and writes rows.tsv, probe_rows.tsv, summary.tsv and
summary.json next to this script.  No recursive search is used on evo2: the
suite directories are read by name.
"""
import argparse
import csv
import json
import pathlib
import re
import statistics
import yaml

ROOT = pathlib.Path(__file__).resolve().parent
SUITES = ["p378-516-1t", "p378-516-grid"]
LABEL_RE = re.compile(r"p378\.1-516-(before|after)-(.+)-r(\d+)-j(\d+)")
PROBE_LABEL_RE = re.compile(
    r"p378\.1-516-probe-(before|after)-(standard|aligned)-(\d+)x(\d+)-t(\d+)-r(\d+)-j(\d+)")


def read_runs(results_dir, profile):
    rows = []
    for suite in SUITES:
        suite_dir = results_dir / profile / suite
        if not suite_dir.is_dir():
            continue
        for d in sorted(suite_dir.iterdir()):
            if not d.is_dir() or not (d / "run.yaml").is_file():
                continue
            m = LABEL_RE.search(d.name)
            if not m:
                continue
            arm, tail, round_no, job = m.groups()
            y = yaml.safe_load((d / "run.yaml").read_text())
            freq = y["threads"]["frequency"]
            alloc = y["threads"]["allocation"]
            for p in sorted(d.glob("run*.csv")):
                if ".freq." in p.name:
                    continue
                with p.open(newline="") as fh:
                    for r in csv.DictReader(fh):
                        if r.get("status") != "ok":
                            continue
                        rows.append({
                            "issue": "516",
                            "colmat_sha": y["library"]["commit"],
                            "upstream_faer_sha": y["upstream"]["commit"],
                            "harness_sha": y["harness"]["commit"],
                            "toolkit_sha": y["toolkit"]["commit"],
                            "suite": suite,
                            "arm": arm,
                            "round": int(round_no),
                            "job_id": job,
                            "host": y["host"]["hostname"],
                            "nproc": y["host"]["logical_cpus"],
                            "threads": int(r["threads"]),
                            "dtype": r["dtype"],
                            "order": r["order"],
                            "family": r["family"],
                            "m": r["m"], "n": r["n"], "k": r["k"],
                            "variant": r.get("note", ""),
                            "backend": r["row"],
                            "median_ms": float(r["total_ms"]),
                            "min_ms": min(float(x) for x in r["samples_ms"].strip("[]").split(",")),
                            "max_ms": max(float(x) for x in r["samples_ms"].strip("[]").split(",")),
                            "mhz_median": f"{freq['freq_khz']['median']/1000.0:.3f}",
                            "allocation_ok": alloc.get("ok"),
                            "run_dir": str(pathlib.Path("runs") / suite / d.name),
                        })
    return rows


def read_probe(path):
    rows = []
    if not path.is_file():
        return rows
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        m = PROBE_LABEL_RE.search(rec.get("label", ""))
        if not m:
            continue
        arm, variant, mm, nn, thr, round_no, job = m.groups()
        rec.update({
            "arm": arm, "variant": variant, "m": int(mm), "n": int(nn),
            "threshold": int(thr), "round": int(round_no), "job_id": job,
            "median_ms": rec["median_ns"] / 1e6,
            "min_ms": rec["min_ns"] / 1e6,
            "max_ms": rec["max_ns"] / 1e6,
        })
        rows.append(rec)
    return rows


def write_tsv(path, rows, fields):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore", delimiter="\t")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(pathlib.Path.home() / "work/p378.1-colmat516/harness"))
    ap.add_argument("--profile", default="evo2-zen5-16c-smt-off")
    ap.add_argument("--probe", default=str(pathlib.Path.home() / "work/p378.1-colmat516/probe"))
    args = ap.parse_args()
    rows = read_runs(pathlib.Path(args.root) / "data/results", args.profile)
    probe = []
    pdir = pathlib.Path(args.probe)
    if pdir.is_dir():
        for p in sorted(pdir.glob("*.jsonl")):
            probe.extend(read_probe(p))
    if rows:
        fields = list(rows[0].keys())
        write_tsv(ROOT / "rows.tsv", rows, fields)
    if probe:
        fields = ["arm", "variant", "m", "n", "threshold", "round", "job_id", "median_ms",
                  "min_ms", "max_ms", "residual", "isa", "label"]
        write_tsv(ROOT / "probe_rows.tsv", probe, fields)
    # Summary per suite/cell/backend: median over the 3 rounds of each arm (and AA samples already pooled per run)
    summary = []
    groups = {}
    for r in rows:
        key = (r["suite"], r["threads"], r["dtype"], r["order"], r["family"], r["m"], r["n"], r["variant"], r["backend"])
        groups.setdefault(key, {"before": [], "after": []})[r["arm"]].append(r["median_ms"])
    for key, arms in sorted(groups.items()):
        b = statistics.median(arms["before"]) if arms["before"] else None
        a = statistics.median(arms["after"]) if arms["after"] else None
        summary.append({
            "suite": key[0], "threads": key[1], "dtype": key[2], "order": key[3],
            "family": key[4], "m": key[5], "n": key[6], "variant": key[7], "backend": key[8],
            "before_ms": b, "after_ms": a,
            "ratio": (a / b) if (a and b) else None,
            "before_n": len(arms["before"]), "after_n": len(arms["after"]),
        })
    if summary:
        write_tsv(ROOT / "summary.tsv", summary, list(summary[0].keys()))
    (ROOT / "summary.json").write_text(json.dumps({"rows": len(rows), "probe_rows": len(probe), "summary": summary}, indent=2) + "\n")
    print(f"harvested {len(rows)} fbench rows, {len(probe)} probe rows, {len(summary)} summary cells")


if __name__ == "__main__":
    main()

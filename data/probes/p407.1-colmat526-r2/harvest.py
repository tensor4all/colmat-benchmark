#!/usr/bin/env python3
"""Harvest p407.1 round-2 fbench + tlinalg runs, links, path counts and placement."""
import csv
import glob
import json
import pathlib
import re
import statistics
import sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent
PROFILE = "evo2-zen5-16c-smt-off"
LABEL_RE = re.compile(
    r"p407\.1-526-(?P<harness>fb|tl)-(?P<shape>[0-9x]+)-r(?P<round>\d+)-s(?P<slot>\d+)-"
    r"(?P<arm>before|after)-l(?P<seed>\d+)-j(?P<job>[A-Za-z0-9_.-]+)")


def read_links():
    rows = []
    for p in sorted((ROOT / "links").glob("links-*.tsv")):
        with p.open(newline="") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                if r.get("job_id"):
                    rows.append(r)
    return rows


def read_runs(links_by_label):
    rows = []
    roots = [
        ("fb", ROOT / "runs" / "harness-fbench" / "data/results" / PROFILE / "p407-526-1t"),
        ("tl", ROOT / "runs" / "harness-tl-before" / "data/results" / PROFILE / "tlinalg-scaling"),
        ("tl", ROOT / "runs" / "harness-tl-after" / "data/results" / PROFILE / "tlinalg-scaling"),
    ]
    for harness, root in roots:
        if not root.is_dir():
            continue
        for d in sorted(root.iterdir()):
            if not d.is_dir() or not (d / "run.yaml").is_file():
                continue
            m = LABEL_RE.search(d.name)
            if not m or m.group("harness") != harness:
                continue
            meta = m.groupdict()
            y = yaml.safe_load((d / "run.yaml").read_text())
            lib = y["library"]["commit"]
            hcom = y["harness"]["commit"]
            tk = y["toolkit"]["commit"]
            link = links_by_label.get(d.name.replace(d.name[:d.name.index("p407.1-526-")], ""), {})
            # label suffix starts at p407.1-526- in the directory name
            label = d.name[d.name.index("p407.1-526-"):]
            link = links_by_label.get(label, {})
            for csvp in sorted(d.glob("run*.csv")):
                if ".freq." in csvp.name:
                    continue
                with csvp.open(newline="") as fh:
                    for r in csv.DictReader(fh):
                        if r.get("status") != "ok":
                            continue
                        samples = [float(x) for x in r["samples_ms"].strip("[]").split(",") if x.strip()]
                        rows.append({
                            "harness": "fbench" if harness == "fb" else "tlbench",
                            "colmat_rev": link.get("colmat_rev") or link.get("library_commit", ""),
                            "library_commit": lib,
                            "harness_commit": hcom,
                            "toolkit_commit": tk,
                            "job_id": meta["job"],
                            "kind": "link" if harness == "fb" else "link",
                            "shape": meta["shape"],
                            "round": meta["round"],
                            "slot": meta["slot"],
                            "arm": meta["arm"],
                            "link_seed": meta["seed"],
                            "family": r.get("family", ""),
                            "regime": r.get("regime", ""),
                            "engine": r.get("row", ""),
                            "dtype": r.get("dtype", ""),
                            "order": r.get("order", ""),
                            "threads": r.get("threads", ""),
                            "status": r.get("status", ""),
                            "median_ms": r.get("total_ms", ""),
                            "min_ms": min(samples) if samples else "",
                            "max_ms": max(samples) if samples else "",
                            "samples_ms": r.get("samples_ms", ""),
                            "binary": link.get("binary", ""),
                            "sha256": link.get("sha256", ""),
                            "kb0_addrs": link.get("kb0_addrs", ""),
                            "kb0_mods": link.get("kb0_mods", ""),
                            "kb1_addrs": link.get("kb1_addrs", ""),
                            "kb1_mods": link.get("kb1_mods", ""),
                            "label": label,
                            "run_dir": str(d.relative_to(ROOT)),
                        })
    return rows


def write_tsv(path, rows, fields):
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def main():
    links = read_links()
    if links:
        write_tsv(ROOT / "links.tsv", links, list(links[0].keys()))
    links_by_label = {r.get("label", ""): r for r in links}
    rows = read_runs(links_by_label)
    rows.sort(key=lambda r: (r["harness"], r["shape"], int(r["round"]), int(r["slot"]),
                             r["arm"], r["engine"], r["run_dir"]))
    if rows:
        write_tsv(ROOT / "rows.tsv", rows, list(rows[0].keys()))
    groups = {}
    for r in rows:
        key = (r["harness"], r["shape"], r["arm"], r["engine"], r["family"])
        groups.setdefault(key, []).append((float(r["median_ms"]), r))
    summary = []
    for key, vals in sorted(groups.items()):
        ms = [v[0] for v in vals]
        mods48 = sum(1 for _, r in vals if "48" in str(r["kb0_mods"]).split(","))
        summary.append({
            "harness": key[0], "shape": key[1], "arm": key[2], "engine": key[3], "family": key[4],
            "n": len(ms), "median_ms": statistics.median(ms), "min_ms": min(ms), "max_ms": max(ms),
            "links_kb0_48": mods48,
        })
    if summary:
        write_tsv(ROOT / "summary.tsv", summary, list(summary[0].keys()))
    for src, dst in [
        (ROOT / "build/path-counts-fbench.tsv", ROOT / "path_counts_fbench.tsv"),
        (ROOT / "build/path-counts-tlinalg.tsv", ROOT / "path_counts_tlinalg.tsv"),
    ]:
        if src.is_file():
            dst.write_text(src.read_text())
    placement = []
    for p in sorted((ROOT / "placement").glob("build-*.tsv")):
        placement.append(p.read_text())
    (ROOT / "placement_build.tsv").write_text("".join(placement))
    (ROOT / "summary.json").write_text(json.dumps({
        "rows": len(rows), "summary": summary, "links": links,
    }, indent=2) + "\n")
    print(f"harvested {len(rows)} rows, {len(summary)} summary groups, {len(links)} links")


if __name__ == "__main__":
    main()

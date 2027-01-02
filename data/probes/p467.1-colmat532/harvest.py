#!/usr/bin/env python3
"""Aggregate p467.1 three-arm per-thread TSVs into rows_all.tsv, summary.tsv, and summary.md."""
from __future__ import annotations

import argparse
import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

SHAPE_ORDER = ["4096x96", "4096x256", "16384x256"]
DTYPE_ORDER = ["f64", "c64"]
THREAD_ORDER = [16, 32, 60]
ORDER_ORDER = ["f"]


def fmt(v: float | None, digits: int = 4) -> str:
    if v is None:
        return "-"
    return f"{v:.{digits}f}"


def fmt_spread(vals: list[float]) -> str:
    if not vals:
        return "-"
    return f"{min(vals):.4f}-{max(vals):.4f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-dir", required=True)
    args = ap.parse_args()

    work_dir = Path(args.work_dir)
    res_dir = work_dir / "results"
    manifest = json.loads((work_dir / "manifest.json").read_text())
    pins = manifest["pins"]

    tsvs = sorted(res_dir.glob("rows_f_t*.tsv"))
    if not tsvs:
        raise SystemExit("no cell TSV files found under results/")

    all_rows: list[dict[str, str]] = []
    header: list[str] | None = None
    for p in tsvs:
        with p.open(newline="") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            if header is None:
                header = list(reader.fieldnames or [])
            for row in reader:
                all_rows.append(row)

    assert header is not None
    combined_path = res_dir / "rows_all.tsv"
    with combined_path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=header, delimiter="\t")
        w.writeheader()
        w.writerows(all_rows)

    grouped: dict[tuple[str, str, str, int, str], dict[tuple[str, str], list[float]]] = defaultdict(
        lambda: defaultdict(list)
    )
    mhz_by_cell: dict[tuple[str, str, str, int, str], list[float]] = defaultdict(list)
    meta_by_cell: dict[tuple[str, str, str, int, str], tuple[str, str, str]] = {}

    for r in all_rows:
        if r["status"] != "ok" or not r["total_ms"]:
            continue
        key = (r["order"], r["dtype"], r["shape"], int(r["threads"]), r["variant"])
        grouped[key][(r["arm"], r["backend"])].append(float(r["total_ms"]))
        try:
            mhz_by_cell[key].append(float(r["mhz_median"]))
        except ValueError:
            pass
        meta_by_cell[key] = (r["host"], r["nproc_all"], r["job_id"])

    summary_header = [
        "baseline_sha",
        "main_sha",
        "branch_sha",
        "upstream_faer_sha",
        "host",
        "nproc_all",
        "job_id",
        "order",
        "dtype",
        "shape",
        "threads",
        "variant",
        "n_rounds",
        "colmat_base_ms",
        "colmat_base_spread",
        "colmat_main_ms",
        "colmat_main_spread",
        "colmat_branch_ms",
        "colmat_branch_spread",
        "branch_over_base",
        "branch_over_main",
        "main_over_base",
        "faer_base_ms",
        "faer_main_ms",
        "faer_branch_ms",
        "faer_branch_over_base",
        "faer_main_over_base",
        "openblas_ms",
        "openblas_spread",
        "base_over_openblas",
        "main_over_openblas",
        "branch_over_openblas",
        "mhz_median",
    ]

    def sort_key(k: tuple[str, str, str, int, str]):
        order, dtype, shape, threads, variant = k
        return (
            ORDER_ORDER.index(order) if order in ORDER_ORDER else 99,
            DTYPE_ORDER.index(dtype) if dtype in DTYPE_ORDER else 99,
            0 if variant.startswith("block") else 1,
            SHAPE_ORDER.index(shape) if shape in SHAPE_ORDER else 99,
            THREAD_ORDER.index(threads) if threads in THREAD_ORDER else threads,
            variant,
        )

    summary_rows: list[dict[str, str]] = []
    worst_branch_over_base: tuple[float, dict[str, str]] | None = None

    for key in sorted(grouped.keys(), key=sort_key):
        order, dtype, shape, threads, variant = key
        buckets = grouped[key]
        host, nproc_all, job_id = meta_by_cell[key]

        cb = buckets.get(("baseline", "colmat"), [])
        cm = buckets.get(("main", "colmat"), [])
        cr = buckets.get(("branch", "colmat"), [])
        fb = buckets.get(("baseline", "faer"), [])
        fm = buckets.get(("main", "faer"), [])
        fr = buckets.get(("branch", "faer"), [])
        ob_all = (
            buckets.get(("baseline", "lapack-openblas"), [])
            + buckets.get(("main", "lapack-openblas"), [])
            + buckets.get(("branch", "lapack-openblas"), [])
        )

        cb_med = statistics.median(cb) if cb else None
        cm_med = statistics.median(cm) if cm else None
        cr_med = statistics.median(cr) if cr else None
        fb_med = statistics.median(fb) if fb else None
        fm_med = statistics.median(fm) if fm else None
        fr_med = statistics.median(fr) if fr else None
        ob_med = statistics.median(ob_all) if ob_all else None

        r_br_base = (cr_med / cb_med) if (cr_med and cb_med) else None
        r_br_main = (cr_med / cm_med) if (cr_med and cm_med) else None
        r_mn_base = (cm_med / cb_med) if (cm_med and cb_med) else None
        r_faer_br_base = (fr_med / fb_med) if (fr_med and fb_med) else None
        r_faer_mn_base = (fm_med / fb_med) if (fm_med and fb_med) else None
        r_base_ob = (cb_med / ob_med) if (cb_med and ob_med) else None
        r_main_ob = (cm_med / ob_med) if (cm_med and ob_med) else None
        r_branch_ob = (cr_med / ob_med) if (cr_med and ob_med) else None
        mhz_med = statistics.median(mhz_by_cell[key]) if mhz_by_cell[key] else None

        row = {
            "baseline_sha": pins["colmat_baseline"],
            "main_sha": pins["colmat_main"],
            "branch_sha": pins["colmat_branch"],
            "upstream_faer_sha": pins["upstream_faer"],
            "host": host,
            "nproc_all": nproc_all,
            "job_id": job_id,
            "order": order,
            "dtype": dtype,
            "shape": shape,
            "threads": str(threads),
            "variant": variant,
            "n_rounds": str(min(len(cb), len(cm), len(cr))),
            "colmat_base_ms": fmt(cb_med),
            "colmat_base_spread": fmt_spread(cb),
            "colmat_main_ms": fmt(cm_med),
            "colmat_main_spread": fmt_spread(cm),
            "colmat_branch_ms": fmt(cr_med),
            "colmat_branch_spread": fmt_spread(cr),
            "branch_over_base": fmt(r_br_base),
            "branch_over_main": fmt(r_br_main),
            "main_over_base": fmt(r_mn_base),
            "faer_base_ms": fmt(fb_med),
            "faer_main_ms": fmt(fm_med),
            "faer_branch_ms": fmt(fr_med),
            "faer_branch_over_base": fmt(r_faer_br_base),
            "faer_main_over_base": fmt(r_faer_mn_base),
            "openblas_ms": fmt(ob_med),
            "openblas_spread": fmt_spread(ob_all),
            "base_over_openblas": fmt(r_base_ob),
            "main_over_openblas": fmt(r_main_ob),
            "branch_over_openblas": fmt(r_branch_ob),
            "mhz_median": fmt(mhz_med, 1),
        }
        summary_rows.append(row)
        if r_br_base is not None:
            if worst_branch_over_base is None or r_br_base > worst_branch_over_base[0]:
                worst_branch_over_base = (r_br_base, row)

    summary_tsv = res_dir / "summary.tsv"
    with summary_tsv.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=summary_header, delimiter="\t")
        w.writeheader()
        w.writerows(summary_rows)

    md_lines = [
        "# p467.1: colmat-rs#532 (#40 row-split repair) three-arm scaling verification on keyaki",
        "",
        f"- colmat baseline (column-only): `{pins['colmat_baseline']}`",
        f"- colmat main (row-split): `{pins['colmat_main']}`",
        f"- colmat branch (`{manifest['branch_name']}`, PR #532): `{pins['colmat_branch']}`",
        f"- upstream faer (`faer-v0.24.4`): `{pins['upstream_faer']}`",
        f"- harness (`colmat-benchmark`): `{pins['harness_colmat_benchmark']}`",
        f"- total raw rows: {len(all_rows)}, summary cells: {len(summary_rows)}",
    ]
    if worst_branch_over_base is not None:
        wval, wrow = worst_branch_over_base
        md_lines.append(
            f"- worst branch/base: `{wval:.4f}` "
            f"({wrow['dtype']} {wrow['variant']} {wrow['shape']} T={wrow['threads']})"
        )
    md_lines.append("")

    for dtype in DTYPE_ORDER:
        for vprefix, vtitle in [("block", "block"), ("sequence", "sequence")]:
            sub = [r for r in summary_rows if r["dtype"] == dtype and r["variant"].startswith(vprefix)]
            if not sub:
                continue
            md_lines.append(f"## {dtype} — {vtitle} (order `f`)")
            md_lines.append("")
            md_lines.append(
                "| Shape | T | Base (ms) | Main (ms) | Branch (ms) | Br/Base | Br/Main | Main/Base | Faer Br/Base | OpenBLAS (ms) | Br/OB | MHz |"
            )
            md_lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
            for r in sub:
                md_lines.append(
                    f"| {r['shape']} | {r['threads']} | {r['colmat_base_ms']} | {r['colmat_main_ms']} | "
                    f"{r['colmat_branch_ms']} | {r['branch_over_base']} | {r['branch_over_main']} | "
                    f"{r['main_over_base']} | {r['faer_branch_over_base']} | {r['openblas_ms']} | "
                    f"{r['branch_over_openblas']} | {r['mhz_median']} |"
                )
            md_lines.append("")

    (res_dir / "summary.md").write_text("\n".join(md_lines) + "\n")
    print(f"HARVEST_OK rows={len(all_rows)} summary_cells={len(summary_rows)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Merge p281.2 per-cell TSVs into rows.tsv, cells.tsv and draft-comment.md."""
from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from p281_438_run import FINAL_COLUMNS  # noqa: E402

CELL_FILE = re.compile(r"^(f64|c64)-k\d+n\d+\.tsv$")
DTYPE_ORDER = {"f64": 0, "c64": 1}
EXPECTED_M = [64, 128, 256, 257, 341, 342, 455, 456, 512, 513, 682, 683, 1024, 1025, 1638, 4096]
EXPECTED_LOOPS = 9
EXPECTED_MIN_LOOP_MS = 5
EXPECTED_PRIME_MS = 250

CELL_COLUMNS = [
    "colmat_sha",
    "cell_id",
    "dtype",
    "k",
    "n",
    "sbatch_job_id",
    "host",
    "nproc",
    "threads",
    "mhz_min",
    "mhz_median",
    "mhz_max",
    "freq_source",
    "active_samples",
    "idle_samples",
    "freq_guard",
    "status",
    "rows",
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--pin", required=True)
    ap.add_argument("--pr-url", default="")
    args = ap.parse_args()

    results_dir = pathlib.Path(args.results_dir)
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    all_rows: list[dict[str, str]] = []
    cell_rows: list[dict[str, str]] = []
    for path in sorted(results_dir.glob("*.tsv")):
        if not CELL_FILE.match(path.name):
            continue
        with path.open(newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh, delimiter="\t"))
        if not rows:
            raise SystemExit(f"empty cell file {path}")
        for r in rows:
            if r["colmat_sha"] != args.pin:
                raise SystemExit(f"{path}: pin {r['colmat_sha']} != {args.pin}")
        all_rows.extend(rows)
        first = rows[0]
        cell_rows.append(
            {
                "colmat_sha": first["colmat_sha"],
                "cell_id": first["cell_id"],
                "dtype": first["dtype"],
                "k": first["k"],
                "n": first["n"],
                "sbatch_job_id": first["sbatch_job_id"],
                "host": first["host"],
                "nproc": first["nproc"],
                "threads": first["threads"],
                "mhz_min": first["mhz_min"],
                "mhz_median": first["mhz_median"],
                "mhz_max": first["mhz_max"],
                "freq_source": first["freq_source"],
                "active_samples": first["active_samples"],
                "idle_samples": first["idle_samples"],
                "freq_guard": first["freq_guard"],
                "status": "ok" if all(r["status"] == "ok" for r in rows) else "fail",
                "rows": str(len(rows)),
            }
        )

    # Validate that the accepted set is the complete declared grid and settings,
    # not a partial/stale subset that would make the draft claim more than it has.
    expected_cells = {(d, k, n) for d in ("f64", "c64") for k in (2, 3, 4) for n in (2, 3, 4)}
    seen_cells: dict[tuple[str, int, int], dict[str, dict[str, str]]] = {}
    for r in all_rows:
        key = (r["dtype"], int(r["k"]), int(r["n"]))
        seen_cells.setdefault(key, {})[int(r["m"])] = r
    if set(seen_cells) != expected_cells:
        raise SystemExit(
            f"incomplete cell set: missing={sorted(expected_cells - set(seen_cells))} "
            f"extra={sorted(set(seen_cells) - expected_cells)}"
        )
    if len(all_rows) != len(expected_cells) * len(EXPECTED_M):
        raise SystemExit(f"expected {len(expected_cells) * len(EXPECTED_M)} rows, got {len(all_rows)}")
    for key, by_m in seen_cells.items():
        if sorted(by_m) != sorted(EXPECTED_M):
            raise SystemExit(f"cell {key}: m grid mismatch; expected {EXPECTED_M}, got {sorted(by_m)}")
        for m, r in by_m.items():
            if r["verify_ok"] != "True" or r["status"] != "ok" or r["freq_guard"] != "PASS":
                raise SystemExit(f"cell {key} m={m}: not accepted (verify={r['verify_ok']} status={r['status']} guard={r['freq_guard']})")
    for c in cell_rows:
        meta_path = results_dir / f"{c['cell_id']}.meta.json"
        if not meta_path.is_file():
            raise SystemExit(f"missing meta for {c['cell_id']}: {meta_path}")
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if meta.get("colmat_sha") != args.pin:
            raise SystemExit(f"{meta_path}: pin mismatch")
        if meta.get("cell_id") != c["cell_id"] or meta.get("dtype") != c["dtype"] \
                or int(meta.get("k", -1)) != int(c["k"]) or int(meta.get("n", -1)) != int(c["n"]):
            raise SystemExit(f"{meta_path}: cell identity mismatch")
        if meta.get("loops") != EXPECTED_LOOPS or meta.get("min_loop_ms") != EXPECTED_MIN_LOOP_MS \
                or meta.get("prime_ms") != EXPECTED_PRIME_MS:
            raise SystemExit(
                f"{meta_path}: timing settings mismatch (loops={meta.get('loops')} "
                f"min_loop_ms={meta.get('min_loop_ms')} prime_ms={meta.get('prime_ms')})"
            )
        if meta.get("freq_guard") != "PASS":
            raise SystemExit(f"{meta_path}: freq_guard={meta.get('freq_guard')}")

    def row_key(r: dict[str, str]):
        return (DTYPE_ORDER[r["dtype"]], int(r["k"]), int(r["n"]), int(r["m"]))

    all_rows.sort(key=row_key)
    cell_rows.sort(key=lambda r: (DTYPE_ORDER[r["dtype"]], int(r["k"]), int(r["n"])))

    with (out_dir / "rows.tsv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FINAL_COLUMNS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(all_rows)
    with (out_dir / "cells.tsv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=CELL_COLUMNS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(cell_rows)

    # Draft comment for colmat-rs#438 (never posted by this repo).
    by_key = {(r["dtype"], int(r["k"]), int(r["n"]), int(r["m"])): r for r in all_rows}
    lines = []
    lines.append(args.pin)
    lines.append("")
    lines.append("> **PIN WARNING:** A row at colmat-rs#472 / 67eb1322 measures the bisected regression, not the gate.")
    lines.append("")
    lines.append("## DRAFT comment for colmat-rs#438 (x86-64 certified timing set)")
    lines.append("")
    lines.append(f"- colmat-rs pin: `{args.pin}` (contains #478 `8b04bff6`, #483 `11cdddaf`, #482 `d2053f32`)")
    if args.pr_url:
        lines.append(f"- Full rows, per-cell job ids and README: {args.pr_url}")
    else:
        lines.append("- Full rows, per-cell job ids and README: tensor4all/colmat-benchmark branch `bench/p281.2-438-x86-certified` (`data/probes/p281.2-colmat438/`)")
    lines.append("- Host: evo2 (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 logical CPUs, SMT off, boost=0, governor=performance, scaling_max_freq=3000000 kHz), x86-64 AVX-512.")
    lines.append("- Method: `nano_gemm::planless` and the general kernel (`private_gemm_x86::gemm`, runtime AVX-512) timed separately on the same column-major operands, 1 thread, 250 ms time-based priming per arm before best-of-9 timed loops, ns/row (`ns/call / m`). One cell = one `sbatch --exclusive` perf job; measured CPU 0, observer 8-15; in-cell MHz from `FreqSampler` (scaling_cur_freq fallback, idle 2,000,000 kHz samples excluded); idle gates before/after measurement and staged results published only after post checks.")
    lines.append("- Grid: `k, n in 2..=4`, `m in {64, 128, 256, 257, 341, 342, 455, 456, 512, 513, 682, 683, 1024, 1025, 1638, 4096}`, `f64` and `c64`.")
    lines.append("")
    lines.append("### Gate-boundary cells (both sides of `m*n*k <= 16^3`)")
    lines.append("")
    lines.append("| colmat_sha | dtype | k | n | m below | nano ns/row below | general ns/row below | m above | nano ns/row above | general ns/row above | nano/general above |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for dtype in ("f64", "c64"):
        for k in (2, 3, 4):
            for n in (2, 3, 4):
                below = 4096 // (k * n)
                above = below + 1
                rb = by_key[(dtype, k, n, below)]
                ra = by_key[(dtype, k, n, above)]
                lines.append(
                    f"| `{args.pin}` | `{dtype}` | {k} | {n} | {below} | {float(rb['nano_ns_per_row']):.3f} | "
                    f"{float(rb['general_ns_per_row']):.3f} | {above} | {float(ra['nano_ns_per_row']):.3f} | "
                    f"{float(ra['general_ns_per_row']):.3f} | {float(ra['nano_over_general']):.3f} |"
                )
    lines.append("")
    lines.append("### Per-cell job ids and frequency guard")
    lines.append("")
    lines.append("| colmat_sha | cell | sbatch job | host | nproc | threads | MHz min / median / max | freq source | active / idle samples | guard |")
    lines.append("|---|---|---:|---|---:|---:|---|---|---:|---|")
    for c in cell_rows:
        lines.append(
            f"| `{c['colmat_sha']}` | `{c['cell_id']}` | `{c['sbatch_job_id']}` | `{c['host']}` | {c['nproc']} | {c['threads']} | "
            f"{c['mhz_min']} / {c['mhz_median']} / {c['mhz_max']} | `{c['freq_source']}` | "
            f"{c['active_samples']} / {c['idle_samples']} | `{c['freq_guard']}` |"
        )
    lines.append("")
    lines.append("<details><summary>Full rows (all m, both kernels)</summary>")
    lines.append("")
    lines.append("| colmat_sha | dtype | m | k | n | volume | gate | nano ns/row | general ns/row | nano/general | job | MHz median | guard |")
    lines.append("|---|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---|")
    for r in all_rows:
        lines.append(
            f"| `{r['colmat_sha']}` | `{r['dtype']}` | {r['m']} | {r['k']} | {r['n']} | {r['volume']} | `{r['volume_gate']}` | "
            f"{float(r['nano_ns_per_row']):.4f} | {float(r['general_ns_per_row']):.4f} | "
            f"{float(r['nano_over_general']):.3f} | `{r['sbatch_job_id']}` | {r['mhz_median']} | `{r['freq_guard']}` |"
        )
    lines.append("")
    lines.append("</details>")
    lines.append("")
    (out_dir / "draft-comment.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"merged {len(cell_rows)} cells, {len(all_rows)} rows into {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

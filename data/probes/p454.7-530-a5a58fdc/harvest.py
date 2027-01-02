#!/usr/bin/env python3
"""Harvest and summarize keyaki BEFORE vs AFTER results for colmat-rs#530."""

import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path


def quantile(xs: list[float], q: float) -> float:
    s = sorted(xs)
    pos = (len(s) - 1) * q
    lo = int(pos)
    hi = min(lo + 1, len(s) - 1)
    frac = pos - lo
    return s[lo] * (1.0 - frac) + s[hi] * frac


def main() -> None:
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    res_dir = base / "results"
    prov_path = res_dir / "provenance.json"
    raw_path = res_dir / "raw_rows.jsonl"

    if not raw_path.exists():
        print(f"ERROR: {raw_path} not found", file=sys.stderr)
        sys.exit(2)

    prov = json.loads(prov_path.read_text()) if prov_path.exists() else {}
    rows = [json.loads(line) for line in raw_path.read_text().splitlines() if line.strip()]

    grouped: dict[tuple[str, str, int, int], dict[str, list[dict]]] = defaultdict(lambda: {"before": [], "after": []})
    for r in rows:
        key = (r["op"], r["dtype"], int(r["n"]), int(r["threads"]))
        grouped[key][r["rev"]].append(r)

    print(f"# colmat-rs#530 keyaki harvest ({base.name})")
    print()
    print(f"- BEFORE: `{prov.get('before_sha', '?')}`")
    print(f"- AFTER:  `{prov.get('after_sha', '?')}`")
    print(f"- Host: `{prov.get('hostname', '?')}` | Slurm job: `{prov.get('slurm_job_id', '?')}` | rustc: `{prov.get('rustc', '?')}`")
    print(f"- Power: boost=`{prov.get('boost', '?')}`, governor=`{prov.get('governor', '?')}`, freq=`{prov.get('freq_mhz', {})}`")
    print(f"- Raw records: {len(rows)} ({len(grouped)} unique (op, dtype, n, T) pairs)")
    print()

    header = (
        "| op | dtype | n | T | before med (µs) | after med (µs) | after/before | delta % | "
        "before n_rep | after n_rep | before max res | after max res | before aux res | after aux res | CPUs |"
    )
    sep = "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |"
    print(header)
    print(sep)

    summary_rows = []
    op_order = {"tridiag": 0, "eigh_vals": 1, "eigh_full": 2}
    dtype_order = {"f64": 0, "c64": 1}

    for key in sorted(grouped.keys(), key=lambda k: (op_order.get(k[0], 9), dtype_order.get(k[1], 9), k[2], k[3])):
        op, dtype, n, threads = key
        b_recs = grouped[key]["before"]
        a_recs = grouped[key]["after"]
        b_samples = [x for r in b_recs for x in r["samples_us"]]
        a_samples = [x for r in a_recs for x in r["samples_us"]]
        b_med = statistics.median(b_samples) if b_samples else float("nan")
        a_med = statistics.median(a_samples) if a_samples else float("nan")
        ratio = a_med / b_med if b_med > 0 else float("nan")
        delta_pct = (ratio - 1.0) * 100.0
        b_res = max((r["residual"] for r in b_recs), default=float("nan"))
        a_res = max((r["residual"] for r in a_recs), default=float("nan"))
        b_aux = max((r["residual_aux"] for r in b_recs), default=float("nan"))
        a_aux = max((r["residual_aux"] for r in a_recs), default=float("nan"))
        cpus = sorted({r["cpus_allowed"] for r in b_recs + a_recs})
        cpus_str = ",".join(cpus)

        print(
            f"| {op} | {dtype} | {n} | {threads} | {b_med:.1f} | {a_med:.1f} | {ratio:.4f}x | {delta_pct:+.2f}% | "
            f"{len(b_samples)} | {len(a_samples)} | {b_res:.3e} | {a_res:.3e} | {b_aux:.3e} | {a_aux:.3e} | {cpus_str} |"
        )
        summary_rows.append(
            {
                "op": op,
                "dtype": dtype,
                "n": n,
                "threads": threads,
                "before_median_us": round(b_med, 3),
                "after_median_us": round(a_med, 3),
                "before_iqr_us": round(quantile(b_samples, 0.75) - quantile(b_samples, 0.25), 3) if b_samples else None,
                "after_iqr_us": round(quantile(a_samples, 0.75) - quantile(a_samples, 0.25), 3) if a_samples else None,
                "ratio_after_over_before": round(ratio, 6),
                "delta_pct": round(delta_pct, 3),
                "before_samples": len(b_samples),
                "after_samples": len(a_samples),
                "before_max_residual": b_res,
                "after_max_residual": a_res,
                "before_max_residual_aux": b_aux,
                "after_max_residual_aux": a_aux,
                "cpus_allowed": cpus_str,
            }
        )

    (res_dir / "summary.json").write_text(json.dumps({"provenance": prov, "rows": summary_rows}, indent=2) + "\n")


if __name__ == "__main__":
    main()

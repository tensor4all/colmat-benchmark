#!/usr/bin/env python3
"""driver-bench: the probe prediction and residual of LLT and LU f64 (#272, probe class V).

    python3 driver-bench/predict.py <run dir>

The run directory is one `BENCH_PREDICT=1 driver-bench/run.sh` wrote. Per driver and order, with
each set (`rep`) measuring every input once:

    kernel    = sum over the driver's top-level calls of the run time at the call's shape
    fixed     = sum over those calls of the F2 plan time, one F2 stack check, one driver plan
    predicted = kernel + fixed
    residual  = measured - predicted    (the driver's own time, and the model's error)

Calls a `trsm` or `gemmt` makes itself are inside its run time and are not added again. A cell is
flagged when the range over sets of the measured time and that of the prediction do not overlap
(the `require_non_overlapping_ranges` of `benchmarks/probes/V-driver-validation.yaml`); with fewer
than two sets nothing is judged. Reads the saved data only.
"""
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

F2_ORDERS = (1, 4, 8, 32)
PRIMITIVES = ("potrf_leaf", "lu_leaf", "swap_rows", "trsm", "gemm", "gemmt")
MIN_SETS = 2


def parse_calls(text):
    """`calls.tsv` -> {(driver, n): [(role, call)]}; a call is the key of the kernel records."""
    cells = defaultdict(list)
    for line in text.splitlines():
        cols = line.split("\t")
        if len(cols) != 13:
            raise ValueError(f"calls.tsv: 13 columns expected, got {len(cols)}: {line!r}")
        cells[(cols[0], int(cols[1]))].append((cols[2], " ".join(cols[3:])))
    return cells


def f2_order(call):
    """The largest F2 order that no dimension of the call is below."""
    name, m, n, k, _flag, _rs, _cs, start, end, length = call.split()
    m, n, k, start, end, length = (int(x) for x in (m, n, k, start, end, length))
    dims = {
        "gemm": (m, n, k),
        "gemmt": (n, k),
        "trsm": (n, k),
        "potrf_leaf": (n,),
        "lu_leaf": (m, end - start),
        "swap_rows": (length, n),
    }[name]
    return max((o for o in F2_ORDERS if o <= min(dims)), default=F2_ORDERS[0])


def parse_f2(text):
    """F2 records -> {(primitive, order, part): median ns} for this library's f64 parts."""
    out = {}
    for line in text.splitlines():
        r = json.loads(line)
        if r["library"] == "colmat-next-rs" and r["dtype"] == "f64" and r["part"] in ("plan", "check"):
            out[(r["primitive"], r["n"], r["part"])] = r["median_ns"]
    return out


def predict_set(calls, kernels, f2):
    """One cell and one set: (kernel ns, fixed ns, {primitive: kernel ns})."""
    kernel, fixed = 0.0, f2[("gemm", F2_ORDERS[0], "check")]
    by_primitive = defaultdict(float)
    for role, call in calls:
        name = call.split()[0]
        if role == "driver_plan":
            fixed += kernels[call]
        elif role == "top":
            kernel += kernels[call]
            by_primitive[name] += kernels[call]
            fixed += f2[(name, f2_order(call), "plan")]
        elif role != "nested":
            raise ValueError(f"unknown role {role!r}")
    return kernel, fixed, by_primitive


def judge(measured, predicted):
    """`measured`, `predicted`: one value per set. Returns "yes", "no" or "n/a" (flagged?)."""
    if min(len(measured), len(predicted)) < MIN_SETS:
        return "n/a"
    apart = min(measured) > max(predicted) or max(measured) < min(predicted)
    return "yes" if apart else "no"


def load(run):
    calls = parse_calls((run / "components" / "calls.tsv").read_text())
    samples = defaultdict(list)
    for line in (run / "samples.jsonl").read_text().splitlines():
        r = json.loads(line)
        if r["dtype"] == "f64":
            samples[(r["primitive"], r["n"], r["candidate"], r["rep"])].append(r["ns"])
    sets = {}
    for path in sorted((run / "components").glob("set*.kernels.jsonl")):
        rep = int(path.name[len("set"):].split(".")[0])
        kernels = defaultdict(dict)
        for line in path.read_text().splitlines():
            r = json.loads(line)
            kernels[r["driver"]][r["call"]] = r["ns"]
        f2 = parse_f2((run / "components" / f"set{rep}.f2.jsonl").read_text())
        sets[rep] = (kernels, f2)
    return calls, samples, sets


def table(run):
    calls, samples, sets = load(Path(run))
    med = statistics.median
    main = [
        "| driver | n | measured ns | kernel ns | fixed ns | predicted ns | residual ns | residual / measured "
        "| flagged | colmat-rs ns | next − rs ns |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|",
    ]
    parts = ["| driver | n | " + " | ".join(PRIMITIVES) + " |", "|---|---:|" + "---:|" * len(PRIMITIVES)]
    for (driver, n), cell in sorted(calls.items()):
        measured, predicted, kernel, fixed, other = [], [], [], [], []
        split = defaultdict(list)
        for rep, (kernels, f2) in sorted(sets.items()):
            ns = samples.get((driver, n, "colmat-next", rep))
            if not ns:
                continue
            k, f, by = predict_set(cell, kernels[driver], f2)
            measured.append(med(ns))
            kernel.append(k)
            fixed.append(f)
            predicted.append(k + f)
            for p in PRIMITIVES:
                split[p].append(by.get(p, 0.0))
            rs = samples.get((driver, n, "colmat-rs", rep))
            if rs:
                other.append(med(rs))
        if not measured:
            continue
        m, p = med(measured), med(predicted)
        r = med([a - b for a, b in zip(measured, predicted)])
        rs = f"{med(other):.0f}" if other else "-"
        gap = f"{m - med(other):.0f}" if other else "-"
        main.append(
            f"| {driver} | {n} | {m:.0f} | {med(kernel):.0f} | {med(fixed):.0f} | {p:.0f} | {r:.0f} "
            f"| {r / m:+.0%} | {judge(measured, predicted)} | {rs} | {gap} |"
        )
        parts.append(f"| {driver} | {n} | " + " | ".join(f"{med(split[q]):.0f}" for q in PRIMITIVES) + " |")
    head = f"Probe prediction, f64, one thread, {len(sets)} set(s). Medians over sets."
    return "\n".join([head, "", *main, "", "Kernel time by primitive, ns:", "", *parts])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(table(sys.argv[1]))

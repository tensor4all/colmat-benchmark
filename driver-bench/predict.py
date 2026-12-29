#!/usr/bin/env python3
"""driver-bench: the probe prediction and residual of LLT and LU f64 (#272, probe class V).

    python3 driver-bench/predict.py <run dir>

The run directory is one `BENCH_PREDICT=1 driver-bench/run.sh` wrote. Per driver and order, with
each set (`rep`) measuring every input once:

    kernel    = sum over the driver's top-level calls of the run time at the call's shape
    fixed     = sum over those calls of the F2 plan time, one stack check, one driver plan
    predicted = kernel + fixed
    residual  = measured - predicted    (the driver's own time, and the model's error)

That is the first rule, `RULE` below. A run with `components/set*.own.jsonl` has the second one,
`OWN_RULE`, beside it, and its table shows the residual of both:

    kernel    = the same sum, with the operands and pivots where and as the driver has them
    own       = calls x the driver's own time per call, measured at `OWN_RULE["orders"]` only
    predicted = kernel + own            (`own` replaces `fixed`: both hold the plans)

Both are provisional, pending #272, and README.md says what they assume. F2 has no stack check of
its own for the driver: the "one stack check" is the `check` part of `gemm` at order 1, standing in
for it.

Calls a `trsm` or `gemmt` makes itself are inside its run time and are not added again. A cell is
flagged when the [min, max] of the per-set medians of the measured time (not of the individual
repeats) and the [min, max] of the per-set predictions do not overlap (`set_statistic: median` and
`require_non_overlapping_ranges` of `benchmarks/probes/V-driver-validation.yaml`); with fewer than
two sets nothing is judged. Reads the saved data only.
"""
import gzip
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

F2_ORDERS = (1, 4, 8, 32)
PRIMITIVES = ("potrf_leaf", "lu_leaf", "swap_rows", "trsm", "gemm", "gemmt")
MIN_SETS = 2

# THE SWITCH: the combination rule, PROVISIONAL pending #272 (README.md, "provisional rule").
RULE = {
    # only the outermost call is counted, never the calls a `trsm` / `gemmt` makes inside its run
    "counted_role": "top",
    # the F2 parts paid per call; the order-1 `run` is left out (the kernel time holds it)
    "per_call_parts": ("plan",),
    # paid once per factorization: (primitive, order, part) of F2. `gemm`'s order-1 `check` stands in
    # for the driver's stack check
    "per_factorization": ("gemm", 1, "check"),
}

# The second rule, for runs that hold the driver's own time (`probe_v_split --own`)
OWN_RULE = {
    # the orders the time per call is taken from, per driver; every other order checks it
    "orders": (16, 24, 32, 48),
    # the field of the kernel records: operands in one matrix, `swap_rows` on the driver's pivots
    "kernel": "in_place",
}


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
        if r["library"] == "colmat-next-rs" and r["dtype"] == "f64":
            out[(r["primitive"], r["n"], r["part"])] = r["median_ns"]
    return out


def per_call_cost(call, f2):
    name = call.split()[0]
    return sum(f2[(name, f2_order(call), part)] for part in RULE["per_call_parts"])


def predict_set(calls, kernels, f2):
    """One cell and one set: (kernel ns, fixed ns, {primitive: kernel ns}).

    The combination rule is `RULE`."""
    kernel, fixed = 0.0, f2[RULE["per_factorization"]]
    by_primitive = defaultdict(float)
    for role, call in calls:
        if role not in ("driver_plan", "top", "nested"):
            raise ValueError(f"unknown role {role!r}")
        if role == "driver_plan":
            fixed += kernels[call]
        elif role == RULE["counted_role"]:
            name = call.split()[0]
            kernel += kernels[call]
            by_primitive[name] += kernels[call]
            fixed += per_call_cost(call, f2)
    return kernel, fixed, by_primitive


def parse_own(text):
    """`probe_v_split --own` records -> {(driver, n): (calls, own ns)}: the driver less the replay
    of its calls, plus what the replay costs by itself (the kernels in place are timed without it)."""
    out = {}
    for line in text.splitlines():
        r = json.loads(line)
        out[(r["driver"], r["n"])] = (r["calls"], r["whole"] - r["replay"] + r["overhead"])
    return out


def own_per_call(own, driver):
    """The driver's own time per call, ns: the sum over `OWN_RULE["orders"]` over their calls."""
    cells = [own[(driver, n)] for n in OWN_RULE["orders"]]
    return sum(ns for _, ns in cells) / sum(count for count, _ in cells)


def predict_set_own(driver, calls, in_place, own):
    """One cell and one set by `OWN_RULE`: (kernel ns, own ns, {primitive: kernel ns})."""
    by_primitive = defaultdict(float)
    top = [call for role, call in calls if role == RULE["counted_role"]]
    for call in top:
        by_primitive[call.split()[0]] += in_place[call]
    return sum(by_primitive.values()), len(top) * own_per_call(own, driver), by_primitive


def count_table(calls):
    """Calls per primitive: outermost, and in brackets those nested in a `trsm` / `gemmt`."""
    lines = ["| driver | n | " + " | ".join(PRIMITIVES) + " |", "|---|---:|" + "---:|" * len(PRIMITIVES)]
    for (driver, n), cell in sorted(calls.items()):
        cols = []
        for p in PRIMITIVES:
            top, nested = (
                sum(1 for role, c in cell if role == want and c.split()[0] == p) for want in ("top", "nested")
            )
            cols.append(f"{top} (+{nested})" if nested else str(top))
        lines.append(f"| {driver} | {n} | " + " | ".join(cols) + " |")
    return lines


def f2_table(f2s):
    """F2 parts per primitive and order, the median over sets."""
    parts = ("plan", "scratch", "check", "run")
    lines = ["| primitive | order | " + " | ".join(parts) + " |", "|---|---:|" + "---:|" * len(parts)]
    for p in PRIMITIVES:
        for o in F2_ORDERS:
            cols = []
            for part in parts:
                xs = [f2[(p, o, part)] for f2 in f2s if (p, o, part) in f2]
                cols.append(f"{statistics.median(xs):.1f}" if xs else "not obtained")
            lines.append(f"| {p} | {o} | " + " | ".join(cols) + " |")
    return lines


def judge(measured, predicted):
    """`measured`, `predicted`: one value per set. Returns "yes", "no" or "n/a" (flagged?)."""
    if min(len(measured), len(predicted)) < MIN_SETS:
        return "n/a"
    apart = min(measured) > max(predicted) or max(measured) < min(predicted)
    return "yes" if apart else "no"


def percent(ratio):
    """A signed whole percentage; a ratio that rounds to zero is `0%`, with no sign."""
    text = f"{ratio:+.0%}"
    return "0%" if text[1:] == "0%" else text


def rule_line():
    primitive, order, part = RULE["per_factorization"]
    return (
        f"Combination rule PROVISIONAL, pending #272: kernel run of the `{RULE['counted_role']}` calls + F2 "
        f"{' + '.join(f'`{x}`' for x in RULE['per_call_parts'])} per call + `{primitive}` order-{order} `{part}` "
        "once (standing in for the stack check) + driver plan."
    )


def own_rule_line():
    orders = ", ".join(str(n) for n in OWN_RULE["orders"])
    return (
        f"Second rule PROVISIONAL, pending #272: kernel run of the `{RULE['counted_role']}` calls with the operands "
        "in one matrix and the driver's pivots + calls x the driver's own time per call, which replaces the "
        f"fixed cost. The time per call is taken from n = {orders} (\"used\" below); the other orders check it."
    )


def read_samples(run):
    """`samples.jsonl` of a run directory, or the `.gz` a committed run keeps."""
    path = run / "samples.jsonl"
    if path.exists():
        return path.read_text()
    return gzip.decompress((run / "samples.jsonl.gz").read_bytes()).decode()


def load(run):
    calls = parse_calls((run / "components" / "calls.tsv").read_text())
    samples = defaultdict(list)
    revisions = {}
    for line in read_samples(run).splitlines():
        r = json.loads(line)
        revisions.update(r["revisions"])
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
    return calls, samples, sets, revisions


def load_own(run, sets):
    """{set: ({driver: {call: ns in place}}, {(driver, n): (calls, own ns)})}, or None for a run
    of the first rule only. All sets have the records, or none has."""
    paths = {rep: run / "components" / f"set{rep}.own.jsonl" for rep in sets}
    have = [rep for rep, path in paths.items() if path.exists()]
    if not have:
        return None
    if len(have) != len(sets):
        raise ValueError(f"{run}: own-time records for sets {have} of {sorted(sets)}")
    out = {}
    for rep, path in paths.items():
        in_place = defaultdict(dict)
        for line in (run / "components" / f"set{rep}.kernels.jsonl").read_text().splitlines():
            r = json.loads(line)
            if OWN_RULE["kernel"] in r:
                in_place[r["driver"]][r["call"]] = r[OWN_RULE["kernel"]]
        out[rep] = (in_place, parse_own(path.read_text()))
    return out


def reference_line(run):
    path = Path(run) / "manifest.reference.json"
    if path.exists():
        note = json.loads(path.read_text())
        return f"**{note['label']}** (all rows below): {note['reason']}"
    return None


def revision_column(lines, rev):
    return ["| revision " + lines[0], "|---" + lines[1]] + [f"| `{rev}` " + line for line in lines[2:]]


def own_tables(calls, samples, sets, owns, revisions):
    """The second rule: both residuals per cell, its kernel time by primitive, and the own time
    per order against the term."""
    med = statistics.median
    rev, comparison = revisions["colmat-next"], revisions.get("colmat-rs", "-")
    main = [
        "| driver | n | measured ns | first kernel ns | fixed ns | first residual ns | kernel ns | own ns "
        "| predicted ns | residual ns | residual / measured | flagged | colmat-rs revision | next − rs ns |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---:|",
    ]
    parts = ["| driver | n | " + " | ".join(PRIMITIVES) + " |", "|---|---:|" + "---:|" * len(PRIMITIVES)]
    check = [
        "| driver | n | calls | own ns, measured | own ns, term | term − measured ns | order |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for (driver, n), cell in sorted(calls.items()):
        rows, split = [], defaultdict(list)
        for rep, (kernels, f2) in sorted(sets.items()):
            ns = samples.get((driver, n, "colmat-next", rep))
            if not ns:
                continue
            in_place, own = owns[rep]
            k1, fixed, _ = predict_set(cell, kernels[driver], f2)
            k2, term, by = predict_set_own(driver, cell, in_place[driver], own)
            rs = samples.get((driver, n, "colmat-rs", rep))
            m = med(ns)
            rows.append(
                {"measured": m, "k1": k1, "fixed": fixed, "r1": m - k1 - fixed, "k2": k2, "term": term,
                 "predicted": k2 + term, "r2": m - k2 - term, "own": own[(driver, n)][1],
                 "gap": m - med(rs) if rs else None}
            )
            for p in PRIMITIVES:
                split[p].append(by.get(p, 0.0))
        if not rows:
            continue
        col = {key: [row[key] for row in rows] for key in rows[0]}
        m, r = med(col["measured"]), med(col["r2"])
        gap = "-" if None in col["gap"] else f"{med(col['gap']):.0f}"
        cols = [f"{med(col[key]):.0f}" for key in ("measured", "k1", "fixed", "r1", "k2", "term", "predicted", "r2")]
        main.append(
            f"| {driver} | {n} | " + " | ".join(cols) + f" | {percent(r / m)} "
            f"| {judge(col['measured'], col['predicted'])} | `{comparison}` | {gap} |"
        )
        parts.append(f"| {driver} | {n} | " + " | ".join(f"{med(split[q]):.0f}" for q in PRIMITIVES) + " |")
        off = med([a - b for a, b in zip(col["term"], col["own"])])
        count = sum(role == RULE["counted_role"] for role, _ in cell)
        check.append(
            f"| {driver} | {n} | {count} | {med(col['own']):.0f} | {med(col['term']):.0f} | {off:.0f} "
            f"| {'used' if n in OWN_RULE['orders'] else 'check'} |"
        )
    rates = ", ".join(
        f"{d} {med([own_per_call(own, d) for _, own in owns.values()]):.1f}" for d in sorted({d for d, _ in calls})
    )
    return "\n".join(
        [own_rule_line(), "", *revision_column(main, rev), "", "Kernel time by primitive, second rule, ns:", ""]
        + revision_column(parts, rev)
        + ["", f"The driver's own time (driver less replay, plus the replay's overhead). Term per call, ns: {rates}.", ""]
        + revision_column(check, rev)
    )


def table(run):
    calls, samples, sets, revisions = load(Path(run))
    owns = load_own(Path(run), sets)
    rev = revisions["colmat-next"]
    comparison = revisions.get("colmat-rs", "-")
    med = statistics.median
    main = [
        "| driver | n | measured ns | kernel ns | fixed ns | predicted ns | residual ns | residual / measured "
        "| flagged | colmat-rs revision | colmat-rs ns | next − rs ns |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|---|---:|---:|",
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
            f"| {percent(r / m)} | {judge(measured, predicted)} | `{comparison}` | {rs} | {gap} |"
        )
        parts.append(f"| {driver} | {n} | " + " | ".join(f"{med(split[q]):.0f}" for q in PRIMITIVES) + " |")
    head = [f"{name} revision: {rev}" for name, rev in sorted(revisions.items(), key=lambda kv: kv[0] != "colmat-next")]
    head += ["", f"Probe prediction, f64, one thread, {len(sets)} set(s). Medians over sets.", rule_line()]
    return "\n".join(
        [*head, "", *revision_column(main, rev), "", "Kernel time by primitive, ns:", ""]
        + revision_column(parts, rev)
        + ["", "Calls per factorization, outermost (+nested); shapes are in `components/calls.tsv`:", ""]
        + revision_column(count_table(calls), rev)
        + ["", "F2 per-call parts, ns:", ""]
        + revision_column(f2_table([f2 for _, f2 in sets.values()]), rev)
        + (["", own_tables(calls, samples, sets, owns, revisions)] if owns else [])
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if note := reference_line(sys.argv[1]):
        print(note, end="\n\n")
    print(table(sys.argv[1]))

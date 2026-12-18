#!/usr/bin/env python3
"""Report the placement a finished p269 T1 row actually ran on, read from its own evidence.

The wrapper (`scripts/evo2/p269/t1.sbatch`) writes the row's L3-domain label from this read-back
instead of hard-coding one: the evo2 profile is `placement: allocated`, so the scheduler names the
CPUs of every row and only the affinity the measured process recorded can say which L3 domain(s)
it covered.

Prints one tab-separated line:

  cpus  l3_domains  domain_class  observer_declared  placement  verdict

- `cpus`: the mask the row's `records.jsonl` says the measured process ran on (`placement.cpus`,
  the affinity reported inside that process). `unknown` when the row left no such evidence.
- `l3_domains` / `domain_class`: how many of the host's L3 domains that mask covers (`single-domain`
  = 1, `split-domain` > 1), derived from the sysfs cache topology. Both are `unknown` for a topology gap.
- `observer_declared`: the observer reservation the plan declared for the width (`manifest.json`
  `cpu_sets`), i.e. the CPUs the frequency sampler was told to use - a declaration, not a read-back.
  `none` when the plan declares no observer (16T), `unknown` when it declares nothing at all.
- `placement`: the manifest's placement mode, or "unknown".
- `verdict`: `ok` only when the row's evidence is complete and consistent and its mask misses the
  observer reservation. Otherwise:
  - `unverified`: no records, no `placement.cpus`, or no declared observer to check against;
  - `inconsistent`: the row's records report more than one mask (a row is measured on one set);
  - `topology-gap`: a measured CPU is in no L3 domain of the sysfs tree, so the domain count is
    not a statement about that CPU;
  - `observer-overlap`: the measured mask includes a CPU the observer reservation claims, so the
    frequency sampler sat on a measured CPU and the row's frequency evidence is contaminated.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parents[2]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import cpu_sets  # noqa: E402


def _load_json(path: pathlib.Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


def _load_records(path: pathlib.Path) -> list[dict]:
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def observed_row(run_dir: pathlib.Path, width: int, sysfs_root: pathlib.Path) -> dict[str, str]:
    """Return the row's placement as the evidence reports it, with a verdict on that evidence."""
    records = _load_records(run_dir / "records.jsonl")
    manifest = _load_json(run_dir / "manifest.json")
    width_set = (manifest.get("cpu_sets") or {}).get(str(width)) or {}
    placement = str(manifest.get("placement") or "") or next(
        (str((r.get("placement") or {}).get("mode") or "") for r in records if r.get("placement")), ""
    )

    masks: list[str] = []
    for rec in records:
        spec = (rec.get("placement") or {}).get("cpus")
        if spec:
            masks.append(cpu_sets.fmt_cpu_list(cpu_sets.parse_cpu_list(str(spec))))
    observed = sorted({c for spec in masks for c in cpu_sets.parse_cpu_list(spec)})

    # A declared-but-empty observer (16T) is not an undeclared one: only the latter leaves the row
    # unverified. `observer` is the spec to check against, `observer_declared` what the TSV shows.
    observer = str(width_set["observer"] or "") if "observer" in width_set else None
    observer_declared = "unknown" if observer is None else (observer or "none")

    if not observed or len(masks) != len(records):
        return {
            "cpus": "unknown",
            "l3_domains": "unknown",
            "domain_class": "unverified",
            "observer_declared": observer_declared,
            "placement": placement or "unknown",
            "verdict": "unverified",
        }

    domains = cpu_sets.l3_domains(sysfs_root)
    spanned = [d for d in domains if set(d) & set(observed)]
    mapped = {c for d in domains for c in d}

    if len(set(masks)) > 1:
        verdict = "inconsistent"
    elif set(observed) - mapped:
        verdict = "topology-gap"
    elif observer is None:
        verdict = "unverified"
    elif observer and set(observed) & set(cpu_sets.parse_cpu_list(observer)):
        verdict = "observer-overlap"
    else:
        verdict = "ok"

    domain_class = "single-domain" if len(spanned) == 1 else "split-domain"
    return {
        "cpus": cpu_sets.fmt_cpu_list(observed),
        "l3_domains": "unknown" if verdict == "topology-gap" else str(len(spanned)),
        "domain_class": "unknown" if verdict == "topology-gap" else domain_class,
        "observer_declared": observer_declared,
        "placement": placement or "unknown",
        "verdict": verdict,
    }


FIELDS = ("cpus", "l3_domains", "domain_class", "observer_declared", "placement", "verdict")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run-dir", required=True, help="the p269 row's producer output directory")
    ap.add_argument("--width", required=True, type=int, help="thread width the row was measured at")
    ap.add_argument("--sysfs-root", default="/", help="filesystem root holding sys/devices/system/cpu")
    args = ap.parse_args(argv)

    row = observed_row(pathlib.Path(args.run_dir), args.width, pathlib.Path(args.sysfs_root))
    print("\t".join(row[k] for k in FIELDS))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Probe-owned wrapper around the harness record_run shim for p465.1.

The CPU-affinity check lives upstream in campaign-toolkit (pinned at
764e66540baf6577ccf2da340e620173637961b9), not in this probe. The upstream
`record_run.py` merges the per-invocation verify CSV parts with
`_merge_csv_parts()` but does not move the harness's `<part>.affinity` sidecar
beside the merged verify CSV (the timing path calls `_consolidate_sidecars()`),
while v2 also appends the verify CSV to the timing `cell_csvs` list that
`allocation.judge()` checks. The verify CSV is therefore counted as a cell with
no sidecar: "1 of 4 cells reported no Cpus_allowed_list".

This wrapper keeps the check fully active: it makes every merged CSV (verify and
timing) consolidate its driver-written affinity sidecar beside the merged CSV,
and as a fallback reads the hidden part sidecar if a merged CSV's own sidecar is
absent. A sampled CPU set that differs from the declared one still fails in the
upstream judge; a genuinely absent sidecar is still a problem there (not an
"ok"), and harvest.py records it as `not_sampled` rather than as a match or a
mismatch. No upstream checkout is modified.
"""
import importlib.util
import os
import pathlib
import sys


def install_sidecar_fix():
    from campaign_toolkit import allocation
    from campaign_toolkit import record_run as tk

    if not getattr(tk, "_p465_sidecar_fix", False):
        original_merge = tk._merge_csv_parts

        def merge_with_sidecars(parts, dest, selected):
            ok = original_merge(parts, dest, selected)
            if ok:
                tk._consolidate_sidecars(parts, dest)
            return ok

        tk._merge_csv_parts = merge_with_sidecars
        tk._p465_sidecar_fix = True

    if not getattr(allocation, "_p465_sidecar_fallback", False):
        original_read = allocation.read_sidecar

        def read_sidecar_with_parts(csv_path):
            fields = original_read(csv_path)
            if fields is not None:
                return fields
            path = pathlib.Path(str(csv_path))
            for candidate in sorted(path.parent.glob(f".{path.stem}.part*.csv.affinity")):
                fields = original_read(str(candidate)[:-len(".affinity")])
                if fields is not None:
                    return fields
            return None

        allocation.read_sidecar = read_sidecar_with_parts
        allocation._p465_sidecar_fallback = True


def main():
    install_sidecar_fix()
    H = pathlib.Path(os.environ.get(
        "P465_HARNESS", str(pathlib.Path(__file__).resolve().parent / "harness")))
    spec = importlib.util.spec_from_file_location("record_run_shim", H / "scripts" / "record_run.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["record_run_shim"] = mod
    spec.loader.exec_module(mod)
    return mod.main(sys.argv[1:])


if __name__ == "__main__":
    sys.exit(main())

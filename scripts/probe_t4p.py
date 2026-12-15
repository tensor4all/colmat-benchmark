#!/usr/bin/env python3
"""Producer entrypoint for `T4p-placement-policy` (`benchmarks/probes/T4p-placement-policy.yaml`, #269/#281)."""
from __future__ import annotations

import pathlib
import sys

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_runner  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    try:
        return probe_runner.run_timing_probe("T4p", "probe_t4p", "T4p-placement-policy.yaml", argv)
    except probe_runner.ProbeRunnerError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Producer entrypoint for `B2-stride-sensitivity` (`benchmarks/probes/B2-stride-sensitivity.yaml`, #270/#281)."""
from __future__ import annotations

import pathlib
import sys

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_runner  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    try:
        return probe_runner.run_timing_probe("B2", "probe_b2", "B2-stride-sensitivity.yaml", argv)
    except probe_runner.ProbeRunnerError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

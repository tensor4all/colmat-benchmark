#!/usr/bin/env python3
"""Producer entrypoint for `K2-leaf-kernels` (`benchmarks/probes/K2-leaf-kernels.yaml`, #281)."""
from __future__ import annotations

import pathlib
import sys

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import probe_runner  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    try:
        return probe_runner.run_timing_probe("K2", "probe_k2", "K2-leaf-kernels.yaml", argv)
    except probe_runner.ProbeRunnerError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Shim: the logic lives in campaign_toolkit.report_run.

Kept at this path, with the same CLI, so the campaign's docs, CI and habits do
not change when the shared tooling is updated.
"""
import pathlib
import sys

from campaign_toolkit.report_run import main

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import failed_cells  # noqa: E402

if __name__ == "__main__":
    code = main(root=pathlib.Path(__file__).resolve().parent.parent)
    # #163: the page itself is rendered by the toolkit; name the failed cells next to it, in the log.
    for a in sys.argv[1:]:
        if not a.startswith("-") and pathlib.Path(a).is_dir():
            sys.stdout.write(failed_cells.section(pathlib.Path(a)))
    sys.exit(code)

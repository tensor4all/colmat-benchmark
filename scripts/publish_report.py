#!/usr/bin/env python3
"""Shim: the logic lives in campaign_toolkit.publish_report.

Kept at this path, with the same CLI, so the campaign's docs, CI and habits do
not change when the shared tooling is updated.
"""
import pathlib
import sys

from campaign_toolkit.publish_report import main

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import failed_cells  # noqa: E402


def guarded(argv=None):
    """Publication refuses a run that has a failed cell (#163): marked, never published."""
    for a in (sys.argv[1:] if argv is None else argv):
        if not a.startswith("-") and pathlib.Path(a).is_dir():
            if failed_cells.main(["guard", a]):
                return 1
    return None


if __name__ == "__main__":
    refused = guarded()
    if refused:
        sys.exit(refused)
    sys.exit(main(root=pathlib.Path(__file__).resolve().parent.parent))

#!/usr/bin/env python3
"""Failed cells of a recorded run (#163).

`benchmarks/scripts/pinned.sh` archives a cell whose child exited non-zero as
`<csv>.failed.XXXXXX/` (command.stdout, command.stderr, guard.log, failure.json) beside the
cell's CSV, on the run's shared evidence directory, and exits 76. This lists those archives so the
report can name them, and decides the two bounds the issue asks for:

    failed_cells.py list RUN_DIR      # markdown section naming each failed cell; empty if none
    failed_cells.py guard RUN_DIR     # exit 1 if the run has a failed cell (publication refuses)
    failed_cells.py all-failed RUN_DIR  # exit 1 if no cell of the run succeeded (stop the suite)
"""
import json
import sys
from pathlib import Path


def failed(run_dir: Path) -> list[dict]:
    out = []
    for f in sorted(run_dir.rglob("*.failed.*/failure.json")):
        try:
            rec = json.loads(f.read_text())
        except (OSError, ValueError):
            rec = {"status": "unreadable"}
        rec["archive"] = str(f.parent)
        rec["cell"] = f.parent.name.split(".failed.")[0]
        out.append(rec)
    return out


def succeeded(run_dir: Path) -> list[Path]:
    """Cell CSVs with no failure archive beside them."""
    return [c for c in sorted(run_dir.rglob("*.csv"))
            if ".failed." not in str(c) and ".rejected." not in str(c)
            and not list(c.parent.glob(c.name + ".failed.*"))]


def section(run_dir: Path) -> str:
    bad = failed(run_dir)
    if not bad:
        return ""
    lines = ["## Failed cells", "",
             f"{len(bad)} cell(s) exited non-zero: measured and broke, not 'n/a'. Not retried; archived:", ""]
    for r in bad:
        lines.append(f"- `{r['cell']}`: status {r.get('status')} ({r.get('kind', '?')}"
                     f"{', ' + r['signal_name'] if r.get('signal_name') else ''}); evidence `{r['archive']}`")
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2 or argv[0] not in ("list", "guard", "all-failed"):
        print(__doc__, file=sys.stderr)
        return 2
    run_dir = Path(argv[1])
    if argv[0] == "list":
        sys.stdout.write(section(run_dir))
        return 0
    bad = failed(run_dir)
    if argv[0] == "guard":
        if bad:
            print(f"ERROR: {run_dir} has {len(bad)} failed cell(s); refusing to publish it:", file=sys.stderr)
            for r in bad:
                print(f"  {r['cell']}: status {r.get('status')}, evidence {r['archive']}", file=sys.stderr)
            return 1
        return 0
    if bad and not succeeded(run_dir):
        print(f"ERROR: every cell of {run_dir} failed ({len(bad)}); a build or environment problem, stop.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

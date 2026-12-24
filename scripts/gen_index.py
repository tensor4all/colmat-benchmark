#!/usr/bin/env python3
"""Shim: the logic lives in campaign_toolkit.gen_index.

Kept at this path, with the same CLI, so the campaign's docs, CI and habits do
not change when the shared tooling is updated.

Two campaign-local rules are applied here, both of them to the generated text, because the tooling
is pinned by revision in `requirements.txt` and a package fix could not be pinned without merging it
first.

* **A page below the frozen timing settings is `sub-frozen`** (#151). The recorder
  (`scripts/record_run.py`) only records one when the operator passes `--allow-sub-frozen`; its row
  says `sub-frozen`, so a reader greps one word for "these numbers are not comparable with the rest
  of the table" instead of reading a sentence. The toolkit marks the same pages "not comparable
  with the timing baseline"; the rename is the campaign's wording.
* **A cell whose pages were compiled for different compiler targets says which** (#153). One
  `-C target-cpu` is one kernel -- `znver5` turns the same `mul_add` into `zmm` code with six
  accumulators where the toolchain's baseline writes YMM with 129 stack accesses -- so two pages of
  one cell built for different targets are not two measurements of one library. The target comes
  from the build's own record (`build-info.json` -> `pin.BUILD_TARGET_CPU`/`BUILD_TARGET_FEATURES`,
  written by `scripts/build_for_faer_rev.sh`), never from the reader's guess; a page recorded
  before that record existed says `unrecorded` rather than inheriting a neighbour's target.
"""
import argparse
import csv
import json
from collections import Counter
import pathlib
import sys

from campaign_toolkit import gen_index as toolkit

#: The toolkit's mark for a page below the frozen timing settings, and this campaign's name for it.
TOOLKIT_MARK = "**not comparable with the timing baseline**"
MARK = "**sub-frozen**"

#: The toolkit's own entry points, captured before `main` replaces them with the wrappers below.
_toolkit_collect, _toolkit_row = toolkit.collect, toolkit._row
_toolkit_render, _toolkit_render_history = toolkit.render, toolkit.render_history


def read_target(run_dir):
    """`(target_cpu, target_features)` the run's build recorded (#153), or `(None, None)`.

    The build writes them into the pin file it emits, which the recorder copies verbatim into
    `build-info.json`, so this is the build's own statement and not an inference. A run recorded
    before the target was recorded says nothing, and is marked as saying nothing.
    """
    try:
        info = json.loads((pathlib.Path(run_dir) / "build-info.json").read_text())
    except (OSError, ValueError):
        return None, None
    pin = info.get("pin") or {}
    return pin.get("BUILD_TARGET_CPU"), pin.get("BUILD_TARGET_FEATURES")


def target_note(page, others):
    """The mark `page` carries when it disagrees with `others` about the compiler target, else ''.

    `annotate` passes a page's chronological neighbours in its cell (the immediately preceding and
    following pages in `sort_key` order), so only the two pages across a target transition carry
    the mark -- later pages that stay on the same target stay quiet. When one side of a transition
    predates the target record, it is marked `unrecorded` rather than assumed to share its
    neighbour's target.
    """
    keys = {(p.get("target_cpu"), p.get("target_features")) for p in others}
    if keys <= {(page.get("target_cpu"), page.get("target_features"))}:
        return ""
    cpu, features = page.get("target_cpu"), page.get("target_features")
    if not cpu:
        return "**target: unrecorded** (this page's build predates the target record)"
    named = f"`{cpu}`" + (f" with `{features}`" if features and features != "default" else "")
    return f"**target: {named}**"


def annotate(pages):
    """Give every page its build's target, and mark consecutive pages where a cell's target changes (#153)."""
    cells = {}
    for page in pages:
        page["target_cpu"], page["target_features"] = read_target(page["run_dir"])
        key = (page["suite"], page["profile"], page["vendor"])
        cells.setdefault(key, []).append(page)
    for cell in cells.values():
        ordered = sorted(
            cell,
            key=lambda p: p.get("sort_key") or (p.get("timestamp") or p.get("date") or "", p.get("page") or ""),
        )
        for index, page in enumerate(ordered):
            neighbours = [ordered[j] for j in (index - 1, index + 1) if 0 <= j < len(ordered)]
            page["target_note"] = target_note(page, neighbours)


def sub_frozen(text, pages):
    """`text` with the toolkit's timing-baseline mark renamed to `sub-frozen`, where there is one.

    `pages` is the set of pages rendered into `text` (so `INDEX.md` and `HISTORY.md` are judged
    independently). Loud, never silent, when the wording moves: a rendered page below the frozen
    settings that is not visibly marked any more is the failure #151 is about, so an index that
    cannot mark it fails instead of printing.
    """
    below = [p for p in pages if p and p.get("below_baseline")]
    if not below:
        return text
    # Count only table rows (lines starting with `|`), not the legend sentence below the table,
    # which carries the same mark and would otherwise mask one missing row mark.
    row_marks = sum(1 for line in text.splitlines()
                    if line.startswith("|") and TOOLKIT_MARK in line)
    if row_marks < len(below):
        raise SystemExit(
            f"ERROR: {len(below)} rendered page(s) were recorded below the campaign's frozen timing "
            f"settings, but the generated document's table rows carry only {row_marks} "
            f"`{TOOLKIT_MARK}` mark(s) to rename to `{MARK}`: campaign_toolkit.gen_index changed "
            f"its wording, so scripts/gen_index.py has to follow (colmat-benchmark#151). Nothing "
            f"was written.")
    return text.replace(TOOLKIT_MARK, MARK)


TARGET_NOTE = [
    "A `status` marked **target: ...** names the `-C target-cpu` the page's binary was compiled",
    "for (colmat-benchmark#153). It appears on the pages where a cell's compiler target changes",
    "from an adjacent page, because two pages of one cell built for different targets are two",
    "kernels of one library: compare them with each other, not across the mark. `unrecorded` is a",
    "page recorded before the build recorded its target; it is not assumed to have been built",
    "like its neighbour.",
]


def _row(page, dual, profile_mark=""):
    """One table row: the toolkit's, with the cell's target mark in the status cell (#153)."""
    note = page.get("target_note")
    if note:
        page = dict(page, status=f"{page['status']}; {note}")
    return _toolkit_row(page, dual, profile_mark)


def tuning_evidence():
    root = toolkit.descriptor.current().root
    rows = []
    for path in sorted(root.glob('data/tuning/*/*/cells.csv'), reverse=True):
        with path.open(newline='', encoding='utf-8') as stream:
            reader = csv.DictReader(stream)
            if 'verdict' not in (reader.fieldnames or ()):
                continue  # historical records predate the explicit vocabulary
            counts = Counter(row['verdict'] for row in reader)
        report = path.with_name('REPORT.md').relative_to(root)
        rows.append(f'| {path.parent.name} | [{path.parent.parent.name}](../{report}) | '
                    f'{counts["PASS"]} | {counts["FAIL"]} | {counts["no_mhz"]} |')
    if not rows:
        return ''
    return '\n'.join(['', '## Tuning evidence', '',
                      'Tuning verdicts do not establish publication coverage or pin freshness.', '',
                      '| Evidence date | Tuning record | PASS | FAIL | no_mhz |',
                      '|---|---|---:|---:|---:|', *rows, ''])


def probe_archives(root=None):
    """Map `(suite, profile)` -> list of `(label, rel_href)` for archived probes with a README."""
    root = pathlib.Path(root) if root is not None else toolkit.descriptor.current().root
    archives = {}
    for campaign_path in sorted(root.glob("data/probes/*/meta/campaign.json")):
        try:
            meta = json.loads(campaign_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        suite = meta.get("suite")
        profile = meta.get("profile")
        readme = campaign_path.parents[1] / "README.md"
        if not suite or not profile or not readme.is_file():
            continue
        rel = readme.relative_to(root).as_posix()
        archives.setdefault((suite, profile), []).append((rel, f"../{rel}"))
    return archives


def annotate_probe_archives(text, root=None):
    """Link archived probe evidence on `missing` rows without hiding that no published page exists."""
    archives = probe_archives(root)
    if not archives:
        return text
    out = []
    for line in text.splitlines(keepends=True):
        nl = "\n" if line.endswith("\n") else ""
        stripped = line[:-1] if nl else line
        if stripped.startswith("| ") and stripped.endswith(" |"):
            cols = [c.strip() for c in stripped[1:-1].split("|")]
            if len(cols) == 9 and cols[7] == "missing" and cols[8] == "-":
                suite = cols[0].strip("`")
                profile = cols[1].split()[0].strip("`")
                links = archives.get((suite, profile))
                if links:
                    cols[7] = "missing (no published result; probe archive)"
                    cols[8] = ", ".join(f"[{label}]({href})" for label, href in links)
                    out.append("| " + " | ".join(cols) + " |" + nl)
                    continue
        out.append(line)
    return "".join(out)


def render(pages, declared, references, generated, resolved=None):
    """`INDEX.md`: the toolkit's, with `sub-frozen` (#151) and the target marks (#153)."""
    current, _ = toolkit.split_pages(pages, declared, resolved if resolved is not None else references)
    shown = [cell["page"] for cell in current if cell["page"]]
    text = sub_frozen(_toolkit_render(pages, declared, references, generated, resolved), shown)
    if any(p and p.get("target_note") for p in shown):
        text = text.rstrip("\n") + "\n" + "\n".join(TARGET_NOTE) + "\n"
    return annotate_probe_archives(text) + tuning_evidence()


def render_history(pages, declared, references, generated, resolved=None):
    """`HISTORY.md`: the toolkit's, with `sub-frozen` (#151) and the target marks (#153)."""
    _, history = toolkit.split_pages(pages, declared, resolved if resolved is not None else references)
    text = sub_frozen(_toolkit_render_history(pages, declared, references, generated, resolved),
                      history)
    if any(p and p.get("target_note") for p in history):
        text = text.rstrip("\n") + "\n" + "\n".join(TARGET_NOTE) + "\n"
    return text + tuning_evidence()


def collect():
    """The toolkit's `collect`, with every page annotated with its build's target (#153)."""
    found = _toolkit_collect()
    annotate(found["pages"])
    return found


def main(argv=None, root=None):
    # Validate the whole command line first: a typo must fail even when the skip below applies.
    # Abbreviations are refused so the argv handed on is exactly the toolkit's own spelling.
    ap = argparse.ArgumentParser(allow_abbrev=False)
    ap.add_argument("--check", action="store_true",
                    help="fail if the committed file differs, or a required cell is missing/stale")
    ap.add_argument("--fail-on-stale", action="store_true",
                    help="also fail when a required cell is stale")
    ap.add_argument("--write", action="store_true", help="write result/INDEX.md")
    ap.add_argument("--strict", action="store_true",
                    help="with --check, fail instead of skipping when a reference checkout is absent")
    args = ap.parse_args(sys.argv[1:] if argv is None else argv)
    strict = args.strict or args.fail_on_stale
    argv = [flag for flag, on in (("--check", args.check), ("--fail-on-stale", args.fail_on_stale),
                                  ("--write", args.write)) if on]
    if args.check and not args.write:
        if root is not None:
            toolkit.descriptor.set_root(root)
        campaign = toolkit.descriptor.current()
        absent = [campaign.identity(i)["extern_dir"] for i in campaign.identities
                  if not (campaign.checkout_dir(i) / ".git").exists()]
        if absent:
            print(f"{'FAIL' if strict else 'SKIP'} index check: missing {', '.join(absent)}",
                  file=sys.stderr)
            return int(strict)
    # The toolkit's `main` renders through the module's own names and collects the same way, so
    # these are the whole seam.
    toolkit.collect, toolkit._row = collect, _row
    toolkit.render, toolkit.render_history = render, render_history
    return toolkit.main(argv, root=root)


if __name__ == "__main__":
    sys.exit(main(root=pathlib.Path(__file__).resolve().parent.parent))

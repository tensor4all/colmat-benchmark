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
import json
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
    """The mark a row carries when its cell's pages disagree about the compiler target, else ''.

    `others` are the cell's other pages. One target in a cell is not worth a mark -- every page in
    the table would carry one -- and a cell that disagrees carries it on every row, including the
    older pages whose build record says nothing: those are exactly the rows a reader would
    otherwise assume were built like their neighbour.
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
    """Give every page its build's target, and a mark when its cell's pages disagree (#153)."""
    cells = {}
    for page in pages:
        page["target_cpu"], page["target_features"] = read_target(page["run_dir"])
        key = (page["suite"], page["profile"], page["vendor"])
        cells.setdefault(key, []).append(page)
    for key, cell in cells.items():
        for page in cell:
            page["target_note"] = target_note(page, [p for p in cell if p is not page])


def sub_frozen(text, pages):
    """`text` with the toolkit's timing-baseline mark renamed to `sub-frozen`, where there is one.

    Loud, never silent, when the wording moves: a page that is below the frozen settings and is not
    visibly marked any more is the failure #151 is about, so an index that cannot mark it fails
    instead of printing.
    """
    below = [p for p in pages if p and p.get("below_baseline")]
    if not below:
        return text
    if TOOLKIT_MARK not in text:
        raise SystemExit(
            f"ERROR: {len(below)} page(s) were recorded below the campaign's frozen timing "
            f"settings, but the generated index carries no `{TOOLKIT_MARK}` to rename to `{MARK}`: "
            f"campaign_toolkit.gen_index changed its wording, so scripts/gen_index.py has to "
            f"follow (colmat-benchmark#151). Nothing was written.")
    return text.replace(TOOLKIT_MARK, MARK)


TARGET_NOTE = [
    "A `status` marked **target: ...** names the `-C target-cpu` the page's binary was compiled",
    "for (colmat-benchmark#153). It appears only in a cell whose pages disagree, because two pages",
    "of one cell built for different targets are two kernels of one library: compare them with each",
    "other, not across the mark. `unrecorded` is a page recorded before the build recorded its",
    "target; it is not assumed to have been built like its neighbour.",
]


def _row(page, dual, profile_mark=""):
    """One table row: the toolkit's, with the cell's target mark in the status cell (#153)."""
    note = page.get("target_note")
    if note:
        page = dict(page, status=f"{page['status']}; {note}")
    return _toolkit_row(page, dual, profile_mark)


def render(pages, declared, references, generated, resolved=None):
    """`INDEX.md`: the toolkit's, with `sub-frozen` (#151) and the target marks (#153)."""
    text = sub_frozen(_toolkit_render(pages, declared, references, generated, resolved), pages)
    if any(p and p.get("target_note") for p in pages):
        text = text.rstrip("\n") + "\n" + "\n".join(TARGET_NOTE) + "\n"
    return text


def render_history(pages, declared, references, generated, resolved=None):
    """`HISTORY.md`: the toolkit's, with `sub-frozen` (#151) and the target marks (#153)."""
    text = sub_frozen(_toolkit_render_history(pages, declared, references, generated, resolved),
                      pages)
    if any(p and p.get("target_note") for p in pages):
        text = text.rstrip("\n") + "\n" + "\n".join(TARGET_NOTE) + "\n"
    return text


def collect():
    """The toolkit's `collect`, with every page annotated with its build's target (#153)."""
    found = _toolkit_collect()
    annotate(found["pages"])
    return found


def main(argv=None, root=None):
    # The toolkit's `main` renders through the module's own names and collects the same way, so
    # these are the whole seam.
    toolkit.collect, toolkit._row = collect, _row
    toolkit.render, toolkit.render_history = render, render_history
    return toolkit.main(argv, root=root)


if __name__ == "__main__":
    sys.exit(main(root=pathlib.Path(__file__).resolve().parent.parent))

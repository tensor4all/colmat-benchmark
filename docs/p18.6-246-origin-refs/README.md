# p18.6: evo2 campaign checkout origin-ref repair (colmat-benchmark#246)

## Origin-reachable harness commit

The harness commit recorded for the #246 work, `8bc1f0c8caf66cda486f39216606791484c69601`,
was a merge on the deleted branch `record/evo2-allocated-and-tune-gemm` and is not
reachable from `origin`. The equivalent merged commit on `origin/main` is
`51c4a66e946c56234835c251c5538ac28c591228` (PR #262), which carries the same
harness changes: `placement: allocated` for `evo2-zen5-16c-smt-off`, boundary
protocol `b1`, the per-cell frequency sampling, and the quiet-cell staging.

## Campaign checkouts repaired

The current evo2 campaign layout is `~/work/colmat-evo2/<cell>-<vendor>` (six
checkouts: `small-mkl`, `small-openblas`, `small-aocl`, `large-mkl`,
`large-openblas`, `large-aocl`). The older paths named in the issue comments
(`~/work/cb-262-2026-12-16/checkouts/` and `~/work/colmat-bench-246/checkouts/`)
are no longer present on evo2.

All six checkouts are at `61ce76a3ffd5dcc6784b2479ccccb818340bac79`, a descendant
of `51c4a66e` and reachable from `origin/main`. Their stale `refs/remotes/origin`
were refreshed with `git fetch origin`; `campaign_toolkit.record_run.require_commits_on_remote`
then passes for the harness, measured library, upstream faer, and toolkit in
every checkout.

The measured pins and cells are unchanged:

- colmat: `7b9ad9af145a9ee61eff22def10fdc9453562398` (`0.35.0`)
- upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- campaign-toolkit: `ec01be2a6729722109f117e8b645999f044fb1a8`

No pin file or `Cargo.lock` change is required at this checkout state.

## Refused cells

The six #246 cells named in the issue comments (old jobs `244`–`249`) are
`small-mkl`, `small-aocl`, `small-openblas`, `large-mkl`, `large-aocl`, and
`large-openblas`. No duplicate jobs were submitted: the remote gate no longer
refuses these checkouts, and all six cells already have `placement: allocated`
records at the unchanged pin in `data/results/evo2-zen5-16c-smt-off/`
(the `p276.2-merged` runs).

# p376.2: colmat-rs#519 thin SVD f64 quiet-host before/after rows on evo2

Before = `f62ce33db86be6751e3e5af2af8f556543c341da` (colmat-rs#519 base on main),
after = `2b2022165329d085d252799685661298edb0f731` (colmat-rs#519 head).

Status: in progress — the earlier pending rehearsal `10065` and chain
`10072`-`10077` (submitted before the rehearsal completed) were cancelled by
evo-w13; the real `harness/target` directory is in place and the rehearsal is
being rerun to completion before resubmitting the chain.

Attempt 1 (`10043`-`10045`) failed in build job `10043` at the stage-probe compile
(`*s[i]`/`*u[(i,j)]`/`*v[(i,j)]` on `f64`); cells `10044` and `10045` were
cancelled. Fixed in commit `1e94942d`; both probes were built and run once on
evo2 before resubmitting.

Attempt 2 (`10055`-`10057`) built and verified, then failed inside every cell's
internal rehearsal at `report_run.py:1068`: `run_dir.relative_to(d.root)`
(`.../harness-target/rehearsal-.../run` is not in the subpath of
`.../harness`). Cause: `harness/target` was a symlink to
`projects/workers/evo-w8/p376.2-colmat519/harness-target` outside the harness
root. Fixed by replacing the link with a real directory `harness/target` inside
the harness; the old target contents were moved there and the failed rehearsal
scratch and incomplete result dirs removed.

The declared suite grid is `1/2/3/4/8T` at `n=512, 1024, 2048` (no 16T row in
the suite or the issue; the issue leaves >8T unmeasured). Each cell job runs all
shapes and all six ABBA items (three rounds per arm) for one thread count.

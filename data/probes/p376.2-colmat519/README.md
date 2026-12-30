# p376.2: colmat-rs#519 thin SVD f64 quiet-host before/after rows on evo2

Before = `f62ce33db86be6751e3e5af2af8f556543c341da` (colmat-rs#519 base on main),
after = `2b2022165329d085d252799685661298edb0f731` (colmat-rs#519 head).

Status: in progress — rehearsal job `10084` (`p376-519-rehearse`, perf, 30 min,
`--exclusive`) COMPLETED at 18:29:57 JST with ExitCode `0:0` (started 18:20:57,
ran 9 min): all ten rehearsal labels (`before`/`after` x 1/2/3/4/8T, shape 512)
PASS and the log ends `p376.2 rehearsal done job=10084 rc=0`; host power state
checked before and after (online 0-15, boost=0, performance). The build job
`10109` and the five cells `10110`-`10114` (1/2/3/4/8T) were submitted at
18:52:09 JST with `--dependency=afterok:10109` on the cells, `afterany`
cell-to-cell, `--exclusive`, partition `perf`, time limits 50 min (build) and
55 min (cells), one job per thread count running all shapes (`n=512,1024,2048`)
with three before/after ABBA rounds in the same job; see [jobs.tsv](jobs.tsv).
At 18:58 JST the whole chain was PENDING behind other slots' jobs (`p177.6`,
`strided652`), with Slurm estimating build `10109` to start at 19:51 JST.
Next turn: read `10109`'s log once when it should be done, then the first cell's
log/record once after it starts; if the build or first cell failed, cancel the
remaining own jobs and report. When all five cells are done, harvest the rows
with [harvest.py](harvest.py) and open the PR.

Note on submission: pinned `campaign_toolkit.submit` (`4d1ddd57`) refuses
`afterok`/`afterany` dependencies outside its managed `--chain` mode, and that
managed chain runs one `record_run` cell per job (it cannot run the before/after
ABBA rounds for all shapes in one job). The chain therefore uses the toolkit
preflight for each job and the `sbatch --dependency` lines required by the ABBA
chain design.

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

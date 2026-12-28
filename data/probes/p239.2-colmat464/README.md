ebac44063cd95bf2a701f29536fe10fb1c409b8e

# p239.2 — colmat-rs#464 GEVD old/new reduction and whole-solve cells on evo2

Measured library: `tensor4all/colmat-rs`
`ebac44063cd95bf2a701f29536fe10fb1c409b8e` (full 40-hex revision the driver
builds against, recorded first). It is not `main`: `ebac4406` is the #463 merge
commit and is contained in `main` (`e20d626887797c83243d8979ae690237d29e1b5c`
was 25 commits ahead and 0 behind at collection time; no branch-only changes).

Status: complete. The crossover grid (`n = 384, 512, 768` × `threads = 1, 4, 8`
× `{f64, c64}`, block width 64, two independent runs per cell) ran as 36 cell
jobs plus one build job on `EVO-X2` (`evo2`), one `sbatch --exclusive` `perf`
job per cell. Every job was dry-run with `sbatch --test-only` before
submission; the chain uses `afterany` and was appended behind the queue tail
(`5758`). All 36 cells completed with exit code `0` and frequency guard `PASS`;
no cell was refused.

- Pin: `ebac44063cd95bf2a701f29536fe10fb1c409b8e`.
- Harness: `colmat-benchmark` branch `p239.2-gevd-crossover-rows`, commit
  `7e540cd59dce9cb290cf3a872322e24fd0a4c202` (the measured harness commit); the
  binary SHA-256 recorded with every row is
  `f21cae8380daf6f070d0740543a7924491e9af7a86da655a51c8997397442e72`. A later
  commit on the PR head only moves the build job's binary copy after its
  verify-only gate and deduplicates the submit script's sbatch options; it does
  not change measurement code or any recorded row.
- Build job `5796`: release build of `driver-bench/gevd` at the pin, followed by
  `--verify-only` checks at `n = 384, 512, 768` (f64, 1T, width 64), all
  passing before any timing cell.
- Cell jobs `5797`–`5832`: 18 cells × 2 runs, 4 arms per cell (old/new ×
  reduce/solve) = 144 rows.
- Grid: `n = 384, 512, 768`; `threads = 1, 4, 8`; `dtype = f64, c64`; block
  width 64 (`pinned-public-api`, the public `self_adjoint_to_standard_in_place`
  path).
- Host/protocol per row: host `EVO-X2`, allocated `nproc=16` (profile
  `evo2-zen5-16c-smt-off`), `measured_nproc` 1/4/8, measured CPU sets `0`,
  `0-3`, `0,1,2,3,4,5,6,7` (all L3-local in the 0–7 domain), observer CPUs
  `8-15`, measured MHz (`mhz_min` / `mhz_median` / `mhz_max`), cell wall time,
  sample count and spread (`min_ns` / `max_ns` / `median_ns`), per-arm
  residual, and `freq_verdict = PASS` for every cell.
- Raw results remain on evo2 under
  `~/work/p239.2-colmat464/results/<job_id>/` (`cell.json`, `rows.jsonl`,
  `guard.log`); submitted jobs are listed in [jobs.tsv](jobs.tsv).

## Files

- [rows.tsv](rows.tsv): 144 rows, one per harness arm (old/new × reduce/solve)
  with pin first, job id, host, nproc, measured CPU set, observer CPUs, MHz,
  arm, median/min/max ns, samples, per-arm residual, and frequency verdict.
- [cells.tsv](cells.tsv): 36 cells (18 configurations × 2 runs), with per-cell
  old/new medians and new/old ratios for reduction and whole solve.
- [jobs.tsv](jobs.tsv): build and cell -> sbatch job id -> `afterany`
  dependency chain (including the reused queue-tail dependency `5758`).
- [draft-comment.md](draft-comment.md): link comment for colmat-rs#464.
- [pilot-rows.tsv](pilot-rows.tsv) and
  [pilot-4144-cell.json](pilot-4144-cell.json): the earlier p239.2 width-64
  `f64` `n=256` `1T` pilot row (job `4144`), kept unchanged; it predates the
  per-arm residual schema used in [rows.tsv](rows.tsv).

## Residual field

Reduction arms (`gevd-reduce-old`, `gevd-reduce-new`) report
`||A - L C L^H||_F / ||A||_F` from that arm's `L` and `C`; solve arms
(`gevd-solve-old`, `gevd-solve-new`) report
`max_j ||A u_j - lambda_j B u_j||_2 / (||A u_j||_2 + |lambda_j| ||B u_j||_2)`
from that arm's eigenpairs, as emitted by the gevd recorder at this pin.

ebac44063cd95bf2a701f29536fe10fb1c409b8e

## Link for colmat-rs#464 (p239.2 GEVD crossover cells on evo2)

- colmat-rs revision: `ebac44063cd95bf2a701f29536fe10fb1c409b8e` (#463 merge commit; contained in `main`, 25 commits behind `main` `e20d6268` at collection time, no branch-only changes)
- Recorded rows: `data/probes/p239.2-colmat464/rows.tsv` (144 rows = 36 cells × old/new × reduce/solve) and `cells.tsv` (36 cells)
- Branch: `p239.2-gevd-crossover-rows`, harness commit `7e540cd59dce9cb290cf3a872322e24fd0a4c202`, binary SHA-256 `f21cae8380daf6f070d0740543a7924491e9af7a86da655a51c8997397442e72`
- Grid: n = 384 / 512 / 768 × {f64, c64} × {1, 4, 8} threads at block width 64, two independent runs per cell; one `sbatch --exclusive` `perf` job per cell, dry-run before each submission, `afterany` chain; build job `5796`, cells `5797`–`5832`, all exit code 0 and frequency guard PASS
- Host: evo2 (`EVO-X2`), `nproc=16` allocated, measured CPU sets `0` / `0-3` / `0-7`, observer `8-15`, MHz and per-arm residuals recorded with every row
- Raw results on evo2 under `~/work/p239.2-colmat464/results/<job_id>/`

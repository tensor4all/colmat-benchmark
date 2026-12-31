# p376.2: colmat-rs#519 evo2 quiet-host before/after rows

BEFORE = `f62ce33db86be6751e3e5af2af8f556543c341da` (base of colmat-rs#519, `main`).
AFTER = `2b2022165329d085d252799685661298edb0f731` (head of colmat-rs#519).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).

Suite: `p376-519-svd-thin`, thin SVD f64, F order, U+V vectors, shapes 512/1024/2048,
threads 1/2/3/4/8 (15 cells). Three ABBA rounds per arm (`before, after, after, before,
before, after`), each arm-round measured with `--reps 5 --aa 3 --prime-ms 250 --engines
colmat,faer,lapack-openblas` (vendor arm OpenBLAS 0.3.32), plus an instrumented stage/digest
probe per arm-round.

## Host and environment

Host EVO-X2 (AMD Ryzen AI MAX+ 395), profile `evo2-zen5-16c-smt-off`, 16 CPUs, SMT off,
boost 0, governor `performance`, 3.0 GHz cap. One Slurm `perf` job per thread count, each
running all shapes for that thread count; the idle gate passed before every run.

## Jobs

- `10110`: 1T (512/1024/2048)
- `10223`: 1T resume (2048 rounds completed after the first 1T job hit its time limit)
- `10224`: 2T; `10225`: 3T; `10226`: 4T; `10227`: 8T
- `10263`: 2T resume (2048 before r2/r3 and after r3)
- `10264`: 3T resume (2048 before r3 and after r3)
- `10265`: 4T resume (2048 after r3)

The resume jobs 10263-10265 completed with exit code 0 (`p376.2 cell done ... rc=0`).

## Results

- `rows.tsv`: 450 fbench rows (15 cells x 3 rounds x 2 arms x 5 rows: colmat, colmat
  api-inclusive, faer, faer api-inclusive, lapack-openblas). All 90 fbench arm-rounds
  are present.
- `summary.tsv` / `summary.json`: 15 cells, colmat before/after ABBA medians over 9
  core samples per arm (`variant=""` only; 3 round medians, 3 run dirs; the
  api-inclusive variant stays in `rows.tsv` only), faer and openblas control ratios
  from core rows, stage totals. `before_job_id`/`after_job_id` include the resume jobs
  (e.g. 2048-1t-f `10110,10223`). All 90 fbench arm-rounds (450 rows) are present,
  while 89 of 90 stage-probe arm-rounds are present: the 2048-4t-f before round 3
  stage probe is absent (`before_stage_samples=10` vs 15; job 10226 hit its time
  limit during that stage probe, while its fbench record_run completed rc=0). All 15
  cells have `digest_match=True`.
- `freq_below_floor=True` on 240/450 rows (1024/2048 at 2T-8T; `mhz_min=2000.000`,
  `mhz_median` ~2967-2982), as in prior evo2 probes.

# p406.3: colmat-rs#518 16T repeat of householder_apply-f64-f-1024x64

Before = `460d103b6dafff60850a99233decaecf7a1550cf` (colmat-rs#518 base on `main`).
After = `335fb5f76621695821f6636966025356c9e9d679` (colmat-rs#518 head).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).
Harness = `1d7d4cc07fd983f59ea1246b919ebb716de8638e`.
Campaign toolkit = `6184315c529b7661fc01479972c6ab5035bcf428` (main at run time; after the
target-symlink fix).

Purpose: repeat the p371.1 16T finding for the one cell slower by more than 3%,
`householder_apply-f64-f-1024x64-16t` (p371.1 ratio 1.088 over 3 rounds), with 6 ABBA
rounds (12 runs) in one quiet-host job.

## Protocol and criteria

- Cell: `target/householder_apply/1024x64/f64/f/16` (f64, F order, 16 threads, colmat block
  variant used for the before/after decision; faer and lapack-openblas are A/A controls).
- One `sbatch -p perf --exclusive` job on evo2 (`A-p406.3-518-f-16t-all`, 16 CPUs, 25 min
  limit) runs 12 `record_run.py` calls alternating ABBA: before r1, after r1, after r2,
  before r2, before r3, after r3, after r4, before r4, before r5, after r5, after r6,
  before r6. Each call uses `--vendor openblas --engines colmat,faer,lapack-openblas
  --reps 5 --aa 3 --prime-ms 250 --no-publish --allow-local-commits`.
- Each run has 3 AA samples; the cell median is the median over all 18 AA samples per arm.
  Rounds are compared pairwise (before rN vs after rN); the regression is considered
  reproduced if after/before > 1.03 across the rounds while the A/A controls stay near 1.0
  and the clock is unchanged.
- Host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT
  off, boost 0, governor `performance`, 3.0 GHz cap. 16T measures CPUs 0-15 (no observer
  CPU available on this profile). The idle gate passed before every run; power state was
  checked before and after each run.
- Earlier chain jobs 10435-10446 (one job per arm-round) all FAILED with exit 1:0 on the
  symlink path check in `report_run` (`run_dir` resolved through the old extern target
  symlink, so `relative_to(harness)` raised) before timing any cell. Rehearsal job 10453
  passed with exit 0:0 after the symlink fix; job 10454 is the valid full repeat.

## Jobs and states

See [jobs.tsv](jobs.tsv).

- 10435-10446: FAILED, exit 1:0, symlink path check, no cell timed.
- 10453: COMPLETED, exit 0:0, rehearsal (1 before run, 00:05:00 limit).
- 10454: COMPLETED, exit 0:0, host EVO-X2, 16 CPUs, partition perf, nice 12500, 25 min
  limit, 21:10:17-21:32:08 (RunTime 00:21:51), all 12 ABBA runs rc=0. Per-run cell
  records are in [cells/10454.tsv](cells/10454.tsv) and [cells/10453.tsv](cells/10453.tsv);
  job stdout/stderr are in [logs/](logs/).

## Results

- [rows.tsv](rows.tsv) / [rows.csv](rows.csv): 72 rows (12 runs x 3 backends x 2 variants
  `block` and `sequence`, 3 AA samples each) with per-sample times and frequency/guard
  metadata.
- [summary.tsv](summary.tsv) / [summary.json](summary.json): one cell, colmat before/after
  ABBA medians over 18 samples per arm, plus faer/OpenBLAS control ratios and round medians.
- [table.md](table.md): paired ABBA round table, all 12 runs, summary.
- [runs/p371-518-f/](runs/p371-518-f/): the 12 valid run directories verbatim (run.yaml,
  CSVs, guard logs, report.md, build-info.json, binary-info.txt, link-preflight.json).
  Rejected-attempt archives inside the run directories are retained as recorded.
- [harvest.py](harvest.py): re-derives rows.tsv, summary.tsv and summary.json from the
  recorded run directories under `runs/p371-518-f/`.

Result (colmat block variant, EVO-X2, nproc 16, 16T):

| Round | Before (ns) | After (ns) | After/Before | faer ratio (A/A) | OpenBLAS ratio (A/A) |
|---:|---:|---:|---:|---:|---:|
| 1 | 66418.0 | 73648.0 | 1.1089 | 0.9740 | 1.0028 |
| 2 | 66888.0 | 72228.0 | 1.0798 | 0.9995 | 1.0004 |
| 3 | 67318.0 | 73998.0 | 1.0992 | 0.9837 | 1.0032 |
| 4 | 66138.0 | 74148.0 | 1.1211 | 0.9256 | 1.0105 |
| 5 | 66458.0 | 74858.0 | 1.1264 | 0.9717 | 0.9937 |
| 6 | 67678.0 | 73398.0 | 1.0845 | 0.9965 | 1.0026 |
| **Median over 18 samples** | **66958.0** | **73897.5** | **1.1036** | **0.9810** | **1.0004** |

- Regression: **reproduces**. `householder_apply-f64-f-1024x64-16t` is 10.4% slower after
  `335fb5f7` (ratio 1.1036; every round 1.080-1.126, consistent across all six rounds),
  matching the p371.1 3-round finding (ratio 1.088).
- A/A controls: faer 111116.0 -> 109006.0 ns (ratio 0.9810); OpenBLAS 183294.5 -> 183375.0
  ns (ratio 1.0004). The after runs are not uniformly slower; only the colmat cell regresses.
- Frequency: colmat median MHz 2969.435 before vs 2968.047 after (per-run medians
  2966.4-2970.6). All 36 after rows report `freq_below_floor=True` with `mhz_min=2000.000`
  (idle P-state sample); the 36 before rows report `False` with `mhz_min` 2918.476-2954.172.
  `allocation_ok=True` on all 72 rows; 16T affinity recorded 0-15.

# p411.1: colmat-rs#518 evo2 before/after rows (jobs 10583-10586, 10627, 10634)

Before = `460d103b6dafff60850a99233decaecf7a1550cf` (colmat-rs#518 base on `main`).
After = `d357ce4c559c5191a20a45b8664731811d0ea179` (`fix/513-self-scaling` head).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).
Harness fbench = `1d7d4cc07fd983f59ea1246b919ebb716de8638e`.
Campaign toolkit = `6184315c529b7661fc01479972c6ab5035bcf428`.

Host EVO-X2 (AMD Ryzen AI MAX+ 395), profile `evo2-zen5-16c-smt-off`, nproc 16,
SMT off, boost 0, governor `performance`, 3.0 GHz cap (`scaling_max_freq`
3000000 kHz), Slurm partition `perf`, `--exclusive`, 16 CPUs.

## Cells and protocol

All cells are f64, F (column-major) order unless noted, engines
`colmat,faer,lapack-openblas`, vendor OpenBLAS 0.3.32 from source (static).

- 8T job (`p411-518-8t-f`): `lu` n=512, 1024, 2048, 4096 (F order), measured on
  CPUs 0-7 with observer CPUs 8-15. The recorder process is pinned with
  `taskset -c 8-15` so it stays outside the measured L3 domain (the 8T CPU set
  is CPUs 0-7; CPUs 8-15 are the other L3 domain on this host).
- 16T job, suites `p411-518-16t-f` and `p411-518-16t-c`, measured on CPUs 0-15
  with no observer CPU (the profile declares none; every online CPU is measured):
  - guards: `householder_apply` 1024x64 (F and C order), `qr` 1024x64 (F and C
    order), `lu` n=2048 and n=4096 (F order);
  - new LU: `lu` n=512 and n=1024 (F order), plus the 2048/4096 guards above;
  - large family cases at n=1024 (F order): full-pivoting LU (`full_piv_lu`),
    EVD (`eigh`), SVD (`svd_values`).
- Bunch-Kaufman and LDLT: the reused fbench harness (`1d7d4cc`) has no
  `bunch_kaufman` or `ldlt` family in `ALL_FAMILIES` (only `cholesky` and
  `cholesky_upper`, both LLT), so no cell can be selected for them without a new
  harness adapter; they are not measured here. The large family cases are at
  n=1024, the `linalg-large` tier (1024/1536); the adoption-only tier
  (2048/3072/4096) does not fit the 60-minute cell job under the frozen
  5-rep/3-aa protocol with 6 ABBA arm passes.
- Protocol: three ABBA rounds per arm (`before, after, after, before, before,
  after`), each arm-round one `record_run.py` call per suite with `--reps 5
  --aa 3 --prime-ms 250 --no-publish --allow-local-commits`. Each cell median is
  the median over all AA samples of the arm's runs. A/A controls are the
  unchanged faer and OpenBLAS vendor engines in the same runs.
- 8T recorder pinning: job 10585 failed immediately because the recording
  process ran on the measured CPUs 0-7 (inside the measured L3 domain); it
  recorded no rows. Job 10627 reran the 8T cell with the recorder pinned
  `taskset -c 8-15`, measuring CPUs 0-7 with observer CPUs 8-15, and completed
  all three rounds of both arms.
- Criteria: the regression guard `householder_apply-f64-f-1024x64-16t` must be
  back within 3% of base `460d103b` (after/before <= 1.03); any cell more than 3%
  slower (after/before > 1.03) is a regression; A/A controls should stay near
  1.0 and the clock unchanged.

## Jobs and states

See [jobs.tsv](jobs.tsv) for the state table and [jobs.submit.tsv](jobs.submit.tsv)
for the submission records; job states are from `jobcomp.log` (sacct is disabled
on EVO-X2) and `scontrol show job`.

| Job | Name | State | ExitCode | RunTime | Limit | Note |
|---:|---|---|---|---:|---:|---|
| 10583 | A-p411.1-518-build-before | COMPLETED | 0:0 | 00:04:11 | 00:30:00 | builds before fbench arm |
| 10584 | A-p411.1-518-build-after | COMPLETED | 0:0 | 00:04:09 | 00:30:00 | builds after fbench arm |
| 10585 | A-p411.1-518-8t | FAILED | 1:0 | 00:00:04 | 00:45:00 | recorder on measured CPUs 0-7; no rows |
| 10586 | A-p411.1-518-16t | FAILED | 1:0 | 00:58:23 | 01:00:00 | 10 of 11 suite passes rc=0; after-f r3 failed idle gate (busy CPUs 14,15) |
| 10619 | A-p411.1-518-rehearse-8t | COMPLETED | 0:0 | 00:01:06 | 00:05:00 | 8T rehearsal (lu 512), no measured rows |
| 10627 | A-p411.1-518-8t-r2 | COMPLETED | 0:0 | 00:22:48 | 00:45:00 | 8T cell, recorder pinned 8-15, all 6 arm-rounds rc=0 |
| 10632 | A-p411.1-518-16t-r3-rehearsal | COMPLETED | 0:0 | 00:01:02 | 00:05:00 | 5-minute rehearsal, no measured rows |
| 10634 | A-p411.1-518-16t-r3 | COMPLETED | 0:0 | 00:08:37 | 01:00:00 | r3-only after arm both suites; included per owner confirmation |

Job 10634, A-p411.1-518-16t-r3, ran 03:57:14-04:05:51 JST (8:37, nice
16000, 1:00:00 limit) and exited 0:0 (COMPLETED). The 16T third ABBA round
(`after:3`, both suites) came in this job of its own. 10634 was submitted
before the owner's cancel order reached the queue; the owner then confirmed
on 2027-01-01 04:45 that its rows are included in this record. No other job of
ours was running when the slot was checked.

Recorded rounds:

- 8T (`runs/p411-518-8t-f/`): all 3 ABBA rounds for both arms from job 10627
  (before r1-r3, after r1-r3), 6 run directories, all rc=0.
- 16T F suite (`runs/p411-518-16t-f/`): all 3 ABBA rounds for both arms: before
  r1-r3 and after r1-r2 from job 10586, after r3 from job 10634 (6 run
  directories, all rc=0).
- 16T C suite (`runs/p411-518-16t-c/`): all 3 ABBA rounds for both arms: before
  r1-r3 and after r1-r2 from job 10586, after r3 from job 10634 (6 run
  directories, all rc=0).
- Job 10585, the 10619 8T rehearsal and the 10632 16T rehearsal produced no
  measured rows; nothing is imputed. The failed 10586 after-r3 attempt (no
  `run.yaml`) is not included. Per-run records are in `runs/`; `harvest.py`
  re-derives `rows.tsv`, `rows.csv`, `summary.tsv`, `summary.json` and
  `table.md` from `runs/`.

## Clock and guards

- All 456 harvested rows report `allocation_ok=True` (444 measured `ok` rows
  and 12 skipped vendor rows for the C-order `householder_apply`/`qr` paths,
  where the LAPACKE row-major path allocates a transposed copy and is measured
  in F order only).
- Per-run median clock: 2969.810-2974.923 MHz across all 18 run directories
  (8T 2971.093-2973.085 MHz; 16T F 2971.516-2974.923 MHz; 16T C
  2969.810-2971.634 MHz). Minimum sampled frequency is 2000.000 MHz (idle
  P-state sample); 436 of 456 rows report `freq_below_floor=True` with
  `mhz_min=2000.000`, and the 20 rows of two C-order runs that stayed above
  floor report `False` (`mhz_min` 2946.695-2956.903 MHz). The included jobs'
  frequency-floor warnings (min 2000000 kHz at idle samples) were recorded
  without failing the runs.

## Results

`rows.tsv` / `rows.csv`: 456 rows (444 measured `ok`, 12 skipped vendor rows).
`summary.tsv` / `summary.json`: 30 summary rows (15 cells x variants). All rows
(8T and 16T) have 3 rounds per arm and 9 samples per arm (`rounds=3`).
`table.md` is the same summary table. Colmat ratios below are after/before
medians over the recorded AA samples per arm; faer and OpenBLAS are the A/A
control ratios.

| cell | variant | T | colmat before ms | colmat after ms | after/before | faer ratio | openblas ratio |
|---|---|---:|---:|---:|---:|---:|---:|
| eigh-f64-f-1024-16t |  | 16 | 20.360898 | 19.784139 | 0.9717 | 0.9976 | 0.9875 |
| eigh-f64-f-1024-16t | api-inclusive | 16 | 24.478068 | 23.815682 | 0.9729 | 1.0093 |  |
| full_piv_lu-f64-f-1024-16t |  | 16 | 13.250677 | 13.527999 | 1.0209 | 0.9955 | 0.9911 |
| full_piv_lu-f64-f-1024-16t | api-inclusive | 16 | 16.590054 | 15.786973 | 0.9516 | 1.0019 |  |
| householder_apply-f64-c-1024x64-16t | block(basis=64,target=64) | 16 | 0.093217 | 0.064938 | 0.6966 | 1.0157 |  |
| householder_apply-f64-c-1024x64-16t | sequence(basis=64,target=64) | 16 | 0.090497 | 0.064368 | 0.7113 | 1.0177 |  |
| householder_apply-f64-f-1024x64-16t | block(basis=64,target=64) | 16 | 0.066278 | 0.066598 | 1.0048 | 1.0130 | 1.0080 |
| householder_apply-f64-f-1024x64-16t | sequence(basis=64,target=64) | 16 | 0.065597 | 0.065758 | 1.0025 | 1.0007 | 0.9974 |
| lu-f64-f-1024-16t |  | 16 | 3.089681 | 3.068974 | 0.9933 | 1.0144 | 1.0042 |
| lu-f64-f-1024-16t | api-inclusive | 16 | 7.174873 | 6.960592 | 0.9701 | 1.0046 |  |
| lu-f64-f-1024-8t |  | 8 | 2.614358 | 2.636797 | 1.0086 | 1.0008 | 0.9969 |
| lu-f64-f-1024-8t | api-inclusive | 8 | 5.969181 | 5.839597 | 0.9783 | 0.9864 |  |
| lu-f64-f-2048-16t |  | 16 | 13.467068 | 13.359272 | 0.9920 | 0.9977 | 0.9969 |
| lu-f64-f-2048-16t | api-inclusive | 16 | 30.195206 | 30.543006 | 1.0115 | 1.0028 |  |
| lu-f64-f-2048-8t |  | 8 | 14.610329 | 14.637781 | 1.0019 | 0.9979 | 1.0009 |
| lu-f64-f-2048-8t | api-inclusive | 8 | 30.225208 | 29.932242 | 0.9903 | 0.9998 |  |
| lu-f64-f-4096-16t |  | 16 | 72.507865 | 72.584900 | 1.0011 | 0.9659 | 1.0007 |
| lu-f64-f-4096-16t | api-inclusive | 16 | 132.492244 | 131.645457 | 0.9936 | 1.0071 |  |
| lu-f64-f-4096-8t |  | 8 | 97.340510 | 96.995631 | 0.9965 | 1.0020 | 0.9993 |
| lu-f64-f-4096-8t | api-inclusive | 8 | 156.920933 | 155.343329 | 0.9899 | 1.0053 |  |
| lu-f64-f-512-16t |  | 16 | 0.839584 | 0.745596 | 0.8881 | 1.0106 | 1.0030 |
| lu-f64-f-512-16t | api-inclusive | 16 | 1.827312 | 1.651418 | 0.9037 | 0.9923 |  |
| lu-f64-f-512-8t |  | 8 | 0.641799 | 0.649040 | 1.0113 | 1.0033 | 0.9990 |
| lu-f64-f-512-8t | api-inclusive | 8 | 1.424595 | 1.442545 | 1.0126 | 0.9897 |  |
| qr-f64-c-1024x64-16t |  | 16 | 0.731257 | 0.554393 | 0.7581 | 0.9827 |  |
| qr-f64-c-1024x64-16t | api-inclusive | 16 | 0.695188 | 0.659799 | 0.9491 | 1.0047 |  |
| qr-f64-f-1024x64-16t |  | 16 | 0.398918 | 0.388107 | 0.9729 | 1.0066 | 0.9972 |
| qr-f64-f-1024x64-16t | api-inclusive | 16 | 0.649180 | 0.614260 | 0.9462 | 1.0249 |  |
| svd_values-f64-f-1024-16t |  | 16 | 53.065758 | 53.594663 | 1.0100 | 0.9965 | 1.0114 |
| svd_values-f64-f-1024-16t | api-inclusive | 16 | 53.221473 | 53.443179 | 1.0042 | 1.0184 |  |

Cells more than 3% off 1.0 (after/before):

- Faster by more than 3%:
  - `householder_apply-f64-c-1024x64-16t` block: 0.6966 (-30.3%); sequence:
    0.7113 (-28.9%);
  - `qr-f64-c-1024x64-16t` target: 0.7581 (-24.2%); api-inclusive: 0.9491
    (-5.1%);
  - `lu-f64-f-512-16t` target: 0.8881 (-11.2%); api-inclusive: 0.9037 (-9.6%);
  - `full_piv_lu-f64-f-1024-16t` api-inclusive: 0.9516 (-4.8%);
  - `qr-f64-f-1024x64-16t` api-inclusive: 0.9462 (-5.4%).
- Slower by more than 3%: none (the largest slower ratio is
  `full_piv_lu-f64-f-1024-16t` target 1.0209, +2.1%).
- Regression guard `householder_apply-f64-f-1024x64-16t`: block 1.0048
  (0.066278 -> 0.066598 ms), sequence 1.0025 (0.065597 -> 0.065758 ms), both
  within the 3% criterion.
- A/A controls stay near 1.0: faer 0.9659-1.0249, OpenBLAS 0.9875-1.0114.

## Files

- [rows.tsv](rows.tsv) / [rows.csv](rows.csv): 456 harvested rows.
- [summary.tsv](summary.tsv) / [summary.json](summary.json) / [table.md](table.md):
  per-cell before/after medians, ratios, A/A controls and round counts.
- [harvest.py](harvest.py): re-derives the harvest files from `runs/`.
- [jobs.tsv](jobs.tsv), [jobs.submit.tsv](jobs.submit.tsv), `cells/`, `logs/`,
  `dry/`, `dry-runs.tsv`, `build/`, `rehearsal/`: job states, per-run cell
  records, raw job logs (including the 10619 and 10632 rehearsal logs),
  test-only dry runs, build provenance and the 8T rehearsal records.
- `runs/`: the 18 included raw run directories verbatim (no binaries): 6 for
  each of the 8T, 16T F and 16T C suites. The failed 10586 after-r3 partial
  directory (no `run.yaml`) is not included.
- `submit.py`, `run.sbatch`, `run-16t-r3.sbatch`, `rehearse-8t.sbatch`,
  `rehearse-16t-r3.sbatch`: submission and job scripts.

# p1.7: colmat-rs#518 fix measurement on evo2 (16T)

Before = `460d103b6dafff60850a99233decaecf7a1550cf` (colmat-rs#518 base on `main`).
After = `0b391d6cfa17a3a592af467f5ea6e7240b601666` (`fix/513-self-scaling` fix head;
the previous head `335fb5f76621695821f6636966025356c9e9d679` is the failing measurement).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).
Harness = `1d7d4cc07fd983f59ea1246b919ebb716de8638e`; campaign-toolkit =
`6184315c529b7661fc01479972c6ab5035bcf428`.

Status: complete. Rehearsal passed on the local evo host (4T before-arm record for both
suites: F 63 rows, C 30 rows, under `rehearsal/`); `sbatch --test-only` passed for both
jobs (`dry-runs.tsv`, `dry/`); evo2 jobs build `10557` and cell `10558` both COMPLETED
with exit 0:0. Harvested rows and results are under `runs/`, `rows.tsv`,
`summary.tsv` and `summary.json`.

## Protocol

- Cells at 16T: `householder_apply` f64 1024x64 column-major (regression cell) and
  row-major; `qr` f64 1024x64 column-major and row-major; `lu` f64 n=2048 and n=4096
  (column-major). Suites `p17-518-f` (F order: householder_apply, qr, lu 2048/4096)
  and `p17-518-c` (C order: householder_apply, qr).
- Three ABBA rounds per arm in one cell job (`before, after, after, before, before, after`),
  each arm-round invokes `scripts/record_run.py ... --reps 5 --aa 3 --prime-ms 250
  --no-publish --allow-local-commits` once per suite. Cell median is the median over all
  9 AA samples of the three runs of that arm. A/A controls are the unchanged upstream
  faer and OpenBLAS vendor engines measured in the same runs; `qr`/`householder_apply`
  in C order have no OpenBLAS vendor row (the vendor path allocates and transposes a
  row-major copy, so the vendor row is measured in F order only).
- Host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16,
  SMT off, boost 0, governor `performance`, 3.0 GHz cap; Slurm `perf --exclusive -c 16`.
  All 174 measured rows report `allocation_ok=True`; arm-median clock 2969.182-2972.981
  MHz (min 2968.438, max 2973.901 across the 12 run medians). 166 of 174 rows report
  `freq_below_floor=True` with
  `mhz_min=2000.000` (idle P-state sample); the other 8 rows report `False` with
  `mhz_min=2952.225`.
- Width/task split: the harness does not print the block-apply width or task count. The
  fix's source rule is `cost::block_apply_width`: 16T f64 1024x64 column-major width 16,
  row-major width 8, thin-Q 16-column blocks width 8; tasks = `min(n_tasks, width)`.
  The fix's unit test expects those widths.
- Criteria: `householder_apply-f64-f-1024x64-16t` must be back within 3% of base
  `460d103b` (after/before <= 1.03); any cell more than 3% slower (after/before > 1.03)
  is reported as a regression. A/A control ratios should stay near 1.0 and the clock
  unchanged.
- Rehearsal: local evo host (12 logical CPUs, 4T measured on CPUs 4-7, before arm
  `460d103b`), both rehearsal suites recorded to their record files; the rehearsal host
  was shared, so the rehearsal wrapper used `PINNED_MAX_BUSY=1.0` and recorded the
  frequency floor warning without failing.

## Jobs and states

`jobs.tsv` lists the submitted jobs; `dry-runs.tsv` records the `sbatch --test-only`
predictions (test-only predicted job ids 10555/10556; the actual submitted ids are
10557/10558).

| Job | Step | State | ExitCode | RunTime | Limit | Node / CPUs | Dependency |
|---:|---|---|---|---:|---:|---|---|
| 10557 | A-p1.7-518-fix-build | COMPLETED | 0:0 | 00:08:05 | 00:45:00 | EVO-X2 / 16 | - |
| 10558 | A-p1.7-518-fix-cell | COMPLETED | 0:0 | 00:34:44 | 01:00:00 | EVO-X2 / 16 | afterok:10557 |

Job 10558 ran the 3 ABBA rounds of both suites (12 run directories, 6 per suite) with
all runs rc=0. Per-run records are in `runs/p17-518-f/` and `runs/p17-518-c/`.

## Results

- `rows.tsv`: 186 rows (174 measured `ok` rows, 3 AA samples each, plus 12 `skipped`
  vendor rows for the C-order vendor paths).
- `summary.tsv` / `summary.json`: the six cells, before/after medians over 9 AA samples
  per arm, per-round medians, A/A control ratios and clock ranges.

Summary (colmat, EVO-X2, nproc 16, 16T; before = `460d103b`, after = `0b391d6c`):

| Cell | Before (ns) | After (ns) | After/Before | Round ratios r1/r2/r3 | faer A/A | OpenBLAS A/A |
|---|---:|---:|---:|---|---:|---:|
| householder_apply f64 f 1024x64 | 67848.0 | 65568.0 | 0.9664 | 0.9451 / 1.0006 / 0.9609 | 1.0260 | 0.9886 |
| householder_apply f64 c 1024x64 | 93508.0 | 64338.0 | 0.6880 | 0.7100 / 0.6795 / 0.7036 | 0.9991 | - |
| qr f64 f 1024x64 | 406107.0 | 393628.0 | 0.9693 | 0.9618 / 0.9713 / 0.9658 | 0.9977 | 1.0111 |
| qr f64 c 1024x64 | 744377.0 | 559813.0 | 0.7521 | 0.7385 / 0.7390 / 0.7612 | 0.9567 | - |
| lu f64 n=2048 | 13537262.0 | 14658697.0 | 1.0828 | 1.0920 / 1.0815 / 1.0779 | 1.0000 | 1.0026 |
| lu f64 n=4096 | 71601762.0 | 97074066.0 | 1.3557 | 1.3767 / 1.3369 / 1.3455 | 1.0106 | 1.0113 |

Measured result:

- The owner read is confirmed: `lu-f64-f-4096-16t` is **+35.6% slower** after the fix
  (after/before 1.3557; 71.60 ms -> 97.07 ms; every round 1.337-1.377). This is a
  regression above the 3% threshold.
- A second cell is above 3% slower: `lu-f64-f-2048-16t` is **+8.3% slower**
  (after/before 1.0828; 13.54 ms -> 14.66 ms; every round 1.078-1.092).
- The regression cell `householder_apply-f64-f-1024x64-16t` (f64 f 1024x64, column-major)
  is back within the 3% criterion: after/before 0.9664 (67.85 -> 65.57 µs, rounds
  0.9451 / 1.0006 / 0.9609).
- `householder_apply-f64-c-1024x64-16t` (f64 c 1024x64, row-major) is 31.2% faster
  (0.6880; 93.51 µs -> 64.34 µs; every round 0.680-0.710).
- `qr-f64-f-1024x64-16t` (f64 f 1024x64, column-major) is 3.1% faster (0.9693) and
  `qr-f64-c-1024x64-16t` (f64 c 1024x64, row-major) is 24.8% faster (0.7521), both
  within the 3% criterion.
- A/A controls stay near 1.0 (faer 0.9567-1.0260, OpenBLAS 0.9886-1.0113), and the clock
  is unchanged between arms (f cells 2972.667 vs 2972.981 MHz; c cells 2969.370 vs
  2969.182 MHz).

## Files

- `run.sbatch`, `submit.py`, `rehearse_local.sh`: job, submission and local rehearsal scripts.
- `suites/`: the two measuring suites and the two local rehearsal suites.
- `harvest.py`: harvests `rows.tsv`, `summary.tsv` and `summary.json` from `runs/`.
- `runs/p17-518-f/`, `runs/p17-518-c/`: the 12 recorded run directories verbatim.
- `rows.tsv`, `summary.tsv`, `summary.json`: harvested rows and per-cell summaries.
- `rehearsal/`: local rehearsal records; `dry-runs.tsv`, `dry/`: test-only dry runs;
  `jobs.tsv`: submitted jobs.

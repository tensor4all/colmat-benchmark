# p1.7: colmat-rs#518 fix measurement on evo2 (16T)

Before = `460d103b6dafff60850a99233decaecf7a1550cf` (colmat-rs#518 base on `main`).
After = `0b391d6cfa17a3a592af467f5ea6e7240b601666` (`fix/513-self-scaling` fix head;
the previous head `335fb5f76621695821f6636966025356c9e9d679` is the failing measurement).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).
Harness = `1d7d4cc07fd983f59ea1246b919ebb716de8638e`; campaign-toolkit =
`6184315c529b7661fc01479972c6ab5035bcf428`.

Status: rehearsal passed on evo (4T before-arm record for both suites: F 63 rows, C 30 rows,
under `rehearsal/`); `sbatch --test-only` passed for both jobs (`dry-runs.tsv`, `dry/`);
submitted evo2 jobs build `10557` (45 min) and cell `10558` (60 min, `afterok:10557`) in
`jobs.tsv`. Rows and README results are added after the job completes.

## Protocol

- Cells at 16T: `householder_apply` f64 1024x64 column-major (regression cell) and
  row-major; `qr` f64 1024x64 column-major and row-major; `lu` f64 n=2048 and n=4096
  (column-major). Suites `p17-518-f` (F order: householder_apply, qr, lu 2048/4096)
  and `p17-518-c` (C order: householder_apply, qr).
- Three ABBA rounds per arm in one cell job (`before, after, after, before, before, after`),
  each arm-round invokes `scripts/record_run.py ... --reps 5 --aa 3 --prime-ms 250
  --no-publish --allow-local-commits` once per suite. Cell median is the median over all
  9 AA samples of the three runs of that arm.
- Host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16,
  SMT off, boost 0, governor performance, 3.0 GHz cap; Slurm `perf --exclusive -c 16`.
- Width/task split: the harness does not print the block-apply width or task count; the
  fix's source rule (`cost::block_apply_width`) and its unit-test expectations are noted
  in the results section. On evo2 16T the fix's unit test expects the `1024x64` f64
  column-major apply at width 16, the row-major apply at width 8, and the 16-column
  blocks of a thin `Q` at width 8 (tasks are `min(n_tasks, width)`).
- Rehearsal: local evo host (12 logical CPUs, 4T measured on CPUs 4-7, before arm
  `460d103b`), both rehearsal suites recorded to their record files; the rehearsal host
  was shared, so the rehearsal wrapper used `PINNED_MAX_BUSY=1.0` and recorded the
  frequency floor warning without failing.

## Files

- `run.sbatch`, `submit.py`, `rehearse_local.sh`: job, submission and local rehearsal scripts.
- `suites/`: the two measuring suites and the two local rehearsal suites.
- `harvest.py`: harvests `rows.tsv`, `summary.tsv` and `summary.json`.

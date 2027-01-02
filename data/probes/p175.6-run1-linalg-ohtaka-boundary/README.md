# p175.6: run1 linalg-ohtaka-boundary rows

## Provenance

- Measured colmat revision: `7b9ad9af145a9ee61eff22def10fdc9453562398`
  (binary path `7b9ad9af145a-mkl`, colmat 0.35.0).
- The revision does not contain `colmat-rs` main (92 commits behind main at the
  p175.3 check).
- Upstream faer baseline: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
  (`faer-v0.24.4`).
- Harness revision: unverified; the archived run directory has no `run.yaml` or
  manifest, and the Slurm logs do not record it.
- Binary: `7b9ad9af145a-mkl` (MKL arm, `fbench` release build).
- Profile / suite: `ohtaka-cpu` / `faer-kernels-ohtaka-large`, regime
  `linalg-ohtaka-boundary`, f64, F (column-major) order, n = 4095 and 4097,
  batch 1, rows `colmat,lapack-mkl`, 5 reps, 250 ms priming, median statistic.

## Why these four cells are run1, not job 3257240

Job `3257240` hit Slurm `TIMEOUT` (elapsed `24:00:19`, 1 node); its cells are not
used. The four boundary cells below come from a separate run, run1 of the CPU-2
large MKL slice (`20261218T211203Z-p31-cpu2-large-mkl-run2`), jobs
`3275663`–`3275666`. All four completed with Slurm `COMPLETED` and exit `0:0`,
56/56 rows each (`ok`). They therefore come from run1 rather than the timed-out
job `3257240`.

## Cells (one row per job)

| Job | Host | nproc | MHz | Threads | Rows OK | Rows FAIL | Walltime (s) | Node-h |
|---|---|---:|---|---:|---:|---:|---:|---:|
| 3275663 | c18u03n2 | unverified | unverified | 16 | 56 | 0 | 1493 | 0.415 |
| 3275664 | c18u05n1 | unverified | unverified | 32 | 56 | 0 | 1049 | 0.291 |
| 3275665 | c18u04n4 | unverified | unverified | 64 | 56 | 0 | 1149 | 0.319 |
| 3275666 | c18u02n4 | unverified | unverified | 128 | 56 | 0 | 2075 | 0.576 |

Per-job `nproc` was not captured in the archived logs; the `ohtaka-cpu` node
profile has 128 logical CPUs. MHz is unverified: `ohtaka-cpu` exposes no cpufreq
and the archived frequency sidecars have no populated `freq_khz` samples.
Node-hours use `walltime × 1 node / 3600`; the four cells sum to 1.602 node-h
(1.603 node-h in Slurm accounting).

## Files

- `rows.tsv`: 224 rows (4 thread cells × 56 timing rows), one row per
  `(cell, family, shape, backend, variant)`. `median_ms` is the archived CSV's
  `total_ms`; `samples_ms` preserves its five samples. `backend` is the archived
  `row` column (`colmat` or `lapack-mkl`) and `variant` is its `note`
  (`api-inclusive` or empty).
- `jobs.tsv`: the four run1 jobs with host, threads, state, row counts, walltime,
  node-hours, binary and revisions.
- `harvest.py`: re-derives `rows.tsv` and `jobs.tsv` from the p175.3 archive.

The source timing CSVs and their affinity/guard/frequency sidecars are in
`data/probes/p175.3-ohtaka-2026-12-23/20261218T211203Z-p31-cpu2-large-mkl-run2/`.
The raw Slurm logs in the p175.3 archive contain absolute home paths and are not
copied here; no absolute home path or user name appears in this directory.

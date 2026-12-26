da138124a6f7144757e1e0ee9d997188c6428f37 — candidate
64de0de38e1df81060ea2572d83521b9cc865b87 — baseline

# p233.2: colmat-rs #468 adoption worklog

The block Householder row-split change directly affects `householder_apply`. Tall QR factorization, explicit QR, and the two SVD modes are downstream guards. GEMM and LU are collateral controls.

The existing fbench adapter binds basis and target widths for tall Householder fixtures. Of the six approved shapes only `4096x256/256` is representable; the other 60 target cells (five shapes × two dtypes × two orders × three budgets) cannot be measured without a different fixture. The harness declares all four tall guard families. The adoption grid caps at 8T; neither the issue #40 scaling curve nor its separate OpenBLAS comparison is part of #468 acceptance.

## Provenance (re-measurement at harness main after PR #373)

- candidate: `da138124a6f7144757e1e0ee9d997188c6428f37` (colmat-rs #468 head; `6d6e727e` is never measured)
- baseline: `64de0de38e1df81060ea2572d83521b9cc865b87` (parent named by the owner instruction)
- upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- harness: `eaee674cc7fc5985ce477045188e0dd92e930688` = colmat-benchmark `main` `8237bb8201f196ad799a0f0598a8930057ef8da7` (includes PR #373) plus the two suite declarations (`benchmarks/suites/colmat-468-{c,f}.yaml`) only; no harness code edited
- campaign-toolkit: `764e66540baf6577ccf2da340e620173637961b9`
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc=16, SMT off, boost=0, governor=performance, 3.0 GHz cap
- evo2 work directory: `~/work/468-da138124/` (results stay on the measuring host; only record rows are copied here)

## Submission and dry runs

All 30 cells passed `sbatch --test-only` (dry-run job ids 4434–4463) before any live submission; see `dry-runs.tsv`. They were submitted as one `sbatch -p bench --exclusive` job per cell, chained with `afterany`, jobs 4464–4493 (`jobs.tsv`). Each job measures baseline and candidate in the same exclusive allocation with `--reps 5 --aa 4 --prime-ms 250`; observer CPUs `8-15`.

## Status

Submitted 2026-12-27 01:11 JST (2026-12-26 16:11 UTC). Harvested at 2026-12-27 04:16 JST (2026-12-26 19:16 UTC) from `~/work/468-da138124/logs/` (single read of `squeue`, `scontrol show job 4487` and `/var/log/slurm/jobcomp.log`):

- **Completed: 16** — jobs 4470–4485 (cells 07–22), `JobState=COMPLETED` with `ExitCode=0:0` in `jobcomp.log`; each has a `logs/<job>.compare.json` with `identity_differences: []`, and the faer control was outside its recorded baseline range in 0 of 16 cells.
- **Running: 1** — job 4487 (cell 24, `lu` 1024 f64 4T f), listed `RUNNING` in `squeue` and `JobState=RUNNING` / `Reason=None` / `Dependency=(null)` in `scontrol show job 4487`, started 2026-12-27T04:11:59 JST; no `compare.json` yet, so it has no row.
- **Failed: 1** — job 4486 (cell 23, `gemm` 2048 f64 8T f), `JobState=FAILED` with `ExitCode=75:0` in `jobcomp.log`; its `.err` records the evo2 idle gate refusing the cell after 8 attempts because cpus 8–15 were busy (exit 75), and no `compare.json` exists.
- **Pending / never started: 12** — jobs 4464–4469 (cells 01–06) and 4488–4493 (cells 25–30), all listed `PENDING` with 0:00 elapsed in `squeue`.
- **Cancelled: 0.**

No job was held, released or cancelled by this slot.

## Harvested cells

Every completed cell is one row in [rows.tsv](rows.tsv) with the full 40-hex `candidate_rev` (`da138124a6f7144757e1e0ee9d997188c6428f37`) first and `baseline_rev` (`64de0de38e1df81060ea2572d83521b9cc865b87`) second, host, candidate-manifest median MHz, nproc, thread count, colmat baseline/candidate medians (ms) and the rotation-averaged `candidate_over_baseline` ratio. Guard families (`qr_factor`, `qr`, `svd_thin`, `svd_values`) are present at 4T and 8T as their own rows. The faer control below is the unchanged row; the full compare records stay on evo2.

| Cell | Job | Family | Shape | dtype | Threads | Order | Host | nproc | MHz | colmat baseline → candidate (ms) | candidate/baseline | faer control ratio |
|---|---:|---|---|---|---:|---|---|---:|---:|---|---:|---:|
| 07 | 4470 | `qr_factor` | 4096x256 | f64 | 4 | f | EVO-X2 | 16 | 2970.264 | 4.80114 → 4.93978 | 1.029× | 0.996× |
| 08 | 4471 | `qr_factor` | 4096x256 | f64 | 8 | f | EVO-X2 | 16 | 2977.261 | 3.95678 → 4.07621 | 1.030× | 0.994× |
| 09 | 4472 | `qr_factor` | 4096x256 | c64 | 4 | f | EVO-X2 | 16 | 2966.679 | 12.6158 → 12.42 | 0.985× | 1.010× |
| 10 | 4473 | `qr_factor` | 4096x256 | c64 | 8 | f | EVO-X2 | 16 | 2972.512 | 9.26484 → 8.99274 | 0.969× | 1.005× |
| 11 | 4474 | `qr` | 4096x256 | f64 | 4 | f | EVO-X2 | 16 | 2979.879 | 8.84681 → 8.97088 | 1.013× | 1.002× |
| 12 | 4475 | `qr` | 4096x256 | f64 | 8 | f | EVO-X2 | 16 | 2981.775 | 6.36914 → 6.49102 | 1.019× | 0.997× |
| 13 | 4476 | `qr` | 4096x256 | c64 | 4 | f | EVO-X2 | 16 | 2970.281 | 26.8087 → 26.595 | 0.991× | 1.005× |
| 14 | 4477 | `qr` | 4096x256 | c64 | 8 | f | EVO-X2 | 16 | 2975.8145 | 17.4239 → 17.1887 | 0.985× | 1.008× |
| 15 | 4478 | `svd_thin` | 4096x256 | f64 | 4 | f | EVO-X2 | 16 | 2981.2695 | 13.7855 → 14.3462 | 1.041× | 1.000× |
| 16 | 4479 | `svd_thin` | 4096x256 | f64 | 8 | f | EVO-X2 | 16 | 2991.642 | 11.2751 → 11.8762 | 1.053× | 0.997× |
| 17 | 4480 | `svd_thin` | 4096x256 | c64 | 4 | f | EVO-X2 | 16 | 2968.282 | 34.8624 → 35.9037 | 1.030× | 1.000× |
| 18 | 4481 | `svd_thin` | 4096x256 | c64 | 8 | f | EVO-X2 | 16 | 2983.564 | 25.2327 → 26.1739 | 1.038× | 0.997× |
| 19 | 4482 | `svd_values` | 4096x256 | f64 | 4 | f | EVO-X2 | 16 | 2972.3955 | 8.7101 → 9.34676 | 1.073× | 1.002× |
| 20 | 4483 | `svd_values` | 4096x256 | f64 | 8 | f | EVO-X2 | 16 | 2984.8455 | 7.97069 → 8.58806 | 1.079× | 1.003× |
| 21 | 4484 | `svd_values` | 4096x256 | c64 | 4 | f | EVO-X2 | 16 | 2977.304 | 18.5171 → 19.3511 | 1.045× | 1.007× |
| 22 | 4485 | `svd_values` | 4096x256 | c64 | 8 | f | EVO-X2 | 16 | 2989.013 | 15.3556 → 16.1644 | 1.053× | 1.005× |

All completed cells are `tall` regime, `f` order. Cell 22 (job 4485) completed with `frequency_below_floor: true` in its candidate manifest (one sample at 2000000 kHz, below `min_freq_khz` 2850000; manifest median 2989.013 MHz); its `compare.json` has `identity_differences: []` and its faer control is inside the recorded baseline range, so the row is reported as recorded.

## Missing cells

A cell that did not complete gets no row. The 14 missing cells are:

| Cell | Job | Family | Shape | dtype | Threads | Regime | State | Record |
|---|---:|---|---|---|---:|---|---|---|
| 01 | 4464 | `householder_apply` | 4096x256 | f64 | 1 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 02 | 4465 | `householder_apply` | 4096x256 | f64 | 4 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 03 | 4466 | `householder_apply` | 4096x256 | f64 | 8 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 04 | 4467 | `householder_apply` | 4096x256 | c64 | 1 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 05 | 4468 | `householder_apply` | 4096x256 | c64 | 4 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 06 | 4469 | `householder_apply` | 4096x256 | c64 | 8 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 23 | 4486 | `gemm` | 2048 | f64 | 8 | gemm | FAILED | jobcomp: ExitCode=75:0; idle gate host busy on cpus 8–15 after 8 attempts (exit 75); no compare.json |
| 24 | 4487 | `lu` | 1024 | f64 | 4 | lu | RUNNING | scontrol: JobState=RUNNING since 2026-12-27T04:11:59 JST; no compare.json yet |
| 25 | 4488 | `householder_apply` | 4096x256 | f64 | 1 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 26 | 4489 | `householder_apply` | 4096x256 | f64 | 4 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 27 | 4490 | `householder_apply` | 4096x256 | f64 | 8 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 28 | 4491 | `householder_apply` | 4096x256 | c64 | 1 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 29 | 4492 | `householder_apply` | 4096x256 | c64 | 4 | target | PENDING | squeue: PENDING, 0:00 (never started) |
| 30 | 4493 | `householder_apply` | 4096x256 | c64 | 8 | target | PENDING | squeue: PENDING, 0:00 (never started) |

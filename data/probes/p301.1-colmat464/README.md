ebac44063cd95bf2a701f29536fe10fb1c409b8e

# p301.1 — colmat-rs#464 GEVD old/new reduction and solve cells on evo2

Status: complete. All ten cells (`4408`–`4426`, after build `4406`) ran on
`EVO-X2` as one `sbatch --exclusive` `perf` job per cell, each completed with
exit code `0` and frequency guard `PASS`. The first submission (`4383`, cells
`4386`–`4404`) was cancelled before any job started because its spooled batch
script had a shell syntax error; no measurement ran from it. The cancelled rows
are kept in [jobs.tsv](jobs.tsv).

- colmat-rs revision (first): `ebac44063cd95bf2a701f29536fe10fb1c409b8e` (head of
  the #463 merge referenced by #464; contained in colmat-rs `main` — `main` is
  21 commits ahead and 0 behind at collection time).
- Harness: `colmat-benchmark` branch
  `ebac44063cd95bf2a701f29536fe10fb1c409b8e-p301.1-gevd-cells`; the measured
  `driver-bench/gevd` code is `0c439799cc31d5ebe88aaab4e68aefd0991e632c`,
  binary SHA-256
  `7c63eab8cbd49d110ab351f53e7bd3f104c2ebb8e7a1346411eccdeb4c07047b`.
  `driver-bench/gevd` emits four arms per cell (old/new × reduce/solve).
- Grid: n = 256 / 1024 / 2048 × {f64, c64} × 1 thread at block width 64, plus
  n = 1024 × {f64, c64} at block widths 32 and 128 (10 cells, 4 arms each =
  40 rows).
- Width 64 uses the pinned public `self_adjoint_to_standard_in_place`
  (`pinned-public-api`); widths 32 and 128 use the labelled benchmark-only
  mirror of `gevd::to_standard::{blocked, unblocked}` at that revision with the
  block size as a parameter (`benchmark-mirror`).
- Each job is one `sbatch --exclusive` `perf` job (16 allocated CPUs, 1 measured
  thread, measured CPU set `0`, observer `8-15`, requested walltime
  `00:30:00`); every job was dry-run with `sbatch --test-only` before
  submission; the chain uses `afterany`. Host, measured MHz (`mhz_min` /
  `mhz_median` / `mhz_max`) and nproc (`nproc=16` allocated,
  `measured_nproc=1`) are recorded with every row.
- Jobs are listed in [jobs.tsv](jobs.tsv); raw results remain on evo2 under
  `~/work/gevd-p301.1/results/<job_id>/`.

## Files

- [rows.tsv](rows.tsv): 40 rows, one per harness arm (colmat pin first column,
  job id, host, nproc, MHz, scope, arm, median/min/max ns, samples, per-arm
  residual; see below).
- [cells.tsv](cells.tsv): per-cell job id, MHz, frequency guard, and the old/new
  medians and new/old ratios for both scopes.
- [draft-comment.md](draft-comment.md): link comment for colmat-rs#464.
- [jobs.tsv](jobs.tsv): submitted build/cell -> sbatch job id -> `afterany`
  dependency chain (including the cancelled `4383` chain).

## Residual field

The original recording wrote one `residual` number per scope. For both
reduction arms it was the cross-arm agreement
`max|C_old - C_new| / (max|C_old| * n * eps)`, and for both solve arms it was
`max|lambda_new - lambda_base| / (max|C_old| * n * eps)` against the pinned
`self_adjoint_generalized_eigen` base. Both arms in a scope therefore carried
the same agreement number, not an arm's own residual.

The `residual` column in [rows.tsv](rows.tsv) now holds each arm's own
dimensionless residual. Reduction arms (`gevd-reduce-old`, `gevd-reduce-new`)
report `||A - L C L^H||_F / ||A||_F` from that arm's `L` and `C`; solve arms
(`gevd-solve-old`, `gevd-solve-new`) report
`max_j ||A u_j - lambda_j B u_j||_2 / (||A u_j||_2 + |lambda_j| ||B u_j||_2)`
from that arm's eigenpairs. These fields were recomputed in `--verify-only`
mode (no timing) at the same pin and cell configuration; timings, pins, MHz,
host, nproc, cell configuration and Slurm job ids remain the original evo2
recording. The driver still checks the cross-arm agreements against
`RESIDUAL_LIMIT` before timing.

## Per-cell results (1 thread, evo2 `EVO-X2`)

| colmat_sha | cell | variant | job | MHz median | reduce old / new ns | new/old | solve old / new ns | new/old |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n256-t1-w64` | `pinned-public-api` | `4408` | 2980.756 | 782525.0 / 820234.0 | 1.0482 | 4055690.0 / 4106683.5 | 1.0126 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n256-t1-w64` | `pinned-public-api` | `4410` | 2981.054 | 2703413.0 / 2217008.0 | 0.8201 | 10406635.0 / 9938560.0 | 0.9550 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n1024-t1-w64` | `pinned-public-api` | `4412` | 2979.447 | 46397916.0 / 26507686.5 | 0.5713 | 179619494.0 / 160297527.0 | 0.8924 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n1024-t1-w64` | `pinned-public-api` | `4414` | 2970.129 | 138015975.0 / 86310620.0 | 0.6254 | 527539708.0 / 476020739.0 | 0.9023 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n2048-t1-w64` | `pinned-public-api` | `4416` | 2965.604 | 339348153.0 / 194871239.0 | 0.5743 | 1351784232.0 / 1204831169.0 | 0.8913 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n2048-t1-w64` | `pinned-public-api` | `4418` | 2970.207 | 1034483989.0 / 646308557.0 | 0.6248 | 4286739285.0 / 3895654301.0 | 0.9088 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n1024-t1-w32` | `benchmark-mirror` | `4420` | 2978.871 | 43809524.0 / 27053588.0 | 0.6175 | 176950431.0 / 159854492.0 | 0.9034 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n1024-t1-w32` | `benchmark-mirror` | `4422` | 2970.209 | 137344690.0 / 86302397.0 | 0.6284 | 526802260.0 / 474865866.0 | 0.9014 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n1024-t1-w128` | `benchmark-mirror` | `4424` | 2977.976 | 43952728.0 / 30030402.5 | 0.6832 | 177073263.0 / 162784589.0 | 0.9193 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n1024-t1-w128` | `benchmark-mirror` | `4426` | 2970.097 | 137624903.0 / 92146259.0 | 0.6695 | 526627157.0 / 480790905.0 | 0.9130 |

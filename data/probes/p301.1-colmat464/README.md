ebac44063cd95bf2a701f29536fe10fb1c409b8e

# p301.1 / p310.2 — colmat-rs#464 GEVD old/new reduction and solve cells on evo2

Status: complete. The p301.1 ten cells (`4408`–`4426`, after build `4406`) ran on
`EVO-X2` as one `sbatch --exclusive` `perf` job per cell, each completed with
exit code `0` and frequency guard `PASS`. The first p301.1 submission (`4383`,
cells `4386`–`4404`) was cancelled before any job started because its spooled
batch script had a shell syntax error; no measurement ran from it. The cancelled
rows are kept in [jobs.tsv](jobs.tsv).

The p310.2 follow-up added twelve cells (`4856`–`4878`, after build `4854`) for
4 and 8 threads at block width 64, also one `sbatch --exclusive` `perf` job per
cell, each completed with exit code `0` and frequency guard `PASS`.

- colmat-rs revision (first): `ebac44063cd95bf2a701f29536fe10fb1c409b8e` (head of
  the #463 merge referenced by #464; contained in colmat-rs `main` — `main` is
  21 commits ahead and 0 behind at collection time). p310.2 built against the
  same pin; no newer benchmark pin was published in colmat-rs `main` docs at
  collection time.
- Harness p301.1: `colmat-benchmark` branch
  `ebac44063cd95bf2a701f29536fe10fb1c409b8e-p301.1-gevd-cells`; the measured
  `driver-bench/gevd` code is `0c439799cc31d5ebe88aaab4e68aefd0991e632c`,
  binary SHA-256
  `7c63eab8cbd49d110ab351f53e7bd3f104c2ebb8e7a1346411eccdeb4c07047b`.
  `driver-bench/gevd` emits four arms per cell (old/new × reduce/solve).
- Harness p310.2: `colmat-benchmark` branch
  `ebac44063cd95bf2a701f29536fe10fb1c409b8e-p310.2-gevd-4t8t-cells`; the
  measured `driver-bench/gevd` code is
  `370f6874e5ffc4f225c97c6826b765c307493163`, binary SHA-256
  `f5ced92a4974b48c9ff85c94e3868131f5fb13829b07ce0e47cf4b1e58f58b32`.
- Grid p301.1: n = 256 / 1024 / 2048 × {f64, c64} × 1 thread at block width 64,
  plus n = 1024 × {f64, c64} at block widths 32 and 128 (10 cells, 4 arms each
  = 40 rows).
- Grid p310.2: n = 256 / 1024 / 2048 × {f64, c64} × {4, 8} threads at block
  width 64 (12 cells, 4 arms each = 48 rows), all `pinned-public-api`.
- Width 64 uses the pinned public `self_adjoint_to_standard_in_place`
  (`pinned-public-api`); widths 32 and 128 use the labelled benchmark-only
  mirror of `gevd::to_standard::{blocked, unblocked}` at that revision with the
  block size as a parameter (`benchmark-mirror`).
- Each job is one `sbatch --exclusive` `perf` job (16 allocated CPUs, requested
  walltime `00:30:00`, observer CPUs `8-15`); every job was dry-run with
  `sbatch --test-only` before submission; the chain uses `afterany`. The 1T
  cells measured CPU set `0`; the 4T cells `0,1,2,3` and the 8T cells
  `0,1,2,3,4,5,6,7` (both L3-local in the 0-7 L3 domain). Host, measured MHz
  (`mhz_min` / `mhz_median` / `mhz_max`) and nproc (`nproc=16` allocated,
  `measured_nproc` = 1, 4 or 8) are recorded with every row.
- Jobs are listed in [jobs.tsv](jobs.tsv); raw p301.1 results remain on evo2
  under `~/work/gevd-p301.1/results/<job_id>/` and p310.2 results under
  `~/work/gevd-p310.2/results/<job_id>/`.

## Files

- [rows.tsv](rows.tsv): 88 rows (40 p301.1 + 48 p310.2), one per harness arm
  (colmat pin first column, job id, host, nproc, MHz, scope, arm, median/min/max
  ns, samples, per-arm residual; see below).
- [cells.tsv](cells.tsv): 22 cells (10 p301.1 + 12 p310.2), per-cell job id, MHz,
  frequency guard, and the old/new medians and new/old ratios for both scopes.
- [draft-comment.md](draft-comment.md): link comment for colmat-rs#464.
- [jobs.tsv](jobs.tsv): submitted build/cell -> sbatch job id -> `afterany`
  dependency chain (including the cancelled `4383` chain and the p310.2 chain).
  The `script_sha256` column records the sbatch script sha256 at each submission:
  `3742ebd7…` is `scripts/evo2/p301_1_gevd.sbatch` at revision `a457edf2`
  (measured p301.1 chain) and `f3355ee0…` is `scripts/evo2/p310_2_gevd.sbatch` at
  revision `9f502c4e` (p310.2 chain); both were consolidated into the shared
  `scripts/evo2/gevd.sbatch` + `scripts/evo2/submit_gevd.sh`. The cancelled `4383`
  chain has `-` because its pre-fix script text was not preserved.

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
from that arm's eigenpairs. For the p301.1 rows these fields were recomputed in
`--verify-only` mode (no timing) at the same pin and cell configuration;
timings, pins, MHz, host, nproc, cell configuration and Slurm job ids remain the
original evo2 recording. The p310.2 rows were recorded directly with the
per-arm residual driver (p310.1) and carry its residuals without a separate
verify-only pass. The driver still checks the cross-arm agreements against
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

## Per-cell results (4 and 8 threads, width 64, evo2 `EVO-X2`)

| colmat_sha | cell | variant | job | MHz median | reduce old / new ns | new/old | solve old / new ns | new/old |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n256-t4-w64` | `pinned-public-api` | `4856` | 2969.604 | 349169.0 / 587187.0 | 1.6817 | 1905485.5 / 2158547.0 | 1.1328 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n256-t4-w64` | `pinned-public-api` | `4858` | 2975.618 | 966855.0 / 1371732.0 | 1.4188 | 3861198.5 / 4260316.5 | 1.1034 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n1024-t4-w64` | `pinned-public-api` | `4860` | 2977.648 | 16696225.0 / 11458350.0 | 0.6863 | 60454619.0 / 54944272.0 | 0.9089 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n1024-t4-w64` | `pinned-public-api` | `4862` | 2969.665 | 43607109.0 / 31994634.0 | 0.7337 | 156838878.0 / 145995219.0 | 0.9309 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n2048-t4-w64` | `pinned-public-api` | `4864` | 2970.361 | 109976842.0 / 70507013.0 | 0.6411 | 405880447.0 / 362793622.0 | 0.8938 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n2048-t4-w64` | `pinned-public-api` | `4866` | 2967.524 | 296471688.0 / 208442974.0 | 0.7031 | 1195034271.0 / 1099867572.0 | 0.9204 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n256-t8-w64` | `pinned-public-api` | `4868` | 2973.592 | 312490.0 / 569407.0 | 1.8222 | 1696612.0 / 1961323.5 | 1.1560 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n256-t8-w64` | `pinned-public-api` | `4870` | 2973.459 | 789675.0 / 1265905.0 | 1.6031 | 3133682.0 / 3596103.0 | 1.1476 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n1024-t8-w64` | `pinned-public-api` | `4872` | 2979.332 | 12679623.5 / 9225352.0 | 0.7276 | 42622610.0 / 39046251.0 | 0.9161 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n1024-t8-w64` | `pinned-public-api` | `4874` | 2978.827 | 28442806.0 / 23377461.0 | 0.8219 | 97800427.0 / 92965458.0 | 0.9506 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `f64-n2048-t8-w64` | `pinned-public-api` | `4876` | 2971.257 | 77758927.0 / 50899507.0 | 0.6546 | 253628733.0 / 222690791.0 | 0.8780 |
| `ebac44063cd95bf2a701f29536fe10fb1c409b8e` | `c64-n2048-t8-w64` | `pinned-public-api` | `4878` | 2971.910 | 176728989.0 / 137284824.0 | 0.7768 | 680712308.0 / 632544885.0 | 0.9292 |

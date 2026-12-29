# p223.1: colmat-rs#40 and #82 rows on evo2

colmat candidate (full 40-hex): `ab8af9df84e730a7fffcbe39fb53e5db096a528d`
(colmat-rs `origin/main`, 2026-12-27; contains `main` — it is the current
`pins/colmat.rev` of colmat-benchmark).
colmat baseline (full 40-hex): `6a3d1a0b4e7421d7ce98393b365f69a30c4f912f`
(parent of the block-apply row split, column-only; ancestor of candidate).
upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).

Status: in progress. Results under `~/work/colmat40/` on evo2.

## Grid

- #40: `householder_apply`, f64, 4096x256 and 16384x256, C and F orders, 1/4/8/16T,
  OpenBLAS arm (`colmat`, `faer`, `lapack-openblas`), baseline and candidate in the same
  exclusive job.
- #82: `qr_factor` and `qr`, 4096x256, f64, F order, 1/4/8T, MKL arm
  (`colmat`, `faer`, `lapack-mkl`) at the candidate; plus 8T OpenBLAS arm.

One cell = one `sbatch -p perf --exclusive` job. The build job is the parent of the
cells with `afterok`; cells form one `afterany` chain. One `sbatch --test-only` dry run
precedes the chain.

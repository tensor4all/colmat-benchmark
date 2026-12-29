# p348.1: colmat-rs#40 column-only vs row split on evo2

Status: in progress (harness prepared, measurement pending).

`f62ce33db86be6751e3e5af2af8f556543c341da` — colmat candidate (colmat-rs `origin/main`,
2026-12-29; contains `main`, row split for the deep targets).
`6a3d1a0b4e7421d7ce98393b365f69a30c4f912f` — colmat baseline (parent of the block-apply
row split `856089b5`; column-only; ancestor of the candidate).
`0539947ffb757a739d7e703a7d2fa0c792a909c1` — upstream faer (`faer-v0.24.4`).

- colmat-benchmark checkout measured with: `03e6e6d52863496bfb0507500cf6e3ccac4261bc` (main)
  plus the `p348-40-openblas` suite declaration only ([suites/](suites/)). There is no
  `pins/colmat-rs.rev` in the repository; `pins/colmat.rev` is `ab8af9df...`, not the
  revision measured here.
- campaign-toolkit: `4d1ddd57e37a5748c0761515bbd9e92e73308748` (the pin in `requirements.txt`
  at `03e6e6d5`).
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc 16, SMT off,
  boost 0, governor performance, 3.0 GHz cap.

## Grid

`householder_apply`, f64, F order, 4096x256 and 16384x256, 4 and 8 threads, OpenBLAS arm
(`colmat`, `faer`, `lapack-openblas`), column-only baseline and row-split candidate in the
same `sbatch -p perf --exclusive` job. One cell = one job; the build job is the parent of
the cells with `afterok` and the cells form one `afterany` chain. One `sbatch --test-only`
dry run precedes the chain. Results stay under `~/work/p348.1-colmat40/` on evo2.

## Files

- [run.sbatch](run.sbatch), [submit.py](submit.py), [suites/p348-40-openblas.yaml](suites/p348-40-openblas.yaml):
  archived harness scripts and suite declaration.

# p370.1: colmat-rs#517 triangular_solve f64 order f quiet-host before/after rows on evo2

Status: in progress (measurement pending, chain 9956-9964).

Note: the first chain 9824-9832 failed before measuring: the pinned campaign-toolkit
`4d1ddd57` rejects a vendorless suite when `benchmarks/campaign.yaml` has a `{vendor}`
build template (`campaign-toolkit#193`).  The suite therefore declares the OpenBLAS arm
(`lapack-openblas`), and `run.sbatch` builds and records with `--vendor openblas` while
keeping the colmat/faer rows as the comparison of interest.  All new sbatch jobs carry
`--nice=10000` (owner rule, 2026-12-30); no job of another user was touched.

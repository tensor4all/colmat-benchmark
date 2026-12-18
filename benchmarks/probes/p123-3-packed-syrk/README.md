# p123.3: packed SYRK versus generic fallback (WIP)

Refs tensor4all/colmat-rs#281.

Measurement pin: `3fff0bda064557466ca8e38bf901a6806bb5a54a` (verified as the remote default-branch HEAD at preflight). This probe does not use or change the publication pin in `pins/colmat.rev` (`7b9ad9af145a9ee61eff22def10fdc9453562398`).

Default-branch evidence: `git merge-base --is-ancestor 3fff0bda064557466ca8e38bf901a6806bb5a54a origin/main` → `rc=0` (no stdout).

Planned grid: f64 column-major, n = 512/1024/2048, block size = 32/64, 1/4 threads, trailing update and full factorization. Compare packed, generic and production in the same benchmark binary, keeping the existing correctness checks. Production dispatch is unchanged.

Official rows: evo2 only, performance governor and boost off, one exclusive Slurm job per cell. Record effective affinity, per-cell active MHz, median seconds, GFLOP/s and packed/generic time ratio. No root rows.

Any optional evo (gfx1150) comparison is a same-binary boost-on ratio, not an absolute value.

Status: preflight pin selected; no new measurements yet.

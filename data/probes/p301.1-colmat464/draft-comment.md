ebac44063cd95bf2a701f29536fe10fb1c409b8e

## Link for colmat-rs#464 (p301.1 GEVD cells on evo2)

- colmat-rs revision: `ebac44063cd95bf2a701f29536fe10fb1c409b8e` (contained in `main`)
- Recorded rows: tensor4all/colmat-benchmark PR #396, `data/probes/p301.1-colmat464/rows.tsv` (40 rows = 10 cells × old/new × reduce/solve)
- Branch: `ebac44063cd95bf2a701f29536fe10fb1c409b8e-p301.1-gevd-cells`
- Host: evo2 (`EVO-X2`), one `sbatch --exclusive` `perf` job per cell, dry-run before each submission, `afterany` chain, 1 thread, observer CPUs 8-15, frequency guard `PASS` for every cell.
- Width 64 uses the pinned public API (`pinned-public-api`); widths 32/128 use the labelled benchmark-only mirror (`benchmark-mirror`).
- p310.2 follow-up: 12 cells (n = 256 / 1024 / 2048 × {f64, c64} × {4, 8} threads at block width 64) recorded in the same `rows.tsv` (48 more rows) and `cells.tsv` (12 more cells), after build `4854`, cells `4856`–`4878`, same pin `ebac44063cd95bf2a701f29536fe10fb1c409b8e`, harness `370f6874e5ffc4f225c97c6826b765c307493163`, binary SHA-256 `f5ced92a4974b48c9ff85c94e3868131f5fb13829b07ce0e47cf4b1e58f58b32`, branch `ebac44063cd95bf2a701f29536fe10fb1c409b8e-p310.2-gevd-4t8t-cells`.
- Residual: the old single number was the cross-arm agreement (`max|C_old - C_new| / (max|C_old| n eps)` for reduction, `max|lambda_new - lambda_base| / (max|C_old| n eps)` for solve) shared by both arms of a scope; `rows.tsv` now carries per-arm residuals: reduction `||A - L C L^H||_F / ||A||_F`, solve `max_j ||A u_j - lambda_j B u_j||_2 / (||A u_j||_2 + |lambda_j| ||B u_j||_2)`, recomputed in verify-only mode at the same pin and configuration (timing, host and job fields unchanged).

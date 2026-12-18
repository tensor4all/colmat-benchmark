# Stage-1 `gemm-f64` sweep, evo2, 2026-12-18 — job status

In-flight Slurm jobs for the declared grid `benchmarks/tuning/gemm-f64.yaml`
(tensor4all/colmat-benchmark#152). This file records the submission while the
jobs run; the recorded cells, `cells.csv`, `passes.csv` and `REPORT.md` are added
when the jobs finish.

- Host / profile: `evo2` (`EVO-X2`, AMD Ryzen AI MAX+ 395, 16 cores, SMT off),
  `evo2-zen5-16c-smt-off`, `placement: allocated`.
- Harness checkout: `/home/shinaoka/work/colmat-p38-2-2026-12-18/harness`,
  commit `69fb4c75` (Derive tuning floor evidence from recorded sidecars, #302).
- Measurements: `colmat` `7b9ad9af145a9ee61eff22def10fdc9453562398` (0.35.0),
  upstream faer `0539947ffb757a739d7e703a7d2fa0c792a909c1` (v0.24.4).
- Output: `/home/shinaoka/work/colmat-p38-2-2026-12-18/out/<job id>/tuning/gemm-f64`.
- Partition `perf`, walltime `00:25:00` per job, `-c 16 --exclusive`.

| job | name | width | order | cells | state at submission |
| --- | --- | --- | --- | --- | --- |
| 293 | `gemm152-w1-f-rest` | 1 | f | 11 (the `square-small` cells are reused from job 154) | PENDING |
| 286 | `gemm152-w1-c` | 1 | c | 22 | PENDING |
| 287 | `gemm152-w2-f` | 2 | f | 22 | PENDING |
| 288 | `gemm152-w2-c` | 2 | c | 22 | PENDING |
| 289 | `gemm152-w4-f` | 4 | f | 22 | PENDING |
| 290 | `gemm152-w4-c` | 4 | c | 22 | PENDING |
| 291 | `gemm152-w8-f` | 8 | f | 22 | PENDING |
| 292 | `gemm152-w8-c` | 8 | c | 22 | PENDING |

The 11 `w1-f-square-small` cells are the already-recorded historical set from
Slurm job 154 (harness `00799258`) and are reused from
`data/tuning/gemm-f64/2026-12-16/`. An earlier attempt had queued job 285
(`gemm152-w1-f`, all groups) before that exclusion was applied; it was cancelled
while still pending (2026-12-18T16:18:13+09:00, before it ran) and replaced by
job 293, so those 11 cells are not re-measured.

Dry runs passed in the same checkout for every submitted filter,
`scripts/tune_sweep.py --grid benchmarks/tuning/gemm-f64.yaml --profile
evo2-zen5-16c-smt-off --widths <W> --orders <O> --dry-run`: 22 cells for each
of the `w1-c`..`w8-c` jobs, and 11 cells for `w1-f-rest`
(`--groups square-cliff,skinny-m,skinny-n`).

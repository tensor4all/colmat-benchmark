7b9ad9af145a9ee61eff22def10fdc9453562398

# p281.5: before/after `colmat::matmul` over the colmat-benchmark set (`colmat-rs#438`)

Status: submitted (2026-12-26T16:25Z) — before `7b9ad9af145a9ee61eff22def10fdc9453562398` (last certified pin on
colmat-rs main before the gate change; the last merged weekly record #365 used it) and after
`8b04bff659eb62fd895f97126b6db6ca30f26ef3` (#478; #490 is a later docs-only PATCHSET commit and is
not part of this revision).

Scope decisions:

- Host: `evo2` (`EVO-X2`, profile `evo2-zen5-16c-smt-off`, `nproc=16`, SMT off, boost=0,
  governor `performance`, 3.0 GHz cap). Only evo2 is reachable from this slot; the ohtaka hosts'
  `small`/`c64`/`large` suites are not measured here.
- Suites: the repository's `colmat-kernels` (small) and `colmat-kernels-large` (large) suites,
  restricted to the `gemm` family (`colmat::matmul`), both declared orders (`c`, `f`), the
  suite's declared evo2 thread rows (`1/4/8/16T` small, `4/8/16T` large), and the declared vendor
  arms `mkl`, `openblas`, `aocl`. Regimes: `gemm-small`, `gemm-mid`, `gemm-tall`, `gemm-wide` for
  small and `gemm-large` for large (the large suite's `gemm-huge` is adoption-only and outside its
  default regime set in `scripts/submit/hosts/evo2.json`).
- Dtypes: `f64` and `c64` (the large suite's declared dtypes; `c64` is the dtype the benchmark
  set's `c64` suite measures and the dtype whose route #478 changed). `f32`/`c32` share the
  f64/c64 routing classes and are not separately measured.
- One cell = one `(suite, vendor, thread row)` exclusive `perf` Slurm job; each job measures the
  before revision then the after revision back-to-back with the campaign recorder
  (`scripts/record_run.py`, `--reps 5 --aa 3 --prime-ms 250`, `--no-publish --allow-local-commits`).

## Submission

The 21 cells are submitted as one `afterany` chain on the evo2 `perf` partition
(`jobs.tsv`); the chain is pending behind the running `p276.2-large-aocl-t16-b` job and
the `strided590` chain, so results are not available in this turn. Results root on evo2:
`~/work/p281.5/` (`results/`, `logs/`, `jobs.tsv`).

Results and per-cell ratios will be added after the jobs complete.

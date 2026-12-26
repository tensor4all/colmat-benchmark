7b9ad9af145a9ee61eff22def10fdc9453562398

# p281.5: before/after `colmat::matmul` over the colmat-benchmark set (`colmat-rs#438`)

Status: submitted (2026-12-26T16:45Z) — before `7b9ad9af145a9ee61eff22def10fdc9453562398` and after
`8b04bff659eb62fd895f97126b6db6ca30f26ef3`. Results are pending in the evo2 Slurm queue; no performance
number is claimed until the jobs finish and their frequency/idle guards pass.

Scope decisions:

- Before revision: `7b9ad9af145a9ee61eff22def10fdc9453562398` is the last certified pin on colmat-rs main
  before `8b04bff6` (`pins/colmat.rev`, colmat 0.35.0) and the revision the last merged weekly record
  (colmat-benchmark#365) used. `67eb1322` is not used: colmat-benchmark#392 carries a PIN WARNING that a
  row at that revision measures the bisected regression, not the gate.
- After revision: `8b04bff659eb62fd895f97126b6db6ca30f26ef3` (colmat-rs#478, `colmat-rs#438`).
  `colmat-rs#490` (the PATCHSET docs entry) merged later (2026-12-26T14:22Z) and is not contained in
  `8b04bff6`.
- The full set, from `docs/benchmark-set.md`: the evo2 row lists only the `small` suite
  (`colmat-kernels`) with vendor arms OpenBLAS, MKL and AOCL and thread rows 1, 4, 8, 16; the same file
  explicitly places `colmat-kernels-large` on evo2 outside the set. The `small`/`large`/`c64` suites of
  `ohtaka-cpu` and `ohtaka-fat` are not reachable from an evo slot (no host key), so the full set
  measurable here is evo2's `small` share. `colmat-kernels.yaml` declares dtypes
  `f64, c64, f32, c32`, orders `c, f`, family `gemm`, and gemm regimes `gemm-small`, `gemm-mid`,
  `gemm-tall`, `gemm-wide`; all are measured. OpenBLAS's `vendor_families` includes `gemm`.
- Host: `evo2` (`EVO-X2`, profile `evo2-zen5-16c-smt-off`, `nproc=16`, SMT off, boost=0, governor
  `performance`, 3.0 GHz cap). `exclusive_machine` is not declared: evo2 is isolated by Slurm.
- One cell = one `(suite, vendor, thread row)` exclusive `perf` Slurm job (12 cells); each job measures
  the before revision then the after revision back-to-back with the campaign recorder
  (`scripts/record_run.py`, `--reps 5 --aa 3 --prime-ms 250`, `--no-publish --allow-local-commits`).
  Every row will carry host, measured active-only MHz (in-cell sampler, idle 2,000,000 kHz samples
  excluded), nproc, threads and the job id, with the full 40-hex before revision in column 0.

Earlier pending submissions (jobs 4517-4557, 21 cells, and 4571-4593, 12 cells with comma-separated
`--export` lists truncated by Slurm) were cancelled before any job ran and replaced by the chain below.
The first had included `colmat-kernels-large` on evo2 (outside the set) and only `f64,c64` (not the
suite's full declared dtype grid); the submitter now encodes comma-separated dtype/regime lists with
`+` for `--export` and `run.sbatch` decodes them.

## Submission

The 12 cells are submitted as one `afterany` chain on the evo2 `perf` partition (`jobs.tsv`), each after
a passing `sbatch --test-only` dry run. Results root on evo2: `~/work/p281.5/` (`results/`, `logs/`,
`jobs.tsv`).

Results, per-cell ratios and any cell outside the 3% acceptance band will be added after the jobs complete.

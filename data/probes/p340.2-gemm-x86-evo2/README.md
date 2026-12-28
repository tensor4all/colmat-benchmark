# p340.2: evo2 before/after GEMM rows for `t4a-private-gemm-x86` 0.1.35

Status: in progress (branch skeleton pushed; cells pending).

## Request

Core's bench ask (2026-12-29, `lead-tensor4all-core` work room): evo2 before/after rows for
`t4a-private-gemm-x86` 0.1.35 — 0.1.34 against `main`, GEMM `f64` and `c64`, small to large,
1/4/8/16 threads, not more than 3 % slower anywhere; rows to post on the version PR
(`tensor4all/t4a-private-gemm-x86#67`) before its merge. Core names no record repository;
the default record repository `tensor4all/colmat-benchmark` is used here, in the repository's
`data/probes/<probe>/` record layout (`README.md`, `rows.tsv`, `cells.json`, `jobs.tsv`,
`comparison.md`).

## Pinned revisions

- Before (`v0.1.34` tag): `f1c1946126f400d4120e4d78eba4329fefdadaec`.
- After (`main`): `d6470bc905db4d3c76bcd39b4d3f7654052cb7d2`.
- Branch / main note: `main` contains `v0.1.34` (ahead 6, behind 0); the version PR #67 is a
  version-only change on `main` (`ea0bf06373161763c7e5eb5bdef2b5cc07afe178`), so measuring `main`
  is the after state.

## Cells

Cells are `(revision, dtype, threads)` jobs, each measuring the shape grid below (f64 and c64,
column-major, AVX-512, `gemm_with` on a `Fork` of the given width) in one exclusive Slurm job:

- shapes: `64x64x64`, `256x256x32`, `256x256x256`, `2676x256x256`, `1024x1024x1024`,
  `2048x2048x2048` (small to large; `2676x256x256` and `256x256x32` are the PR #65 shapes, the
  one-node host rows PR #65 left unmeasured).
- types: `f64`, `c64`.
- threads and CPU sets on evo2 (`EVO-X2`, 16 CPUs): 1T `0`, 4T `0-3`, 8T `0-7`, 16T `0-15`,
  placement `allocated` via `srun --ntasks=1 --cpus-per-task=<threads> --exact` inside
  `sbatch --exclusive` on partition `perf`.

Each row records host, nproc, observed `Cpus_allowed_list`, governor/boost, measured MHz
(min/median/max), job id, revision, dtype, shape, threads, median time and GFLOP/s.

## Host and timing

- Host `EVO-X2` (`evo2`), AMD Ryzen AI MAX+ 395 (Zen 5, AVX-512), 16 CPUs, SMT off,
  governor `performance`, boost `0`.
- Slurm `perf` partition, one cell per `sbatch --exclusive`, `afterany` chain only.
- Work root on evo2: `~/work/gemm-x86/`. No results in the slot directory.

54ab1f080431b31f670b0c3ee62e0d9bdc46dee3

# p287.1: Pfaffian validation for colmat-rs#80 (team scaling and AVX-512 dispatch)

Status: correctness and SIMD-dispatch checks complete; timed bars blocked by host power/queue
state (see `blockers.md` and `REPORT.md`).

## Pinned revision (measured library)

`54ab1f080431b31f670b0c3ee62e0d9bdc46dee3`

That is `tensor4all/colmat-rs` `origin/main` at the start of this step (`git rev-parse origin/main`
== `54ab1f08`, 2026-12-26 00:21:08 +0900, `perf(matmul): add L1-tiled single-column tall-tiny route
past 64 KiB (#438) (#475)`). Upstream `faer` baseline: `faer-v0.24.4`
(`0539947ffb757a739d7e703a7d2fa0c792a909c1`). Harness base: `cde6f6f044d7393df505073282959873a6764221`.

## What is in this directory

- `REPORT.md`: what was run, the build configurations, the observed SIMD type/lane counts and the
  correctness results.
- `blockers.md`: exact commands and outputs showing why the timed cells could not be started.
- `results/smoke-correctness.csv`: all 132 correctness rows (12 pfapack Fortran references plus
  2 builds x 12 matrix cells x 5 held-team widths).
- `logs/`: the full test/build/smoke logs.
- `harness/`: the probe sources and matrix generator used for the correctness comparison.

## Scope

- Matrices: seeded `f64` and `c64` skew-symmetric, `n = 2/64/128/256/512/1024`.
- Thread rows: `Seq` (1T) and held teams of 1/4/8/32 for correctness; the timed cells requested
  `Seq` and held teams of 4/8/32.
- Bars: `t(Seq, n) <= t(pfapack Fortran, 1 thread, n)` within 5%; `t(Team 8, n) >= 4x` best
  1-thread time at `n >= 256`. Neither bar was timed (blocked; not claimed as met or unmet).
- AVX-512: native-type correctness, held-team and no-allocation checks in both the default and
  `x86-v4` builds on this AVX-512 host, recording the actually selected SIMD type and lane count.
- Team32 scaling: a quiet host with at least 32 physical cores, via Slurm `--exclusive`, one cell
  per job, boost off and governor performance (blocked; see `blockers.md`).

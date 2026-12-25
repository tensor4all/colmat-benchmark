# p287.1: Pfaffian validation for colmat-rs#80 (team scaling and AVX-512 dispatch)

Status: in progress (initial branch push; measurements pending).

## Pinned revision (measured library)

`54ab1f080431b31f670b0c3ee62e0d9bdc46dee3`

That is `tensor4all/colmat-rs` `origin/main` at the start of this step (`git rev-parse origin/main`
== `54ab1f08`, 2026-12-26 00:21:08 +0900, `perf(matmul): add L1-tiled single-column tall-tiny route
past 64 KiB (#438) (#475)`). Upstream `faer` baseline: `faer-v0.24.4`
(`0539947ffb757a739d7e703a7d2fa0c792a909c1`). Harness base: `cde6f6f044d7393df505073282959873a6764221`.

## Scope

- Matrices: seeded `f64` and `c64` skew-symmetric, `n = 64/128/256/512/1024`.
- Thread rows: `Seq` (1T) and held teams of 4/8/32.
- Bars: `t(Seq, n) <= t(pfapack Fortran, 1 thread, n)` within 5%; `t(Team 8, n) >= 4x` best
  1-thread time at `n >= 256`.
- AVX-512: native-type correctness, held-team and no-allocation checks in both the default and
  `x86-v4` builds on an AVX-512 host, recording the actually selected SIMD type and lane count.
- Team32 scaling: a quiet host with at least 32 physical cores, via Slurm `--exclusive`, one cell
  per job, boost off and governor performance.

## Host notes

- This worker slot runs on `evo` (`AMD Ryzen AI 9 HX 470`, 12 physical cores, SMT off,
  `Cpus_allowed_list = 4-11`). Power state at start: global and per-CPU
  `cpufreq/boost = 1`, governor `performance`, CPPC feedback counters above nominal; host is
  shared with other worker slots and not quiet.
- `broccoli` (EPYC 7702P, 64 cores) and `primerose` (EPYC 7713P, 64 cores) are reachable over SSH
  from this evo slot through `primerose`. At start: `broccoli` boost=1 / governor `schedutil`,
  load ~47 with 60/64 CPUs allocated; `primerose` boost=1 / governor `schedutil`, load ~14 with
  20/64 CPUs allocated.

## Archived files

To be filled after the measurement attempt: raw runs, per-sample CSVs, medians, rejected attempts,
SIMD type/lane evidence and the blocker record for any timing cell that could not be taken.

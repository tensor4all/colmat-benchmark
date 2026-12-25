54ab1f080431b31f670b0c3ee62e0d9bdc46dee3

# Pfaffian correctness and SIMD dispatch at colmat-rs 54ab1f08 (colmat-rs#80)

## Pin and identities

- Measured library (`tensor4all/colmat-rs` `origin/main`): `54ab1f080431b31f670b0c3ee62e0d9bdc46dee3`
  (`git rev-parse origin/main` verified this exact 40-hex sha at step start; `main` had not moved
  past `54ab1f08`).
- Upstream `faer` baseline (for the campaign pin): `faer-v0.24.4`
  (`0539947ffb757a739d7e703a7d2fa0c792a909c1`).
- Harness repository base: `cde6f6f044d7393df505073282959873a6764221`.
- PfaPack reference source: `5ad8a9b11020db5ac6acc9705408213ee67a1294`.
- Toolchain: `rustc 1.96.0 (ac68faa20 2026-05-25)` / `cargo 1.96.0 (30a34c682 2026-05-25)`
  (the workspace `rust-toolchain.toml` pin). No `RUSTFLAGS`, no `CARGO_ENCODED_RUSTFLAGS`, no
  `target-cpu=native`, no feature-default change.
- Host: `shinaoka-EVO-X1Pro` (`AMD Ryzen AI 9 HX 470 w/ Radeon 890M`, 12 physical cores, SMT off,
  `nproc=8`, `Cpus_allowed_list=4-11`, one 8-CPU L3 domain, `avx512f` and the AVX-512 feature set).
  Full raw state is in `host-facts.txt`.

## Build configurations

Both configurations used the default feature set with only `x86-v4` added for the second build;
`bench-internals` was added only for the dispatch-counter test, which needs the hidden counters.

| configuration | cargo invocation | selected SIMD type | f64 lanes | c64 lanes |
|---|---|---|---:|---:|
| default | `cargo test -p colmat --profile ci --test pfaffian --test no_step_alloc` | `pulp::x86::v3::V3` | 4 | 2 |
| `x86-v4` | `cargo test -p colmat --profile ci --features x86-v4 --test pfaffian --test no_step_alloc` | `pulp::x86::v4::V4` | 8 | 4 |

The SIMD type and lane counts are the ones the running test binary selected at run time
(`runtime_selected_lane` in `logs/default-pfaffian-tests.log` line 226 and
`logs/x86v4-pfaffian-tests.log` line 78). The `t4a-private-gemm-x86` trailing-update route
dispatched to AVX-512 in both builds: `pfaffian_dispatch_avx512` passed with
`--features bench-internals` and with `--features bench-internals,x86-v4`, asserting the
detected/forced AVX-512 dispatch counts `(4, 0)` and `(0, 4)` on this host.

## Checks that ran and passed (both build configurations)

| check | command | default | `x86-v4` |
|---|---|---|---|
| native-type Pfaffian correctness + held-team agreement (`f64`, `c64`, `f32`, `c32`) | `cargo test -p colmat --profile ci [--features x86-v4] --test pfaffian` | 21 passed | 21 passed |
| held-team no-allocation (`parallel_regions_allocate_nothing`, including Pfaffian and Pfaffian inverse) | `cargo test -p colmat --profile ci [--features x86-v4] --test no_step_alloc` | 1 passed | 1 passed |
| Pfaffian module unit tests | `cargo test -p colmat --profile ci [--features x86-v4] --lib linalg::pfaffian` | 5 passed | 5 passed |
| AVX-512 trailing-update dispatch | `cargo test -p colmat --profile ci --features bench-internals[,x86-v4] --test pfaffian_dispatch_avx512` | 1 passed | 1 passed |

The `pfaffian` test includes held-team widths `[1, 3, 8, 32]` on `n = 258` matrices and
`team_validation_checks_nonleading_columns`; `no_step_alloc` runs Pfaffian and Pfaffian-inverse
on a held team and asserts zero heap allocations during the parallel region.

## Exact seeded-matrix correctness against pfapack Fortran

`harness/generate.py` generated the exact seeded matrices (seeds 171/242, uniform `[-2,2]/sqrt(n)`,
little-endian column-major; hashes in `results/matrices-manifest.json`). The Fortran reference is
PfaPack `dskpfa`/`zskpfa` (`runner.f90`, linked against the system OpenBLAS, 1 thread). The colmat
probe (`harness/main.rs`) called `colmat::linalg::pfaffian::pfaffian` on each matrix with
`Par::Seq` and held teams of 1, 4, 8 and 32 (the 32-thread rows are oversubscribed on this 8-CPU
slot and are correctness-only).

`results/smoke-correctness.csv` has all 132 rows: 12 Fortran references + 2 builds x 12
(n/dtype) cells x 5 widths. Every colmat row matched the Fortran reference within
`5e-10 * max(|got|, |ref|)`; the largest absolute difference across all rows was
`7.27e-15`. Both builds reported the expected lane counts in every row.

## Timed bars: not measured (blocked)

The timed Seq-vs-Fortran and Team 4/8/32 cells were not started. The brief forbids running a
benchmark with boost on or the governor unset, and every host that could take the assigned role
failed that gate or was busy:

- **evo** (assigned for Seq-vs-Fortran, Team8 and AVX-512 timing): per-CPU `cpufreq/boost = 1`
  on CPUs 4-11, governor `performance`, CPPC counters at 1.58-1.59x nominal, root-owned switch
  and `sudo: a password is required`; the host also had other worker load.
- **broccoli** (64 physical cores): boost=1, governor `schedutil`, 60/64 CPUs allocated, load ~47.
- **keyaki** (same EPYC 7702P, boost=0, performance): 40/64 CPUs allocated, load ~34; an
  `--exclusive` job cannot start while those jobs run.
- **primerose** (64 physical cores): boost=1, governor `schedutil`, 20/64 CPUs allocated.
- **evo2** (boost=0, performance): 16 physical cores (below >=32 for Team32), node allocated and
  queue pending (including another worker's `p284.1-colmat427` job and a weekly queue).
- **wasabi**: idle but 16 physical / 32 logical cores (SMT on), below the >=32-physical-core
  requirement.

Consequently the two bars are **not measured** (neither reported as met nor as unmet), the
default-vs-`x86-v4` timing comparison was not run, and no Team32 timing row exists. Exact commands
and outputs are in `blockers.md`.

## Reproducing the checks that ran

```sh
cd ~/work/p287.1/colmat-rs
export PATH="$HOME/.cargo/bin:$PATH" CARGO_BUILD_JOBS=4
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS
cargo test -p colmat --profile ci --test pfaffian --test no_step_alloc -- --nocapture
cargo test -p colmat --profile ci --features x86-v4 --test pfaffian --test no_step_alloc -- --nocapture
cargo test -p colmat --profile ci --lib linalg::pfaffian
cargo test -p colmat --profile ci --features x86-v4 --lib linalg::pfaffian
cargo test -p colmat --profile ci --features bench-internals --test pfaffian_dispatch_avx512 -- --nocapture
cargo test -p colmat --profile ci --features bench-internals,x86-v4 --test pfaffian_dispatch_avx512 -- --nocapture
python3 ~/work/p287.1/probe/smoke.py
```

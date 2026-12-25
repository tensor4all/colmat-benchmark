# p284.2: evo2 QR measurements for `tensor4all/colmat-rs#82`

Status: in progress (initial branch push; measurements pending on `evo2`).

## Pinned revisions

- `colmat-rs` main HEAD: `54ab1f080431b31f670b0c3ee62e0d9bdc46dee3` (read via `gh api repos/tensor4all/colmat-rs/commits/main` at start)
- upstream `faer` (`faer-v0.24.4`): `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- harness (`colmat-benchmark` base): `cde6f6f044d7393df505073282959873a6764221`

## Hardware profile

- Host: `EVO-X2` (`evo2-zen5-16c-smt-off`, AMD Ryzen AI MAX+ 395, Zen 5, 16 physical / 16 logical CPUs, `nproc=16`, SMT off, governor `performance`, `cpufreq/boost=0`, timing policy v2)
- Campaign directory on `evo2`: `~/work/p284.2-colmat82/`

## Planned cells

- Families: `qr_factor`, `qr`
- Shapes: `4096x256` (primary), `1024x64`
- Dtypes: `f64`, `c64`
- Layouts: `f` (column-major), `c` (row-major)
- Threads: `1`, `4`, `8` (held team)
- Vendor arm: MKL (`colmat`, `faer`, `lapack-mkl`) measured in the same session
- Execution: dry run first, one cell per `sbatch --exclusive` job on `evo2` partition `perf`, chained with `afterany` (never `afterok`).
- Acceptance bar: `colmat/MKL` (and `faer/MKL`) ratio `<= 1.00` at 8T on `4096x256 f64 F`, and no regression at 1T/4T against existing recorded rows (`docs/qr-rebaseline-82/summary.tsv` and `result/evo2-zen5-16c-smt-off/`).

# p50.1 measurement plan: colmat `?trsyl`/`?trsyl3` threshold sweep (evo2 Zen 5)

- **Target**: `colmat` (`pins/colmat.rev`, CPU stack) Sylvester triangular kernel `sylvester_from_schur_{real,cplx}` (`trsyl` family in `fbench`: `unblocked` = `?trsyl`, `blocked` = `?trsyl3`, `auto` = library default).
- **Source thresholds**:
  - `TrsylParams::blocked_threshold = 0` (`faer/src/linalg/evd/sylvester/mod.rs`), so `TrsylMethod::Auto` delegates to `trsyl3` for all `(m, n)`.
  - Inside `trsyl3` (`faer/src/linalg/evd/sylvester/trsyl3.rs`), `tile_size` clamps `nb` to `[48, 240]` for real (`f64`) and `[24, 80]` for complex (`c64`), and `trsyl3` returns early to the unblocked diagonal solver whenever `min(ceil(m / nb), ceil(n / nb)) == 1`, giving an effective switch at `min(m, n) = 48 -> 49` for `f64` and `min(m, n) = 24 -> 25` for `c64`.
- **Host & queue**: `evo2` via Slurm `perf` partition (`<= 30 min`), `evo2-zen5-16c-smt-off` (live evo2 SMT-off topology; 16 physical/logical CPUs), `evo2_check_power_state "$EVO2_ROOT" before|after`, per-cell MHz recorded inside accepted `pinned.sh` windows.
- **Threads**: `1T` (CPU 8, observer 0-7) and `16T` (CPUs 0-15, unobserved full-machine row).
- **Fixed grids** (column-major `f` order; `m x n` where `A` is `m x m`, `B` is `n x n`, `C` is `m x n`):
  - `f64`: `m, n in {16, 32, 48, 49, 64, 128, 256}` (brackets `48 -> 49` with 2 below and 3 above in each direction).
  - `c64`: `m, n in {8, 16, 24, 25, 32, 64, 128}` (brackets `24 -> 25` with 2 below and 3 above in each direction).
- **Job layout**: one dry-run-validated Slurm job per kind (`f64`, `c64`) running all shapes and thread counts in sequence; raw results saved under `~/work/p50.1/` on `evo2`.

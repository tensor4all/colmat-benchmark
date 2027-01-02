# p454.6: colmat-rs#530 tridiagonal reduction and eigenvalues (evo2)

Before = `1e5771e63b0e86a581743ff19c12836ff6454781` (merge-base of colmat-rs `main` and PR #530).
After  = `a5a58fdc059143cc5fc64716150ed733facbaa65` (PR #530 head named by the owner order;
the PR has since advanced to `b9e01e0ddd39f78ff1c6b532e1184f7b947d0533`, which is not measured here).
Upstream faer is not linked: the probe measures the colmat revision only.

## Probe

`probe/main.rs` is a standalone colmat probe (no fbench/toolkit suite) that times:

- `tridiag`: `linalg::evd::tridiag::tridiag_in_place` on a Hermitian matrix,
  scratch from `tridiag_in_place_scratch`, `householder` at `recommended_block_size`;
- `evd`: `linalg::evd::self_adjoint_evd` with `ComputeEigenvectors::Yes`,
  scratch from `self_adjoint_evd_scratch`.

Each invocation primes for 250 ms, times `reps` calls (restoring the input outside
the clock), and records host, host nproc, allowed CPUs, MHz before/after/min/max,
ISA, scratch bytes, samples, and the residual per row:

- `evd`: `max |A V - V diag(w)| / (eps * n * max |A|)` (the PR's residual probe);
- `tridiag`: `max |A Q - Q T| / (eps * n * max |A|)`, with `T` the tridiagonal
  factor stored in `A` and `Q` formed from the stored Householder sequence.

Cells: `op` in {tridiag, evd} x `dtype` in {f64, c64} x `n` in
{64, 128, 256, 512, 1024, 2048, 4096} x `threads` in {1, 4, 8, 16} = 112 cells.
Each cell is measured in three ABBA rounds per arm (`before, after, after, before,
before, after`), 6 rows per cell. Reps are 5 for n <= 1024, 2 for n = 2048 and
1 for n = 4096. Plain thread environment (ambient thread variables unset).

Host/profile: EVO-X2, `evo2-zen5-16c-smt-off`, 16 CPUs, boost off, governor
performance, 3.0 GHz cap, partition `perf`, `--exclusive -c 16 -N 1 -n 1`.
1/4/8T are pinned to 0 / 0-3 / 0-7 with observer CPUs 8-15; 16T runs on 0-15.
Power is checked before and after each arm-round and at job end; a 3 s idle gate
runs before each arm-round.

## Jobs

Class A (`--nice = 10000 + 100 * minutes`, name prefix `A-p454.6-530-`), all on
`perf` with `--exclusive`. Build gates every cell job with `afterok`; cell jobs
are chained `afterany` in the order of `submit.py` (pilot cells n=64..256 at 1T
and 4T first, then the rest). `n=4096 c64` tridiagonal and evd cells are separate
jobs because the 1T cells exceed 10 minutes each.

## Commands (work folder on evo2: ~/work/p454.6-530-a5a58fdc)

```sh
python3 submit.py dry
python3 submit.py submit
python3 harvest.py
```

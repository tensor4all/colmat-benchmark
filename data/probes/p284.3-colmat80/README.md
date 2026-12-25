54ab1f080431b31f670b0c3ee62e0d9bdc46dee3

# p284.3: Pfaffian quiet-host validation on evo2 for colmat-rs#80

Status: in progress (initial branch push; Slurm jobs preparing on `evo2`).

## Pinned revision (measured library)

`54ab1f080431b31f670b0c3ee62e0d9bdc46dee3`

`tensor4all/colmat-rs` `main` head read via `gh api repos/tensor4all/colmat-rs/commits/main --jq .sha`
at step start.

## Scope (evo/evo2 parts only)

1. Seeded skew-symmetric `f64`/`c64` matrices (`n = 64, 128, 256, 512, 1024`), `Par::Seq` and held
   `Par::Team` widths `4` and `8`, against `pfapack` (Fortran, 1T) and `mvmc-rs` public API (1T);
   campaign bars (`Team8 >= 4x` best 1T at `n >= 256`, `Seq <= 1.05 * Fortran 1T`).
2. AVX-512 correctness and default (`pulp::x86::v3::V3`) vs `x86-v4` (`pulp::x86::v4::V4`)
   comparison on `evo2` (`AMD Ryzen AI MAX+ 395`, Zen 5, AVX-512, boost off, governor `performance`,
   SMT off, `nproc=16`), correctness first, timings second.
3. Skipped (HELD per owner): `Team32` scaling cells (`colmat-rs#80` Team32 scaling must not run on
   `evo2` which has 16 physical cores, and must not go to `broccoli`).

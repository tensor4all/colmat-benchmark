# p284.1: evo2 measurements for colmat-rs#315, #316, #166, #281

Status: in progress (initial branch push; measurements pending on `evo2`).

## Pinned revisions

- `colmat-rs` main HEAD: `0730beee6cd779b9af497b2be3a1465ba1dedb91` (read via `gh api repos/tensor4all/colmat-rs/commits/main` at start)
- upstream `faer` (`faer-v0.24.4`): `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- harness (`colmat-benchmark` base): `cde6f6f044d7393df505073282959873a6764221`

## Hardware profile

- Host: `EVO-X2` (`evo2-zen5-16c-smt-off`, AMD Ryzen AI MAX+ 395, Zen 5, 16 physical / 16 logical CPUs, `nproc=16`, SMT off, governor `performance`, `cpufreq/boost=0`, timing policy v2)
- Campaign directory on `evo2`: `~/work/p284.1-colmat427/`

## Planned cells

1. `tensor4all/colmat-rs#315` `triangular_solve`: `f32,f64,c32,c64` x C/F x `n=32,64,96,128,1024` x `1T/4T/8T`, vs `faer 0.24.4` (MKL arm).
2. `tensor4all/colmat-rs#316` `full_piv_lu`: `n=32,64,96,128,64x1024` x `f32,f64,c32,c64` x C/F x `1T/4T/8T`, vs `faer 0.24.4` (MKL arm).
3. `tensor4all/colmat-rs#166` `gemm`: `f64,c64` `m=16,n=240,k=4096` (`fbench` `MxKxN` shape `16x4096x240`), C/F, `1T/4T/8T`, MKL and OpenBLAS arms.
4. `tensor4all/colmat-rs#281` Cholesky SYRK packed-vs-fallback: `f64` SPD `n=512,1024,2048`, `bs=32,64`, `1T/4T` pinned (`llt_route_bench`), asserting packed route is taken before timing; medians + spread.

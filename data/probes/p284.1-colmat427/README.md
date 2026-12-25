# p284.1: evo2 measurements for colmat-rs#315, #316, #166, #281

Status: all four planned cells have run jobs on `evo2` (see Job log); no planned cell remains pending. Planned cell 3 (#166) is not complete: job 3864 (`166-gemm-oblas-t8`) has only 12 of 36 rows passing (r2 only); its rerun is tracked as a separate measurement step.

## Pinned revisions

- `colmat-rs` main HEAD: `0730beee6cd779b9af497b2be3a1465ba1dedb91` (read via `gh api repos/tensor4all/colmat-rs/commits/main` at start)
- upstream `faer` (`faer-v0.24.4`): `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- harness (`colmat-benchmark` base): `cde6f6f044d7393df505073282959873a6764221` (jobs 3808, 3854-3864)
- harness (`colmat-benchmark` #281 fix): `fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac` (jobs 4019, 4021, 4023)

## Hardware profile

- Host: `EVO-X2` (`evo2-zen5-16c-smt-off`, AMD Ryzen AI MAX+ 395, Zen 5, 16 physical / 16 logical CPUs, `nproc=16`, SMT off, governor `performance`, `cpufreq/boost=0`, timing policy v2)
- Campaign directory on `evo2`: `~/work/p284.1-colmat427/`

## Planned cells

1. `tensor4all/colmat-rs#315` `triangular_solve`: `f32,f64,c32,c64` x C/F x `n=32,64,96,128,1024` x `1T/4T/8T`, vs `faer 0.24.4` (MKL arm). Complete: jobs 3808, 3854, 3855 (harness `cde6f6f0`).
2. `tensor4all/colmat-rs#316` `full_piv_lu`: `n=32,64,96,128,64x1024` x `f32,f64,c32,c64` x C/F x `1T/4T/8T`, vs `faer 0.24.4` (MKL arm). Complete: jobs 3856, 3857, 3858 (harness `cde6f6f0`).
3. `tensor4all/colmat-rs#166` `gemm`: `f64,c64` `m=16,n=240,k=4096` (`fbench` `MxKxN` shape `16x4096x240`), C/F, `1T/4T/8T`, MKL and OpenBLAS arms. Jobs: 3859-3861 (MKL) and 3862-3864 (OpenBLAS) (harness `cde6f6f0`). Not complete: job 3864 (`166-gemm-oblas-t8`) ended `done rows=36 fail_rows=24 unmeasured_rows=0`: 12 of its 36 rows pass (only r2 passed); 24 of its 36 rows failed the frequency check (r1 2847.8 MHz, r3 2789.8 MHz vs the 2850 MHz floor) and are not usable as published rows. Rerun tracked as a separate measurement step (no new measurement).
4. `tensor4all/colmat-rs#281` Cholesky SYRK packed-vs-fallback: `f64` SPD `n=512,1024,2048`, `bs=32,64`, `1T/4T` pinned (`llt_route_bench`), asserting packed route is taken before timing; medians + spread. Complete for 1T/4T: build job 4019, `281-llt-t1` job 4021, `281-llt-t4` job 4023 (harness `fdaf9fa0`).

Pending planned cells: none (job 3864 rerun tracked as a separate measurement step).

Resume checks exact `repo_rev` and `harness_rev` matches in cell metadata and in every row (metadata-only check cells and older row-only cells included), refuses dirty revisions, and compares the recorded `--n`/`--bs`/`--reps`/`--warmup`, so a README-only harness commit also rejects saved cells.

## Job log (`evo2`)

- 4019 `281-llt-build`: COMPLETED (`0:0`), harness `fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac` (recorded as `harness_sha` in `jobs.json`; the build log itself prints no revision, and the harness checkout HEAD is `fdaf9fa0`).
- 4021 `281-llt-t1`: COMPLETED (`0:0`), harness `fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac`, rows=36; log `llt_route_bench rev-first: harness=fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac colmat=0730beee6cd779b9af497b2be3a1465ba1dedb91`.
- 4023 `281-llt-t4`: COMPLETED (`0:0`), harness `fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac`, rows=36; log `llt_route_bench rev-first: harness=fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac colmat=0730beee6cd779b9af497b2be3a1465ba1dedb91`.

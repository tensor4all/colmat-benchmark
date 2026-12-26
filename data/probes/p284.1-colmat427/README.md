# p284.1: evo2 measurements for `tensor4all/colmat-rs#427` (bench-stage cells left by #315, #316, #166, #281)

Status: all four planned cells have run jobs on `evo2` (see Job log). A pinned 4T/8T re-record is in progress under campaign `p67.2-colmat82-427` on `evo2` (step p67.2). `#315` triangular_solve is complete at 1T/4T/8T (all 360 rows per thread `ok` and `PASS`); `#316` full_piv_lu is complete at 1T/4T/8T (all colmat/faer rows `ok` and `PASS`; 32 `lapack-mkl` cells per thread, 96 vendor cells in total, declared `skipped`); `#166` gemm MKL is complete at 1T/4T/8T and OpenBLAS at 1T/4T, but OpenBLAS 8T job `3864` ended `fail_rows=24` (only 12 of 36 rows pass; r1 and r3 below the 2850 MHz floor) and is not usable as published rows; `#281` LLT route is complete at 1T/4T (build job `4019`, route jobs `4021`/`4023`).

## Pinned revisions

- `colmat-rs` main HEAD: `0730beee6cd779b9af497b2be3a1465ba1dedb91` (read via `gh api repos/tensor4all/colmat-rs/commits/main` at start)
- upstream `faer` (`faer-v0.24.4`): `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- harness (`colmat-benchmark` base): `cde6f6f044d7393df505073282959873a6764221` (jobs 3808, 3854-3864)
- harness (`colmat-benchmark` #281 fix): `fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac` (jobs 4019, 4021, 4023)

## Hardware profile

- Host: `EVO-X2` (`evo2-zen5-16c-smt-off`, AMD Ryzen AI MAX+ 395, Zen 5, 16 physical / 16 logical CPUs, `nproc=16`, SMT off, governor `performance`, `cpufreq/boost=0`, timing policy v2)
- Campaign directory on `evo2`: `~/work/p284.1-colmat427/`

## Planned cells (recorded)

1. `tensor4all/colmat-rs#315` `triangular_solve`: `f32,f64,c32,c64` x C/F x `n=32,64,96,128,1024` x `1T/4T/8T`, vs `faer 0.24.4` (MKL arm). Complete: jobs 3808, 3854, 3855 (harness `cde6f6f0`).
2. `tensor4all/colmat-rs#316` `full_piv_lu`: `n=32,64,96,128,64x1024` x `f32,f64,c32,c64` x C/F x `1T/4T/8T`, vs `faer 0.24.4` (MKL arm). Complete: jobs 3856, 3857, 3858 (harness `cde6f6f0`).
3. `tensor4all/colmat-rs#166` `gemm`: `f64,c64` `m=16,n=240,k=4096` (`fbench` `MxKxN` shape `16x4096x240`), C/F, `1T/4T/8T`, MKL and OpenBLAS arms. Jobs: 3859-3861 (MKL) and 3862-3864 (OpenBLAS) (harness `cde6f6f0`). Not complete: job 3864 (`166-gemm-oblas-t8`) ended `done rows=36 fail_rows=24 unmeasured_rows=0`: 12 of its 36 rows pass (only r2 passed); 24 of its 36 rows failed the frequency check (r1 2847.8 MHz, r3 2789.8 MHz vs the 2850 MHz floor) and are not usable as published rows. Rerun tracked as a separate measurement step (no new measurement).
4. `tensor4all/colmat-rs#281` Cholesky SYRK packed-vs-fallback: `f64` SPD `n=512,1024,2048`, `bs=32,64`, `1T/4T` pinned (`llt_route_bench`), asserting packed route is taken before timing; medians + spread. Complete for 1T/4T: build job 4019, `281-llt-t1` job 4021, `281-llt-t4` job 4023 (harness `fdaf9fa0`).

## Recorded cells

The tables below give one row per measured cell (`host`, `nproc`, `shape`, `dtype`, `layout`, `threads`, `vendor`); numbers are medians over the 3 recorded repeats in `cells/<job-dir>.rows.csv` (the per-repeat rows and manifests are retained under `cells/`). Machine-readable summary: `summary.tsv`.

### #315 `triangular_solve` (TRSV, MKL arm)

| job | host | nproc | shape | dtype | layout | threads | vendor | colmat (ms) | faer (ms) | lapack-mkl (ms) | colmat/mkl | colmat/faer | MHz (min/med/max) | ok/fail | notice |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `3808` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 1 | `mkl` | `0.000740` | `0.000630` | `0.000680` | `1.0882` | `1.1746` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 4 | `mkl` | `0.000760` | `0.000620` | `0.000680` | `1.1176` | `1.2258` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 8 | `mkl` | `0.000779` | `0.000640` | `0.000680` | `1.1456` | `1.2172` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 1 | `mkl` | `0.000780` | `0.000770` | `0.000640` | `1.2187` | `1.0130` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 4 | `mkl` | `0.000790` | `0.000730` | `0.000640` | `1.2344` | `1.0822` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 8 | `mkl` | `0.000790` | `0.000740` | `0.000640` | `1.2344` | `1.0676` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 1 | `mkl` | `0.000830` | `0.000710` | `0.000650` | `1.2769` | `1.1690` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 4 | `mkl` | `0.000850` | `0.000710` | `0.000650` | `1.3077` | `1.1972` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 8 | `mkl` | `0.000860` | `0.000700` | `0.000650` | `1.3231` | `1.2286` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 1 | `mkl` | `0.000920` | `0.000870` | `0.000640` | `1.4375` | `1.0575` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 4 | `mkl` | `0.000880` | `0.000820` | `0.000640` | `1.3750` | `1.0732` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 8 | `mkl` | `0.000910` | `0.000850` | `0.000640` | `1.4219` | `1.0706` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 1 | `mkl` | `0.000510` | `0.000470` | `0.000320` | `1.5938` | `1.0851` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 4 | `mkl` | `0.000540` | `0.000460` | `0.000310` | `1.7419` | `1.1739` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 8 | `mkl` | `0.000540` | `0.000460` | `0.000310` | `1.7419` | `1.1739` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 1 | `mkl` | `0.000550` | `0.000520` | `0.000300` | `1.8333` | `1.0577` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 4 | `mkl` | `0.000580` | `0.000530` | `0.000300` | `1.9333` | `1.0943` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 8 | `mkl` | `0.000570` | `0.000520` | `0.000300` | `1.9000` | `1.0962` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 1 | `mkl` | `0.000510` | `0.000460` | `0.000350` | `1.4571` | `1.1087` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 4 | `mkl` | `0.000530` | `0.000470` | `0.000350` | `1.5143` | `1.1277` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 8 | `mkl` | `0.000520` | `0.000470` | `0.000350` | `1.4857` | `1.1064` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 1 | `mkl` | `0.000570` | `0.000520` | `0.000330` | `1.7273` | `1.0962` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 4 | `mkl` | `0.000560` | `0.000510` | `0.000330` | `1.6970` | `1.0980` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 8 | `mkl` | `0.000570` | `0.000500` | `0.000330` | `1.7273` | `1.1400` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 1 | `mkl` | `0.001690` | `0.001440` | `0.001520` | `1.1118` | `1.1736` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 4 | `mkl` | `0.001690` | `0.001440` | `0.001510` | `1.1192` | `1.1736` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 8 | `mkl` | `0.001710` | `0.001450` | `0.001510` | `1.1325` | `1.1793` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 1 | `mkl` | `0.001870` | `0.001840` | `0.001410` | `1.3262` | `1.0163` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 4 | `mkl` | `0.001750` | `0.001670` | `0.001410` | `1.2411` | `1.0479` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 8 | `mkl` | `0.001820` | `0.001780` | `0.001410` | `1.2908` | `1.0225` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 1 | `mkl` | `0.001990` | `0.001740` | `0.001670` | `1.1916` | `1.1437` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 4 | `mkl` | `0.002010` | `0.001750` | `0.001660` | `1.2108` | `1.1486` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 8 | `mkl` | `0.002010` | `0.001740` | `0.001680` | `1.1964` | `1.1552` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 1 | `mkl` | `0.002030` | `0.001940` | `0.001660` | `1.2229` | `1.0464` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 4 | `mkl` | `0.002100` | `0.002020` | `0.001660` | `1.2651` | `1.0396` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 8 | `mkl` | `0.002050` | `0.001970` | `0.001660` | `1.2349` | `1.0406` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 1 | `mkl` | `0.001080` | `0.000979` | `0.000600` | `1.8000` | `1.1032` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 4 | `mkl` | `0.001090` | `0.000990` | `0.000600` | `1.8167` | `1.1010` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 8 | `mkl` | `0.001090` | `0.000990` | `0.000600` | `1.8167` | `1.1010` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 1 | `mkl` | `0.001260` | `0.001180` | `0.000560` | `2.2500` | `1.0678` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 4 | `mkl` | `0.001230` | `0.001120` | `0.000570` | `2.1579` | `1.0982` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 8 | `mkl` | `0.001230` | `0.001110` | `0.000560` | `2.1964` | `1.1081` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 1 | `mkl` | `0.001120` | `0.001070` | `0.000730` | `1.5342` | `1.0467` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 4 | `mkl` | `0.001130` | `0.001010` | `0.000740` | `1.5270` | `1.1188` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 8 | `mkl` | `0.001150` | `0.001040` | `0.000740` | `1.5541` | `1.1058` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 1 | `mkl` | `0.001380` | `0.001280` | `0.000690` | `2.0000` | `1.0781` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 4 | `mkl` | `0.001250` | `0.001140` | `0.000700` | `1.7857` | `1.0965` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 8 | `mkl` | `0.001330` | `0.001250` | `0.000690` | `1.9275` | `1.0640` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 1 | `mkl` | `0.002940` | `0.002590` | `0.002550` | `1.1529` | `1.1351` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 4 | `mkl` | `0.002920` | `0.002580` | `0.002550` | `1.1451` | `1.1318` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 8 | `mkl` | `0.002940` | `0.002590` | `0.002560` | `1.1484` | `1.1351` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 1 | `mkl` | `0.002950` | `0.002910` | `0.002420` | `1.2190` | `1.0137` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 4 | `mkl` | `0.002910` | `0.002720` | `0.002430` | `1.1975` | `1.0699` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 8 | `mkl` | `0.003040` | `0.002910` | `0.002420` | `1.2562` | `1.0447` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 1 | `mkl` | `0.003599` | `0.003210` | `0.003119` | `1.1539` | `1.1212` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 4 | `mkl` | `0.003580` | `0.003179` | `0.003130` | `1.1438` | `1.1261` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 8 | `mkl` | `0.003580` | `0.003190` | `0.003130` | `1.1438` | `1.1223` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 1 | `mkl` | `0.003670` | `0.003550` | `0.003130` | `1.1725` | `1.0338` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 4 | `mkl` | `0.003460` | `0.003339` | `0.003150` | `1.0984` | `1.0362` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 8 | `mkl` | `0.003740` | `0.003540` | `0.003140` | `1.1911` | `1.0565` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 1 | `mkl` | `0.001790` | `0.001670` | `0.000930` | `1.9247` | `1.0719` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 4 | `mkl` | `0.001780` | `0.001629` | `0.000930` | `1.9140` | `1.0927` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 8 | `mkl` | `0.001830` | `0.001650` | `0.000930` | `1.9677` | `1.1091` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 1 | `mkl` | `0.001990` | `0.001900` | `0.000890` | `2.2360` | `1.0474` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 4 | `mkl` | `0.001920` | `0.001740` | `0.000890` | `2.1573` | `1.1034` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 8 | `mkl` | `0.002040` | `0.001880` | `0.000890` | `2.2921` | `1.0851` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 1 | `mkl` | `0.001990` | `0.001890` | `0.001220` | `1.6311` | `1.0529` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 4 | `mkl` | `0.001870` | `0.001759` | `0.001230` | `1.5203` | `1.0631` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 8 | `mkl` | `0.002050` | `0.001880` | `0.001230` | `1.6667` | `1.0904` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 1 | `mkl` | `0.002239` | `0.002140` | `0.001150` | `1.9470` | `1.0463` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 4 | `mkl` | `0.002050` | `0.001930` | `0.001160` | `1.7672` | `1.0622` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 8 | `mkl` | `0.002290` | `0.002170` | `0.001160` | `1.9741` | `1.0553` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 1 | `mkl` | `0.004139` | `0.003660` | `0.003819` | `1.0838` | `1.1309` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 4 | `mkl` | `0.004180` | `0.003709` | `0.003810` | `1.0971` | `1.1270` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 8 | `mkl` | `0.004160` | `0.003680` | `0.003830` | `1.0862` | `1.1304` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 1 | `mkl` | `0.004250` | `0.004060` | `0.003650` | `1.1644` | `1.0468` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 4 | `mkl` | `0.004420` | `0.004330` | `0.003660` | `1.2077` | `1.0208` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 8 | `mkl` | `0.004270` | `0.004070` | `0.003660` | `1.1667` | `1.0491` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 1 | `mkl` | `0.005320` | `0.004829` | `0.005020` | `1.0598` | `1.1017` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 4 | `mkl` | `0.005360` | `0.004790` | `0.005060` | `1.0593` | `1.1190` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 8 | `mkl` | `0.005290` | `0.004860` | `0.005040` | `1.0496` | `1.0885` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 1 | `mkl` | `0.005600` | `0.005410` | `0.005089` | `1.1004` | `1.0351` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 4 | `mkl` | `0.005219` | `0.005370` | `0.005089` | `1.0255` | `0.9719` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 8 | `mkl` | `0.005610` | `0.005480` | `0.005090` | `1.1022` | `1.0237` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 1 | `mkl` | `0.002460` | `0.002290` | `0.001320` | `1.8636` | `1.0742` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 4 | `mkl` | `0.002380` | `0.002170` | `0.001320` | `1.8030` | `1.0968` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 8 | `mkl` | `0.002510` | `0.002240` | `0.001320` | `1.9015` | `1.1205` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 1 | `mkl` | `0.003070` | `0.002850` | `0.001240` | `2.4758` | `1.0772` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 4 | `mkl` | `0.002809` | `0.002540` | `0.001240` | `2.2653` | `1.1059` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 8 | `mkl` | `0.003010` | `0.002760` | `0.001240` | `2.4274` | `1.0906` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 1 | `mkl` | `0.002840` | `0.002690` | `0.001820` | `1.5604` | `1.0558` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 4 | `mkl` | `0.003000` | `0.002810` | `0.001820` | `1.6484` | `1.0676` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 8 | `mkl` | `0.002860` | `0.002710` | `0.001820` | `1.5714` | `1.0554` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 1 | `mkl` | `0.003150` | `0.002980` | `0.001710` | `1.8421` | `1.0570` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 4 | `mkl` | `0.003430` | `0.003230` | `0.001710` | `2.0058` | `1.0619` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 8 | `mkl` | `0.003120` | `0.002970` | `0.001710` | `1.8246` | `1.0505` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `1024x1024` | `c32` | `c` | 1 | `mkl` | `0.129546` | `0.125944` | `0.133414` | `0.9710` | `1.0286` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `1024x1024` | `c32` | `c` | 4 | `mkl` | `0.069708` | `0.072098` | `0.133586` | `0.5218` | `0.9669` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `1024x1024` | `c32` | `c` | 8 | `mkl` | `0.065878` | `0.064908` | `0.133716` | `0.4927` | `1.0149` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `1024x1024` | `c32` | `f` | 1 | `mkl` | `0.123027` | `0.121256` | `0.137066` | `0.8976` | `1.0146` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `1024x1024` | `c32` | `f` | 4 | `mkl` | `0.102147` | `0.074068` | `0.137345` | `0.7437` | `1.3791` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `1024x1024` | `c32` | `f` | 8 | `mkl` | `0.116496` | `0.075058` | `0.136676` | `0.8524` | `1.5521` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `1024x1024` | `c64` | `c` | 1 | `mkl` | `0.220984` | `0.218763` | `0.246610` | `0.8961` | `1.0102` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `1024x1024` | `c64` | `c` | 4 | `mkl` | `0.109026` | `0.118017` | `0.245983` | `0.4432` | `0.9238` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `1024x1024` | `c64` | `c` | 8 | `mkl` | `0.091097` | `0.101987` | `0.246052` | `0.3702` | `0.8932` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `1024x1024` | `c64` | `f` | 1 | `mkl` | `0.211224` | `0.218481` | `0.256333` | `0.8240` | `0.9668` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `1024x1024` | `c64` | `f` | 4 | `mkl` | `0.116757` | `0.119336` | `0.255512` | `0.4570` | `0.9784` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `1024x1024` | `c64` | `f` | 8 | `mkl` | `0.122087` | `0.109067` | `0.256353` | `0.4762` | `1.1194` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `1024x1024` | `f32` | `c` | 1 | `mkl` | `0.070167` | `0.070468` | `0.046978` | `1.4936` | `0.9957` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `1024x1024` | `f32` | `c` | 4 | `mkl` | `0.041189` | `0.039029` | `0.047228` | `0.8721` | `1.0553` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `1024x1024` | `f32` | `c` | 8 | `mkl` | `0.041749` | `0.037939` | `0.049469` | `0.8439` | `1.1004` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `1024x1024` | `f32` | `f` | 1 | `mkl` | `0.074218` | `0.074007` | `0.046788` | `1.5863` | `1.0029` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `1024x1024` | `f32` | `f` | 4 | `mkl` | `0.044768` | `0.048089` | `0.046949` | `0.9535` | `0.9309` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `1024x1024` | `f32` | `f` | 8 | `mkl` | `0.052769` | `0.045499` | `0.046869` | `1.1259` | `1.1598` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `1024x1024` | `f64` | `c` | 1 | `mkl` | `0.113047` | `0.118446` | `0.076957` | `1.4690` | `0.9544` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `1024x1024` | `f64` | `c` | 4 | `mkl` | `0.057708` | `0.060918` | `0.088967` | `0.6486` | `0.9473` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `1024x1024` | `f64` | `c` | 8 | `mkl` | `0.053259` | `0.055959` | `0.092907` | `0.5733` | `0.9518` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |
| `3808` | `EVO-X2` | 16 | `1024x1024` | `f64` | `f` | 1 | `mkl` | `0.114745` | `0.113656` | `0.086397` | `1.3281` | `1.0096` | `2967.591` / `2979.960` / `2992.248` | ok | — |
| `3854` | `EVO-X2` | 16 | `1024x1024` | `f64` | `f` | 4 | `mkl` | `0.079828` | `0.072698` | `0.091158` | `0.8757` | `1.0981` | `2917.877` / `2971.372` / `2998.030` | ok | Our harness did not pin the vendor workers for these rows. |
| `3855` | `EVO-X2` | 16 | `1024x1024` | `f64` | `f` | 8 | `mkl` | `0.064548` | `0.066128` | `0.090787` | `0.7110` | `0.9761` | `2899.396` / `2966.190` / `3003.326` | ok | Our harness did not pin the vendor workers for these rows. |

The `#315` cells were run with harness `cde6f6f0` per the probe job log; the cell manifests record only `repo_rev` and no harness revision field, so under the rule these cells count as **not pinned**, and no `vendor_workers=` line exists in the record. Harness `cde6f6f0` contains no vendor worker pinning (it does not include #380, `fd59dd5f`/`2465e01f`). The 1T rows stand on their own and remain as recorded; the 4T and 8T rows carry the notice above, are not comparable to a vendor-pinned run, and no conclusion is drawn from their vendor ratios.

### #316 `full_piv_lu` (MKL arm)

| job | host | nproc | shape | dtype | layout | threads | vendor | colmat (ms) | faer (ms) | lapack-mkl (ms) | colmat/mkl | colmat/faer | MHz (min/med/max) | ok/fail | notice |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `3856` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 1 | `mkl` | `0.008150` | `0.007010` | `skipped` | `—` | `1.1626` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 4 | `mkl` | `0.008199` | `0.007030` | `skipped` | `—` | `1.1663` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 8 | `mkl` | `0.008190` | `0.007029` | `skipped` | `—` | `1.1652` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 1 | `mkl` | `0.008230` | `0.006980` | `skipped` | `—` | `1.1791` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 4 | `mkl` | `0.008270` | `0.006989` | `skipped` | `—` | `1.1833` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 8 | `mkl` | `0.008360` | `0.007030` | `skipped` | `—` | `1.1892` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 1 | `mkl` | `0.010040` | `0.009220` | `skipped` | `—` | `1.0889` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 4 | `mkl` | `0.010050` | `0.009170` | `skipped` | `—` | `1.0960` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 8 | `mkl` | `0.010080` | `0.009230` | `skipped` | `—` | `1.0921` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 1 | `mkl` | `0.010300` | `0.009179` | `0.014559` | `0.7075` | `1.1221` | `2962.953` / `2972.140` / `2986.277` | ok | — |
| `3857` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 4 | `mkl` | `0.010360` | `0.009200` | `0.014519` | `0.7135` | `1.1261` | `2924.662` / `2969.124` / `2995.778` | ok | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 8 | `mkl` | `0.010350` | `0.009260` | `0.014780` | `0.7003` | `1.1177` | `2892.912` / `2967.213` / `3002.027` | ok | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 1 | `mkl` | `0.006929` | `0.005500` | `skipped` | `—` | `1.2598` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 4 | `mkl` | `0.006949` | `0.005480` | `skipped` | `—` | `1.2681` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 8 | `mkl` | `0.006920` | `0.005480` | `skipped` | `—` | `1.2628` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 1 | `mkl` | `0.006350` | `0.005500` | `skipped` | `—` | `1.1545` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 4 | `mkl` | `0.006390` | `0.005490` | `skipped` | `—` | `1.1639` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 8 | `mkl` | `0.006360` | `0.005490` | `skipped` | `—` | `1.1585` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 1 | `mkl` | `0.006729` | `0.005860` | `skipped` | `—` | `1.1483` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 4 | `mkl` | `0.006720` | `0.005779` | `skipped` | `—` | `1.1628` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 8 | `mkl` | `0.006760` | `0.005870` | `skipped` | `—` | `1.1516` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 1 | `mkl` | `0.006420` | `0.005910` | `0.016719` | `0.3840` | `1.0863` | `2962.953` / `2972.140` / `2986.277` | ok | — |
| `3857` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 4 | `mkl` | `0.006409` | `0.006010` | `0.016609` | `0.3859` | `1.0664` | `2924.662` / `2969.124` / `2995.778` | ok | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 8 | `mkl` | `0.006450` | `0.005890` | `0.016599` | `0.3886` | `1.0951` | `2892.912` / `2967.213` / `3002.027` | ok | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 1 | `mkl` | `0.037139` | `0.034649` | `skipped` | `—` | `1.0719` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 4 | `mkl` | `0.037689` | `0.034509` | `skipped` | `—` | `1.0921` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 8 | `mkl` | `0.037827` | `0.034689` | `skipped` | `—` | `1.0905` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 1 | `mkl` | `0.037749` | `0.034549` | `skipped` | `—` | `1.0926` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 4 | `mkl` | `0.037919` | `0.034489` | `skipped` | `—` | `1.0995` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 8 | `mkl` | `0.037728` | `0.034639` | `skipped` | `—` | `1.0892` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 1 | `mkl` | `0.057229` | `0.055879` | `skipped` | `—` | `1.0242` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 4 | `mkl` | `0.065707` | `0.055828` | `skipped` | `—` | `1.1770` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 8 | `mkl` | `0.066728` | `0.056438` | `skipped` | `—` | `1.1823` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 1 | `mkl` | `0.058248` | `0.055728` | `0.098777` | `0.5897` | `1.0452` | `2962.953` / `2972.140` / `2986.277` | ok | — |
| `3857` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 4 | `mkl` | `0.067348` | `0.055728` | `0.098466` | `0.6840` | `1.2085` | `2924.662` / `2969.124` / `2995.778` | ok | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 8 | `mkl` | `0.068507` | `0.056158` | `0.098597` | `0.6948` | `1.2199` | `2892.912` / `2967.213` / `3002.027` | ok | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 1 | `mkl` | `0.025639` | `0.022489` | `skipped` | `—` | `1.1401` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 4 | `mkl` | `0.025730` | `0.022580` | `skipped` | `—` | `1.1395` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 8 | `mkl` | `0.025969` | `0.022569` | `skipped` | `—` | `1.1506` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 1 | `mkl` | `0.024599` | `0.022429` | `skipped` | `—` | `1.0967` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 4 | `mkl` | `0.024509` | `0.022439` | `skipped` | `—` | `1.0923` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 8 | `mkl` | `0.024459` | `0.022529` | `skipped` | `—` | `1.0857` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 1 | `mkl` | `0.030049` | `0.027869` | `skipped` | `—` | `1.0782` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 4 | `mkl` | `0.030239` | `0.028319` | `skipped` | `—` | `1.0678` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 8 | `mkl` | `0.030059` | `0.028469` | `skipped` | `—` | `1.0559` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 1 | `mkl` | `0.029259` | `0.028149` | `0.128486` | `0.2277` | `1.0394` | `2962.953` / `2972.140` / `2986.277` | ok | — |
| `3857` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 4 | `mkl` | `0.029509` | `0.028000` | `0.128245` | `0.2301` | `1.0539` | `2924.662` / `2969.124` / `2995.778` | ok | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 8 | `mkl` | `0.029579` | `0.028349` | `0.128335` | `0.2305` | `1.0434` | `2892.912` / `2967.213` / `3002.027` | ok | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x1024` | `c32` | `c` | 1 | `mkl` | `0.507095` | `0.569663` | `skipped` | `—` | `0.8902` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x1024` | `c32` | `c` | 4 | `mkl` | `0.259013` | `0.569783` | `skipped` | `—` | `0.4546` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x1024` | `c32` | `c` | 8 | `mkl` | `0.251332` | `0.569560` | `skipped` | `—` | `0.4413` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x1024` | `c32` | `f` | 1 | `mkl` | `0.820456` | `0.809936` | `skipped` | `—` | `1.0130` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x1024` | `c32` | `f` | 4 | `mkl` | `0.353290` | `0.808686` | `skipped` | `—` | `0.4369` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x1024` | `c32` | `f` | 8 | `mkl` | `0.342858` | `0.806786` | `skipped` | `—` | `0.4250` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x1024` | `c64` | `c` | 1 | `mkl` | `1.014050` | `1.071139` | `skipped` | `—` | `0.9467` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x1024` | `c64` | `c` | 4 | `mkl` | `0.421294` | `1.065359` | `skipped` | `—` | `0.3954` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x1024` | `c64` | `c` | 8 | `mkl` | `0.353277` | `1.068342` | `skipped` | `—` | `0.3307` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x1024` | `c64` | `f` | 1 | `mkl` | `1.323441` | `1.530845` | `skipped` | `—` | `0.8645` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x1024` | `c64` | `f` | 4 | `mkl` | `0.449393` | `1.515023` | `skipped` | `—` | `0.2966` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x1024` | `c64` | `f` | 8 | `mkl` | `0.352149` | `1.534915` | `skipped` | `—` | `0.2294` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x1024` | `f32` | `c` | 1 | `mkl` | `0.239692` | `0.303941` | `skipped` | `—` | `0.7886` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x1024` | `f32` | `c` | 4 | `mkl` | `0.175753` | `0.301789` | `skipped` | `—` | `0.5824` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x1024` | `f32` | `c` | 8 | `mkl` | `0.184294` | `0.302151` | `skipped` | `—` | `0.6099` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x1024` | `f32` | `f` | 1 | `mkl` | `0.594742` | `0.545754` | `skipped` | `—` | `1.0898` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x1024` | `f32` | `f` | 4 | `mkl` | `0.370259` | `0.541034` | `skipped` | `—` | `0.6844` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x1024` | `f32` | `f` | 8 | `mkl` | `0.310950` | `0.540124` | `skipped` | `—` | `0.5757` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x1024` | `f64` | `c` | 1 | `mkl` | `0.448837` | `0.508375` | `skipped` | `—` | `0.8829` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x1024` | `f64` | `c` | 4 | `mkl` | `0.237173` | `0.509345` | `skipped` | `—` | `0.4656` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x1024` | `f64` | `c` | 8 | `mkl` | `0.235372` | `0.507873` | `skipped` | `—` | `0.4634` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `64x1024` | `f64` | `f` | 1 | `mkl` | `0.769537` | `0.711639` | `skipped` | `—` | `1.0814` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `64x1024` | `f64` | `f` | 4 | `mkl` | `0.321578` | `0.723608` | `skipped` | `—` | `0.4444` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `64x1024` | `f64` | `f` | 8 | `mkl` | `0.311169` | `0.722285` | `skipped` | `—` | `0.4308` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 1 | `mkl` | `0.104537` | `0.099557` | `skipped` | `—` | `1.0500` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 4 | `mkl` | `0.113807` | `0.099837` | `skipped` | `—` | `1.1399` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 8 | `mkl` | `0.115135` | `0.100504` | `skipped` | `—` | `1.1456` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 1 | `mkl` | `0.106137` | `0.099607` | `skipped` | `—` | `1.0656` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 4 | `mkl` | `0.117596` | `0.099497` | `skipped` | `—` | `1.1819` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 8 | `mkl` | `0.120223` | `0.100454` | `skipped` | `—` | `1.1968` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 1 | `mkl` | `0.173515` | `0.171825` | `skipped` | `—` | `1.0098` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 4 | `mkl` | `0.162243` | `0.171295` | `skipped` | `—` | `0.9472` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 8 | `mkl` | `0.165834` | `0.171294` | `skipped` | `—` | `0.9681` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 1 | `mkl` | `0.174365` | `0.171905` | `0.312671` | `0.5577` | `1.0143` | `2962.953` / `2972.140` / `2986.277` | ok | — |
| `3857` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 4 | `mkl` | `0.168633` | `0.170845` | `0.311888` | `0.5407` | `0.9871` | `2924.662` / `2969.124` / `2995.778` | ok | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 8 | `mkl` | `0.171934` | `0.171495` | `0.311941` | `0.5512` | `1.0026` | `2892.912` / `2967.213` / `3002.027` | ok | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 1 | `mkl` | `0.060708` | `0.055818` | `skipped` | `—` | `1.0876` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 4 | `mkl` | `0.061968` | `0.055659` | `skipped` | `—` | `1.1134` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 8 | `mkl` | `0.062226` | `0.056918` | `skipped` | `—` | `1.0933` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 1 | `mkl` | `0.058169` | `0.055408` | `skipped` | `—` | `1.0498` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 4 | `mkl` | `0.059378` | `0.055619` | `skipped` | `—` | `1.0676` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 8 | `mkl` | `0.059886` | `0.056578` | `skipped` | `—` | `1.0585` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 1 | `mkl` | `0.083298` | `0.079758` | `skipped` | `—` | `1.0444` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 4 | `mkl` | `0.099506` | `0.080018` | `skipped` | `—` | `1.2435` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 8 | `mkl` | `0.100804` | `0.084555` | `skipped` | `—` | `1.1922` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 1 | `mkl` | `0.081418` | `0.079587` | `0.433417` | `0.1879` | `1.0230` | `2962.953` / `2972.140` / `2986.277` | ok | — |
| `3857` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 4 | `mkl` | `0.100067` | `0.079917` | `0.432814` | `0.2312` | `1.2521` | `2924.662` / `2969.124` / `2995.778` | ok | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 8 | `mkl` | `0.100844` | `0.084745` | `0.433395` | `0.2327` | `1.1900` | `2892.912` / `2967.213` / `3002.027` | ok | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 1 | `mkl` | `0.231214` | `0.234483` | `skipped` | `—` | `0.9861` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 4 | `mkl` | `0.198563` | `0.233453` | `skipped` | `—` | `0.8505` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 8 | `mkl` | `0.202038` | `0.233522` | `skipped` | `—` | `0.8652` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 1 | `mkl` | `0.235332` | `0.233603` | `skipped` | `—` | `1.0074` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 4 | `mkl` | `0.208142` | `0.231633` | `skipped` | `—` | `0.8986` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 8 | `mkl` | `0.212873` | `0.232423` | `skipped` | `—` | `0.9159` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 1 | `mkl` | `0.395628` | `0.524614` | `skipped` | `—` | `0.7541` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 4 | `mkl` | `0.260292` | `0.521040` | `skipped` | `—` | `0.4996` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 8 | `mkl` | `0.270072` | `0.519272` | `skipped` | `—` | `0.5201` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 1 | `mkl` | `0.400429` | `0.491265` | `0.813586` | `0.4922` | `0.8151` | `2962.953` / `2972.140` / `2986.277` | ok | — |
| `3857` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 4 | `mkl` | `0.264502` | `0.491705` | `0.817030` | `0.3237` | `0.5379` | `2924.662` / `2969.124` / `2995.778` | ok | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 8 | `mkl` | `0.276030` | `0.486533` | `0.823076` | `0.3354` | `0.5673` | `2892.912` / `2967.213` / `3002.027` | ok | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 1 | `mkl` | `0.124427` | `0.123167` | `skipped` | `—` | `1.0102` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 4 | `mkl` | `0.131936` | `0.122766` | `skipped` | `—` | `1.0747` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 8 | `mkl` | `0.135182` | `0.122906` | `skipped` | `—` | `1.0999` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 1 | `mkl` | `0.126136` | `0.122077` | `skipped` | `—` | `1.0332` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 4 | `mkl` | `0.136444` | `0.121827` | `skipped` | `—` | `1.1200` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 8 | `mkl` | `0.137512` | `0.122107` | `skipped` | `—` | `1.1262` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 1 | `mkl` | `0.204784` | `0.207433` | `skipped` | `—` | `0.9872` | `2962.953` / `2972.140` / `2986.277` | ok (vendor skipped) | — |
| `3857` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 4 | `mkl` | `0.181925` | `0.205492` | `skipped` | `—` | `0.8853` | `2924.662` / `2969.124` / `2995.778` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 8 | `mkl` | `0.185374` | `0.205582` | `skipped` | `—` | `0.9017` | `2892.912` / `2967.213` / `3002.027` | ok (vendor skipped) | Our harness did not pin the vendor workers for these rows. |
| `3856` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 1 | `mkl` | `0.203104` | `0.200664` | `1.040720` | `0.1952` | `1.0122` | `2962.953` / `2972.140` / `2986.277` | ok | — |
| `3857` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 4 | `mkl` | `0.185465` | `0.200674` | `1.039851` | `0.1784` | `0.9242` | `2924.662` / `2969.124` / `2995.778` | ok | Our harness did not pin the vendor workers for these rows. |
| `3858` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 8 | `mkl` | `0.188519` | `0.200543` | `1.041784` | `0.1810` | `0.9400` | `2892.912` / `2967.213` / `3002.027` | ok | Our harness did not pin the vendor workers for these rows. |

`lapack-mkl` is skipped (96 of 120 cells) because the harness has no f32/c32 LAPACK route, `?getc2` has no row-major C-order entry point, and `?getc2` is square-only so the non-square `64x1024` vendor cell is skipped; `colmat` and `faer` are recorded in every cell.

### #166 `gemm` (MKL and OpenBLAS arms)

| job | host | nproc | vendor | shape | dtype | layout | threads | colmat (ms) | faer (ms) | vendor lib (ms) | colmat/vendor | faer/vendor | colmat/faer | MHz (min/med/max) | ok/fail | notice |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `3859` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `c` | 1 | `1.499008` | `1.489657` | `3.644391` | `0.4113` | `0.4088` | `1.0063` | `2956.396` / `2968.362` / `2986.005` | ok | — |
| `3860` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `c` | 4 | `0.390916` | `0.560330` | `1.235717` | `0.3163` | `0.4534` | `0.6977` | `2945.516` / `2964.793` / `2999.731` | ok | Our harness did not pin the vendor workers for these rows. |
| `3861` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `c` | 8 | `0.219484` | `0.288231` | `0.536973` | `0.4087` | `0.5368` | `0.7615` | `2894.512` / `2967.560` / `3008.808` | ok | Our harness did not pin the vendor workers for these rows. |
| `3859` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `f` | 1 | `1.354413` | `1.354892` | `3.490587` | `0.3880` | `0.3882` | `0.9996` | `2956.396` / `2968.362` / `2986.005` | ok | — |
| `3860` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `f` | 4 | `0.346288` | `0.985415` | `7.917250` | `0.0437` | `0.1245` | `0.3514` | `2945.516` / `2964.793` / `2999.731` | ok | Our harness did not pin the vendor workers for these rows. |
| `3861` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `f` | 8 | `0.188814` | `1.590002` | `6.814003` | `0.0277` | `0.2333` | `0.1188` | `2894.512` / `2967.560` / `3008.808` | ok | Our harness did not pin the vendor workers for these rows. |
| `3859` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `c` | 1 | `0.535492` | `0.532942` | `0.919118` | `0.5826` | `0.5798` | `1.0048` | `2956.396` / `2968.362` / `2986.005` | ok | — |
| `3860` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `c` | 4 | `0.133615` | `0.187143` | `0.253941` | `0.5262` | `0.7370` | `0.7140` | `2945.516` / `2964.793` / `2999.731` | ok | Our harness did not pin the vendor workers for these rows. |
| `3861` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `c` | 8 | `0.068138` | `0.188234` | `0.162145` | `0.4202` | `1.1609` | `0.3620` | `2894.512` / `2967.560` / `3008.808` | ok | Our harness did not pin the vendor workers for these rows. |
| `3859` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `f` | 1 | `0.350797` | `0.358418` | `1.590084` | `0.2206` | `0.2254` | `0.9787` | `2956.396` / `2968.362` / `2986.005` | ok | — |
| `3860` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `f` | 4 | `0.096087` | `0.405046` | `0.404106` | `0.2378` | `1.0023` | `0.2372` | `2945.516` / `2964.793` / `2999.731` | ok | Our harness did not pin the vendor workers for these rows. |
| `3861` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `f` | 8 | `0.052788` | `0.752887` | `0.222103` | `0.2377` | `3.3898` | `0.0701` | `2894.512` / `2967.560` / `3008.808` | ok | Our harness did not pin the vendor workers for these rows. |
| `3862` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `c64` | `c` | 1 | `1.503492` | `1.499972` | `2.540829` | `0.5917` | `0.5903` | `1.0023` | `2965.580` / `2974.267` / `2988.863` | ok | — |
| `3863` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `c64` | `c` | 4 | `0.386768` | `0.557203` | `0.665110` | `0.5815` | `0.8378` | `0.6941` | `2913.202` / `2967.988` / `3001.764` | ok | Our harness did not pin the vendor workers for these rows. |
| `3862` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `c64` | `f` | 1 | `1.356697` | `1.352486` | `2.025066` | `0.6700` | `0.6679` | `1.0031` | `2965.580` / `2974.267` / `2988.863` | ok | — |
| `3863` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `c64` | `f` | 4 | `0.345799` | `0.988060` | `0.548033` | `0.6310` | `1.8029` | `0.3500` | `2913.202` / `2967.988` / `3001.764` | ok | Our harness did not pin the vendor workers for these rows. |
| `3862` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `f64` | `c` | 1 | `0.530243` | `0.533974` | `0.633751` | `0.8367` | `0.8426` | `0.9930` | `2965.580` / `2974.267` / `2988.863` | ok | — |
| `3863` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `f64` | `c` | 4 | `0.133826` | `0.187284` | `0.206963` | `0.6466` | `0.9049` | `0.7146` | `2913.202` / `2967.988` / `3001.764` | ok | Our harness did not pin the vendor workers for these rows. |
| `3862` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `f64` | `f` | 1 | `0.354999` | `0.355079` | `0.628711` | `0.5646` | `0.5648` | `0.9998` | `2965.580` / `2974.267` / `2988.863` | ok | — |
| `3863` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `f64` | `f` | 4 | `0.096367` | `0.406248` | `0.170454` | `0.5654` | `2.3833` | `0.2372` | `2913.202` / `2967.988` / `3001.764` | ok | Our harness did not pin the vendor workers for these rows. |

Job `3864` (OpenBLAS 8T) failed the frequency guard: r1 `mhz_min=2847.845`, r3 `2789.775` vs the 2850 MHz floor, so 24 of 36 rows fail and only r2 (12/36 rows) passes; its four 8T OpenBLAS cells are excluded from the table above and are **not** publishable (kept only in the job log and this failure note).

### #281 LLT packed-vs-generic route (`llt_route_bench`, f64, 1T/4T)

| job | host | nproc | n | bs | threads | kind | generic (ms) | packed (ms) | production (ms) | packed/generic | production/generic | MHz (min/med/max) | ok/fail |
| --- | --- | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `4021` | `EVO-X2` | 16 | 512 | 32 | 1 | `factor` | `0.8622` | `1.2530` | `0.8611` | 1.4533 | 0.9987 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 512 | 32 | 1 | `update` | `0.6913` | `1.0797` | `0.6921` | 1.5619 | 1.0012 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 512 | 64 | 1 | `factor` | `0.8018` | `1.1747` | `0.8015` | 1.4650 | 0.9996 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 512 | 64 | 1 | `update` | `0.5638` | `0.9412` | `0.5638` | 1.6692 | 0.9999 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 1024 | 32 | 1 | `factor` | `6.0475` | `9.0556` | `6.0504` | 1.4974 | 1.0005 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 1024 | 32 | 1 | `update` | `5.3940` | `8.4174` | `5.3989` | 1.5605 | 1.0009 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 1024 | 64 | 1 | `factor` | `5.4921` | `8.5995` | `5.4934` | 1.5658 | 1.0002 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 1024 | 64 | 1 | `update` | `4.5967` | `7.7197` | `4.5967` | 1.6794 | 1.0000 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 2048 | 32 | 1 | `factor` | `46.0585` | `68.6875` | `45.7969` | 1.4913 | 0.9943 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 2048 | 32 | 1 | `update` | `45.1632` | `67.4960` | `44.9941` | 1.4945 | 0.9963 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 2048 | 64 | 1 | `factor` | `42.8580` | `66.6015` | `42.6733` | 1.5540 | 0.9957 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4021` | `EVO-X2` | 16 | 2048 | 64 | 1 | `update` | `46.9705` | `64.7072` | `46.8851` | 1.3776 | 0.9982 | `2953.564` / `2968.370` / `2986.313` | ok |
| `4023` | `EVO-X2` | 16 | 512 | 32 | 4 | `factor` | `0.3245` | `0.4409` | `0.3242` | 1.3589 | 0.9993 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 512 | 32 | 4 | `update` | `0.2011` | `0.3165` | `0.2016` | 1.5736 | 1.0024 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 512 | 64 | 4 | `factor` | `0.3123` | `0.4200` | `0.3143` | 1.3448 | 1.0061 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 512 | 64 | 4 | `update` | `0.1696` | `0.2760` | `0.1701` | 1.6271 | 1.0027 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 1024 | 32 | 4 | `factor` | `1.8564` | `2.6392` | `1.8567` | 1.4217 | 1.0001 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 1024 | 32 | 4 | `update` | `1.4848` | `2.2859` | `1.4846` | 1.5395 | 0.9998 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 1024 | 64 | 4 | `factor` | `1.6807` | `2.4984` | `1.6809` | 1.4865 | 1.0001 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 1024 | 64 | 4 | `update` | `1.2751` | `2.1075` | `1.2772` | 1.6528 | 1.0016 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 2048 | 32 | 4 | `factor` | `12.7339` | `18.3191` | `12.5896` | 1.4386 | 0.9887 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 2048 | 32 | 4 | `update` | `12.2268` | `17.7335` | `12.1190` | 1.4504 | 0.9912 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 2048 | 64 | 4 | `factor` | `12.0682` | `17.6691` | `11.9656` | 1.4641 | 0.9915 | `2911.284` / `2975.760` / `3001.802` | ok |
| `4023` | `EVO-X2` | 16 | 2048 | 64 | 4 | `update` | `11.1645` | `16.7696` | `11.1334` | 1.5021 | 0.9972 | `2911.284` / `2975.760` / `3001.802` | ok |

The `check` step (residuals in `check-t{1,4}.log`; metadata in `cells/281-llt-t*.check-t*.json`) passed: residuals 3.53e-16–6.19e-16, packed route taken when forced, production bitwise equal to generic and `packed_admitted_by_production=false` (`packed_blocks=0`) in every cell.

## Job log (`evo2`)

- 3808 `315-trsv-t1`: COMPLETED, rows=360, fail_rows=0, all `PASS`, harness `cde6f6f0`.
- 3854 `315-trsv-t4`: COMPLETED, rows=360, fail_rows=0, all `PASS`, harness `cde6f6f0`.
- 3855 `315-trsv-t8`: COMPLETED, rows=360, fail_rows=0, all `PASS`, harness `cde6f6f0`.
- 3856 `316-fplu-t1`: COMPLETED, rows=600, fail_rows=0 (96 vendor rows declared skipped), all `PASS`, harness `cde6f6f0`.
- 3857 `316-fplu-t4`: COMPLETED, rows=600, fail_rows=0 (96 vendor rows declared skipped), all `PASS`, harness `cde6f6f0`.
- 3858 `316-fplu-t8`: COMPLETED, rows=600, fail_rows=0 (96 vendor rows declared skipped), all `PASS`, harness `cde6f6f0`.
- 3859 `166-gemm-mkl-t1`: COMPLETED, rows=36, fail_rows=0, all `PASS`, harness `cde6f6f0`.
- 3860 `166-gemm-mkl-t4`: COMPLETED, rows=36, fail_rows=0, all `PASS`, harness `cde6f6f0`.
- 3861 `166-gemm-mkl-t8`: COMPLETED, rows=36, fail_rows=0, all `PASS`, harness `cde6f6f0`.
- 3862 `166-gemm-oblas-t1`: COMPLETED, rows=36, fail_rows=0, all `PASS`, harness `cde6f6f0`.
- 3863 `166-gemm-oblas-t4`: COMPLETED, rows=36, fail_rows=0, all `PASS`, harness `cde6f6f0`.
- 3864 `166-gemm-oblas-t8`: COMPLETED rc=0 but rows=36, fail_rows=24 (r1/r3 frequency FAIL), only 12/36 rows `PASS`, harness `cde6f6f0`.
- 4019 `281-llt-build`: COMPLETED (`0:0`), harness `fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac`.
- 4021 `281-llt-t1`: COMPLETED (`0:0`), rows=36, fail_rows=0, all `PASS`, harness `fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac`.
- 4023 `281-llt-t4`: COMPLETED (`0:0`), rows=36, fail_rows=0, all `PASS`, harness `fdaf9fa0d6e8850e51adfb2072e667ab34d3eeac`.
- Earlier LLT attempts 3865 (build), 3866 (`281-llt-t1`), 3867 (`281-llt-t4`) did not produce data (`3866`/`3867` failed the route check `rc=76`); the result directories are from jobs 4019/4021/4023.

## Conclusion

The p284.1 cells record the outstanding #427 bench-stage evidence: TRSV (120 cells, all guard-PASS; the 4T and 8T rows are **not pinned** — harness `cde6f6f0` per the probe job log, no harness revision field in the cell manifests, no `vendor_workers=` line — and carry the notice above, so no conclusion is drawn from their vendor ratios; the 1T rows remain as recorded with colmat/MKL 0.8240–2.4758, faster on 4/40), FPLU (120 cells, guard-PASS; MKL measured only on 24 f64/c64 square F cells, 96 vendor cells (288 rows) are skipped; on the 1T rows colmat/MKL is 0.1879–0.7075, while the 4T/8T vendor ratios are not usable because the vendor workers were not pinned), GEMM (MKL 1T/4T/8T all guard-PASS; OpenBLAS 1T/4T guard-PASS, but OpenBLAS 8T job 3864 is FAIL — only 12/36 rows PASS, r1/r3 below 2850 MHz — so those four 8T cells are not usable; on the 1T rows colmat/MKL is 0.2206–0.5826 and OpenBLAS colmat/vendor is 0.5646–0.8367, while the 4T/8T vendor ratios are not usable because the vendor workers were not pinned), and LLT 1T/4T (all guard-PASS, forced packed 1.3448–1.6794× generic while production never admits packed and matches generic 0.9887–1.0061×); these numbers do not cover #239 or the #208/#253 kernel side, do not establish the cause of the TRSV/FPLU deficits, do not supply a usable OpenBLAS 8T GEMM cell, and do not show why the packed LLT route is slower.

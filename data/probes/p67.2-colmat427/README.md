0730beee6cd779b9af497b2be3a1465ba1dedb91

# p67.2: pinned 4T/8T re-record on evo2 for `tensor4all/colmat-rs#427` (TRSV, FPLU, GEMM, LLT route)

Status: **9 of 9 jobs COMPLETED** (`8638`–`8646`, `afterany` chain behind `8636`). Eight cells have
all three repeats `PASS`; `166-gemm-oblas-t8` (job `8638`) completed but its repeat 1 (r1) has
12/36 rows fail the frequency guard (`mhz_min=2784.738` below the `2850000` kHz floor), while r2
and r3 pass. Its four summary cells below use medians over the passing repeats r2/r3 and are
flagged; the raw rows (including r1 `FAIL`) are retained in
`cells/166-gemm-oblas-t8.rows.csv` and its manifest. All `#315`, `#316`, `#166` MKL, `#166`
OpenBLAS 4T and `#281` rows are guard `PASS` and pinned.

## Pinned revisions

- Measured library (`tensor4all/colmat-rs`): `0730beee6cd779b9af497b2be3a1465ba1dedb91`.
- Branch-vs-main note: the pinned `colmat-rs` revision `0730beee6cd779b9af497b2be3a1465ba1dedb91`
  is 24 commits behind `colmat-rs` `main` (`55f1b7752f9982662053ae572452309cb17a929a`)
  (does not contain `main`).
- Harness (`colmat-benchmark`): `bb94d6fa42d24042bb49a4455042845ffb3b4e51` (reused from
  `~/work/p67.2-colmat82-427/harness`). It is recorded as `harness_sha` in `jobs.tsv` and
  `cells.tsv` for all nine cells, and as `harness_rev` in `cells/281-llt-t4.manifest.json` (top
  level and per cell) and the `harness_rev` column of `cells/281-llt-t4.rows.csv`. The eight
  `colmat-fbench` cells (`166-gemm-*`, `315-trsv-*`, `316-fplu-*`) have no `harness_rev` column in
  their `cells/*.rows.csv` and `cells[*].harness_rev` is null in their manifests, because
  `scripts/p100/measure.py:773` at that revision writes only `{"job": "colmat-fbench", "repo_rev": rev}`.
- Upstream `faer` (`faer-v0.24.4`): `0539947ffb757a739d7e703a7d2fa0c792a909c1`.
- Host: `EVO-X2` (`evo2-zen5-16c-smt-off`, AMD Ryzen AI MAX+ 395, 16 physical / 16 logical CPUs,
  `nproc=16`, SMT off, governor `performance`, boost `0`), placement `allocated` via
  `srun --ntasks=1 --cpus-per-task=<threads> --exact`.

## Job log (queue read on `evo2`, `scontrol show job`)

| job | cell | state | exit | start | end | run time |
| ---: | --- | --- | --- | --- | --- | --- |
| `8638` | `166-gemm-oblas-t8` | COMPLETED | 0:0 | 2026-12-29T03:20:54 | 2026-12-29T03:21:36 | 00:00:42 |
| `8639` | `166-gemm-oblas-t4` | COMPLETED | 0:0 | 2026-12-29T03:21:37 | 2026-12-29T03:22:18 | 00:00:41 |
| `8640` | `166-gemm-mkl-t4` | COMPLETED | 0:0 | 2026-12-29T03:22:21 | 2026-12-29T03:23:02 | 00:00:41 |
| `8641` | `166-gemm-mkl-t8` | COMPLETED | 0:0 | 2026-12-29T03:23:02 | 2026-12-29T03:23:43 | 00:00:41 |
| `8642` | `315-trsv-t4` | COMPLETED | 0:0 | 2026-12-29T03:23:43 | 2026-12-29T03:25:50 | 00:02:07 |
| `8643` | `315-trsv-t8` | COMPLETED | 0:0 | 2026-12-29T03:25:51 | 2026-12-29T03:27:57 | 00:02:06 |
| `8644` | `316-fplu-t4` | COMPLETED | 0:0 | 2026-12-29T03:27:57 | 2026-12-29T03:30:42 | 00:02:45 |
| `8645` | `316-fplu-t8` | COMPLETED | 0:0 | 2026-12-29T03:30:42 | 2026-12-29T03:33:27 | 00:02:45 |
| `8646` | `281-llt-t4` | COMPLETED | 0:0 | 2026-12-29T03:33:27 | 2026-12-29T03:40:11 | 00:06:44 |

## Recorded cells

Tables below give one row per measured cell (`summary.tsv` is the machine-readable copy; the
per-repeat rows and manifests are under `cells/`). Medians are over the three repeats (`r1`–`r3`)
where all pass, and over the two passing repeats (`r2`–`r3`) for `166-gemm-oblas-t8`, whose r1
failed the frequency guard. `MHz (min/med/max)` is the min of `mhz_min`, median of `mhz_median`
and max of `mhz_max` across the repeats used.

### #315 `triangular_solve` (TRSV, MKL arm)

| job | host | nproc | shape | dtype | layout | threads | vendor | colmat (ms) | faer (ms) | lapack-mkl (ms) | colmat/mkl | colmat/faer | MHz (min/med/max) | status | notice |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `8642` | `EVO-X2` | 16 | `1024x1024` | `c32` | `c` | 4 | `mkl` | `0.074628` | `0.076868` | `0.134475` | `0.5550` | `0.9709` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `1024x1024` | `c32` | `c` | 8 | `mkl` | `0.068488` | `0.070257` | `0.135126` | `0.5068` | `0.9748` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `1024x1024` | `c32` | `f` | 4 | `mkl` | `0.084887` | `0.078828` | `0.137236` | `0.6185` | `1.0769` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `1024x1024` | `c32` | `f` | 8 | `mkl` | `0.095007` | `0.076578` | `0.137926` | `0.6888` | `1.2407` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `1024x1024` | `c64` | `c` | 4 | `mkl` | `0.123436` | `0.126016` | `0.253462` | `0.4870` | `0.9795` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `1024x1024` | `c64` | `c` | 8 | `mkl` | `0.106996` | `0.099926` | `0.251612` | `0.4252` | `1.0708` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `1024x1024` | `c64` | `f` | 4 | `mkl` | `0.146595` | `0.113676` | `0.254172` | `0.5768` | `1.2896` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `1024x1024` | `c64` | `f` | 8 | `mkl` | `0.161675` | `0.114146` | `0.256132` | `0.6312` | `1.4164` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `1024x1024` | `f32` | `c` | 4 | `mkl` | `0.041499` | `0.038739` | `0.050208` | `0.8265` | `1.0712` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `1024x1024` | `f32` | `c` | 8 | `mkl` | `0.040868` | `0.036429` | `0.047699` | `0.8568` | `1.1219` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `1024x1024` | `f32` | `f` | 4 | `mkl` | `0.044308` | `0.049668` | `0.048739` | `0.9091` | `0.8921` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `1024x1024` | `f32` | `f` | 8 | `mkl` | `0.049778` | `0.047709` | `0.048628` | `1.0236` | `1.0434` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `1024x1024` | `f64` | `c` | 4 | `mkl` | `0.063608` | `0.066037` | `0.076668` | `0.8297` | `0.9632` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `1024x1024` | `f64` | `c` | 8 | `mkl` | `0.058408` | `0.057738` | `0.090537` | `0.6451` | `1.0116` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `1024x1024` | `f64` | `f` | 4 | `mkl` | `0.080988` | `0.071418` | `0.074508` | `1.0870` | `1.1340` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `1024x1024` | `f64` | `f` | 8 | `mkl` | `0.069028` | `0.067678` | `0.090777` | `0.7604` | `1.0199` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 4 | `mkl` | `0.004190` | `0.003690` | `0.003840` | `1.0911` | `1.1355` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 8 | `mkl` | `0.004160` | `0.003660` | `0.003829` | `1.0864` | `1.1366` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 4 | `mkl` | `0.004440` | `0.004300` | `0.003660` | `1.2131` | `1.0326` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 8 | `mkl` | `0.004170` | `0.004050` | `0.003670` | `1.1362` | `1.0296` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 4 | `mkl` | `0.005280` | `0.004820` | `0.005050` | `1.0455` | `1.0954` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 8 | `mkl` | `0.005400` | `0.004780` | `0.005010` | `1.0778` | `1.1297` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 4 | `mkl` | `0.005640` | `0.005070` | `0.005099` | `1.1061` | `1.1124` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 8 | `mkl` | `0.005779` | `0.005480` | `0.005080` | `1.1376` | `1.0546` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 4 | `mkl` | `0.002380` | `0.002190` | `0.001320` | `1.8030` | `1.0868` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 8 | `mkl` | `0.002490` | `0.002280` | `0.001320` | `1.8864` | `1.0921` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 4 | `mkl` | `0.002750` | `0.002540` | `0.001240` | `2.2177` | `1.0827` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 8 | `mkl` | `0.002980` | `0.002760` | `0.001240` | `2.4032` | `1.0797` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 4 | `mkl` | `0.002980` | `0.002830` | `0.001830` | `1.6284` | `1.0530` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 8 | `mkl` | `0.002890` | `0.002740` | `0.001820` | `1.5879` | `1.0547` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 4 | `mkl` | `0.003450` | `0.003210` | `0.001720` | `2.0058` | `1.0748` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 8 | `mkl` | `0.003170` | `0.002970` | `0.001710` | `1.8538` | `1.0673` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 4 | `mkl` | `0.000760` | `0.000630` | `0.000680` | `1.1176` | `1.2063` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 8 | `mkl` | `0.000760` | `0.000630` | `0.000680` | `1.1176` | `1.2063` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 4 | `mkl` | `0.000800` | `0.000740` | `0.000640` | `1.2500` | `1.0811` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 8 | `mkl` | `0.000790` | `0.000740` | `0.000640` | `1.2344` | `1.0676` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 4 | `mkl` | `0.000850` | `0.000710` | `0.000650` | `1.3077` | `1.1972` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 8 | `mkl` | `0.000850` | `0.000709` | `0.000640` | `1.3281` | `1.1989` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 4 | `mkl` | `0.000890` | `0.000810` | `0.000640` | `1.3906` | `1.0988` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 8 | `mkl` | `0.000910` | `0.000840` | `0.000640` | `1.4219` | `1.0833` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 4 | `mkl` | `0.000540` | `0.000460` | `0.000310` | `1.7419` | `1.1739` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 8 | `mkl` | `0.000540` | `0.000460` | `0.000310` | `1.7419` | `1.1739` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 4 | `mkl` | `0.000599` | `0.000510` | `0.000300` | `1.9967` | `1.1745` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 8 | `mkl` | `0.000560` | `0.000510` | `0.000300` | `1.8667` | `1.0980` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 4 | `mkl` | `0.000510` | `0.000460` | `0.000360` | `1.4167` | `1.1087` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 8 | `mkl` | `0.000510` | `0.000460` | `0.000350` | `1.4571` | `1.1087` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 4 | `mkl` | `0.000580` | `0.000500` | `0.000330` | `1.7576` | `1.1600` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 8 | `mkl` | `0.000570` | `0.000500` | `0.000340` | `1.6765` | `1.1400` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 4 | `mkl` | `0.001680` | `0.001440` | `0.001510` | `1.1126` | `1.1667` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 8 | `mkl` | `0.001710` | `0.001440` | `0.001510` | `1.1325` | `1.1875` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 4 | `mkl` | `0.001730` | `0.001660` | `0.001410` | `1.2270` | `1.0422` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 8 | `mkl` | `0.001840` | `0.001770` | `0.001410` | `1.3050` | `1.0395` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 4 | `mkl` | `0.002000` | `0.001740` | `0.001680` | `1.1905` | `1.1494` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 8 | `mkl` | `0.002020` | `0.001740` | `0.001660` | `1.2169` | `1.1609` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 4 | `mkl` | `0.002140` | `0.002009` | `0.001660` | `1.2892` | `1.0652` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 8 | `mkl` | `0.002130` | `0.001960` | `0.001650` | `1.2909` | `1.0867` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 4 | `mkl` | `0.001090` | `0.000990` | `0.000600` | `1.8167` | `1.1010` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 8 | `mkl` | `0.001080` | `0.000980` | `0.000600` | `1.8000` | `1.1020` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 4 | `mkl` | `0.001220` | `0.001130` | `0.000570` | `2.1404` | `1.0796` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 8 | `mkl` | `0.001219` | `0.001130` | `0.000570` | `2.1386` | `1.0788` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 4 | `mkl` | `0.001080` | `0.000990` | `0.000740` | `1.4595` | `1.0909` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 8 | `mkl` | `0.001150` | `0.001060` | `0.000740` | `1.5541` | `1.0849` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 4 | `mkl` | `0.001260` | `0.001150` | `0.000690` | `1.8261` | `1.0957` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 8 | `mkl` | `0.001359` | `0.001240` | `0.000690` | `1.9696` | `1.0960` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 4 | `mkl` | `0.002920` | `0.002560` | `0.002560` | `1.1406` | `1.1406` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 8 | `mkl` | `0.002949` | `0.002580` | `0.002560` | `1.1520` | `1.1430` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 4 | `mkl` | `0.002819` | `0.002700` | `0.002420` | `1.1649` | `1.0441` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 8 | `mkl` | `0.003030` | `0.002930` | `0.002420` | `1.2521` | `1.0341` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 4 | `mkl` | `0.003580` | `0.003200` | `0.003130` | `1.1438` | `1.1187` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 8 | `mkl` | `0.003629` | `0.003210` | `0.003120` | `1.1631` | `1.1305` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 4 | `mkl` | `0.003680` | `0.003320` | `0.003139` | `1.1723` | `1.1084` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 8 | `mkl` | `0.003770` | `0.003600` | `0.003120` | `1.2083` | `1.0472` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 4 | `mkl` | `0.001780` | `0.001670` | `0.000940` | `1.8936` | `1.0659` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 8 | `mkl` | `0.001830` | `0.001670` | `0.000939` | `1.9489` | `1.0958` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 4 | `mkl` | `0.001890` | `0.001750` | `0.000880` | `2.1477` | `1.0800` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 8 | `mkl` | `0.002030` | `0.001860` | `0.000870` | `2.3333` | `1.0914` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 4 | `mkl` | `0.001850` | `0.001750` | `0.001230` | `1.5041` | `1.0571` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 8 | `mkl` | `0.001990` | `0.001850` | `0.001230` | `1.6179` | `1.0757` | `2889.170` / `2966.685` / `3002.829` | ok | — |
| `8642` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 4 | `mkl` | `0.002030` | `0.001929` | `0.001150` | `1.7652` | `1.0524` | `2924.433` / `2967.899` / `2995.721` | ok | — |
| `8643` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 8 | `mkl` | `0.002320` | `0.002180` | `0.001150` | `2.0174` | `1.0642` | `2889.170` / `2966.685` / `3002.829` | ok | — |

`#316` `lapack-mkl` is skipped in 32 of 40 cells per thread (64 skipped summary cells across
4T/8T, 32 per thread; 192 skipped raw rows, 96 per thread; the manifest rows carry the reason: no
f32/c32 LAPACK route, no C-order vendor route, or non-square `64x1024`). `colmat` and `faer` are
recorded in every cell; `colmat_api_inclusive_ms` is in `summary.tsv`.

### #316 `full_piv_lu` (MKL arm)

| job | host | nproc | shape | dtype | layout | threads | vendor | colmat (ms) | faer (ms) | lapack-mkl (ms) | colmat/mkl | colmat/faer | MHz (min/med/max) | status | notice |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `8644` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 4 | `mkl` | `0.200854` | `0.236912` | `` | `—` | `0.8478` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `128x128` | `c32` | `c` | 8 | `mkl` | `0.203464` | `0.235113` | `` | `—` | `0.8654` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 4 | `mkl` | `0.206913` | `0.236202` | `` | `—` | `0.8760` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `128x128` | `c32` | `f` | 8 | `mkl` | `0.211393` | `0.236103` | `` | `—` | `0.8953` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 4 | `mkl` | `0.257912` | `0.520694` | `` | `—` | `0.4953` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `128x128` | `c64` | `c` | 8 | `mkl` | `0.269841` | `0.519854` | `` | `—` | `0.5191` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 4 | `mkl` | `0.264582` | `0.489114` | `0.809764` | `0.3267` | `0.5409` | `2922.018` / `2968.858` / `2997.554` | ok | — |
| `8645` | `EVO-X2` | 16 | `128x128` | `c64` | `f` | 8 | `mkl` | `0.277312` | `0.483865` | `0.813244` | `0.3410` | `0.5731` | `2889.975` / `2967.680` / `3005.534` | ok | — |
| `8644` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 4 | `mkl` | `0.133306` | `0.125396` | `` | `—` | `1.0631` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `128x128` | `f32` | `c` | 8 | `mkl` | `0.135996` | `0.125746` | `` | `—` | `1.0815` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 4 | `mkl` | `0.136766` | `0.122966` | `` | `—` | `1.1122` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `128x128` | `f32` | `f` | 8 | `mkl` | `0.139295` | `0.123667` | `` | `—` | `1.1264` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 4 | `mkl` | `0.182104` | `0.205434` | `` | `—` | `0.8864` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `128x128` | `f64` | `c` | 8 | `mkl` | `0.186124` | `0.205804` | `` | `—` | `0.9044` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 4 | `mkl` | `0.186174` | `0.200724` | `1.036737` | `0.1796` | `0.9275` | `2922.018` / `2968.858` / `2997.554` | ok | — |
| `8645` | `EVO-X2` | 16 | `128x128` | `f64` | `f` | 8 | `mkl` | `0.190524` | `0.200374` | `1.039558` | `0.1833` | `0.9508` | `2889.975` / `2967.680` / `3005.534` | ok | — |
| `8644` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 4 | `mkl` | `0.008210` | `0.007199` | `` | `—` | `1.1404` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `32x32` | `c32` | `c` | 8 | `mkl` | `0.008309` | `0.007270` | `` | `—` | `1.1429` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 4 | `mkl` | `0.008370` | `0.007210` | `` | `—` | `1.1609` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `32x32` | `c32` | `f` | 8 | `mkl` | `0.008359` | `0.007159` | `` | `—` | `1.1676` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 4 | `mkl` | `0.010180` | `0.009160` | `` | `—` | `1.1114` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `32x32` | `c64` | `c` | 8 | `mkl` | `0.010100` | `0.009250` | `` | `—` | `1.0919` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 4 | `mkl` | `0.010539` | `0.009190` | `0.014640` | `0.7199` | `1.1468` | `2922.018` / `2968.858` / `2997.554` | ok | — |
| `8645` | `EVO-X2` | 16 | `32x32` | `c64` | `f` | 8 | `mkl` | `0.010449` | `0.009280` | `0.014569` | `0.7172` | `1.1260` | `2889.975` / `2967.680` / `3005.534` | ok | — |
| `8644` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 4 | `mkl` | `0.006990` | `0.005729` | `` | `—` | `1.2201` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `32x32` | `f32` | `c` | 8 | `mkl` | `0.007030` | `0.005620` | `` | `—` | `1.2509` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 4 | `mkl` | `0.006410` | `0.005650` | `` | `—` | `1.1345` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `32x32` | `f32` | `f` | 8 | `mkl` | `0.006379` | `0.005640` | `` | `—` | `1.1310` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 4 | `mkl` | `0.006730` | `0.005980` | `` | `—` | `1.1254` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `32x32` | `f64` | `c` | 8 | `mkl` | `0.006770` | `0.006069` | `` | `—` | `1.1155` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 4 | `mkl` | `0.006390` | `0.006019` | `0.016669` | `0.3833` | `1.0616` | `2922.018` / `2968.858` / `2997.554` | ok | — |
| `8645` | `EVO-X2` | 16 | `32x32` | `f64` | `f` | 8 | `mkl` | `0.006499` | `0.006030` | `0.016659` | `0.3901` | `1.0778` | `2889.975` / `2967.680` / `3005.534` | ok | — |
| `8644` | `EVO-X2` | 16 | `64x1024` | `c32` | `c` | 4 | `mkl` | `0.258422` | `0.568973` | `` | `—` | `0.4542` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x1024` | `c32` | `c` | 8 | `mkl` | `0.253302` | `0.569362` | `` | `—` | `0.4449` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x1024` | `c32` | `f` | 4 | `mkl` | `0.342319` | `0.808484` | `` | `—` | `0.4234` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x1024` | `c32` | `f` | 8 | `mkl` | `0.328069` | `0.807164` | `` | `—` | `0.4064` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x1024` | `c64` | `c` | 4 | `mkl` | `0.420707` | `1.073836` | `` | `—` | `0.3918` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `64x1024` | `c64` | `c` | 8 | `mkl` | `0.354119` | `1.069425` | `` | `—` | `0.3311` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `64x1024` | `c64` | `f` | 4 | `mkl` | `0.440016` | `1.529892` | `` | `—` | `0.2876` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no vendor route for the non-square shape 64x1024: ?getc2, the only complete-pivoting LU LAPACK ships, is square only; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x1024` | `c64` | `f` | 8 | `mkl` | `0.358169` | `1.529991` | `` | `—` | `0.2341` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no vendor route for the non-square shape 64x1024: ?getc2, the only complete-pivoting LU LAPACK ships, is square only; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x1024` | `f32` | `c` | 4 | `mkl` | `0.175834` | `0.302571` | `` | `—` | `0.5811` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x1024` | `f32` | `c` | 8 | `mkl` | `0.184475` | `0.303010` | `` | `—` | `0.6088` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x1024` | `f32` | `f` | 4 | `mkl` | `0.307481` | `0.553262` | `` | `—` | `0.5558` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x1024` | `f32` | `f` | 8 | `mkl` | `0.313750` | `0.561093` | `` | `—` | `0.5592` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x1024` | `f64` | `c` | 4 | `mkl` | `0.240853` | `0.508614` | `` | `—` | `0.4735` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `64x1024` | `f64` | `c` | 8 | `mkl` | `0.239512` | `0.508624` | `` | `—` | `0.4709` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `64x1024` | `f64` | `f` | 4 | `mkl` | `0.323580` | `0.722467` | `` | `—` | `0.4479` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no vendor route for the non-square shape 64x1024: ?getc2, the only complete-pivoting LU LAPACK ships, is square only; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x1024` | `f64` | `f` | 8 | `mkl` | `0.313671` | `0.721777` | `` | `—` | `0.4346` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no vendor route for the non-square shape 64x1024: ?getc2, the only complete-pivoting LU LAPACK ships, is square only; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 4 | `mkl` | `0.037379` | `0.035249` | `` | `—` | `1.0604` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x64` | `c32` | `c` | 8 | `mkl` | `0.037379` | `0.035399` | `` | `—` | `1.0559` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 4 | `mkl` | `0.037909` | `0.035439` | `` | `—` | `1.0697` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x64` | `c32` | `f` | 8 | `mkl` | `0.037918` | `0.035479` | `` | `—` | `1.0687` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 4 | `mkl` | `0.065368` | `0.055658` | `` | `—` | `1.1745` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `64x64` | `c64` | `c` | 8 | `mkl` | `0.066568` | `0.056438` | `` | `—` | `1.1795` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 4 | `mkl` | `0.066978` | `0.055748` | `0.098997` | `0.6766` | `1.2014` | `2922.018` / `2968.858` / `2997.554` | ok | — |
| `8645` | `EVO-X2` | 16 | `64x64` | `c64` | `f` | 8 | `mkl` | `0.068078` | `0.056428` | `0.098667` | `0.6900` | `1.2065` | `2889.975` / `2967.680` / `3005.534` | ok | — |
| `8644` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 4 | `mkl` | `0.025469` | `0.023250` | `` | `—` | `1.0954` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x64` | `f32` | `c` | 8 | `mkl` | `0.025909` | `0.023250` | `` | `—` | `1.1144` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 4 | `mkl` | `0.024619` | `0.023169` | `` | `—` | `1.0626` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `64x64` | `f32` | `f` | 8 | `mkl` | `0.024499` | `0.023210` | `` | `—` | `1.0555` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 4 | `mkl` | `0.030099` | `0.028009` | `` | `—` | `1.0746` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `64x64` | `f64` | `c` | 8 | `mkl` | `0.029979` | `0.028689` | `` | `—` | `1.0450` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 4 | `mkl` | `0.029419` | `0.027989` | `0.128246` | `0.2294` | `1.0511` | `2922.018` / `2968.858` / `2997.554` | ok | — |
| `8645` | `EVO-X2` | 16 | `64x64` | `f64` | `f` | 8 | `mkl` | `0.029419` | `0.028609` | `0.128276` | `0.2293` | `1.0283` | `2889.975` / `2967.680` / `3005.534` | ok | — |
| `8644` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 4 | `mkl` | `0.114416` | `0.102077` | `` | `—` | `1.1209` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `96x96` | `c32` | `c` | 8 | `mkl` | `0.115627` | `0.102607` | `` | `—` | `1.1269` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 4 | `mkl` | `0.117546` | `0.101897` | `` | `—` | `1.1536` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `96x96` | `c32` | `f` | 8 | `mkl` | `0.119396` | `0.102637` | `` | `—` | `1.1633` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no c32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 4 | `mkl` | `0.162425` | `0.170965` | `` | `—` | `0.9500` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `96x96` | `c64` | `c` | 8 | `mkl` | `0.166645` | `0.171375` | `` | `—` | `0.9724` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 4 | `mkl` | `0.168315` | `0.170915` | `0.312150` | `0.5392` | `0.9848` | `2922.018` / `2968.858` / `2997.554` | ok | — |
| `8645` | `EVO-X2` | 16 | `96x96` | `c64` | `f` | 8 | `mkl` | `0.171605` | `0.170875` | `0.311780` | `0.5504` | `1.0043` | `2889.975` / `2967.680` / `3005.534` | ok | — |
| `8644` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 4 | `mkl` | `0.061948` | `0.056598` | `` | `—` | `1.0945` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `96x96` | `f32` | `c` | 8 | `mkl` | `0.062338` | `0.058678` | `` | `—` | `1.0624` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 4 | `mkl` | `0.059028` | `0.056258` | `` | `—` | `1.0492` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8645` | `EVO-X2` | 16 | `96x96` | `f32` | `f` | 8 | `mkl` | `0.059208` | `0.057618` | `` | `—` | `1.0276` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu has no f32 LAPACK route in this harness yet; the vendor row is skipped |
| `8644` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 4 | `mkl` | `0.098527` | `0.079528` | `` | `—` | `1.2389` | `2922.018` / `2968.858` / `2997.554` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8645` | `EVO-X2` | 16 | `96x96` | `f64` | `c` | 8 | `mkl` | `0.100217` | `0.084517` | `` | `—` | `1.1858` | `2889.975` / `2967.680` / `3005.534` | ok (vendor skipped) | full_piv_lu in c order has no vendor route: ?getc2 is a Fortran routine with no row-major entry point (LAPACKE does not wrap it), so a row-major input would need a transposed copy inside the vendor's clock. The vendor row is measured in f order, where both arms run column-major |
| `8644` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 4 | `mkl` | `0.099557` | `0.079607` | `0.432506` | `0.2302` | `1.2506` | `2922.018` / `2968.858` / `2997.554` | ok | — |
| `8645` | `EVO-X2` | 16 | `96x96` | `f64` | `f` | 8 | `mkl` | `0.100747` | `0.084387` | `0.433667` | `0.2323` | `1.1939` | `2889.975` / `2967.680` / `3005.534` | ok | — |

### #166 `gemm` (MKL and OpenBLAS arms)

| job | host | nproc | vendor | shape | dtype | layout | threads | colmat (ms) | faer (ms) | vendor lib (ms) | colmat/vendor | faer/vendor | colmat/faer | MHz (min/med/max) | status | notice |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `8640` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `c` | 4 | `0.389658` | `0.557233` | `1.238532` | `0.3146` | `0.4499` | `0.6993` | `2945.858` / `2965.185` / `2997.994` | ok | — |
| `8639` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `c64` | `c` | 4 | `0.385787` | `0.558122` | `0.658589` | `0.5858` | `0.8475` | `0.6912` | `2922.547` / `2969.247` / `3002.764` | ok | — |
| `8641` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `c` | 8 | `0.216193` | `0.287921` | `0.537774` | `0.4020` | `0.5354` | `0.7509` | `2918.121` / `2964.499` / `3006.130` | ok | — |
| `8638` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `c64` | `c` | 8 | `0.216658` | `0.288731` | `0.374338` | `0.5788` | `0.7713` | `0.7504` | `2894.609` / `2968.164` / `3010.331` | ok (repeat 1 freq FAIL) | repeat 1 failed frequency guard (min 2784.738 MHz < 2850000 kHz); medians over passing repeats |
| `8640` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `f` | 4 | `0.346449` | `0.985369` | `12.178751` | `0.0284` | `0.0809` | `0.3516` | `2945.858` / `2965.185` / `2997.994` | ok | — |
| `8639` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `c64` | `f` | 4 | `0.346379` | `0.980570` | `0.550382` | `0.6293` | `1.7816` | `0.3532` | `2922.547` / `2969.247` / `3002.764` | ok | — |
| `8641` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `c64` | `f` | 8 | `0.188844` | `1.589432` | `7.431666` | `0.0254` | `0.2139` | `0.1188` | `2918.121` / `2964.499` / `3006.130` | ok | — |
| `8638` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `c64` | `f` | 8 | `0.188494` | `1.595309` | `0.328085` | `0.5745` | `4.8625` | `0.1182` | `2894.609` / `2968.164` / `3010.331` | ok (repeat 1 freq FAIL) | repeat 1 failed frequency guard (min 2784.738 MHz < 2850000 kHz); medians over passing repeats |
| `8640` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `c` | 4 | `0.133336` | `0.187664` | `0.242623` | `0.5496` | `0.7735` | `0.7105` | `2945.858` / `2965.185` / `2997.994` | ok | — |
| `8639` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `f64` | `c` | 4 | `0.132466` | `0.188204` | `0.200813` | `0.6596` | `0.9372` | `0.7038` | `2922.547` / `2969.247` / `3002.764` | ok | — |
| `8641` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `c` | 8 | `0.057768` | `0.187884` | `0.161875` | `0.3569` | `1.1607` | `0.3075` | `2918.121` / `2964.499` / `3006.130` | ok | — |
| `8638` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `f64` | `c` | 8 | `0.069123` | `0.187679` | `0.129396` | `0.5342` | `1.4504` | `0.3683` | `2894.609` / `2968.164` / `3010.331` | ok (repeat 1 freq FAIL) | repeat 1 failed frequency guard (min 2784.738 MHz < 2850000 kHz); medians over passing repeats |
| `8640` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `f` | 4 | `0.097437` | `0.404927` | `0.402678` | `0.2420` | `1.0056` | `0.2406` | `2945.858` / `2965.185` / `2997.994` | ok | — |
| `8639` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `f64` | `f` | 4 | `0.096247` | `0.406017` | `0.171874` | `0.5600` | `2.3623` | `0.2371` | `2922.547` / `2969.247` / `3002.764` | ok | — |
| `8641` | `EVO-X2` | 16 | `mkl` | `16x240x4096` | `f64` | `f` | 8 | `0.053088` | `0.746348` | `0.223673` | `0.2373` | `3.3368` | `0.0711` | `2918.121` / `2964.499` / `3006.130` | ok | — |
| `8638` | `EVO-X2` | 16 | `openblas` | `16x240x4096` | `f64` | `f` | 8 | `0.052568` | `0.743822` | `0.103037` | `0.5102` | `7.2190` | `0.0707` | `2894.609` / `2968.164` / `3010.331` | ok (repeat 1 freq FAIL) | repeat 1 failed frequency guard (min 2784.738 MHz < 2850000 kHz); medians over passing repeats |

### #281 LLT packed-vs-generic route (`llt_route_bench`, f64, 4T)

| job | host | nproc | n | bs | threads | kind | generic (ms) | packed (ms) | production (ms) | packed/generic | production/generic | MHz (min/med/max) | status |
| --- | --- | --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| `8646` | `EVO-X2` | 16 | 1024 | 32 | 4 | `factor` | `1.8161` | `2.6327` | `1.8168` | `1.4496` | `1.0004` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 1024 | 32 | 4 | `update` | `1.4689` | `2.2881` | `1.4720` | `1.5578` | `1.0021` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 1024 | 64 | 4 | `factor` | `1.6735` | `2.5292` | `1.6736` | `1.5113` | `1.0001` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 1024 | 64 | 4 | `update` | `1.2707` | `2.1091` | `1.2697` | `1.6597` | `0.9991` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 2048 | 32 | 4 | `factor` | `12.5033` | `18.3196` | `12.4453` | `1.4652` | `0.9954` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 2048 | 32 | 4 | `update` | `11.9104` | `17.6997` | `11.8675` | `1.4861` | `0.9964` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 2048 | 64 | 4 | `factor` | `12.3460` | `18.1449` | `12.1483` | `1.4697` | `0.9840` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 2048 | 64 | 4 | `update` | `11.0249` | `17.0038` | `10.9801` | `1.5423` | `0.9959` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 512 | 32 | 4 | `factor` | `0.3252` | `0.4405` | `0.3245` | `1.3544` | `0.9978` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 512 | 32 | 4 | `update` | `0.2014` | `0.3185` | `0.2019` | `1.5814` | `1.0028` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 512 | 64 | 4 | `factor` | `0.3134` | `0.4208` | `0.3125` | `1.3430` | `0.9974` | `2927.867` / `2976.233` / `3002.706` | ok |
| `8646` | `EVO-X2` | 16 | 512 | 64 | 4 | `update` | `0.1708` | `0.2781` | `0.1695` | `1.6280` | `0.9926` | `2927.867` / `2976.233` / `3002.706` | ok |

## Files

- `README.md`: this record.
- `summary.tsv`: 188 summary rows (80 `#315`, 80 `#316`, 16 `#166`, 12 `#281`).
- `jobs.tsv`, `cells.tsv`: the `8638`–`8646` chain, cells, job ids and `afterany` dependencies.
- `cells/<cell>.rows.csv`: per-repeat rows copied from `~/work/p67.2-colmat427-p305.1/results/`
  with the `host` column added (`EVO-X2`); `cells/<cell>.manifest.json`: the cell manifests.
- `cells/281-llt-t4.route-t4.json`, `cells/281-llt-t4.check-t4.json`: LLT route/check records.

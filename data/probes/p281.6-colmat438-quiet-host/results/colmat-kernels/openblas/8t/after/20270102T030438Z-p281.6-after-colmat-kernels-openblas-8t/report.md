# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T03:11:03.316546Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.32, linked static, kernel `Cooperlake`, pthread threading, config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`
- host role: `measurement` — published dataset host

## Charts

The charts against size are on the campaign's index page ([`index.html`](../../index.html)), under the `evo2-zen5-16c-smt-off` profile: one per family, drawn from the runs its current pages hold.
The tables below hold the same numbers; a chart is a view of them, not a second measurement.

## Results

Each value is milliseconds: the median of the process medians ± their sample SD, and `W`
the median within-process SD. A thread budget is a column. `vs <row>` is the
rotation-averaged ratio of that engine to the first row (`R > 1`: slower). `-` is not
measured, `*` a declared row with no measurement here, `!` a between-start range over 5%, `p` a position effect over 5%, and a `·` a difference inside the band.
How each mark is decided, and what these numbers cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).

<details markdown="1">
<summary>How these numbers were verified, and what their spread means</summary>

Every timed cell matches a successful verification census, including operation variants.
Each process retains 5 chronological calls; 3 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.09%, worst 102.96% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 40 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.78%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00122 ± 1.1547e-05 (W 1.92354e-05) | 0.00231 ± 0.000136504 (W 0.000588829) | 0.00078 ± 1.52753e-05 (W 3.67423e-05) | 🔵 colmat 1.89× faster than `faer` | 🔴 colmat 1.56× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0027 ± 0.000105879 (W 8.58487e-05) | 0.00469 ± 1.52753e-05 (W 0.000110644) | 0.00574 ± 0.000104083 (W 3.20656e-05) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00396 ± 6.06658e-05 (W 3.69351e-05) | 0.00955 ± 0.000167033 (W 0.000178928) | 0.01917 ± 6.10765e-05 (W 2.81301e-05) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 4.84× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00774 ± 6.89952e-05 (W 4.77724e-05) | 0.064318 ± 0.00898991 (W 0.0147768) | 0.013369 ± 0.000156558 (W 0.000739831) | 🔵 colmat 8.31× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021659 ± 9.23598e-05 (W 5.01727e-05) | 0.121126 ± 0.000523333 (W 0.0220414) | 0.035069 ± 9.64365e-05 (W 0.00041632) | 🔵 colmat 5.59× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052648 ± 0.000141774 (W 0.000195564) | 0.155765 ± 0.00606011 (W 0.0271793) | 0.073247 ± 0.000380391 (W 0.000983609) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.161455 ± 0.000195533 (W 0.00022891) | 0.245752 ± 0.00180233 (W 0.00409509) | 0.210723 ± 0.00060136 (W 0.0013187) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.417037 ± 0.00142041 (W 0.00373236) | 0.472165 ± 0.00535362 (W 0.00746927) | 0.494395 ± 0.000285196 (W 0.00206344) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.34156 ± 0.000411413 (W 0.00485879) | 1.35187 ± 0.00559607 (W 0.00763404) | 1.5822 ± 0.00394693 (W 0.00671039) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.069217 ± 0.000732992 (W 0.000171616) | 0.188424 ± 0.00191338 (W 0.0012555) | 0.124156 ± 0.00106002 (W 0.000878368) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.137196 ± 0.0156573 (W 0.0192499) | 0.147155 ± 0.00966486 (W 0.00102317) | 0.145845 ± 0.00305423 (W 0.00697676) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.051599 ± 8.66622e-05 (W 0.000147402) | 0.095087 ± 0.00200573 (W 0.00208833) | 0.080537 ± 0.000545008 (W 0.000114194) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052878 ± 0.000428113 (W 0.000117487) | 0.075308 ± 0.000610063 (W 0.000227137) | 0.086348 ± 0.000454962 (W 0.000546417) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00129 ± 1.52753e-05 (W 1.30384e-05) | 0.00239 ± 8.73689e-05 (W 0.000160951) | 0.00077 ± 5.7735e-06 (W 2.50998e-05) | 🔵 colmat 1.85× faster than `faer` | 🔴 colmat 1.68× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00289 ± 2.88675e-05 (W 5.3742e-05) | 0.00471 ± 6.08276e-05 (W 0.000112797) | 0.00575 ± 3.51188e-05 (W 2.61572e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00376 ± 2.51661e-05 (W 4.25699e-05) | 0.00943 ± 0.000121766 (W 0.000131443) | 0.019319 ± 0.000103184 (W 2.61209e-05) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 5.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00842 ± 6.1101e-05 (W 0.000104499) | 0.040049 ± 0.0174073 (W 0.0134108) | 0.01384 ± 0.000169726 (W 0.000207755) | 🔵 colmat 4.76× faster than `faer` (marginal: spread 0.97 of the difference) | 🔵 colmat 1.64× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022929 ± 8.0829e-05 (W 6.866e-05) | 0.120426 ± 0.00106408 (W 0.0275715) | 0.035349 ± 0.000200083 (W 0.000368822) | 🔵 colmat 5.25× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051668 ± 0.000289719 (W 0.000215252) | 0.148745 ± 0.0328158 (W 0.0331335) | 0.073828 ± 0.000243311 (W 0.000668848) | 🔵 colmat 2.88× faster than `faer` (marginal: spread 0.63 of the difference) | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.169405 ± 0.00337307 (W 0.000479984) | 0.241102 ± 0.00216077 (W 0.00411932) | 0.210624 ± 0.000970036 (W 0.00144165) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.417346 ± 0.00289901 (W 0.00364992) | 0.471616 ± 0.0032887 (W 0.00660378) | 0.495104 ± 0.000382048 (W 0.00179631) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.34303 ± 0.00284353 (W 0.00630031) | 1.34535 ± 0.00220682 (W 0.00434766) | 1.58475 ± 0.00621155 (W 0.0170891) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052648 ± 0.000157162 (W 0.000275282) | 0.741556 ± 0.00192225 (W 0.00909601) | 0.101637 ± 0.000369387 (W 0.00017522) | 🔵 colmat 14.09× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.140215 ± 0.00612834 (W 0.00160122) | 0.167095 ± 0.00253628 (W 0.0012738) | 0.193873 ± 0.000145041 (W 0.00204204) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053128 ± 0.000243311 (W 0.000146953) | 0.075428 ± 0.000306187 (W 0.000368118) | 0.086188 ± 0.000667643 (W 0.00114306) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051468 ± 0.000587055 (W 0.00022316) | 0.095017 ± 0.000611474 (W 0.00662967) | 0.080408 ± 0.000280238 (W 0.000402946) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00178 ± 5.50757e-05 (W 0.000642997) | 0.00327 ± 1.73205e-05 (W 2.16795e-05) | 0.0046 ± 3.05505e-05 (W 2.07364e-05) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00424 ± 8.68927e-05 (W 8.61522e-05) | 0.0104 ± 5.50757e-05 (W 0.000127422) | 0.010979 ± 4.52806e-05 (W 0.000188529) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011489 ± 5.85947e-05 (W 4.79927e-05) | 0.015059 ± 9.32577e-05 (W 8.5512e-05) | 0.022879 ± 7.93725e-05 (W 0.000252141) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025929 ± 3.51188e-05 (W 6.9857e-05) | 0.063368 ± 0.00822121 (W 0.00796886) | 0.037209 ± 6.245e-05 (W 0.000170409) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.079197 ± 0.000115976 (W 0.000101214) | 0.115056 ± 0.00160341 (W 0.00323619) | 0.113366 ± 0.000521313 (W 0.00107407) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.187264 ± 0.000715565 (W 0.00090751) | 0.222343 ± 0.000491528 (W 0.00397708) | 0.262102 ± 0.00112511 (W 0.00122194) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.63163 ± 0.000360971 (W 0.0017801) | 0.63101 ± 0.00047648 (W 0.0022956) | 0.808494 ± 0.000528858 (W 0.00155629) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.4994 ± 0.0034362 (W 0.00585856) | 1.49845 ± 0.0017651 (W 0.00422299) | 1.89686 ± 0.00602264 (W 0.00748807) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.03898 ± 0.00883355 (W 0.0062853) | 5.01083 ± 0.00795385 (W 0.0110176) | 6.41432 ± 0.00121069 (W 0.00395958) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.216853 ± 0.00205239 (W 0.00170644) | 0.287671 ± 0.00113848 (W 0.00142531) | 0.376178 ± 0.00121261 (W 0.00193127) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.31824 ± 0.00313165 (W 0.0211112) | 0.31963 ± 0.019136 (W 0.00160176) | 0.548423 ± 0.000768136 (W 0.0110321) | · | 🔵 colmat 1.72× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.190224 ± 0.000596574 (W 0.00109001) | 0.243293 ± 0.00340655 (W 0.0140218) | 0.260071 ± 0.000804852 (W 0.000834621) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196664 ± 0.00178401 (W 0.00082691) | 0.201654 ± 0.000913866 (W 0.00104516) | 0.299761 ± 0.00136338 (W 0.00117214) | · | 🔵 colmat 1.52× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0018 ± 4.50925e-05 (W 3.11448e-05) | 0.00326 ± 1.1547e-05 (W 2.40832e-05) | 0.00459 ± 2.64575e-05 (W 1.83085e-05) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00447 ± 1.52753e-05 (W 4.84376e-05) | 0.01045 ± 8.93141e-05 (W 8.56872e-05) | 0.010959 ± 0.000164612 (W 0.000160428) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01151 ± 5.23482e-05 (W 3.85136e-05) | 0.015119 ± 0.00011662 (W 0.000149941) | 0.022859 ± 0.000100167 (W 0.000335321) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024909 ± 9.53939e-05 (W 6.54217e-05) | 0.062088 ± 0.0032971 (W 0.008924) | 0.037449 ± 0.000259981 (W 0.000444992) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.079818 ± 0.00045606 (W 0.000104777) | 0.115677 ± 0.000836678 (W 0.00330142) | 0.114067 ± 0.000380053 (W 0.000891645) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.198513 ± 0.000568838 (W 0.00110552) | 0.220643 ± 0.0017906 (W 0.00351101) | 0.261232 ± 0.0010427 (W 0.00157909) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.63099 ± 0.000736274 (W 0.0017443) | 0.63133 ± 0.00115093 (W 0.00206144) | 0.811034 ± 0.002519 (W 0.00378311) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.49704 ± 0.000941754 (W 0.00247096) | 1.49796 ± 0.00310315 (W 0.00323369) | 1.89844 ± 0.00327575 (W 0.00387706) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.03681 ± 0.017485 (W 0.00656331) | 5.03399 ± 0.0145063 (W 0.0119958) | 6.40956 ± 0.0102295 (W 0.00332326) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.189304 ± 0.000591016 (W 0.0011677) | 1.57896 ± 0.00562534 (W 0.0247119) | 0.323729 ± 0.00164923 (W 0.00147923) | 🔵 colmat 8.34× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.31737 ± 0.0234935 (W 0.00300299) | 0.324839 ± 0.00133832 (W 0.00295632) | 0.562763 ± 0.00162933 (W 0.0175389) | · | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.195864 ± 0.000394318 (W 0.0010654) | 0.202034 ± 0.0012852 (W 0.000984068) | 0.29833 ± 0.000546523 (W 0.00132767) | · | 🔵 colmat 1.52× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.190294 ± 0.00100344 (W 0.00097452) | 0.230012 ± 0.0125937 (W 0.013193) | 0.259342 ± 0.000776681 (W 0.00103588) | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.63 of the difference) | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 5.7735e-06 (W 2.60768e-05) | 0.00223 ± 8.5049e-05 (W 0.000244377) | 0.00045 ± 5.7735e-06 (W 1.51658e-05) | 🔵 colmat 3.48× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00194 ± 5.7735e-06 (W 1.67988e-05) | 0.00309 ± 3.78594e-05 (W 0.000209142) | 0.00288 ± 1.67432e-05 (W 2.68328e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00435 ± 8.0829e-05 (W 0.000650345) | 0.005109 ± 0.000121162 (W 0.000592281) | 0.009549 ± 2.5632e-05 (W 2.53239e-05) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 2.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00475 ± 3.82143e-05 (W 4.57296e-05) | 0.038069 ± 0.00244583 (W 0.00516895) | 0.00789 ± 0.00015695 (W 0.000313868) | 🔵 colmat 8.01× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011749 ± 5.18684e-05 (W 6.24604e-05) | 0.158675 ± 0.00129626 (W 0.0387983) | 0.018009 ± 0.000304138 (W 0.000265822) | 🔵 colmat 13.51× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026169 ± 0.000212838 (W 0.000103586) | 0.198674 ± 0.0634112 (W 0.0639333) | 0.033629 ± 0.000572917 (W 0.000589621) | 🔵 colmat 7.59× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.080307 ± 0.000240069 (W 0.000116449) | 0.270892 ± 0.00800036 (W 0.0448286) | 0.095267 ± 0.000378462 (W 0.000713113) | 🔵 colmat 3.37× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.198824 ± 0.000439811 (W 0.00117203) | 0.399118 ± 0.0191134 (W 0.0647563) | 0.228793 ± 0.00070316 (W 0.00124638) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.688628 ± 0.00204207 (W 0.00435113) | 0.805904 ± 0.0010809 (W 0.0063078) | 0.672989 ± 0.000680392 (W 0.00382247) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037148 ± 0.00010602 (W 0.000366789) | 0.178944 ± 0.000788623 (W 0.00100357) | 0.059268 ± 0.00132217 (W 0.00131611) | 🔵 colmat 4.82× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.026909 ± 0.000227156 (W 0.000221314) | 0.056078 ± 0.00359171 (W 0.00345629) | 0.048039 ± 0.000689662 (W 0.000259471) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.02536 ± 0.000104644 (W 4.72038e-05) | 0.049448 ± 0.00035451 (W 0.00120833) | 0.036499 ± 0.00043589 (W 0.000217881) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027559 ± 0.000127017 (W 0.00010025) | 0.039169 ± 0.000458803 (W 0.000584568) | 0.058248 ± 0.00189913 (W 0.000628315) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 4.04145e-05 (W 2.77489e-05) | 0.00215 ± 6.80686e-05 (W 0.000261257) | 0.00045 ± 1.1547e-05 (W 1.30384e-05) | 🔵 colmat 3.41× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00191 ± 5.7735e-05 (W 2.92438e-05) | 0.003 ± 0.000119304 (W 0.000155338) | 0.00288 ± 5.7735e-06 (W 2.16795e-05) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00301 ± 3.60555e-05 (W 2.71146e-05) | 0.00512 ± 0.000182483 (W 0.000183805) | 0.00959 ± 3.78594e-05 (W 3.945e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00436 ± 6e-05 (W 8.10555e-05) | 0.045248 ± 0.000695464 (W 0.00869724) | 0.008029 ± 0.000252191 (W 0.000309908) | 🔵 colmat 10.38× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011879 ± 8.49137e-05 (W 7.66114e-05) | 0.157695 ± 0.000747262 (W 0.0360194) | 0.017819 ± 0.000207727 (W 0.000452861) | 🔵 colmat 13.28× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027029 ± 0.000150997 (W 8.38827e-05) | 0.094897 ± 0.0563047 (W 0.059559) | 0.034359 ± 0.000225019 (W 0.00056152) | · | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.082538 ± 0.000236644 (W 0.000223357) | 0.270101 ± 0.0613028 (W 0.0473501) | 0.097617 ± 0.000583981 (W 0.000475531) | 🔵 colmat 3.27× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.193744 ± 0.000485627 (W 0.00118586) | 0.388698 ± 0.00868195 (W 0.0554211) | 0.235522 ± 0.000811447 (W 0.00147295) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 0.688398 ± 0.000257358 (W 0.00437207) | 0.807805 ± 0.00060542 (W 0.0070682) | 0.679978 ± 0.00580077 (W 0.0024525) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045969 ± 0.000127017 (W 8.02702e-05) | 0.392127 ± 0.00381278 (W 0.00366042) | 0.056099 ± 0.00029506 (W 0.00014224) | 🔵 colmat 8.53× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.030729 ± 0.000463069 (W 0.000245112) | 0.047579 ± 0.000309892 (W 0.000381847) | 0.083707 ± 0.000547154 (W 0.00127656) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.028069 ± 0.000380832 (W 0.000156026) | 0.038408 ± 0.000670918 (W 0.000270376) | 0.058578 ± 0.00164705 (W 0.000565875) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02532 ± 7.16961e-05 (W 4.59053e-05) | 0.047979 ± 0.00147991 (W 0.00176274) | 0.036539 ± 0.000472113 (W 0.000145155) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00188 ± 5.7735e-06 (W 2.60768e-05) | 0.002989 ± 1.67432e-05 (W 0.000195243) | 0.00225 ± 1.52753e-05 (W 1.87083e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00454 ± 5.68624e-05 (W 4.53674e-05) | 0.007629 ± 6.40859e-05 (W 0.000127934) | 0.005229 ± 0.000110546 (W 9.63328e-05) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00611 ± 5.1316e-05 (W 8.38761e-05) | 0.01455 ± 9.13072e-05 (W 0.000110815) | 0.011089 ± 0.000147309 (W 0.000149299) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013039 ± 5.1316e-05 (W 7.26932e-05) | 0.068088 ± 0.0141843 (W 0.017072) | 0.01763 ± 0.000159478 (W 0.000182336) | 🔵 colmat 5.22× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040158 ± 0.000125819 (W 4.33624e-05) | 0.137625 ± 0.0231832 (W 0.0207576) | 0.050308 ± 0.000462853 (W 0.000565162) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.097427 ± 0.000549303 (W 0.000168908) | 0.184424 ± 0.0169785 (W 0.0174761) | 0.113276 ± 0.00050685 (W 0.000701844) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.30835 ± 0.00102084 (W 0.000782483) | 0.379158 ± 0.000573992 (W 0.00337263) | 0.33487 ± 0.00046016 (W 0.00170233) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.761556 ± 0.00119918 (W 0.00184103) | 0.786695 ± 0.0018161 (W 0.00553888) | 0.806785 ± 0.00231858 (W 0.00213088) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.51008 ± 0.00125981 (W 0.0068572) | 2.50994 ± 0.00295833 (W 0.00495954) | 2.60154 ± 0.012727 (W 0.0307253) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102537 ± 6.4291e-05 (W 0.000304281) | 0.284791 ± 0.0010929 (W 0.00137954) | 0.152465 ± 0.000806494 (W 0.000809526) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.162465 ± 0.00189071 (W 0.00143549) | 0.172424 ± 0.000519462 (W 0.00159045) | 0.255982 ± 0.000756241 (W 0.00253619) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.099597 ± 0.000885569 (W 0.000123085) | 0.143686 ± 0.00198536 (W 0.00513642) | 0.120196 ± 0.000779487 (W 0.00103181) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096337 ± 0.000222785 (W 0.000131263) | 0.109986 ± 0.000539528 (W 0.000443696) | 0.130176 ± 0.00173047 (W 0.00131961) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00158 ± 3.21455e-05 (W 2.16795e-05) | 0.003049 ± 7.35323e-05 (W 0.000144693) | 0.00226 ± 1.52753e-05 (W 1.73205e-05) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00339 ± 1.48436e-05 (W 2.88097e-05) | 0.007679 ± 2.00083e-05 (W 0.000175978) | 0.00519 ± 8.54225e-05 (W 0.000170632) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00639 ± 3.10966e-05 (W 3.77386e-05) | 0.014609 ± 8.14269e-05 (W 0.00019496) | 0.01108 ± 8.63153e-05 (W 0.00011662) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01369 ± 7.76745e-05 (W 5.7483e-05) | 0.054268 ± 0.0118613 (W 0.0157924) | 0.01783 ± 0.000171931 (W 0.000192349) | 🔵 colmat 3.96× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040258 ± 7.19745e-05 (W 4.49244e-05) | 0.134266 ± 0.00375221 (W 0.0164075) | 0.051239 ± 0.000220273 (W 0.00134448) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.093807 ± 0.000195533 (W 0.000188335) | 0.162055 ± 0.00523036 (W 0.0219319) | 0.115266 ± 0.000630553 (W 0.000482595) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.3125 ± 0.00409714 (W 0.0011386) | 0.379908 ± 0.00298621 (W 0.00273782) | 0.33766 ± 0.000845596 (W 0.00115264) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.763865 ± 0.00469979 (W 0.00165468) | 0.789255 ± 0.00218238 (W 0.00580791) | 0.851773 ± 0.00413097 (W 0.00424445) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.50557 ± 0.00674337 (W 0.00823022) | 2.50456 ± 0.00562366 (W 0.00687663) | 2.61726 ± 0.00235539 (W 0.00585723) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109346 ± 0.000255408 (W 0.00017754) | 0.791805 ± 0.00396263 (W 0.0123536) | 0.153135 ± 0.000595735 (W 0.00111381) | 🔵 colmat 7.24× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.142236 ± 0.000510118 (W 0.00192784) | 0.167165 ± 0.000497591 (W 0.000835302) | 0.266542 ± 0.0015385 (W 0.00457676) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.096497 ± 0.0003005 (W 0.000174728) | 0.109597 ± 0.000115902 (W 0.000274571) | 0.139026 ± 0.000932756 (W 0.00112505) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099417 ± 0.000375278 (W 0.000259862) | 0.140026 ± 0.00157589 (W 0.00409897) | 0.120296 ± 0.000497233 (W 0.000838093) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `-` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `8237bb8201f196ad799a0f0598a8930057ef8da7`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `0d18e608948629055c717d52be3aa967871fe6513222a93888212cab416f772f`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-openblas-8t --job-id 10952 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T030438Z-p281.6-after-colmat-kernels-openblas-8t/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2923687.934 kHz, median 2968681.5 kHz; max 52.5 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1232 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (97 sample(s) across 8 cell(s); recorded; run kept).**
</details>

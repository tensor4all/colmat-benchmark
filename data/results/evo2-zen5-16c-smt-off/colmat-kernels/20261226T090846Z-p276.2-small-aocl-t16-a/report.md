# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T09:31:54.471013Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `aocl` 5.2.0, linked shared, kernel `blis=zen5, flame=avx512`, openmp threading, config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.06%, worst 1269.84% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 242 of 1128 engine cells exceed 5% and carry `!`; median within-process relative SD 1.44%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 5.7735e-06 (W 2.58844e-05) | 0.00517 ± 8.18535e-05 (W 0.00046695) | 0.0009 ± 5.7735e-06 (W 2.70185e-05) | 🔵 colmat 5.39× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00338 ± 9.71253e-05 (W 8.77394e-05) | 0.006489 ± 0.000215198 (W 0.000623568) | 0.00304 ± 5.19615e-05 (W 7.75319e-05) | 🔵 colmat 1.92× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00431 ± 6.02771e-05 (W 6.59545e-05) | 0.011169 ± 0.000291377 (W 0.000531933) | 0.00482 ± 8.7178e-05 (W 9.6339e-05) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00672 ± 0.000115902 (W 0.000203858) | 0.015059 ± 0.000184481 (W 0.00078257) | 0.00878 ± 7.9689e-05 (W 0.000205378) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01545 ± 0.000485627 (W 0.000356069) | 0.021319 ± 0.000368538 (W 0.000478965) | 0.01606 ± 0.000453689 (W 0.000286542) | 🔵 colmat 1.38× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.029779 ± 0.000105987 (W 9.00566e-05) | 0.349919 ± 0.0174443 (W 0.00657708) | 0.031519 ± 0.00149687 (W 0.00376975) | 🔵 colmat 11.75× faster than `faer` | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.088347 ± 0.000148436 (W 0.000431045) | 0.490205 ± 0.000926625 (W 0.0129478) | 0.088277 ± 0.000513258 (W 0.00130065) | 🔵 colmat 5.55× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.485494 ± 0.00434435 (W 0.00336755) | 0.796916 ± 0.0259256 (W 0.0360919) | 0.432477 ± 0.00614219 (W 0.00456141) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.19338 ± 0.00794274 (W 0.0515439) | 1.93901 ± 0.01208 (W 0.0546467) | 0.805094 ± 0.0716552 (W 0.00195912) | 🔵 colmat 1.62× faster than `faer` | 🔴 colmat 1.48× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037059 ± 0.000585019 (W 0.000621967) | 0.210033 ± 0.00105945 (W 0.00115321) | 0.053168 ± 0.00215698 (W 0.00115316) | 🔵 colmat 5.67× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.071388 ± 0.000199141 (W 0.00124807) | 0.150025 ± 0.000377664 (W 0.00998069) | 0.073038 ± 0.00050548 (W 0.00131674) | 🔵 colmat 2.10× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.037499 ± 0.000355106 (W 0.000779394) | 0.158965 ± 0.00187561 (W 0.00306664) | 0.035359 ± 0.000191364 (W 0.000355596) | 🔵 colmat 4.24× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.034819 ± 0.000450777 (W 0.000746204) | 0.049499 ± 0.00150696 (W 0.00108138) | 0.041419 ± 0.000442267 (W 0.000629394) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001 ± 5.1316e-05 (W 3.71484e-05) | 0.00515 ± 0.000236432 (W 0.000621757) | 0.00087 ± 1.52753e-05 (W 3.45138e-05) | 🔵 colmat 5.15× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00346 ± 7.57188e-05 (W 9.62808e-05) | 0.006279 ± 0.000289477 (W 0.000413849) | 0.00306 ± 3.60555e-05 (W 8.08084e-05) | 🔵 colmat 1.81× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0044 ± 7.81025e-05 (W 8.3715e-05) | 0.01118 ± 0.000805519 (W 0.00117778) | 0.00482 ± 4.3589e-05 (W 6.05822e-05) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006259 ± 0.000121327 (W 9.69907e-05) | 0.015129 ± 0.00051265 (W 0.00063527) | 0.00891 ± 0.00031225 (W 0.000311307) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.014299 ± 0.000343046 (W 0.000187113) | 0.021639 ± 0.000225382 (W 0.000514423) | 0.015969 ± 0.000209046 (W 0.000396683) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.03031 ± 0.000336165 (W 9.09395e-05) | 0.345249 ± 0.00504278 (W 0.0080871) | 0.032109 ± 0.00124444 (W 0.000470393) | 🔵 colmat 11.39× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.085607 ± 0.00109185 (W 0.000375453) | 0.487675 ± 0.00185847 (W 0.00328907) | 0.088907 ± 0.00153865 (W 0.00108326) | 🔵 colmat 5.70× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.483804 ± 0.00220845 (W 0.00361786) | 0.793625 ± 0.0472175 (W 0.0783282) | 0.368218 ± 0.00533456 (W 0.00403789) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.18364 ± 0.00467868 (W 0.0197567) | 1.92787 ± 0.0107613 (W 0.0638128) | 0.799096 ± 0.0542616 (W 0.00215732) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.48× slower than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.028189 ± 0.000173877 (W 0.000304253) | 0.080767 ± 0.000503061 (W 0.00142445) | 0.032379 ± 0.000224796 (W 0.000477705) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.075137 ± 0.000458825 (W 0.00117019) | 0.196554 ± 0.00254936 (W 0.00943473) | 0.116956 ± 0.000467365 (W 0.000883875) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.035179 ± 0.000127738 (W 0.00236515) | 0.048399 ± 0.000932645 (W 0.00128833) | 0.040969 ± 0.000105453 (W 0.00102833) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037739 ± 0.000248462 (W 0.00345526) | 0.160006 ± 0.00206223 (W 0.017223) | 0.035199 ± 0.000300389 (W 0.000522465) | 🔵 colmat 4.24× faster than `faer` | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00304 ± 4.93288e-05 (W 4.74679e-05) | 0.00327 ± 6.08276e-06 (W 2.29826e-05) | 0.0026 ± 5.2915e-05 (W 8.10074e-05) | 🔵 colmat 1.08× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00459 ± 8.32666e-05 (W 4.72356e-05) | 0.01219 ± 0.000637268 (W 0.000401055) | 0.00564 ± 2.64575e-05 (W 0.000209421) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00864 ± 0.0001367 (W 0.000185877) | 0.017859 ± 0.00049962 (W 0.0005475) | 0.0113 ± 0.00095828 (W 0.00114105) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` (marginal: spread 0.68 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.015859 ± 5.04017e-05 (W 0.000160038) | 0.02182 ± 1.47309e-05 (W 0.000376942) | 0.020709 ± 0.000351862 (W 0.000642794) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044368 ± 5.32948e-05 (W 0.000265649) | 0.058708 ± 0.000359212 (W 0.000587834) | 0.053348 ± 0.000502394 (W 0.000526165) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.099657 ± 0.000581034 (W 0.000283778) | 0.404458 ± 0.00222344 (W 0.00453138) | 0.148296 ± 0.000816476 (W 0.00112867) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.568022 ± 0.000797001 (W 0.00204215) | 0.92511 ± 0.0694957 (W 0.0153074) | 0.392208 ± 0.00796265 (W 0.00170279) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 1.08858 ± 0.0016723 (W 0.00464965) | 1.35843 ± 0.123324 (W 0.0871555) | 1.09612 ± 0.00464067 (W 0.00797348) | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.81 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.15619 ± 0.0212916 (W 0.0427889) | 3.21135 ± 0.0259741 (W 0.0518509) | 3.37869 ± 0.00531091 (W 0.00915078) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.110497 ± 0.000299595 (W 0.00049092) | 0.316351 ± 0.00560521 (W 0.0036108) | 0.147396 ± 0.00439289 (W 0.00219051) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.138805 ± 0.00101793 (W 0.00283657) | 0.269642 ± 0.00188429 (W 0.00262977) | 0.139665 ± 0.00116225 (W 0.00210336) | 🔵 colmat 1.94× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.097337 ± 0.000134536 (W 0.000294483) | 0.254131 ± 0.00530144 (W 0.00458065) | 0.104327 ± 0.000684203 (W 0.0010691) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099887 ± 0.000903715 (W 0.00133539) | 0.116956 ± 0.00107328 (W 0.00131122) | 0.126186 ± 0.00090813 (W 0.000638592) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00306 ± 4e-05 (W 6.42651e-05) | 0.00326 ± 1.52753e-05 (W 2.04939e-05) | 0.00256 ± 8.88819e-05 (W 7.95613e-05) | 🔵 colmat 1.07× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00457 ± 0.000115036 (W 0.000130856) | 0.012589 ± 0.000255969 (W 0.000546804) | 0.00556 ± 5e-05 (W 8.11246e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00832 ± 0.000112947 (W 0.000214523) | 0.018239 ± 0.00060781 (W 0.00119714) | 0.01157 ± 0.000272556 (W 0.000267693) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01579 ± 8.93141e-05 (W 0.000150643) | 0.021859 ± 7.50555e-05 (W 0.000424223) | 0.01907 ± 0.00071121 (W 0.000308688) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043139 ± 0.000107643 (W 0.000265342) | 0.058778 ± 0.000884888 (W 0.000450241) | 0.053368 ± 0.000375234 (W 0.000382714) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.098897 ± 0.000753996 (W 0.00124846) | 0.401697 ± 0.00238642 (W 0.00952426) | 0.135995 ± 0.00374018 (W 0.000664695) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.568942 ± 0.000333217 (W 0.00465663) | 0.93705 ± 0.01016 (W 0.00602962) | 0.368269 ± 0.00497965 (W 0.00183457) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.54× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.08518 ± 0.00232081 (W 0.00716865) | 1.2872 ± 0.152218 (W 0.130441) | 0.984879 ± 0.00383536 (W 0.00218997) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.14992 ± 0.0288541 (W 0.0652196) | 3.12849 ± 0.0181031 (W 0.0401002) | 3.39493 ± 0.0131165 (W 0.0038568) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.100986 ± 0.000533789 (W 0.000553148) | 1.98423 ± 0.0070248 (W 0.0930514) | 0.122916 ± 0.0022643 (W 0.00129285) | 🔵 colmat 19.65× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.150395 ± 0.0020763 (W 0.00217635) | 0.32914 ± 0.00708446 (W 0.0113917) | 0.284031 ± 0.00689993 (W 0.00807709) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.100207 ± 7.54983e-05 (W 0.0013014) | 0.117036 ± 0.00104242 (W 0.00110312) | 0.109446 ± 0.0011465 (W 0.000526092) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097887 ± 0.000121655 (W 0.000966876) | 0.258922 ± 0.0011773 (W 0.0117689) | 0.100206 ± 0.000568736 (W 0.00105286) | 🔵 colmat 2.65× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 2.3094e-05 (W 2.60768e-05) | 0.00518 ± 0.000168226 (W 0.000682524) | 0.00567 ± 5.50757e-05 (W 0.00026249) | 🔵 colmat 8.22× faster than `faer` | 🔵 colmat 9.00× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00317 ± 8.18535e-05 (W 8.06424e-05) | 0.00542 ± 0.000151438 (W 0.000390677) | 0.00586 ± 0.000130512 (W 0.000440949) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00408 ± 8.18535e-05 (W 0.000134796) | 0.0073 ± 0.0534182 (W 0.000675919) | 0.00683 ± 0.000150766 (W 0.000252385) | · | 🔵 colmat 1.67× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.004879 ± 7.54343e-05 (W 0.000106504) | 0.01032 ± 0.000265419 (W 0.000568122) | 0.008549 ± 0.000438999 (W 0.000382994) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00862 ± 0.000200517 (W 0.000147744) | 0.020169 ± 0.000524325 (W 0.000616189) | 0.01236 ± 0.000338674 (W 0.000476115) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01757 ± 0.000347937 (W 0.000179241) | 0.395508 ± 0.00290459 (W 0.00697712) | 0.01789 ± 0.00049673 (W 0.000370229) | 🔵 colmat 22.51× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045168 ± 5.16753e-05 (W 0.000186918) | 0.643281 ± 0.00396382 (W 0.00460316) | 0.056748 ± 0.000621798 (W 0.000471566) | 🔵 colmat 14.24× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.105736 ± 0.000948701 (W 0.000352947) | 0.804982 ± 0.140493 (W 0.167079) | 0.141736 ± 0.00445516 (W 0.00168378) | 🔵 colmat 7.61× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.679617 ± 0.00406435 (W 0.0996254) | 1.15055 ± 0.00281106 (W 0.00504841) | 0.445106 ± 0.00689652 (W 0.00243464) | 🔵 colmat 1.69× faster than `faer` | 🔴 colmat 1.53× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031619 ± 0.000240624 (W 0.00033538) | 0.200163 ± 0.00131883 (W 0.00170232) | 0.068287 ± 0.00518894 (W 0.000555994) | 🔵 colmat 6.33× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.053078 ± 0.000131149 (W 0.000217024) | 0.084637 ± 0.000996109 (W 0.00362938) | 0.050118 ± 0.000504777 (W 0.0006828) | 🔵 colmat 1.59× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.01845 ± 0.000166694 (W 0.000599416) | 0.083638 ± 0.00027978 (W 0.0014438) | 0.01988 ± 0.000372143 (W 0.000427738) | 🔵 colmat 4.53× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02257 ± 0.00018393 (W 0.000336377) | 0.026369 ± 0.000820183 (W 0.000600592) | 0.024569 ± 0.000359212 (W 0.000319279) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.52753e-05 (W 2.07364e-05) | 0.00494 ± 0.000351331 (W 0.000424658) | 0.005619 ± 0.000167572 (W 0.000387126) | 🔵 colmat 7.97× faster than `faer` | 🔵 colmat 9.06× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0033 ± 0.000100167 (W 6.37966e-05) | 0.005389 ± 0.00031423 (W 0.000418366) | 0.0056 ± 0.000144627 (W 0.000239005) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00392 ± 4.50925e-05 (W 0.000100648) | 0.007259 ± 0.000251337 (W 0.000808656) | 0.007019 ± 0.00026266 (W 0.000289738) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00494 ± 6.35085e-05 (W 6.79794e-05) | 0.0108 ± 0.000660404 (W 0.000645574) | 0.00812 ± 0.000410163 (W 0.000431467) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00848 ± 7e-05 (W 0.000208787) | 0.020429 ± 0.000690461 (W 0.000558416) | 0.012119 ± 0.00016328 (W 0.000257257) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01646 ± 6.55769e-05 (W 0.000174265) | 0.395017 ± 0.00264682 (W 0.0137212) | 0.0179 ± 0.000331029 (W 0.000353685) | 🔵 colmat 24.00× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044249 ± 0.000260225 (W 0.000381533) | 0.64377 ± 0.00344158 (W 0.0164077) | 0.056148 ± 0.000386566 (W 0.000495348) | 🔵 colmat 14.55× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.103986 ± 0.00117821 (W 0.000361329) | 0.773963 ± 0.0331245 (W 0.164603) | 0.128576 ± 0.0033285 (W 0.00164126) | 🔵 colmat 7.44× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.677738 ± 0.00347308 (W 0.010902) | 1.15707 ± 0.00408829 (W 0.00677559) | 0.444964 ± 0.00153921 (W 0.00205815) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.52× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.026539 ± 0.00018393 (W 0.000355894) | 0.477085 ± 0.0100325 (W 0.026131) | 0.037539 ± 5.08626e-05 (W 0.000267231) | 🔵 colmat 17.98× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.051818 ± 0.00270512 (W 0.000399292) | 0.069118 ± 0.00212671 (W 0.0046473) | 0.056939 ± 0.000330485 (W 0.000604502) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.95 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.022969 ± 0.000356694 (W 0.000336827) | 0.026679 ± 0.0261218 (W 0.000739953) | 0.024279 ± 0.000195116 (W 0.000272819) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.018589 ± 0.000159813 (W 0.000472796) | 0.083318 ± 0.00109876 (W 0.00166153) | 0.020099 ± 0.000165025 (W 0.000203173) | 🔵 colmat 4.48× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00311 ± 7.60723e-05 (W 6.52472e-05) | 0.00503 ± 0.00014 (W 0.000424761) | 0.00243 ± 6.80686e-05 (W 9.0737e-05) | 🔵 colmat 1.62× faster than `faer` | 🔴 colmat 1.28× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00387 ± 0.000122517 (W 9.87735e-05) | 0.00908 ± 0.000198184 (W 0.000491216) | 0.00371 ± 0.000115036 (W 0.000118786) | 🔵 colmat 2.35× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005509 ± 0.000216288 (W 0.000102324) | 0.017439 ± 0.0756583 (W 0.000469916) | 0.00822 ± 0.000132035 (W 0.000261619) | · | 🔵 colmat 1.49× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00988 ± 0.000277885 (W 0.000320467) | 0.02183 ± 0.000210943 (W 0.000493664) | 0.012559 ± 5.52298e-05 (W 0.000328022) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023769 ± 0.000125033 (W 0.000142934) | 0.030569 ± 0.000265016 (W 0.000512025) | 0.025379 ± 7.45453e-05 (W 0.000455287) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.051838 ± 0.000217387 (W 0.000290076) | 0.351789 ± 0.00967363 (W 0.00437009) | 0.054199 ± 0.000300312 (W 0.000545509) | 🔵 colmat 6.79× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.161474 ± 0.000422252 (W 0.00133797) | 0.551493 ± 0.000555771 (W 0.0115234) | 0.163685 ± 0.00249794 (W 0.00102867) | 🔵 colmat 3.42× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.670449 ± 0.00159194 (W 0.00590659) | 0.966129 ± 0.0332152 (W 0.0530867) | 0.992738 ± 0.00336148 (W 0.00570403) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.86204 ± 0.00390659 (W 0.0131198) | 2.51261 ± 0.0286727 (W 0.00887327) | 1.45171 ± 0.0384684 (W 0.0630542) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.28× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064418 ± 0.000646452 (W 0.000589975) | 0.30741 ± 0.000860484 (W 0.00322087) | 0.068948 ± 0.00141137 (W 0.00131469) | 🔵 colmat 4.77× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.071358 ± 0.00019975 (W 0.00175634) | 0.153235 ± 0.000158935 (W 0.00247915) | 0.101106 ± 0.00128526 (W 0.00239873) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.052498 ± 0.000200517 (W 0.000298334) | 0.175935 ± 0.000655828 (W 0.0181559) | 0.052239 ± 0.000348167 (W 0.000297108) | 🔵 colmat 3.35× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053088 ± 0.000823671 (W 0.000228561) | 0.063308 ± 0.0020349 (W 0.00135981) | 0.060308 ± 0.000367741 (W 0.000392263) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00273 ± 6.65833e-05 (W 8.87592e-05) | 0.00494 ± 0.00024173 (W 0.000584483) | 0.00244 ± 6.65833e-05 (W 7.23187e-05) | 🔵 colmat 1.81× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00385 ± 6.55744e-05 (W 6.97008e-05) | 0.009539 ± 3.55012e-05 (W 0.000384986) | 0.00373 ± 1.1547e-05 (W 7.69168e-05) | 🔵 colmat 2.48× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00549 ± 6.28517e-05 (W 0.000109946) | 0.017379 ± 0.000283032 (W 0.000857349) | 0.0078 ± 0.000228649 (W 0.000147723) | 🔵 colmat 3.17× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00981 ± 0.000172434 (W 0.000220715) | 0.02146 ± 0.000355472 (W 0.000481796) | 0.012309 ± 0.000163586 (W 0.000437241) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023199 ± 0.00020664 (W 0.000187228) | 0.030739 ± 0.000142945 (W 0.000372062) | 0.025589 ± 0.000297041 (W 0.000465865) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.051629 ± 0.000395003 (W 0.000198437) | 0.352779 ± 0.00215924 (W 0.00497045) | 0.054508 ± 0.000503975 (W 0.000443757) | 🔵 colmat 6.83× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.157045 ± 0.000205508 (W 0.0011563) | 0.552871 ± 0.00225181 (W 0.00395653) | 0.158595 ± 0.00107598 (W 0.00175449) | 🔵 colmat 3.52× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.666369 ± 0.000921539 (W 0.0035173) | 0.964941 ± 0.025403 (W 0.0260549) | 0.894731 ± 0.0124707 (W 0.00481247) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.85359 ± 0.0065872 (W 0.00476224) | 2.50641 ± 0.00498638 (W 0.0128915) | 1.44525 ± 0.00533551 (W 0.0282384) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.28× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.058738 ± 0.000471204 (W 0.00147969) | 0.992779 ± 0.0540857 (W 0.0587844) | 0.052739 ± 0.000361216 (W 0.00127761) | 🔵 colmat 16.90× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.073478 ± 0.000789988 (W 0.00116701) | 0.189894 ± 0.00176299 (W 0.0130648) | 0.144355 ± 0.00265064 (W 0.00776888) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.051448 ± 0.00029023 (W 0.000385391) | 0.063588 ± 0.00152 (W 0.00153576) | 0.059579 ± 0.000950411 (W 0.00026312) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052309 ± 0.000151163 (W 0.000221574) | 0.177404 ± 0.000706463 (W 0.0132496) | 0.052228 ± 0.000411461 (W 0.000404104) | 🔵 colmat 3.39× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.237303 ± 0.000655057 (W 0.00319512) | 0.712818 ± 0.0102315 (W 0.0123689) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.238712 ± 0.00408187 (W 0.00190271) | 0.351829 ± 0.00484962 (W 0.00605369) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.21621 ± 0.0114873 (W 0.0103861) | 22.8653 ± 0.236035 (W 0.429547) | - | 🔵 colmat 10.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.30201 ± 0.0645895 (W 0.011543) | 8.65507 ± 0.0304147 (W 0.196145) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.18698 ± 0.0294003 (W 0.011463) | 12.7445 ± 0.324064 (W 0.170171) | - | 🔵 colmat 10.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.05129 ± 0.236098 (W 0.262992) | 7.87838 ± 0.205763 (W 0.382738) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.074817 ± 0.000323167 (W 0.00116337) | 0.448336 ± 0.00466706 (W 0.0117508) | - | 🔵 colmat 5.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.124206 ± 0.000210191 (W 0.000946663) | 0.279921 ± 0.00541666 (W 0.00640292) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.561493 ± 0.00374921 (W 0.0047478) | 0.803294 ± 0.00278546 (W 0.00243643) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.534523 ± 0.00681452 (W 0.00372328) | 0.544403 ± 0.00131943 (W 0.00297299) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.39984 ± 0.235771 (W 0.0955871) | 28.7303 ± 0.113067 (W 1.17726) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 7.47015 ± 0.34118 (W 0.108896) | 11.5484 ± 0.147424 (W 0.123867) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.15322 ± 0.251649 (W 0.0520776) | 7.65788 ± 0.763528 (W 0.106587) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.21245 ± 0.0455428 (W 0.0623345) | 25.3896 ± 1.40813 (W 0.923725) | - | 🔵 colmat 4.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.419816 ± 0.00567876 (W 0.00511617) | 0.511043 ± 0.00127996 (W 0.00173074) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.425906 ± 0.0102888 (W 0.00335104) | 0.834483 ± 0.0074345 (W 0.00171574) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.499955 ± 0.00167395 (W 0.00218344) | 2.88834 ± 0.0783058 (W 0.0725204) | - | 🔵 colmat 5.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 6.01242 ± 0.0171051 (W 0.0155355) | 55.78 ± 1.00197 (W 2.08112) | - | 🔵 colmat 9.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.68841 ± 0.0824365 (W 0.0201679) | 7.5584 ± 0.42008 (W 0.390313) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.369329 ± 0.00353944 (W 0.0029716) | 0.680339 ± 0.00285638 (W 0.0125414) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.613541 ± 0.00913572 (W 0.0120245) | 3.2795 ± 0.179933 (W 0.738244) | - | 🔵 colmat 5.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.741717 ± 0.00183567 (W 0.00363471) | 1.3665 ± 0.106277 (W 0.0242632) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 8.35614 ± 0.0710037 (W 0.0621239) | 61.5455 ± 1.57213 (W 1.4238) | - | 🔵 colmat 7.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 12.6914 ± 0.0554441 (W 0.0432025) | 26.0227 ± 0.18867 (W 0.396757) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.91532 ± 0.389476 (W 0.0287176) | 8.16358 ± 0.222507 (W 0.74872) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.08809 ± 0.0278239 (W 0.173609) | 11.6426 ± 0.333612 (W 0.433251) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.389148 ± 0.00225578 (W 0.0034527) | 0.711247 ± 0.0170713 (W 0.0120115) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.210484 ± 0.00640065 (W 0.00234773) | 0.616611 ± 0.0078915 (W 0.0127374) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.670249 ± 0.00345024 (W 0.00197211) | 1.61411 ± 0.0129472 (W 0.0796438) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.668189 ± 0.0036506 (W 0.00249289) | 1.60599 ± 0.0245306 (W 0.0145969) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.0334 ± 0.040569 (W 0.330781) | 27.7091 ± 0.0505327 (W 1.92357) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.1473 ± 0.0828368 (W 0.600814) | 27.671 ± 0.146363 (W 0.227376) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.914 ± 0.03652 (W 0.020497) | 24.0996 ± 1.08415 (W 1.70554) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.9323 ± 0.110198 (W 0.0133685) | 23.8976 ± 0.325161 (W 2.17646) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.635699 ± 0.00291498 (W 0.00265987) | 1.58862 ± 0.0180901 (W 0.0126043) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.642259 ± 0.00273082 (W 0.0022623) | 1.60514 ± 0.0569054 (W 0.0235275) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.97035 ± 0.00604229 (W 0.00290108) | 2.04244 ± 0.00989374 (W 0.0127448) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.994509 ± 0.00333972 (W 0.00239285) | 2.05701 ± 0.0178537 (W 0.0077253) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 17.9042 ± 0.0403057 (W 0.0779792) | 37.7693 ± 1.23873 (W 1.13507) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 18.0144 ± 0.0146297 (W 0.143198) | 40.5758 ± 1.59147 (W 1.60877) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.15 ± 0.0974487 (W 0.0223332) | 33.9323 ± 0.265203 (W 0.582588) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.0629 ± 0.00874075 (W 0.0224665) | 34.6912 ± 2.93262 (W 2.29379) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.94126 ± 0.0243229 (W 0.00388012) | 2.04903 ± 0.0400623 (W 0.0099705) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.963389 ± 0.00363965 (W 0.0035748) | 2.04524 ± 0.127619 (W 0.0151132) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.089577 ± 0.0024768 (W 0.00320286) | 0.101667 ± 0.0026374 (W 0.00258166) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.089857 ± 0.000736573 (W 0.00473538) | 0.101987 ± 0.00281958 (W 0.00424645) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.97116 ± 0.0112455 (W 0.0147034) | 3.7352 ± 0.103053 (W 0.498419) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.96844 ± 0.00942684 (W 0.0749608) | 3.72116 ± 0.269761 (W 0.457446) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.153125 ± 0.000934712 (W 0.00147742) | 0.276571 ± 0.00362068 (W 0.00379313) | 0.127116 ± 0.00115235 (W 0.0012812) | 🔵 colmat 1.81× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.191854 ± 0.000443385 (W 0.00178551) | 0.33043 ± 0.00360651 (W 0.00572108) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.77703 ± 0.00785728 (W 0.00852278) | 4.05992 ± 0.0136769 (W 0.0489076) | 4.97456 ± 0.128115 (W 0.0959935) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.87755 ± 0.141392 (W 0.031515) | 5.04464 ± 0.136163 (W 0.0431798) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.675459 ± 0.00184301 (W 0.00281267) | 1.72985 ± 0.0611702 (W 0.12068) | 1.05586 ± 0.00068187 (W 0.00701073) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.12438 ± 0.0146298 (W 0.00824683) | 2.62869 ± 0.0938723 (W 0.0741761) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.047698 ± 0.000299934 (W 0.00062763) | 0.102747 ± 0.0035135 (W 0.00698149) | 0.063538 ± 0.00242803 (W 0.00233117) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.088297 ± 0.00140929 (W 0.00144264) | 0.144885 ± 0.0044592 (W 0.00907874) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.464845 ± 0.00621924 (W 0.00367672) | 0.529903 ± 0.00815938 (W 0.00136371) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.528624 ± 0.00343007 (W 0.00351405) | 0.489235 ± 0.0016856 (W 0.00344472) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.21781 ± 0.175666 (W 0.545032) | 7.5957 ± 0.169911 (W 0.080279) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.85581 ± 0.0266488 (W 0.0471993) | 8.09824 ± 0.0842884 (W 0.0247758) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.93474 ± 0.0459994 (W 0.00894813) | 19.3117 ± 0.148358 (W 0.527684) | - | 🔵 colmat 4.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.2671 ± 0.0139258 (W 0.062215) | 18.3971 ± 0.117558 (W 1.26794) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.363198 ± 0.00433966 (W 0.00462639) | 0.733046 ± 0.00376358 (W 0.00406051) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.389517 ± 0.00289063 (W 0.00485254) | 0.690638 ± 0.00230101 (W 0.00251103) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.390848 ± 0.00770608 (W 0.00488612) | 1.1179 ± 0.00230475 (W 0.00866839) | 0.406707 ± 0.00365779 (W 0.00417766) | 🔵 colmat 2.86× faster than `faer` | · |  |
| `qr_factor/4096x256/b1` | 5.30232 ± 0.00775241 (W 0.0132168) | 15.2174 ± 0.256673 (W 1.05288) | 3.6686 ± 0.0105616 (W 0.0121781) | 🔵 colmat 2.87× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.53774 ± 0.0398418 (W 0.0381063) | 4.64162 ± 0.0627739 (W 0.091132) | 10.7499 ± 0.0481332 (W 0.0710446) | 🔵 colmat 3.02× faster than `faer` | 🔵 colmat 6.99× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.109066 ± 0.00247367 (W 0.000838426) | 0.411717 ± 0.00751396 (W 0.0116649) | 0.673119 ± 0.00582333 (W 0.00512109) | 🔵 colmat 3.77× faster than `faer` | 🔵 colmat 6.17× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.454945 ± 0.00643883 (W 0.00220905) | 1.25497 ± 0.00287166 (W 0.0138268) | 0.750276 ± 0.0065208 (W 0.0124577) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.694788 ± 0.00503366 (W 0.00331034) | 1.37342 ± 0.00836369 (W 0.0118456) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.7931 ± 0.0209817 (W 0.00653188) | 20.8914 ± 0.340163 (W 0.273843) | 16.1593 ± 0.678787 (W 0.699258) | 🔵 colmat 3.08× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 11.2371 ± 0.114026 (W 0.0344181) | 24.8497 ± 1.95403 (W 0.437702) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.65513 ± 0.0958697 (W 0.0365622) | 5.28347 ± 0.297119 (W 0.122492) | 12.8851 ± 0.0972632 (W 0.0292029) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 7.78× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 2.40226 ± 0.0280901 (W 0.00836294) | 6.08501 ± 0.133689 (W 0.134756) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.124056 ± 0.000265769 (W 0.0010207) | 0.435996 ± 0.119976 (W 0.00924863) | 0.778876 ± 0.00532687 (W 0.00859191) | 🔵 colmat 3.51× faster than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 6.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.174234 ± 0.00718306 (W 0.00202237) | 0.487205 ± 0.00631245 (W 0.0113362) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.63727 ± 0.00897804 (W 0.00243518) | 1.57423 ± 0.0199336 (W 0.0125713) | 0.652869 ± 0.00174034 (W 0.00242071) | 🔵 colmat 2.47× faster than `faer` | · |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.63846 ± 0.00350047 (W 0.00204638) | 1.59185 ± 0.00541291 (W 0.0115894) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.9763 ± 0.19433 (W 0.359813) | 23.8 ± 0.101995 (W 1.17722) | 9.92553 ± 0.0975079 (W 0.0230308) | 🔵 colmat 2.17× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.8845 ± 0.0670413 (W 0.019243) | 23.8506 ± 0.227452 (W 0.340271) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.9857 ± 0.17941 (W 0.342202) | 27.8197 ± 0.130444 (W 0.432495) | 40.8963 ± 0.168227 (W 0.377692) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.9919 ± 1.70959 (W 0.29933) | 27.8815 ± 0.23082 (W 0.210826) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.663349 ± 0.00137092 (W 0.00266212) | 1.60244 ± 0.00397884 (W 0.00902459) | 1.36794 ± 0.00389847 (W 0.00632946) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.667368 ± 0.00307468 (W 0.00321649) | 1.60804 ± 0.00450314 (W 0.0111547) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.94343 ± 0.0045866 (W 0.00429291) | 2.03242 ± 0.00990537 (W 0.0075931) | 1.67843 ± 0.0115383 (W 0.00815569) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.96435 ± 0.0052177 (W 0.00247913) | 2.07055 ± 0.0063435 (W 0.0298189) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 14.9523 ± 0.128572 (W 0.0691747) | 34.2284 ± 0.0428154 (W 1.90978) | 25.0569 ± 0.0287247 (W 1.21604) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.0872 ± 0.0940356 (W 0.92189) | 34.1574 ± 0.281359 (W 2.26852) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 17.9559 ± 1.39379 (W 0.0314465) | 37.3898 ± 0.517289 (W 1.4954) | 82.924 ± 0.627093 (W 1.00626) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 4.62× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 17.9085 ± 0.0424181 (W 1.4557) | 37.8927 ± 0.442389 (W 0.976024) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.969959 ± 0.0157809 (W 0.00469215) | 2.08619 ± 0.0387835 (W 0.00717061) | 3.21569 ± 0.0314289 (W 0.0365235) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.985569 ± 0.0102062 (W 0.00233413) | 2.06959 ± 0.0131412 (W 0.0130074) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.066708 ± 0.001907 (W 0.00102961) | 0.112157 ± 0.00165827 (W 0.0750514) | 0.360908 ± 0.00506759 (W 0.00455251) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 5.41× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.064207 ± 0.000932593 (W 0.000814353) | 0.107477 ± 0.00364382 (W 0.00404954) | 0.345789 ± 0.00318783 (W 0.00482505) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 5.39× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.25794 ± 0.0871826 (W 0.217068) | 3.64679 ± 0.13005 (W 0.42205) | 4.04447 ± 0.0125603 (W 0.0204471) | 🔴 colmat 1.17× slower than `faer` (marginal: spread 0.69 of the difference) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.03925 ± 0.176971 (W 0.2028) | 3.64606 ± 0.127748 (W 0.300891) | 12.0935 ± 1.11057 (W 0.730322) | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.78 of the difference) | 🔵 colmat 2.99× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.488975 ± 0.00761687 (W 0.00522211) | 0.971829 ± 0.0382824 (W 0.0166316) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.462016 ± 0.00168106 (W 0.0019708) | 0.565951 ± 0.00213752 (W 0.003548) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.36735 ± 12.5036 (W 0.0405311) | 41.2401 ± 0.131655 (W 0.261385) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 8.5253 ± 8.00011 (W 0.100028) | 16.8385 ± 0.0432186 (W 0.0941326) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.51489 ± 0.11021 (W 0.037055) | 13.844 ± 0.257883 (W 0.242748) | - | 🔵 colmat 5.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.29509 ± 0.0938481 (W 0.252138) | 9.08049 ± 16.2491 (W 0.393862) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.151365 ± 0.00199063 (W 0.00271003) | 0.467855 ± 0.00239342 (W 0.0123222) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.205383 ± 0.00053913 (W 0.00203081) | 0.30543 ± 0.0245151 (W 0.00498526) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.770726 ± 0.00416451 (W 0.0041802) | 1.8608 ± 0.0295792 (W 0.017342) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.737858 ± 0.0158724 (W 0.00530072) | 1.18661 ± 0.00541604 (W 0.0020492) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.6954 ± 0.0340901 (W 0.474227) | 47.2786 ± 0.243145 (W 1.1654) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.1098 ± 0.590016 (W 0.223905) | 20.3778 ± 0.396991 (W 1.19699) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.74689 ± 0.290095 (W 1.33458) | 11.1251 ± 0.368451 (W 0.844365) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.6985 ± 0.175861 (W 0.0741243) | 37.8836 ± 51.1541 (W 0.878428) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.563856 ± 0.0149446 (W 0.00471196) | 1.07279 ± 0.0057624 (W 0.00652241) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.556703 ± 0.00180476 (W 0.00314591) | 1.63397 ± 1.20357 (W 0.0117334) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.839914 ± 0.00354996 (W 0.00362301) | 3.2645 ± 0.141392 (W 0.0753088) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 12.6412 ± 0.00824765 (W 0.0177794) | 85.993 ± 0.829719 (W 1.57731) | - | 🔵 colmat 6.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.8329 ± 0.196008 (W 0.030375) | 10.5343 ± 0.0280359 (W 0.144706) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.427326 ± 0.00200831 (W 0.00258313) | 0.757606 ± 0.018301 (W 0.0923408) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.986618 ± 0.00119161 (W 0.00281262) | 3.31187 ± 0.0264104 (W 0.0432857) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.36658 ± 0.00305892 (W 0.00545789) | 1.94996 ± 0.0395051 (W 0.426321) | - | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 18.302 ± 0.404223 (W 0.0775462) | 99.1151 ± 0.548288 (W 1.79608) | - | 🔵 colmat 5.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 29.7767 ± 0.36981 (W 0.157043) | 47.5996 ± 4.90209 (W 1.72348) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.92991 ± 0.0999273 (W 0.029556) | 11.419 ± 0.313123 (W 0.919561) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 7.18142 ± 0.0667438 (W 0.041839) | 17.5236 ± 8.19935 (W 1.47919) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.453666 ± 0.00481352 (W 0.0025419) | 0.814635 ± 0.0263592 (W 0.0109712) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.387968 ± 0.0106994 (W 0.00232288) | 0.783666 ± 0.0137873 (W 0.0265482) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.13894 ± 0.00434388 (W 0.00452363) | 2.0548 ± 0.0670999 (W 0.0151735) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.13597 ± 0.00121195 (W 0.00328319) | 2.02446 ± 0.0194233 (W 0.0170023) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.3785 ± 0.0770005 (W 0.418164) | 47.3247 ± 0.863749 (W 1.6721) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 27.4472 ± 0.1746 (W 1.21914) | 47.0313 ± 2.94659 (W 0.803015) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 20.4581 ± 0.0925291 (W 0.611503) | 40.9136 ± 0.199818 (W 1.65778) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 20.2749 ± 0.355541 (W 0.202005) | 41.397 ± 0.320244 (W 1.56204) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.14536 ± 0.00254451 (W 0.00475072) | 2.02773 ± 0.0363942 (W 0.0188904) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.14741 ± 0.0119361 (W 0.081514) | 2.02246 ± 0.0399775 (W 0.0162763) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.55584 ± 0.00924681 (W 0.0055688) | 2.86534 ± 0.0226706 (W 0.0284893) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.56635 ± 0.0766894 (W 0.00529318) | 2.8815 ± 0.0511778 (W 0.0291762) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 36.1582 ± 0.0882916 (W 0.591305) | 65.354 ± 7.94793 (W 1.69022) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 36.3583 ± 0.186147 (W 0.851075) | 67.0599 ± 0.678424 (W 3.64196) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 29.912 ± 0.151643 (W 1.1813) | 60.5418 ± 0.416963 (W 1.45002) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 30.0763 ± 0.0930338 (W 1.17271) | 60.6172 ± 1.57472 (W 1.94643) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.59948 ± 0.010164 (W 0.00686647) | 2.95251 ± 0.0997024 (W 0.0662535) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.60313 ± 0.0236135 (W 0.00674684) | 2.99139 ± 0.238961 (W 0.03203) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.145725 ± 0.002974 (W 0.00295513) | 0.200433 ± 0.00449485 (W 0.00956744) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.147286 ± 0.000600528 (W 0.00143455) | 0.206523 ± 0.00881755 (W 0.00711282) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 5.58257 ± 0.0779591 (W 0.172716) | 5.66109 ± 0.210515 (W 0.474764) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 5.4897 ± 0.093845 (W 0.693354) | 5.75663 ± 0.141704 (W 0.193755) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.381908 ± 0.0071236 (W 0.00397294) | 0.456616 ± 0.00321629 (W 0.00517548) | 0.549272 ± 0.0950263 (W 0.0219039) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` (marginal: spread 1.00 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.439106 ± 0.00166792 (W 0.00316809) | 0.535923 ± 0.00302471 (W 0.00602953) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.27536 ± 0.395057 (W 0.0207735) | 7.7797 ± 0.104532 (W 0.0503408) | 5.62731 ± 0.0849636 (W 0.02626) | 🔵 colmat 1.47× faster than `faer` | · | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 7.10925 ± 0.0333285 (W 0.0174293) | 9.56757 ± 0.313231 (W 0.497094) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.08814 ± 0.00413109 (W 0.0188059) | 3.38471 ± 0.190391 (W 0.164587) | 5.31135 ± 0.0026086 (W 0.00386643) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.95343 ± 0.020724 (W 0.0177484) | 5.23196 ± 0.100562 (W 0.175545) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.104796 ± 0.00164869 (W 0.000883449) | 0.139427 ± 0.00667274 (W 0.00618656) | 0.128306 ± 0.000515859 (W 0.00146832) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.178675 ± 0.00395704 (W 0.00204504) | 0.231075 ± 0.00592098 (W 0.0074824) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.604021 ± 0.00324546 (W 0.00398324) | 1.10055 ± 0.00353139 (W 0.00188166) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.728827 ± 0.00584292 (W 0.0051244) | 1.09794 ± 0.00447294 (W 0.00302911) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 9.77895 ± 0.114158 (W 0.0280359) | 11.6082 ± 0.0374776 (W 0.215957) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.0341 ± 0.48941 (W 0.618431) | 13.4165 ± 0.321465 (W 0.411593) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 7.51992 ± 0.044442 (W 0.146675) | 32.1377 ± 0.218728 (W 1.40118) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.41417 ± 0.06243 (W 0.0509772) | 31.5894 ± 0.343761 (W 1.00907) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.466195 ± 0.0129182 (W 0.0026183) | 1.50028 ± 0.0311331 (W 0.00598701) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.530383 ± 0.00333521 (W 0.00242834) | 1.51681 ± 0.0071895 (W 0.00400885) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.67512 ± 0.00115 (W 0.00304209) | 1.45045 ± 0.0381923 (W 0.0276818) | 0.856472 ± 0.0141479 (W 0.00401721) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 11.4913 ± 0.0562247 (W 0.0882354) | 25.829 ± 0.413925 (W 1.04474) | 36.542 ± 0.165827 (W 0.129503) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.78013 ± 0.0605799 (W 0.0120411) | 8.67882 ± 0.430597 (W 0.979905) | 47.0396 ± 0.786261 (W 0.188983) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 12.44× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/64x1024/b1` | 0.245972 ± 0.00745732 (W 0.00194458) | 0.550923 ± 0.011953 (W 0.0513266) | 1.25239 ± 0.0105611 (W 0.00296458) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 5.09× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.805734 ± 0.00160135 (W 0.00249697) | 1.74267 ± 0.0100176 (W 0.018955) | 1.5119 ± 0.0123081 (W 0.0121603) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.31169 ± 0.00279277 (W 0.0074995) | 1.99451 ± 0.0314587 (W 0.0374233) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 16.9836 ± 0.103782 (W 0.817073) | 39.2601 ± 0.191608 (W 1.48313) | 50.7265 ± 0.922942 (W 0.63942) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 2.99× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 26.0617 ± 0.28971 (W 0.834289) | 41.9676 ± 4.62384 (W 2.08663) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.05135 ± 0.0183055 (W 0.0141643) | 9.41299 ± 0.122701 (W 0.242889) | 48.7543 ± 1.10326 (W 0.359347) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 12.03× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 5.519 ± 0.073528 (W 0.0103534) | 10.7729 ± 0.243471 (W 0.640543) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.276491 ± 0.00641726 (W 0.00221491) | 0.609151 ± 0.00285533 (W 0.0198138) | 1.51495 ± 0.416306 (W 0.00828838) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 5.48× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.362389 ± 0.0055783 (W 0.0037702) | 0.732297 ± 0.0110624 (W 0.030001) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.14801 ± 0.0111532 (W 0.0048542) | 2.10838 ± 0.263804 (W 0.091853) | 1.1858 ± 0.021048 (W 0.00386578) | 🔵 colmat 1.84× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.15318 ± 0.00815981 (W 0.00498416) | 2.02761 ± 0.0351295 (W 0.0168049) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 20.2903 ± 0.106631 (W 0.0829813) | 40.8592 ± 0.273232 (W 2.55478) | 46.2647 ± 6.20325 (W 0.53736) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 20.2295 ± 0.159429 (W 0.0736898) | 40.9636 ± 0.112379 (W 0.764259) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.3345 ± 0.193566 (W 0.131862) | 47.0974 ± 0.113145 (W 1.64493) | 123.238 ± 1.11446 (W 0.539914) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 4.51× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.3054 ± 0.0359463 (W 0.138279) | 47.4321 ± 0.274455 (W 1.03944) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.14833 ± 0.00904061 (W 0.00425519) | 2.01158 ± 0.0217286 (W 0.0124689) | 2.44707 ± 0.0327681 (W 0.00510878) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.14466 ± 0.00424057 (W 0.0021453) | 1.99686 ± 0.029009 (W 0.0957761) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.57391 ± 0.0174161 (W 0.0105355) | 2.9221 ± 0.199403 (W 0.0367915) | 2.3684 ± 0.00745091 (W 0.00685254) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.5802 ± 0.0315532 (W 0.00590768) | 3.14048 ± 0.259566 (W 0.4235) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 30.1399 ± 0.667104 (W 1.03249) | 59.9245 ± 0.729468 (W 1.2405) | 88.5836 ± 0.635979 (W 1.47495) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 29.5075 ± 0.123602 (W 0.0950557) | 60.2265 ± 1.32253 (W 4.16325) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 36.8533 ± 0.526655 (W 0.738685) | 65.7117 ± 0.562392 (W 1.28285) | 241.908 ± 1.73956 (W 1.21596) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 6.56× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 36.8465 ± 0.118487 (W 1.01285) | 67.409 ± 1.86665 (W 4.0572) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.59172 ± 0.00231507 (W 0.00383101) | 3.00131 ± 0.124404 (W 0.108025) | 4.72727 ± 0.0497626 (W 0.00870834) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.60079 ± 0.00396677 (W 0.00930344) | 2.96605 ± 0.0293001 (W 0.0230008) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.150815 ± 0.00557983 (W 0.00304713) | 0.222253 ± 0.00637571 (W 0.0101915) | 0.515314 ± 0.00413595 (W 0.0112223) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.157525 ± 0.00477704 (W 0.00240401) | 0.228633 ± 0.00702787 (W 0.00801267) | 0.635449 ± 0.0134895 (W 0.0136612) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 4.03× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 12.1761 ± 3.12853 (W 0.791444) | 6.08286 ± 0.0901531 (W 0.278258) | 6.9532 ± 0.240872 (W 0.0950174) | 🔴 colmat 2.00× slower than `faer` (marginal: spread 0.92 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 9.69633 ± 0.956121 (W 0.727557) | 5.6944 ± 0.068633 (W 0.351564) | 12.4648 ± 0.184267 (W 0.074963) | 🔴 colmat 1.70× slower than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.193204 ± 0.00119626 (W 0.00178091) | 0.627321 ± 0.0139551 (W 0.00899638) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.197563 ± 0.00118165 (W 0.00149842) | 0.258952 ± 0.00176571 (W 0.00658946) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.74871 ± 0.0256164 (W 0.0532229) | 17.0413 ± 0.21505 (W 0.619756) | - | 🔵 colmat 9.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.95574 ± 0.0344708 (W 0.0442796) | 5.31674 ± 0.039998 (W 0.0440169) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.812294 ± 0.00691086 (W 0.00954602) | 8.69247 ± 2.36484 (W 0.385681) | - | 🔵 colmat 10.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.86695 ± 0.147922 (W 0.100164) | 6.97992 ± 0.290889 (W 0.305402) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.054808 ± 0.000728583 (W 0.000844583) | 0.440066 ± 0.00833326 (W 0.0150681) | - | 🔵 colmat 8.03× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.115627 ± 0.000205013 (W 0.00101877) | 0.242242 ± 0.00402292 (W 0.0052828) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.476995 ± 0.00332907 (W 0.00332976) | 0.607011 ± 0.00396872 (W 0.00582901) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.465066 ± 0.00352131 (W 0.00368394) | 0.33665 ± 0.00237532 (W 0.00630157) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.16046 ± 0.257024 (W 0.664151) | 18.3603 ± 0.397658 (W 0.406171) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.79458 ± 0.0369257 (W 0.0455731) | 8.65977 ± 0.525118 (W 0.264828) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.99863 ± 0.0275418 (W 0.042397) | 6.12819 ± 0.121643 (W 0.0331455) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.17403 ± 0.0321479 (W 0.0366714) | 16.8438 ± 0.088721 (W 0.111967) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.359339 ± 0.0051717 (W 0.00411555) | 0.30163 ± 0.00105044 (W 0.00222457) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.404727 ± 0.00157476 (W 0.00292216) | 0.697478 ± 0.0025584 (W 0.0023939) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.390918 ± 0.00342946 (W 0.00268675) | 2.30409 ± 0.154121 (W 0.123784) | - | 🔵 colmat 5.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 3.93146 ± 0.0197374 (W 0.0373395) | 40.3259 ± 0.350223 (W 1.21655) | - | 🔵 colmat 10.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.16085 ± 0.409761 (W 0.0185373) | 5.8548 ± 0.344616 (W 0.837659) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.354449 ± 0.000336566 (W 0.00415296) | 0.651438 ± 0.00991277 (W 0.0105642) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.516284 ± 0.00270503 (W 0.00810582) | 2.47012 ± 0.0552022 (W 0.0822898) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.514994 ± 0.00138377 (W 0.00359046) | 1.26754 ± 0.0300275 (W 0.0132688) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 5.20188 ± 0.0376298 (W 0.0643588) | 43.3042 ± 0.265945 (W 1.907) | - | 🔵 colmat 8.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.37426 ± 0.0304973 (W 0.551422) | 18.8345 ± 0.253872 (W 0.967108) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.05165 ± 0.0639785 (W 0.0225871) | 6.27841 ± 0.0337294 (W 0.0788446) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.49859 ± 0.0562995 (W 0.0555451) | 10.5712 ± 0.107505 (W 0.12839) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.372988 ± 0.00249574 (W 0.00291122) | 0.710558 ± 0.00533797 (W 0.00732785) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.231283 ± 0.00681901 (W 0.00770337) | 0.584931 ± 0.00365918 (W 0.00904794) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.508544 ± 0.00108347 (W 0.00147023) | 1.44653 ± 0.0956114 (W 0.11337) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.513264 ± 0.00158105 (W 0.00134588) | 1.42018 ± 0.120909 (W 0.0178965) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 9.01883 ± 0.00831114 (W 0.0347472) | 20.4753 ± 0.138189 (W 0.263682) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.04305 ± 0.242801 (W 0.468604) | 20.8389 ± 0.278527 (W 1.04266) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 7.2074 ± 0.012919 (W 0.0492541) | 18.3082 ± 0.207817 (W 0.2029) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 7.20722 ± 0.0168889 (W 0.0489685) | 18.3667 ± 0.216435 (W 1.18141) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.487625 ± 0.00522128 (W 0.00243956) | 1.41186 ± 0.0300656 (W 0.00564932) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.487765 ± 0.0029872 (W 0.00291848) | 1.42129 ± 0.123207 (W 0.146352) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.708708 ± 0.00251574 (W 0.00496958) | 1.68023 ± 0.0215078 (W 0.00571297) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.720547 ± 0.00453208 (W 0.00442657) | 1.68446 ± 0.0147606 (W 0.0132239) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 10.8844 ± 0.05488 (W 0.163053) | 25.6538 ± 0.202297 (W 0.263271) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 11.0161 ± 0.0252507 (W 0.0138566) | 25.871 ± 0.260581 (W 1.0847) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.05831 ± 0.0237803 (W 0.0129468) | 24.0587 ± 0.283192 (W 1.55359) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.20071 ± 0.029108 (W 0.0218696) | 24.2875 ± 0.299954 (W 0.730888) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.705409 ± 0.00473025 (W 0.00846036) | 1.68722 ± 0.0144591 (W 0.0145725) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.704789 ± 0.000835851 (W 0.00307922) | 1.67994 ± 0.00198893 (W 0.00687145) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.100387 ± 0.00432815 (W 0.00397438) | 0.092867 ± 0.00101227 (W 0.00401253) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.101237 ± 0.00221127 (W 0.00419248) | 0.092367 ± 0.00160204 (W 0.00216656) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.27501 ± 0.00123112 (W 0.0551953) | 3.01681 ± 0.134318 (W 0.634145) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.31663 ± 0.0567182 (W 0.0788122) | 3.16355 ± 0.347359 (W 0.320406) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.119136 ± 0.000188468 (W 0.000666494) | 0.208773 ± 0.00810291 (W 0.00539386) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.135376 ± 0.000832006 (W 0.00164549) | 0.232833 ± 0.00551098 (W 0.00637461) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.36582 ± 0.00495367 (W 0.00528541) | 2.9813 ± 0.00923507 (W 0.0145829) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.79963 ± 0.00470973 (W 0.0137786) | 3.49777 ± 0.0590822 (W 0.0741952) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.452556 ± 0.0012046 (W 0.00203388) | 1.27668 ± 0.00282186 (W 0.085593) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.680559 ± 0.00505319 (W 0.00398128) | 1.96849 ± 0.0465352 (W 0.0435033) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.036109 ± 0.00136537 (W 0.00143017) | 0.092137 ± 0.00155952 (W 0.00610195) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.057728 ± 0.000918477 (W 0.00264714) | 0.112387 ± 0.00250556 (W 0.00659498) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.397467 ± 0.00344582 (W 0.00627999) | 0.316979 ± 0.00174366 (W 0.00136861) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.420376 ± 0.00534398 (W 0.00314039) | 0.299971 ± 0.00154767 (W 0.00155244) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.48269 ± 0.0559584 (W 0.0147267) | 6.13335 ± 0.042071 (W 0.0890934) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.86255 ± 0.0569217 (W 0.729862) | 6.47043 ± 0.22526 (W 0.0832332) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 2.76567 ± 0.020799 (W 0.022628) | 11.4864 ± 0.537427 (W 0.0448253) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.94124 ± 0.0191302 (W 0.0121064) | 11.5491 ± 0.386935 (W 0.127937) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.346869 ± 0.000112398 (W 0.00196473) | 0.551942 ± 0.00470438 (W 0.00556246) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.351839 ± 0.0101743 (W 0.0027711) | 0.556203 ± 0.00554758 (W 0.00526686) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.295851 ± 0.00101185 (W 0.00281886) | 1.07227 ± 0.0222137 (W 0.00687386) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.45327 ± 0.00748745 (W 0.00844829) | 12.8215 ± 0.294505 (W 1.43763) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 0.995236 ± 0.00157156 (W 0.00413858) | 3.87379 ± 0.0115511 (W 0.0659348) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.087317 ± 0.000353601 (W 0.00104435) | 0.367647 ± 0.00997884 (W 0.00656567) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.3372 ± 0.00195911 (W 0.00376223) | 1.15874 ± 0.0186357 (W 0.0146288) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.460085 ± 0.0010342 (W 0.00419195) | 1.20379 ± 0.00285833 (W 0.0100993) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 4.28608 ± 0.0320818 (W 0.410448) | 16.2814 ± 0.129933 (W 1.3518) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 6.21865 ± 0.0287303 (W 0.0185455) | 16.8774 ± 0.113381 (W 0.369705) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.0852 ± 0.00415198 (W 0.0046372) | 4.36713 ± 0.115092 (W 0.0554907) | - | 🔵 colmat 4.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 1.46209 ± 0.0149065 (W 0.0707846) | 4.92688 ± 0.0179903 (W 0.0749409) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.097627 ± 0.00023516 (W 0.00100412) | 0.424467 ± 0.00252605 (W 0.00610441) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.170324 ± 0.0004993 (W 0.00562271) | 0.455526 ± 0.002401 (W 0.00546612) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.491165 ± 0.000773419 (W 0.00270061) | 1.43951 ± 0.0212065 (W 0.00999279) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.487805 ± 0.000699743 (W 0.00346358) | 1.42772 ± 0.0187014 (W 0.00787988) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 7.13631 ± 0.0293189 (W 0.0454884) | 18.4089 ± 0.128436 (W 0.0862743) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 7.13489 ± 0.0242186 (W 0.0109385) | 18.5785 ± 0.184809 (W 1.65912) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.02094 ± 0.10932 (W 0.146814) | 20.6889 ± 0.336206 (W 0.451686) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 9.30627 ± 0.398819 (W 0.0700083) | 20.928 ± 0.369611 (W 1.6746) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.507714 ± 0.00299164 (W 0.00327403) | 1.40311 ± 0.0276927 (W 0.0117478) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.506194 ± 0.00420907 (W 0.00339763) | 1.5067 ± 0.111353 (W 0.21072) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.695387 ± 0.00388893 (W 0.00295636) | 1.68452 ± 0.0242174 (W 0.0315445) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.702438 ± 0.0035943 (W 0.00237827) | 1.69463 ± 0.00767707 (W 0.0100896) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.00693 ± 0.0463174 (W 0.827133) | 23.8507 ± 0.0633553 (W 1.84862) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.22959 ± 0.0286462 (W 0.0145257) | 24.1147 ± 0.111921 (W 0.956054) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 10.8284 ± 0.048482 (W 0.0157518) | 25.6678 ± 0.142539 (W 1.20055) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 10.9985 ± 0.0541959 (W 0.0186919) | 26.6448 ± 0.536893 (W 1.27385) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.711447 ± 0.000201619 (W 0.00261638) | 1.74672 ± 0.114243 (W 0.642077) | - | 🔵 colmat 2.46× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.719877 ± 0.00383578 (W 0.00222817) | 1.6836 ± 0.0140459 (W 0.0115547) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.038679 ± 0.000637913 (W 0.00135476) | 0.092717 ± 0.000756241 (W 0.00364578) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.038309 ± 0.000480729 (W 0.00056356) | 0.092847 ± 0.00159736 (W 0.00338105) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.65501 ± 0.211362 (W 0.236429) | 3.50721 ± 0.168438 (W 0.723178) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.77147 ± 0.0390168 (W 0.0817057) | 3.45257 ± 0.16811 (W 0.550846) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.375548 ± 0.0030602 (W 0.00339509) | 0.735257 ± 0.00104058 (W 0.00826451) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.360779 ± 0.000957654 (W 0.00227166) | 0.389157 ± 0.00987971 (W 0.0066045) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.7073 ± 0.14149 (W 0.673911) | 22.3965 ± 0.0827555 (W 0.42963) | - | 🔵 colmat 4.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 5.66476 ± 0.0355732 (W 0.0436286) | 9.20646 ± 0.713695 (W 0.151379) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.60078 ± 6.56682 (W 0.0168428) | 13.8155 ± 14.1485 (W 0.210256) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.98828 ± 6.21971 (W 0.17956) | 8.52935 ± 3.47689 (W 0.368007) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.108837 ± 0.0012699 (W 0.00336641) | 0.491175 ± 0.00717802 (W 0.0170197) | - | 🔵 colmat 4.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.169644 ± 0.00200468 (W 0.00128264) | 0.280631 ± 0.0020306 (W 0.00459008) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.665159 ± 0.00425401 (W 0.00443284) | 0.891271 ± 0.00510736 (W 0.00271139) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.64483 ± 0.00368845 (W 0.004621) | 0.706578 ± 0.000604095 (W 0.00291153) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 7.85138 ± 0.0491228 (W 0.104575) | 28.4191 ± 0.0754181 (W 0.852023) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.19299 ± 0.0845853 (W 0.72009) | 12.9689 ± 0.224581 (W 0.243462) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.73336 ± 6.09562 (W 0.787516) | 7.84615 ± 0.351179 (W 0.026826) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.24912 ± 10.3657 (W 0.0832645) | 24.9547 ± 9.75827 (W 1.11634) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.450926 ± 0.0311486 (W 0.278546) | 0.570782 ± 0.000898165 (W 0.00315936) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.476165 ± 0.01913 (W 4.90401) | 0.951321 ± 0.0204578 (W 0.00186333) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.599941 ± 0.00388886 (W 0.0038413) | 2.83651 ± 0.0290316 (W 0.0759564) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 9.40204 ± 0.262511 (W 0.239389) | 55.6538 ± 0.851686 (W 2.53658) | - | 🔵 colmat 5.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.69066 ± 0.164779 (W 0.0236995) | 7.69535 ± 0.123809 (W 0.189771) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.363909 ± 0.000843837 (W 0.00400665) | 0.65422 ± 0.00207197 (W 0.0144596) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.771926 ± 0.00401361 (W 0.00899531) | 3.03626 ± 0.0804873 (W 0.107102) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.882433 ± 0.0034957 (W 0.00378725) | 1.61756 ± 0.035959 (W 0.0168339) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 11.7871 ± 0.077805 (W 0.0740071) | 63.6464 ± 25.1047 (W 1.8513) | - | 🔵 colmat 5.40× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 16.9945 ± 0.509057 (W 0.879452) | 36.2816 ± 11.1814 (W 1.43537) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.63894 ± 0.0718652 (W 0.0248003) | 8.32118 ± 0.23286 (W 0.145163) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 5.30348 ± 0.0843348 (W 0.0958415) | 12.3213 ± 0.277218 (W 0.520965) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.389548 ± 0.00108331 (W 0.00317964) | 0.687179 ± 0.0141733 (W 0.0174086) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.274871 ± 0.00286856 (W 0.00169757) | 0.68422 ± 0.0242596 (W 0.0143605) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.765825 ± 0.00337459 (W 0.00432666) | 1.72885 ± 0.038931 (W 0.0157789) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.767456 ± 0.0026411 (W 0.00383341) | 1.73293 ± 0.0329875 (W 0.0183182) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 16.7817 ± 0.426156 (W 0.822404) | 31.5793 ± 0.0750244 (W 0.150284) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 16.7941 ± 0.17146 (W 0.0324719) | 31.9264 ± 0.131283 (W 1.76876) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.8394 ± 0.233402 (W 0.0789448) | 28.5191 ± 0.496779 (W 1.61769) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.8856 ± 0.271385 (W 0.1332) | 28.4303 ± 0.166544 (W 1.79111) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.741737 ± 0.00105367 (W 0.00359) | 1.69571 ± 0.0452156 (W 0.0102816) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.744777 ± 0.00127483 (W 0.00403714) | 1.71716 ± 0.13706 (W 0.0179477) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.06388 ± 0.00373406 (W 0.00422006) | 2.06541 ± 0.00267046 (W 0.0154096) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.08741 ± 0.00159427 (W 0.0480666) | 2.07688 ± 0.0237181 (W 0.0161888) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.5054 ± 0.264462 (W 0.696589) | 42.6666 ± 0.38166 (W 1.89785) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.3718 ± 1.36658 (W 0.136217) | 44.2566 ± 0.862484 (W 1.69255) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 18.4509 ± 0.0768227 (W 0.974411) | 39.911 ± 0.246975 (W 0.504116) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 18.98 ± 0.863178 (W 0.945027) | 40.3838 ± 2.10436 (W 2.38624) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.06469 ± 0.00461162 (W 0.00613806) | 2.08113 ± 0.0279659 (W 0.0268172) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.07759 ± 0.0060097 (W 0.00281073) | 2.0715 ± 0.0357402 (W 0.011762) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.125226 ± 0.00230557 (W 0.00209261) | 0.126926 ± 0.00217716 (W 0.00500369) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.122986 ± 0.0013574 (W 0.00260289) | 0.127986 ± 0.000402616 (W 0.00321225) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.77836 ± 0.0119668 (W 0.109957) | 4.50226 ± 0.154098 (W 0.368553) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.79773 ± 0.0134612 (W 0.148129) | 4.29461 ± 0.0336982 (W 0.376628) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.271871 ± 0.00714464 (W 0.00320318) | 0.31306 ± 0.00376087 (W 0.00548073) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31217 ± 0.000875804 (W 0.00201827) | 0.359889 ± 0.00676376 (W 0.00633813) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.79497 ± 0.184853 (W 0.580359) | 4.70419 ± 0.394474 (W 0.301358) | - | 🔵 colmat 1.24× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 4.75773 ± 0.00198797 (W 0.0127259) | 5.66 ± 0.0523899 (W 0.0257794) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.16771 ± 0.0154685 (W 0.652946) | 1.92086 ± 2.29973 (W 0.119528) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.1066 ± 3.40818 (W 0.0228367) | 2.90727 ± 2.22881 (W 0.258636) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.070418 ± 0.000397794 (W 0.000735193) | 0.116567 ± 0.00257186 (W 0.00743723) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110977 ± 0.00117152 (W 0.00183742) | 0.157485 ± 0.000794313 (W 0.00240717) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.546432 ± 0.00331821 (W 0.00281736) | 0.646009 ± 0.00174761 (W 0.00129805) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.610041 ± 0.00740428 (W 0.00608157) | 0.64926 ± 0.00173675 (W 0.00130662) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 7.5885 ± 0.356754 (W 0.962355) | 9.36589 ± 0.466828 (W 0.697656) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.03472 ± 0.0653877 (W 0.0791237) | 9.43874 ± 0.108978 (W 0.10198) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.30074 ± 0.0217547 (W 0.0103886) | 19.5584 ± 0.0681797 (W 0.0974947) | - | 🔵 colmat 4.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.83689 ± 0.0231308 (W 0.00940362) | 19.0386 ± 0.623104 (W 0.294247) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.388898 ± 0.0147967 (W 0.00667869) | 0.806305 ± 0.0019937 (W 0.00175343) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.411677 ± 0.0213066 (W 0.00638207) | 0.805125 ± 0.00313157 (W 0.0011902) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.480655 ± 0.00739738 (W 0.00631172) | 1.32055 ± 0.0262509 (W 0.0124919) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 8.17366 ± 0.0318622 (W 0.0135616) | 19.8504 ± 0.279992 (W 0.186655) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.18588 ± 0.0400014 (W 0.00563825) | 5.44885 ± 0.0456153 (W 0.0485659) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.150815 ± 0.000763374 (W 0.000776096) | 0.453116 ± 0.00883281 (W 0.00557383) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.557923 ± 0.00693039 (W 0.0014688) | 1.51158 ± 0.00629897 (W 0.0110377) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.813535 ± 0.00288109 (W 0.00432217) | 1.58989 ± 0.00991352 (W 0.0294471) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.5829 ± 0.380413 (W 0.0505084) | 26.7208 ± 0.145829 (W 1.12626) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 14.6135 ± 0.020808 (W 0.0398078) | 28.2868 ± 0.152549 (W 2.68435) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.36278 ± 0.00618194 (W 0.0166094) | 6.12486 ± 0.0525444 (W 0.0589452) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.06259 ± 0.0160756 (W 0.0792423) | 7.06799 ± 0.0407253 (W 0.285597) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.171415 ± 0.00113172 (W 0.00134827) | 0.503154 ± 0.0117201 (W 0.0173756) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.226012 ± 0.00245342 (W 0.00218645) | 0.551662 ± 0.00593211 (W 0.00935438) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.747667 ± 0.00710847 (W 0.00341924) | 1.68061 ± 0.047989 (W 0.0127983) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.748376 ± 0.00234502 (W 0.00484114) | 1.66876 ± 0.0298516 (W 0.0175528) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.8701 ± 0.194513 (W 0.749647) | 28.3711 ± 0.152404 (W 0.545058) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.8315 ± 0.451367 (W 0.0162146) | 28.616 ± 0.335953 (W 1.1157) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 16.7706 ± 0.347207 (W 0.0272322) | 31.6999 ± 1.29459 (W 1.96022) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 16.7981 ± 0.0526571 (W 0.443381) | 31.9454 ± 0.488113 (W 2.14202) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.762866 ± 0.00568568 (W 0.00428756) | 1.70699 ± 0.00780972 (W 0.0127359) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.769906 ± 0.00601919 (W 0.00372353) | 1.71915 ± 0.0197616 (W 0.00942574) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.04062 ± 0.00431276 (W 0.00345173) | 2.06219 ± 0.0492456 (W 0.0151694) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.05786 ± 0.00204594 (W 0.00349596) | 2.08893 ± 0.292433 (W 0.0411117) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 18.0278 ± 0.0745612 (W 0.116056) | 39.5545 ± 0.307443 (W 1.3129) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 18.2986 ± 0.0756812 (W 0.88961) | 39.914 ± 0.133772 (W 2.08636) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 21.7388 ± 0.121302 (W 1.25983) | 43.1368 ± 0.374591 (W 2.07748) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 21.8397 ± 0.100584 (W 0.145727) | 46.6076 ± 1.88912 (W 2.23635) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.08828 ± 0.00182722 (W 0.003345) | 2.11886 ± 0.0297904 (W 0.0146648) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.11152 ± 0.00375189 (W 0.0623939) | 2.124 ± 0.0219833 (W 0.00706889) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.079068 ± 0.00195975 (W 0.000846865) | 0.147425 ± 0.00367531 (W 0.00354426) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.075898 ± 0.00201951 (W 0.00112054) | 0.146805 ± 0.00235274 (W 0.00403009) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.89426 ± 0.00398957 (W 0.16487) | 4.28294 ± 0.305955 (W 0.580065) | - | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.65791 ± 0.189404 (W 0.0771917) | 4.08077 ± 0.189897 (W 0.395074) | - | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `06905cbfb8cbace247b71dbe9541ba58997b2c1e`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `657219a9141d94d4d2b40f1ea8f02451185526016483f8e703d3d39a93bfbb00`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-small-aocl-t16-a --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T090846Z-p276.2-small-aocl-t16-a/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.2.0; kernel dispatched to `blis=zen5, flame=avx512`; openmp threading; config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`

**Hardware**

- CPU: `AMD Ryzen AI MAX+ 395`
- logical CPUs: `16`
- L3: `64 MiB (2 instances)`
- L3 domains: `0-7: 32 MiB shared; 8-15: 32 MiB shared`
- OS / arch: `Linux 7.0.0-44-generic` / `x86_64`
- hostname: `EVO-X2`
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 24 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2954335.815 kHz, median 2972007.5 kHz; max 60.25 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (18 cell(s), 5035 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (176 sample(s) across 14 cell(s); recorded; run kept).**
</details>

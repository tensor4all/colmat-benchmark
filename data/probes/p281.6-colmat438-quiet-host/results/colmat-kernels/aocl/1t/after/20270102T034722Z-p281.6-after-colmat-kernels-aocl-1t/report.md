# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T03:54:12.869522Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.63%, worst 43.64% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 10 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.29%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 1.1547e-05 (W 2.82843e-05) | 0.00096 ± 2.51661e-05 (W 3.08221e-05) | 0.00086 ± 5.7735e-06 (W 3.28634e-05) | · | 🔴 colmat 1.13× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006289 ± 7.95634e-05 (W 4.15355e-05) | 0.00622 ± 3.78594e-05 (W 3.76205e-05) | 0.00583 ± 4.93288e-05 (W 5.08055e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019909 ± 1.73205e-05 (W 4.7299e-05) | 0.019939 ± 2.3094e-05 (W 0.000771151) | 0.019219 ± 6.30106e-05 (W 2.84482e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047959 ± 0.000175529 (W 0.000146838) | 0.047988 ± 0.00037581 (W 4.47247e-05) | 0.049198 ± 0.00017673 (W 9.87082e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.160425 ± 0.000221133 (W 0.00115671) | 0.160045 ± 0.00015 (W 0.000936627) | 0.165645 ± 0.000722519 (W 0.00118554) | · | · |  |
| `gemm/256x256x256/b1` | 0.386258 ± 0.00339631 (W 0.00172398) | 0.377348 ± 0.000241109 (W 0.00143658) | 0.398448 ± 0.0191536 (W 0.00147302) | · | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 1.25399 ± 0.00289641 (W 0.00137769) | 1.25361 ± 0.00450034 (W 0.00175872) | 1.54739 ± 0.0299573 (W 0.00891523) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.94258 ± 0.00983179 (W 0.00142191) | 2.94276 ± 0.0108835 (W 0.00357657) | 6.00252 ± 0.0358681 (W 0.00985992) | · | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0726 ± 0.00951711 (W 0.00680345) | 10.0737 ± 0.0120782 (W 0.0066636) | 10.8328 ± 0.846379 (W 0.0113769) | · | · | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.532823 ± 0.00281587 (W 0.00185592) | 0.530963 ± 0.00184681 (W 0.00135938) | 0.361129 ± 0.00218995 (W 0.00187166) | · | 🔴 colmat 1.48× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.497355 ± 0.00161588 (W 0.00254363) | 0.506364 ± 0.0167787 (W 0.0030657) | 0.604791 ± 0.0235321 (W 0.00988885) | · | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.385638 ± 0.000316439 (W 0.00152699) | 0.385328 ± 0.000583456 (W 0.00146296) | 0.387588 ± 0.0073374 (W 0.00149792) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.410917 ± 0.00147059 (W 0.00167113) | 0.414217 ± 0.00102718 (W 0.00133553) | 0.572332 ± 0.00650083 (W 0.00447751) | · | 🔵 colmat 1.39× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.000959 ± 5.50757e-06 (W 2.94958e-05) | 0.00094 ± 6.08276e-06 (W 2.4499e-05) | 0.00087 ± 2.64575e-05 (W 3.49285e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00623 ± 1e-05 (W 6.16458e-05) | 0.00628 ± 9.96009e-05 (W 4.05487e-05) | 0.00577 ± 1.73205e-05 (W 3.34664e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019799 ± 0.000210792 (W 5.92385e-05) | 0.019779 ± 0.000150688 (W 5.22331e-05) | 0.01909 ± 2.47049e-05 (W 5.0708e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047538 ± 0.000127986 (W 0.000152162) | 0.047718 ± 0.000325316 (W 0.000423987) | 0.045299 ± 7.0713e-05 (W 2.93309e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.160404 ± 0.000727872 (W 0.000845583) | 0.159975 ± 0.000952523 (W 0.00115988) | 0.152125 ± 0.000961977 (W 0.000705429) | · | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.382838 ± 0.000206229 (W 0.00142946) | 0.379778 ± 0.00274972 (W 0.00156435) | 0.367338 ± 0.00426252 (W 0.000856341) | · | · |  |
| `gemm/384x384x384/b1` | 1.25583 ± 0.0164698 (W 0.00188112) | 1.2505 ± 0.00909878 (W 0.00154064) | 1.3312 ± 0.0213261 (W 0.00262039) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.93667 ± 0.00518394 (W 0.000953569) | 2.94702 ± 0.00933877 (W 0.00228348) | 5.32315 ± 0.0526893 (W 0.0190239) | · | 🔵 colmat 1.81× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0916 ± 0.029618 (W 0.0060038) | 10.0616 ± 0.012889 (W 0.00421503) | 11.3645 ± 0.194928 (W 0.0179655) | · | 🔵 colmat 1.13× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.346269 ± 0.00450754 (W 0.00144927) | 0.354568 ± 0.00571837 (W 0.00189392) | 0.363208 ± 0.0030459 (W 0.000929072) | · | · |  |
| `gemm/4096x16x240/b1` | 0.503994 ± 0.00573266 (W 0.00317615) | 0.503474 ± 0.00137231 (W 0.0108115) | 0.542513 ± 0.00643534 (W 0.0212972) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.412937 ± 0.0020464 (W 0.00160729) | 0.412597 ± 0.00449646 (W 0.00166135) | 0.496574 ± 0.0129234 (W 0.00296307) | · | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385018 ± 0.00119626 (W 0.00157759) | 0.383198 ± 0.00071905 (W 0.00135061) | 0.390117 ± 0.00616408 (W 0.00127474) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0033 ± 3.60555e-05 (W 3.04959e-05) | 0.00329 ± 3.05505e-05 (W 3.83406e-05) | 0.00298 ± 1.52753e-05 (W 4.77828e-05) | · | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023479 ± 3.51188e-05 (W 5.28791e-05) | 0.023389 ± 7.23418e-05 (W 3.93599e-05) | 0.023949 ± 3e-05 (W 0.000772143) | · | · |  |
| `gemm/96x96x96/b1` | 0.077658 ± 0.000237593 (W 7.49687e-05) | 0.077498 ± 0.000261094 (W 4.42289e-05) | 0.075727 ± 0.000380391 (W 0.000323735) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185774 ± 0.000630505 (W 0.00129604) | 0.186054 ± 0.00129396 (W 0.00117025) | 0.181464 ± 8.49725e-05 (W 0.000613757) | · | · |  |
| `gemm/192x192x192/b1` | 0.613471 ± 0.00183725 (W 0.00143507) | 0.61764 ± 0.00287278 (W 0.00138586) | 0.612731 ± 0.0204842 (W 0.00113553) | · | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 1.46993 ± 0.00228062 (W 0.00161808) | 1.4641 ± 0.0110487 (W 0.00176057) | 1.98034 ± 0.0168772 (W 0.00730789) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.85908 ± 0.00773438 (W 0.00328124) | 4.84657 ± 0.0110734 (W 0.00113364) | 5.38686 ± 0.0210893 (W 0.00485922) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5223 ± 0.00445364 (W 0.0161384) | 11.53 ± 0.0120507 (W 0.0105104) | 15.4337 ± 0.054809 (W 0.0190994) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.633 ± 0.0851933 (W 0.032922) | 39.6549 ± 0.130638 (W 0.0340218) | 51.8904 ± 0.105293 (W 0.0287858) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.50626 ± 0.00723775 (W 0.00207548) | 1.50745 ± 0.00987919 (W 0.00243307) | 1.43225 ± 0.00369446 (W 0.00285229) | · | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 1.59616 ± 0.00217776 (W 0.00342343) | 1.60613 ± 0.0159965 (W 0.00463308) | 1.45946 ± 0.0037948 (W 0.00711773) | · | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.48637 ± 0.0036661 (W 0.00201802) | 1.48706 ± 0.00189872 (W 0.0014557) | 1.57618 ± 0.0077163 (W 0.00145432) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51606 ± 0.00227963 (W 0.00184786) | 1.52497 ± 0.00641033 (W 0.00239475) | 1.86893 ± 0.011083 (W 0.00375919) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0033 ± 1.1547e-05 (W 3.20936e-05) | 0.00326 ± 1.67432e-05 (W 2.28298e-05) | 0.00297 ± 5.7735e-06 (W 4.66283e-05) | · | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.02342 ± 8.05419e-05 (W 5.81395e-05) | 0.023379 ± 1.52753e-05 (W 3.32445e-05) | 0.022989 ± 7.05006e-05 (W 4.70872e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077908 ± 0.000442757 (W 8.8713e-05) | 0.077407 ± 0.00015695 (W 9.05445e-05) | 0.075318 ± 8.32666e-05 (W 4.76582e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185754 ± 0.00152579 (W 0.00114231) | 0.185394 ± 0.000819024 (W 0.00104702) | 0.178494 ± 0.00038371 (W 0.00096681) | · | · |  |
| `gemm/192x192x192/b1` | 0.61502 ± 0.00423849 (W 0.00146862) | 0.6203 ± 0.00192394 (W 0.00155507) | 0.601621 ± 0.00101297 (W 0.00149861) | · | · |  |
| `gemm/256x256x256/b1` | 1.47478 ± 0.00273518 (W 0.00168094) | 1.46622 ± 0.00436239 (W 0.00135946) | 1.74082 ± 0.00350206 (W 0.00223358) | · | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.86228 ± 0.000613553 (W 0.0102714) | 4.86388 ± 0.0413318 (W 0.0120523) | 5.16703 ± 0.00800055 (W 0.00236081) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5131 ± 0.0165521 (W 0.00826757) | 11.5218 ± 0.0308245 (W 0.00394724) | 13.9559 ± 0.0199407 (W 0.00294758) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.5849 ± 0.0091225 (W 0.0185659) | 39.6254 ± 0.103045 (W 0.022357) | 51.7135 ± 0.166949 (W 0.013965) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.34968 ± 0.00158463 (W 0.00176784) | 1.34821 ± 0.000485009 (W 0.00135321) | 1.49926 ± 0.0340445 (W 0.0015535) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 1.60125 ± 0.00765686 (W 0.00866729) | 1.60226 ± 0.0139282 (W 0.00209945) | 1.49972 ± 0.00579976 (W 0.00272958) | · | 🔴 colmat 1.07× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.51269 ± 0.00573462 (W 0.00377515) | 1.51067 ± 0.00352731 (W 0.00174497) | 1.65105 ± 0.00691523 (W 0.00192363) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.4873 ± 0.00747646 (W 0.00249187) | 1.48682 ± 0.00682758 (W 0.00151844) | 1.50358 ± 0.014228 (W 0.00188816) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 1e-05 (W 2.34521e-05) | 0.00053 ± 0 (W 2.94958e-05) | 0.00132 ± 2e-05 (W 4.27785e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.98 of the difference) | 🔵 colmat 2.36× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00305 ± 5.7735e-06 (W 3.43511e-05) | 0.00307 ± 3.01164e-05 (W 2.48998e-05) | 0.00377 ± 2.3094e-05 (W 3.49886e-05) | · | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00985 ± 9.50438e-06 (W 4.10889e-05) | 0.009849 ± 3.72872e-05 (W 3.92721e-05) | 0.01048 ± 5.03322e-05 (W 5.4647e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02443 ± 4.45758e-05 (W 0.00024598) | 0.024589 ± 4.41626e-05 (W 0.000111867) | 0.02482 ± 5.54106e-05 (W 8.20256e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077768 ± 0.000113271 (W 7.03726e-05) | 0.077738 ± 0.000118154 (W 6.71811e-05) | 0.078408 ± 0.000176163 (W 0.000723157) | · | · |  |
| `gemm/256x256x256/b1` | 0.185444 ± 0.0001861 (W 0.00100426) | 0.185684 ± 0.000320547 (W 0.000586967) | 0.188284 ± 0.000600777 (W 0.00123387) | · | · |  |
| `gemm/384x384x384/b1` | 0.62169 ± 0.000872754 (W 0.00198807) | 0.62224 ± 0.00277804 (W 0.00133314) | 0.622501 ± 0.000503554 (W 0.0012818) | · | · |  |
| `gemm/512x512x512/b1` | 1.4593 ± 0.00250674 (W 0.00205134) | 1.46058 ± 0.00791748 (W 0.00184637) | 1.46331 ± 0.00524815 (W 0.00210321) | · | · |  |
| `gemm/768x768x768/b1` | 4.96773 ± 0.0066393 (W 0.00496041) | 5.0318 ± 0.032056 (W 0.00281282) | 5.14048 ± 0.0341474 (W 0.00413368) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.227203 ± 0.00491911 (W 0.00147792) | 0.234633 ± 0.00600009 (W 0.00113523) | 0.193604 ± 0.000694882 (W 0.00162301) | · | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.197513 ± 0.00694352 (W 0.000979257) | 0.196933 ± 0.00886938 (W 0.00103999) | 0.193034 ± 0.000583895 (W 0.00119097) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.184854 ± 0.000753459 (W 0.0010714) | 0.185784 ± 0.000404145 (W 0.0011284) | 0.184824 ± 0.000238048 (W 0.00108529) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.208004 ± 0.000697164 (W 0.00122306) | 0.206334 ± 0.000387208 (W 0.00112334) | 0.228423 ± 0.00123678 (W 0.000993784) | · | 🔵 colmat 1.10× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 5.7735e-06 (W 2.48998e-05) | 0.00052 ± 0 (W 2.60768e-05) | 0.00131 ± 1.73205e-05 (W 4.20714e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 2.38× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 5.7735e-06 (W 3.6513e-05) | 0.00305 ± 5.7735e-06 (W 2.19089e-05) | 0.00379 ± 2.64575e-05 (W 4.12311e-05) | · | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009869 ± 0.000120583 (W 3.22382e-05) | 0.00983 ± 1.52753e-05 (W 2.89016e-05) | 0.010469 ± 3.49333e-05 (W 4.66819e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024429 ± 9.03715e-05 (W 0.000131172) | 0.024319 ± 1.52753e-05 (W 0.000130469) | 0.023809 ± 5.1316e-05 (W 5.74561e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077478 ± 0.000113359 (W 0.000182889) | 0.077687 ± 0.000125607 (W 0.00111052) | 0.076178 ± 0.00010583 (W 0.000611236) | · | · |  |
| `gemm/256x256x256/b1` | 0.185134 ± 0.00037581 (W 0.000970943) | 0.185724 ± 0.000924464 (W 0.000917513) | 0.186984 ± 0.000466047 (W 0.00113065) | · | · |  |
| `gemm/384x384x384/b1` | 0.62055 ± 0.005358 (W 0.00102947) | 0.62423 ± 0.00304153 (W 0.00151276) | 0.618651 ± 0.000230717 (W 0.00142766) | · | · |  |
| `gemm/512x512x512/b1` | 1.45812 ± 0.00341407 (W 0.00120997) | 1.45958 ± 0.00330583 (W 0.00153471) | 1.45663 ± 0.000266521 (W 0.00163922) | · | · |  |
| `gemm/768x768x768/b1` | 4.99734 ± 0.0666273 (W 0.00162694) | 5.01927 ± 0.0381226 (W 0.00503038) | 5.12079 ± 0.017344 (W 0.00350205) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.334119 ± 0.000462742 (W 0.0014243) | 0.335679 ± 0.0015905 (W 0.00139551) | 0.245372 ± 0.000369098 (W 0.00101908) | · | 🔴 colmat 1.36× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.217123 ± 0.000254231 (W 0.000994284) | 0.216854 ± 0.00020288 (W 0.00135495) | 0.217403 ± 0.00184849 (W 0.00193793) | · | · |  |
| `gemm/4096x64x64/b1` | 0.206754 ± 0.00111038 (W 0.00145603) | 0.206183 ± 0.000326283 (W 0.00147185) | 0.220113 ± 0.00268388 (W 0.00132703) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.185094 ± 0.00082002 (W 0.00125718) | 0.185554 ± 0.000669353 (W 0.00168982) | 0.184315 ± 0.000491183 (W 0.0010257) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00164 ± 2.64575e-05 (W 3.03315e-05) | 0.00163 ± 2.08167e-05 (W 4.23698e-05) | 0.00166 ± 2.08167e-05 (W 2.96648e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01221 ± 2.02567e-05 (W 3.71255e-05) | 0.01221 ± 1.73205e-05 (W 3.21605e-05) | 0.011359 ± 2.3094e-05 (W 9.10511e-05) | · | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038719 ± 6.08276e-05 (W 3.78312e-05) | 0.038698 ± 3.06649e-05 (W 4.90031e-05) | 0.038949 ± 0.000226053 (W 0.00079457) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090717 ± 2.64575e-05 (W 3.21279e-05) | 0.090737 ± 0.000142116 (W 7.46324e-05) | 0.093637 ± 7.93725e-05 (W 0.000835781) | · | · |  |
| `gemm/192x192x192/b1` | 0.30468 ± 0.000713606 (W 0.00101321) | 0.30536 ± 0.000364737 (W 0.00106896) | 0.30563 ± 0.000701498 (W 0.00125581) | · | · |  |
| `gemm/256x256x256/b1` | 0.732886 ± 0.00340622 (W 0.00154954) | 0.729837 ± 0.000719354 (W 0.00123911) | 0.734867 ± 0.0116937 (W 0.00129442) | · | · |  |
| `gemm/384x384x384/b1` | 2.43151 ± 0.00248971 (W 0.00142834) | 2.43136 ± 0.011343 (W 0.00237387) | 2.42407 ± 0.00247011 (W 0.00157863) | · | · |  |
| `gemm/512x512x512/b1` | 5.73592 ± 0.00688975 (W 0.00235454) | 5.73636 ± 0.0104515 (W 0.0133405) | 14.5469 ± 0.0170513 (W 0.0423648) | · | 🔵 colmat 2.54× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5944 ± 0.0508671 (W 0.0142702) | 19.5851 ± 0.00859047 (W 0.0130792) | 19.7432 ± 0.0629954 (W 0.0116024) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.757986 ± 0.00351896 (W 0.00185122) | 0.761316 ± 0.00135338 (W 0.00184826) | 0.689438 ± 0.00392053 (W 0.00153743) | · | 🔴 colmat 1.10× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.797365 ± 0.00370522 (W 0.00218704) | 0.800345 ± 0.00170301 (W 0.00138799) | 0.750136 ± 0.000811486 (W 0.00127932) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.771236 ± 0.00779152 (W 0.0012436) | 0.771036 ± 0.00782904 (W 0.00151557) | 0.729007 ± 0.00196604 (W 0.00121658) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.762906 ± 0.00370732 (W 0.00322188) | 0.759196 ± 0.00655152 (W 0.00159342) | 0.914881 ± 0.011597 (W 0.00283665) | · | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00167 ± 1.52753e-05 (W 2.79142e-05) | 0.00162 ± 1e-05 (W 2.60768e-05) | 0.00168 ± 1.1547e-05 (W 3.12922e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0122 ± 1.18462e-05 (W 5.13741e-05) | 0.01219 ± 1.58219e-05 (W 5.36871e-05) | 0.011359 ± 3.95011e-05 (W 4.62418e-05) | · | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038798 ± 9.26841e-05 (W 4.61216e-05) | 0.038898 ± 0.000135192 (W 3.07929e-05) | 0.039019 ± 0.000328923 (W 8.79329e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090847 ± 0.000111505 (W 0.000753152) | 0.091157 ± 0.000115036 (W 5.63667e-05) | 0.091737 ± 0.00024 (W 7.09225e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.30552 ± 0.000321248 (W 0.0012695) | 0.305301 ± 0.000551794 (W 0.00125546) | 0.302011 ± 0.000656818 (W 0.00104025) | · | · |  |
| `gemm/256x256x256/b1` | 0.729707 ± 0.000818189 (W 0.00100948) | 0.731097 ± 0.00200784 (W 0.00155295) | 0.720038 ± 0.000872873 (W 0.00132551) | · | · |  |
| `gemm/384x384x384/b1` | 2.43397 ± 0.00819455 (W 0.0017536) | 2.43166 ± 0.00379039 (W 0.0062125) | 2.42021 ± 0.00610203 (W 0.00124364) | · | · |  |
| `gemm/512x512x512/b1` | 5.7456 ± 0.00583246 (W 0.00549004) | 5.73457 ± 0.00454311 (W 0.00307056) | 11.5 ± 2.55163 (W 0.400258) | · | 🔵 colmat 2.00× faster than `lapack-aocl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 19.6022 ± 0.0389302 (W 0.0111865) | 19.5798 ± 0.0117495 (W 0.010974) | 19.6622 ± 0.124008 (W 0.0112295) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.794185 ± 0.00101385 (W 0.00139097) | 0.794774 ± 0.0031541 (W 0.0014019) | 0.688128 ± 0.00486359 (W 0.00123702) | · | 🔴 colmat 1.15× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.800825 ± 0.000932541 (W 0.00224253) | 0.800894 ± 0.00676067 (W 0.00211244) | 0.801464 ± 0.00263462 (W 0.00264766) | · | · |  |
| `gemm/4096x64x64/b1` | 0.761156 ± 0.00496917 (W 0.00167224) | 0.766755 ± 0.00266435 (W 0.00117065) | 0.859003 ± 0.00474077 (W 0.00117018) | · | 🔵 colmat 1.13× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.771635 ± 0.00543688 (W 0.00145232) | 0.779986 ± 0.00771429 (W 0.00124738) | 0.726787 ± 0.00824088 (W 0.00102346) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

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
- measured binary SHA-256: `202ff253f4b0ba9bd65022fa1759fd95e0b153d626c880b45981848a832799a3`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-aocl-1t --job-id 10954 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T034722Z-p281.6-after-colmat-kernels-aocl-1t/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2962004 kHz, mean 2976651.399 kHz, median 2976404.0 kHz; max 41 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1347 sample(s))
</details>

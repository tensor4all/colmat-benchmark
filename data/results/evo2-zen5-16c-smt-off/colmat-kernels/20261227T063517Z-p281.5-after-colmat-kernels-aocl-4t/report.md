# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T06:41:27.682598Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.03%, worst 43.62% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 40 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00118 ± 2.3094e-05 (W 2.12132e-05) | 0.002079 ± 8.6122e-05 (W 0.000104163) | 0.00089 ± 2.64575e-05 (W 2.87785e-05) | 🔵 colmat 1.76× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00262 ± 4.04145e-05 (W 3.27109e-05) | 0.01151 ± 0.000483932 (W 0.000756554) | 0.00336 ± 5.03322e-05 (W 3.937e-05) | 🔵 colmat 4.39× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00608 ± 7.0946e-05 (W 3.91152e-05) | 0.037299 ± 0.00902904 (W 0.00878879) | 0.00669 ± 5.23482e-05 (W 5.80517e-05) | 🔵 colmat 6.13× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013949 ± 5.9808e-05 (W 5.32381e-05) | 0.040139 ± 0.00531575 (W 0.0108384) | 0.01351 ± 7.05006e-05 (W 0.000124126) | 🔵 colmat 2.88× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042089 ± 5.52298e-05 (W 5.24147e-05) | 0.078718 ± 0.000560357 (W 0.00330127) | 0.039929 ± 0.000183394 (W 8.19707e-05) | 🔵 colmat 1.87× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097597 ± 0.000765528 (W 0.000294089) | 0.134855 ± 0.0142231 (W 0.0122351) | 0.094827 ± 0.00655402 (W 0.000136272) | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.68 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.31911 ± 0.000456545 (W 0.00147579) | 0.33042 ± 0.00301518 (W 0.00232941) | 0.336249 ± 0.0100308 (W 0.00144282) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.785106 ± 0.00128108 (W 0.00276372) | 0.783675 ± 0.00112597 (W 0.00199045) | 0.96958 ± 0.0222161 (W 0.0112616) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.6146 ± 0.00682703 (W 0.00781913) | 2.61645 ± 0.00354495 (W 0.00671552) | 2.92453 ± 0.21632 (W 0.00692961) | · | · | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133835 ± 0.000560571 (W 0.000541598) | 0.187605 ± 0.000289293 (W 0.00120909) | 0.110246 ± 0.000742732 (W 0.000257253) | 🔵 colmat 1.40× faster than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.145825 ± 0.0106066 (W 0.00211173) | 0.208253 ± 0.000465092 (W 0.0186005) | 0.191964 ± 0.0037482 (W 0.0158369) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.097957 ± 0.00058731 (W 0.000397565) | 0.120247 ± 0.000651598 (W 0.00120419) | 0.098746 ± 0.000447795 (W 0.000913165) | 🔵 colmat 1.23× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.106517 ± 0.000706694 (W 0.000662458) | 0.119596 ± 0.000571168 (W 0.00170188) | 0.116556 ± 0.0023344 (W 0.000751721) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00123 ± 2e-05 (W 2.44949e-05) | 0.00214 ± 0.000117898 (W 0.000128609) | 0.00089 ± 5.7735e-06 (W 3.76829e-05) | 🔵 colmat 1.74× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00258 ± 2.3094e-05 (W 5.47723e-05) | 0.01069 ± 0.000437759 (W 0.000974061) | 0.003399 ± 1.70392e-05 (W 6.22093e-05) | 🔵 colmat 4.14× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00609 ± 5.68624e-05 (W 5.11097e-05) | 0.037908 ± 0.000326007 (W 0.00908941) | 0.006729 ± 6.12127e-05 (W 6.41888e-05) | 🔵 colmat 6.22× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01404 ± 0.000102144 (W 8.27967e-05) | 0.049678 ± 0.00499643 (W 0.0120188) | 0.01366 ± 8.54225e-05 (W 0.000150261) | 🔵 colmat 3.54× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042179 ± 8.49137e-05 (W 9.23861e-05) | 0.077057 ± 0.000671109 (W 0.00231867) | 0.039939 ± 7.86787e-05 (W 7.30082e-05) | 🔵 colmat 1.83× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097977 ± 0.00104333 (W 0.00019804) | 0.128186 ± 0.00679981 (W 0.0130072) | 0.105516 ± 0.00181904 (W 0.00121897) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31981 ± 0.000795372 (W 0.00085879) | 0.32918 ± 0.00555094 (W 0.00288979) | 0.354099 ± 0.0041859 (W 0.0011355) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.784525 ± 0.00509044 (W 0.00311461) | 0.782996 ± 0.00314611 (W 0.00363896) | 1.52781 ± 0.0134099 (W 0.00448414) | · | 🔵 colmat 1.95× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.60074 ± 0.00579749 (W 0.00984658) | 2.6208 ± 0.00638953 (W 0.00704707) | 2.68292 ± 0.260771 (W 0.0040517) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096076 ± 0.000133418 (W 0.00024314) | 0.408657 ± 0.00321382 (W 0.00809691) | 0.099857 ± 0.000575847 (W 0.000595579) | 🔵 colmat 4.25× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.163355 ± 0.000510131 (W 0.00186867) | 0.183885 ± 0.000931213 (W 0.00192019) | 0.178394 ± 0.00359187 (W 0.00595343) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.106597 ± 0.000698403 (W 0.000328863) | 0.119726 ± 0.000732143 (W 0.00178301) | 0.131406 ± 0.00448148 (W 0.00132843) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097387 ± 0.00166224 (W 0.000454753) | 0.121326 ± 0.00171033 (W 0.00176087) | 0.098657 ± 0.000634455 (W 0.00027936) | 🔵 colmat 1.25× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00176 ± 2.08167e-05 (W 4.07456e-05) | 0.00327 ± 5.7735e-06 (W 3.57771e-05) | 0.00258 ± 3.60555e-05 (W 5.1672e-05) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00719 ± 2.08167e-05 (W 1.92354e-05) | 0.019239 ± 0.000150444 (W 0.00109607) | 0.007709 ± 8.66045e-05 (W 8.60941e-05) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020679 ± 5.19615e-06 (W 4.58072e-05) | 0.041219 ± 0.00119585 (W 0.00152403) | 0.021309 ± 0.000120625 (W 9.24565e-05) | 🔵 colmat 1.99× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047128 ± 7.05715e-05 (W 0.000161221) | 0.063898 ± 0.00277253 (W 0.0029095) | 0.047748 ± 0.000157703 (W 8.23426e-05) | 🔵 colmat 1.36× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.156075 ± 0.000752363 (W 0.00125667) | 0.160635 ± 0.00012741 (W 0.00143928) | 0.158685 ± 0.000253246 (W 0.000839065) | · | · |  |
| `gemm/256x256x256/b1` | 0.372608 ± 0.00204998 (W 0.00130715) | 0.382838 ± 0.00138218 (W 0.00140555) | 0.435797 ± 0.000559488 (W 0.00101086) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.2364 ± 0.00208238 (W 0.00340875) | 1.23606 ± 0.00256638 (W 0.00331891) | 1.27453 ± 0.00369535 (W 0.00237329) | · | · |  |
| `gemm/512x512x512/b1` | 2.92567 ± 0.0112618 (W 0.00412138) | 2.92343 ± 0.0112533 (W 0.00388497) | 3.42469 ± 0.0102474 (W 0.00496082) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.98295 ± 0.0499975 (W 0.0094944) | 9.98549 ± 0.0233644 (W 0.00949116) | 13.0725 ± 0.00873404 (W 0.0137563) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.390768 ± 0.00161296 (W 0.00179275) | 0.558613 ± 0.0022614 (W 0.00186833) | 0.396638 ± 0.0101723 (W 0.00111) | 🔵 colmat 1.43× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.409897 ± 0.00204985 (W 0.00181712) | 0.490125 ± 0.000410171 (W 0.00462797) | 0.365098 ± 0.00632563 (W 0.00246139) | 🔵 colmat 1.20× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.375948 ± 0.00107156 (W 0.00102028) | 0.414047 ± 0.00077938 (W 0.00680148) | 0.382008 ± 0.00170537 (W 0.00108563) | 🔵 colmat 1.10× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.382808 ± 0.00320188 (W 0.00144387) | 0.396518 ± 0.000802646 (W 0.00126853) | 0.410357 ± 0.00158187 (W 0.00158723) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00182 ± 1.73205e-05 (W 5.61249e-05) | 0.00328 ± 5.7735e-06 (W 4.27785e-05) | 0.00255 ± 5.85947e-05 (W 3.91178e-05) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00712 ± 4.45758e-05 (W 3.06953e-05) | 0.01885 ± 0.00103382 (W 0.00139466) | 0.00793 ± 4.90951e-05 (W 6.06655e-05) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02069 ± 5.83981e-05 (W 5.99441e-05) | 0.040249 ± 0.00143048 (W 0.00405447) | 0.02153 ± 0.000140962 (W 8.02135e-05) | 🔵 colmat 1.95× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047358 ± 0.000160032 (W 0.000116487) | 0.066248 ± 0.000955528 (W 0.00512292) | 0.050018 ± 3.51188e-05 (W 0.000141468) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.156605 ± 0.000137477 (W 0.000833289) | 0.160115 ± 0.000667443 (W 0.000429846) | 0.165885 ± 0.00025697 (W 0.00071345) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.371498 ± 0.000801848 (W 0.00124694) | 0.383578 ± 0.000445084 (W 0.00186155) | 0.506924 ± 0.00895759 (W 0.00194979) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23351 ± 0.00137424 (W 0.00485009) | 1.23564 ± 0.00150582 (W 0.00199211) | 1.33765 ± 0.00235551 (W 0.00506171) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.9213 ± 0.0140123 (W 0.00346634) | 2.92209 ± 0.00279887 (W 0.00261123) | 3.90128 ± 0.039877 (W 0.00559464) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.01 ± 0.0264091 (W 0.00874642) | 9.96843 ± 0.0140395 (W 0.00922389) | 13.1078 ± 0.0113208 (W 0.00722796) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.34582 ± 0.000310516 (W 0.00117491) | 0.98577 ± 0.0069854 (W 0.00397858) | 0.391237 ± 0.00111934 (W 0.00118929) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.412457 ± 0.00415198 (W 0.00158048) | 0.464025 ± 0.00115142 (W 0.00309848) | 0.413747 ± 0.00408967 (W 0.00189887) | 🔵 colmat 1.13× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.384578 ± 0.00146973 (W 0.00152992) | 0.397418 ± 0.0003095 (W 0.00158618) | 0.468445 ± 0.00195306 (W 0.00189248) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.377488 ± 0.0014988 (W 0.00141534) | 0.403028 ± 0.00330265 (W 0.00512691) | 0.398038 ± 0.00140802 (W 0.00134623) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 5.7735e-06 (W 2.79285e-05) | 0.00173 ± 8.3865e-05 (W 9.08801e-05) | 0.00189 ± 5.50757e-05 (W 9.28978e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.001949 ± 4.03361e-05 (W 6.54217e-05) | 0.00622 ± 0.000276689 (W 0.000871297) | 0.00309 ± 3.60555e-05 (W 8.43339e-05) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00347 ± 1.1547e-05 (W 3.50314e-05) | 0.019429 ± 0.000210713 (W 0.000555079) | 0.00486 ± 1e-05 (W 8.78635e-05) | 🔵 colmat 5.60× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006829 ± 5.04017e-05 (W 4.58508e-05) | 0.044798 ± 0.00442991 (W 0.00407382) | 0.00775 ± 0.000131074 (W 8.71275e-05) | 🔵 colmat 6.56× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021059 ± 6.08276e-06 (W 3.92467e-05) | 0.112036 ± 0.0246028 (W 0.024105) | 0.027079 ± 0.000130692 (W 0.000113583) | 🔵 colmat 5.32× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050968 ± 9.50281e-05 (W 9.66607e-05) | 0.130296 ± 0.0149099 (W 0.0175814) | 0.047358 ± 0.00022902 (W 0.00012318) | 🔵 colmat 2.56× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158216 ± 0.000277705 (W 0.00158975) | 0.227693 ± 0.00472652 (W 0.00423088) | 0.152935 ± 0.000377889 (W 0.000180194) | 🔵 colmat 1.44× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.372828 ± 0.000584323 (W 0.00151002) | 0.448176 ± 0.00670836 (W 0.0151729) | 0.463036 ± 0.0123073 (W 0.00176241) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.29059 ± 0.0045645 (W 0.00501039) | 1.29585 ± 0.00496997 (W 0.00366158) | 1.34375 ± 0.0073609 (W 0.00372074) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064068 ± 0.000758837 (W 0.000358092) | 0.178184 ± 0.000315843 (W 0.00151588) | 0.049029 ± 0.000287855 (W 0.000323021) | 🔵 colmat 2.78× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.049968 ± 0.000485263 (W 0.000251436) | 0.085137 ± 0.000481384 (W 0.0012391) | 0.049569 ± 0.000208567 (W 8.35464e-05) | 🔵 colmat 1.70× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.046978 ± 0.000785562 (W 7.0152e-05) | 0.060978 ± 0.000605337 (W 0.000424064) | 0.047838 ± 0.000122312 (W 0.00103446) | 🔵 colmat 1.30× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052939 ± 0.0011566 (W 0.000277254) | 0.066428 ± 0.000185491 (W 0.00130762) | 0.057128 ± 0.000438444 (W 0.000983753) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1.73205e-05 (W 3.39116e-05) | 0.00173 ± 6.18897e-05 (W 9.04831e-05) | 0.001809 ± 5.70117e-05 (W 6.01664e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 2.87× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00193 ± 3.4641e-05 (W 5.12835e-05) | 0.00589 ± 0.000275518 (W 0.000476594) | 0.00316 ± 2.70247e-05 (W 7.51013e-05) | 🔵 colmat 3.05× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00345 ± 6.50641e-05 (W 4.65854e-05) | 0.019469 ± 0.000260903 (W 0.000799172) | 0.004929 ± 2.85832e-05 (W 9.23699e-05) | 🔵 colmat 5.64× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00684 ± 5.2915e-05 (W 5.38999e-05) | 0.045119 ± 0.000378731 (W 0.000846737) | 0.007809 ± 3.59212e-05 (W 0.000110201) | 🔵 colmat 6.60× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02109 ± 9.45357e-05 (W 2.11258e-05) | 0.114566 ± 0.000779252 (W 0.0245654) | 0.027649 ± 4.04145e-05 (W 0.000168396) | 🔵 colmat 5.43× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.050709 ± 0.000148863 (W 0.000143994) | 0.129156 ± 0.00694172 (W 0.00424656) | 0.048458 ± 0.00010055 (W 0.000539627) | 🔵 colmat 2.55× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158425 ± 7.0946e-05 (W 0.000376922) | 0.225543 ± 0.0048796 (W 0.00576474) | 0.154245 ± 0.00137588 (W 0.000847779) | 🔵 colmat 1.42× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.371928 ± 0.00138085 (W 0.00115632) | 0.444996 ± 0.00807057 (W 0.0198518) | 0.486524 ± 0.0234924 (W 0.00213804) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29291 ± 0.00314562 (W 0.00344927) | 1.29483 ± 0.00450511 (W 0.00489764) | 1.33833 ± 0.00245202 (W 0.00295876) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085378 ± 0.000130908 (W 0.000792894) | 0.244372 ± 0.00108519 (W 0.00195799) | 0.125806 ± 0.000687893 (W 0.000755811) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.057168 ± 0.000536781 (W 0.000958586) | 0.066568 ± 0.000304746 (W 0.000511937) | 0.062729 ± 0.000949253 (W 0.00106894) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.054068 ± 0.00151869 (W 0.000159716) | 0.065508 ± 0.000666808 (W 0.000882954) | 0.058118 ± 0.000515978 (W 0.000990861) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.047118 ± 0.000666941 (W 8.80011e-05) | 0.060338 ± 0.000318277 (W 0.00103265) | 0.047938 ± 0.000126361 (W 0.000897736) | 🔵 colmat 1.28× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00174 ± 3.78594e-05 (W 2.70185e-05) | 0.00267 ± 6.80686e-05 (W 9.1259e-05) | 0.00218 ± 9.0185e-05 (W 0.00012818) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00396 ± 6.1101e-05 (W 4.64457e-05) | 0.01364 ± 0.000460826 (W 0.00096288) | 0.00474 ± 6e-05 (W 5.9306e-05) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0109 ± 1.70392e-05 (W 5.36954e-05) | 0.042668 ± 0.00108751 (W 0.00144096) | 0.01143 ± 3e-05 (W 6.5805e-05) | 🔵 colmat 3.91× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024939 ± 7.82326e-05 (W 4.43644e-05) | 0.044039 ± 0.00851249 (W 0.0080777) | 0.02472 ± 0.000150766 (W 6.68895e-05) | 🔵 colmat 1.77× faster than `faer` (marginal: spread 0.88 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077858 ± 0.000115889 (W 0.000126942) | 0.110467 ± 0.0008281 (W 0.00251697) | 0.077207 ± 0.00023567 (W 0.000190245) | 🔵 colmat 1.42× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.183714 ± 0.00082 (W 0.00105668) | 0.211104 ± 0.000753665 (W 0.00659634) | 0.181025 ± 0.0011298 (W 0.001144) | 🔵 colmat 1.15× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.614541 ± 0.000374086 (W 0.00170205) | 0.6186 ± 0.000526982 (W 0.00285797) | 0.608511 ± 0.00237851 (W 0.00106824) | · | · |  |
| `gemm/512x512x512/b1` | 1.47763 ± 0.00398139 (W 0.00664411) | 1.47754 ± 0.00216943 (W 0.00365391) | 2.05549 ± 0.0396465 (W 0.0144196) | · | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.94633 ± 0.0097434 (W 0.00951756) | 4.94356 ± 0.00205661 (W 0.00963988) | 5.04495 ± 0.0423927 (W 0.00339074) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209334 ± 0.000375948 (W 0.00181537) | 0.282581 ± 0.000591805 (W 0.000809982) | 0.207584 ± 0.00055823 (W 0.00123011) | 🔵 colmat 1.35× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.206523 ± 0.000551936 (W 0.00108786) | 0.261252 ± 0.000149823 (W 0.00802368) | 0.197304 ± 0.00163474 (W 0.00198428) | 🔵 colmat 1.27× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.194434 ± 0.000377403 (W 0.00107877) | 0.218483 ± 0.000951457 (W 0.00136968) | 0.184314 ± 0.00115093 (W 0.000973874) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196044 ± 0.000910293 (W 0.000933557) | 0.203943 ± 0.00115237 (W 0.00161899) | 0.218663 ± 0.00307469 (W 0.000859019) | · | 🔵 colmat 1.12× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00143 ± 2.51661e-05 (W 2.94958e-05) | 0.00282 ± 9.83209e-05 (W 9.67988e-05) | 0.00221 ± 9.71253e-05 (W 8.84262e-05) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00395 ± 4e-05 (W 3.27902e-05) | 0.01292 ± 0.00029023 (W 0.000717273) | 0.004789 ± 3.76431e-05 (W 8.06238e-05) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01077 ± 6.245e-05 (W 4.6285e-05) | 0.043229 ± 0.000266965 (W 0.000485048) | 0.011399 ± 5.82266e-05 (W 7.05216e-05) | 🔵 colmat 4.01× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024909 ± 4.3589e-05 (W 6.58878e-05) | 0.050898 ± 0.00606347 (W 0.00518971) | 0.025279 ± 7.76745e-05 (W 7.72606e-05) | 🔵 colmat 2.04× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077718 ± 0.000170998 (W 0.000120757) | 0.109907 ± 0.000468935 (W 0.00227422) | 0.077867 ± 0.000505206 (W 7.17586e-05) | 🔵 colmat 1.41× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.182954 ± 0.000935361 (W 0.00102557) | 0.211643 ± 0.00454792 (W 0.00668003) | 0.183055 ± 0.000391621 (W 0.00102857) | 🔵 colmat 1.16× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.61644 ± 0.00241417 (W 0.00200126) | 0.61808 ± 0.000803698 (W 0.00248988) | 0.611561 ± 0.000622061 (W 0.00159568) | · | · |  |
| `gemm/512x512x512/b1` | 1.47581 ± 0.00109428 (W 0.00399216) | 1.4768 ± 0.00204876 (W 0.00448116) | 3.63312 ± 0.0194676 (W 0.00646518) | · | 🔵 colmat 2.46× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.95296 ± 0.00796821 (W 0.00953864) | 4.94273 ± 0.00141656 (W 0.0073368) | 5.10783 ± 0.0544877 (W 0.014237) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202733 ± 0.001246 (W 0.00112473) | 0.522494 ± 0.00116992 (W 0.00447193) | 0.173455 ± 0.000849959 (W 0.000849189) | 🔵 colmat 2.58× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.203754 ± 0.000350286 (W 0.000979494) | 0.232503 ± 0.000368646 (W 0.00196239) | 0.223053 ± 0.00284746 (W 0.00225947) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.195214 ± 0.000460471 (W 0.000977866) | 0.203904 ± 0.000785144 (W 0.00132674) | 0.240083 ± 0.00343454 (W 0.00174592) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194553 ± 0.000360037 (W 0.000849177) | 0.216693 ± 0.000205508 (W 0.00252824) | 0.184514 ± 0.000414363 (W 0.000885816) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |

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
- measured binary SHA-256: `734375ccd294e388de79068a668246dd5cd45d9d4d64da4fa83a26c7af9a1872`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-aocl-4t --job-id 4625 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T063517Z-p281.5-after-colmat-kernels-aocl-4t/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2939016.612 kHz, median 2966709.5 kHz; max 47.625 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1171 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (53 sample(s) across 7 cell(s); recorded; run kept).**
</details>

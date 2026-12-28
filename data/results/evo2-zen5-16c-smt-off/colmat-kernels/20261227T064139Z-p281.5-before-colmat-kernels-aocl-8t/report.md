# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T06:47:41.455481Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.27%, worst 96.90% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 45 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.90%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00092 ± 3.05505e-05 (W 1.92354e-05) | 0.002379 ± 4.74377e-05 (W 9.32427e-05) | 0.00089 ± 5.7735e-06 (W 2.88097e-05) | 🔵 colmat 2.59× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00175 ± 3.60555e-05 (W 3.1305e-05) | 0.00471 ± 8.544e-05 (W 0.000140372) | 0.00314 ± 8.88819e-05 (W 7.60276e-05) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.004029 ± 5.27289e-05 (W 5.58319e-05) | 0.00882 ± 6.69104e-05 (W 0.000120291) | 0.00487 ± 0.000170392 (W 0.000146219) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00725 ± 4.96689e-05 (W 4.93072e-05) | 0.069898 ± 0.0172967 (W 0.00195045) | 0.008929 ± 3.56417e-05 (W 0.000140553) | 🔵 colmat 9.64× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02101 ± 2.09841e-05 (W 5.6091e-05) | 0.110797 ± 0.0232467 (W 0.0173505) | 0.021639 ± 7e-05 (W 0.000729697) | 🔵 colmat 5.27× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051849 ± 0.000214314 (W 0.000219666) | 0.163235 ± 0.0115065 (W 0.0352559) | 0.054159 ± 0.000483488 (W 0.000214136) | 🔵 colmat 3.15× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.160065 ± 0.00040104 (W 0.000364047) | 0.241843 ± 0.00313285 (W 0.00649656) | 0.162935 ± 0.00115659 (W 0.000977359) | 🔵 colmat 1.51× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.415257 ± 0.00194008 (W 0.00211943) | 0.472125 ± 0.00414609 (W 0.0123942) | 0.646199 ± 0.0117197 (W 0.0104459) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.34454 ± 0.00626936 (W 0.00994936) | 1.34483 ± 0.00593134 (W 0.00784996) | 1.54331 ± 0.0957904 (W 0.00342262) | · | 🔵 colmat 1.15× faster than `lapack-aocl` (marginal: spread 0.90 of the difference) | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068708 ± 0.000292632 (W 0.000228828) | 0.189384 ± 0.000791896 (W 0.00132026) | 0.072968 ± 0.00156645 (W 0.000218827) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` (marginal: spread 0.73 of the difference) |  |
| `gemm/4096x16x240/b1` | 0.158305 ± 0.000130512 (W 0.00141586) | 0.140936 ± 0.000851058 (W 0.00108783) | 0.140166 ± 0.00153798 (W 0.00728624) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.050209 ± 0.000231172 (W 0.000235687) | 0.095127 ± 0.00069515 (W 0.00416664) | 0.051269 ± 0.000471466 (W 0.000169128) | 🔵 colmat 1.89× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053108 ± 0.000424617 (W 0.000652239) | 0.075558 ± 0.000440122 (W 0.0011355) | 0.063588 ± 0.000501232 (W 0.000329424) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00091 ± 2.64575e-05 (W 4.18115e-05) | 0.0023 ± 2.64575e-05 (W 0.000135093) | 0.00089 ± 1.73205e-05 (W 2.38747e-05) | 🔵 colmat 2.53× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00179 ± 2e-05 (W 2.29608e-05) | 0.00483 ± 3.60555e-05 (W 0.000118158) | 0.00313 ± 2.51661e-05 (W 7.66159e-05) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00354 ± 2.51661e-05 (W 5.76194e-05) | 0.00964 ± 6e-05 (W 0.00023543) | 0.004859 ± 6.02771e-05 (W 0.000156343) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00795 ± 1.18462e-05 (W 4.76057e-05) | 0.067138 ± 0.0159081 (W 0.0158214) | 0.00886 ± 5.50757e-05 (W 0.000167759) | 🔵 colmat 8.45× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022569 ± 4.16333e-05 (W 5.55716e-05) | 0.120197 ± 0.0263614 (W 0.0207598) | 0.021589 ± 6.61085e-05 (W 0.000112028) | 🔵 colmat 5.33× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051378 ± 0.000325111 (W 9.91781e-05) | 0.149725 ± 0.0298829 (W 0.0421374) | 0.052378 ± 0.000766442 (W 0.00092555) | 🔵 colmat 2.91× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.167465 ± 0.000607069 (W 0.00120938) | 0.243682 ± 0.00387035 (W 0.00265225) | 0.167385 ± 0.00268838 (W 0.00158253) | 🔵 colmat 1.46× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.415037 ± 0.000965971 (W 0.00389464) | 0.472445 ± 0.00391181 (W 0.0126229) | 0.63496 ± 0.00361696 (W 0.0109978) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.34311 ± 0.000975244 (W 0.00513328) | 1.34283 ± 0.00337011 (W 0.00631887) | 1.54911 ± 0.148767 (W 0.00304822) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052468 ± 0.000163707 (W 0.00015415) | 0.735907 ± 0.00396564 (W 0.0126843) | 0.054869 ± 0.000453994 (W 0.000411342) | 🔵 colmat 14.03× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.128766 ± 0.000158219 (W 0.00483242) | 0.167075 ± 0.000730895 (W 0.000933948) | 0.166445 ± 0.0111781 (W 0.00658055) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052628 ± 6.65833e-05 (W 3.38703e-05) | 0.075887 ± 9.78621e-05 (W 0.00100438) | 0.064598 ± 0.00110604 (W 0.000305581) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.049629 ± 0.000338935 (W 0.00021572) | 0.096047 ± 0.00091309 (W 0.00697449) | 0.051428 ± 0.0011124 (W 0.000163638) | 🔵 colmat 1.94× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00141 ± 1.52753e-05 (W 2.34521e-05) | 0.00329 ± 5.7735e-06 (W 3.03677e-05) | 0.0027 ± 0.000130512 (W 8.87818e-05) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00429 ± 6.80686e-05 (W 9.36814e-05) | 0.01047 ± 6.55744e-05 (W 9.14073e-05) | 0.0057 ± 8.7178e-05 (W 7.82304e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010949 ± 4.12351e-05 (W 5.0708e-05) | 0.01507 ± 0.000112281 (W 0.000108477) | 0.01255 ± 0.000107858 (W 0.000130001) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025179 ± 4.09919e-05 (W 5.89067e-05) | 0.051319 ± 0.00207093 (W 0.00914861) | 0.028609 ± 9.07377e-05 (W 0.000128957) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078317 ± 0.000227156 (W 9.82003e-05) | 0.116357 ± 0.00228135 (W 0.00253634) | 0.085028 ± 0.000330016 (W 0.000794971) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.187264 ± 0.000255147 (W 0.00125673) | 0.220273 ± 0.00343265 (W 0.00244679) | 0.258482 ± 0.000911939 (W 0.00179274) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.63077 ± 0.00116601 (W 0.00144672) | 0.63067 ± 0.000712835 (W 0.00118237) | 0.680148 ± 0.00212941 (W 0.00246395) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49962 ± 0.00263365 (W 0.0033303) | 1.49553 ± 0.00232436 (W 0.00293753) | 1.98541 ± 0.00214603 (W 0.00515263) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.02084 ± 0.00748903 (W 0.00598502) | 5.03445 ± 0.00730802 (W 0.00519253) | 6.55097 ± 0.0270629 (W 0.00636671) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.220243 ± 0.00269337 (W 0.00104599) | 0.290261 ± 0.00125261 (W 0.00158066) | 0.241173 ± 0.00472138 (W 0.00195521) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.31345 ± 0.000695198 (W 0.00218085) | 0.30629 ± 0.0157396 (W 0.0152349) | 0.281951 ± 0.00257383 (W 0.0297393) | · | 🔴 colmat 1.11× slower than `lapack-aocl` (marginal: spread 0.94 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.188494 ± 0.000845596 (W 0.00119191) | 0.220774 ± 0.010868 (W 0.0158271) | 0.197794 ± 0.000503647 (W 0.00114564) | 🔵 colmat 1.17× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195124 ± 0.00104615 (W 0.00133469) | 0.202034 ± 0.00043879 (W 0.00110608) | 0.239742 ± 0.00211597 (W 0.00129292) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00136 ± 1.78979e-05 (W 4.03733e-05) | 0.00331 ± 1.52753e-05 (W 2.91548e-05) | 0.00261 ± 2.08167e-05 (W 6.07635e-05) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00422 ± 4.58258e-05 (W 3.08253e-05) | 0.010559 ± 7.0406e-05 (W 0.000129481) | 0.0056 ± 5.95007e-05 (W 7.12404e-05) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01111 ± 5.1316e-05 (W 4.26638e-05) | 0.01496 ± 8.5049e-05 (W 0.000130101) | 0.01262 ± 0.000104835 (W 9.14073e-05) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024409 ± 6.4291e-05 (W 6.59265e-05) | 0.055838 ± 0.00221048 (W 0.00831683) | 0.028529 ± 0.000115036 (W 9.85901e-05) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.080148 ± 0.000597093 (W 0.000217829) | 0.115197 ± 0.000280358 (W 0.00238705) | 0.086197 ± 0.000761337 (W 0.00024399) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.197824 ± 0.000557019 (W 0.001273) | 0.214943 ± 0.00476158 (W 0.00334083) | 0.259811 ± 0.00174954 (W 0.00142279) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.63005 ± 0.00226726 (W 0.00371656) | 0.63155 ± 0.00190372 (W 0.003326) | 0.677109 ± 0.00255489 (W 0.00133363) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49486 ± 0.00233093 (W 0.00230524) | 1.49524 ± 0.000961787 (W 0.00202098) | 1.99042 ± 0.00475022 (W 0.00587921) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.01657 ± 0.00874404 (W 0.00673452) | 5.02819 ± 0.00330765 (W 0.0073909) | 6.5915 ± 0.0180372 (W 0.00650701) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188814 ± 0.00038 (W 0.00129261) | 1.57613 ± 0.0129264 (W 0.0172209) | 0.210324 ± 0.00108247 (W 0.001057) | 🔵 colmat 8.35× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.276532 ± 0.0110349 (W 0.00167231) | 0.32574 ± 0.000745676 (W 0.00202039) | 0.33678 ± 0.00191603 (W 0.00154048) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.196734 ± 0.00137525 (W 0.000814055) | 0.201474 ± 0.00096917 (W 0.000644876) | 0.237423 ± 0.00169144 (W 0.00131885) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.188304 ± 0.000908974 (W 0.0010229) | 0.231182 ± 0.00863019 (W 0.0124058) | 0.198574 ± 0.000660782 (W 0.00127597) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 5.7735e-06 (W 2.70185e-05) | 0.00215 ± 5.56776e-05 (W 0.000148762) | 0.00225 ± 2.88675e-05 (W 0.000151723) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 3.57× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.001769 ± 2.09841e-05 (W 4.60673e-05) | 0.00313 ± 6.4291e-05 (W 0.000210574) | 0.00282 ± 3.51188e-05 (W 0.00011297) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.002899 ± 0.000112962 (W 3.43511e-05) | 0.00494 ± 7.20902e-05 (W 0.000197624) | 0.00371 ± 8.32666e-05 (W 7.93108e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00486 ± 7.93725e-05 (W 7.29383e-05) | 0.045508 ± 0.000444271 (W 0.00447004) | 0.00555 ± 0.000106209 (W 0.00011254) | 🔵 colmat 9.36× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01132 ± 8.90524e-05 (W 4.98227e-05) | 0.157246 ± 0.000965132 (W 0.0391316) | 0.01522 ± 5.50757e-05 (W 0.000121471) | 🔵 colmat 13.89× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.02522 ± 0.000131074 (W 5.52476e-05) | 0.204804 ± 0.0461508 (W 0.067027) | 0.025809 ± 8.544e-05 (W 0.000109874) | 🔵 colmat 8.12× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.079617 ± 6.45006e-05 (W 7.53014e-05) | 0.277761 ± 0.05543 (W 0.0567695) | 0.078808 ± 0.000349619 (W 0.000839605) | 🔵 colmat 3.49× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.197473 ± 0.000469607 (W 0.000690004) | 0.384098 ± 0.0145507 (W 0.0514911) | 0.271931 ± 0.022158 (W 0.00318916) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.688909 ± 0.00104534 (W 0.00261442) | 0.800935 ± 0.00272815 (W 0.00688301) | 0.621491 ± 0.00433317 (W 0.0015743) | 🔵 colmat 1.16× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036529 ± 0.000112117 (W 0.000241963) | 0.179534 ± 0.000212392 (W 0.000956265) | 0.054738 ± 0.000361156 (W 0.000328477) | 🔵 colmat 4.91× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.025949 ± 0.000166494 (W 9.44987e-05) | 0.058338 ± 0.00135197 (W 0.00157805) | 0.030039 ± 0.000352326 (W 0.00036245) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.024239 ± 0.000315647 (W 5.19827e-05) | 0.047639 ± 0.00102288 (W 0.000805427) | 0.025669 ± 0.000134536 (W 0.000103214) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027659 ± 0.000654666 (W 0.000548122) | 0.038349 ± 5.50757e-05 (W 0.000180776) | 0.031509 ± 0.000391535 (W 0.000293036) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0006 ± 1.52753e-05 (W 2.94958e-05) | 0.00221 ± 0.000184481 (W 0.000147411) | 0.00225 ± 2.58908e-05 (W 6.26897e-05) | 🔵 colmat 3.68× faster than `faer` | 🔵 colmat 3.75× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00139 ± 3.21455e-05 (W 2.54951e-05) | 0.00312 ± 7.54983e-05 (W 0.000101341) | 0.0029 ± 3.05014e-05 (W 0.000173781) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00239 ± 5.2915e-05 (W 6.33814e-05) | 0.00498 ± 0.000117758 (W 0.000146008) | 0.00381 ± 3.60555e-05 (W 7.0214e-05) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00417 ± 0.000102211 (W 6.81264e-05) | 0.045269 ± 0.0050337 (W 0.00445967) | 0.005599 ± 3.76431e-05 (W 6.49938e-05) | 🔵 colmat 10.86× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011429 ± 3.78594e-05 (W 7.29198e-05) | 0.086618 ± 0.0414566 (W 0.0344087) | 0.01524 ± 6.65833e-05 (W 0.000145867) | 🔵 colmat 7.58× faster than `faer` (marginal: spread 0.96 of the difference) | 🔵 colmat 1.33× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026689 ± 0.000174738 (W 0.000153578) | 0.108326 ± 0.0570562 (W 0.0650632) | 0.025919 ± 0.000185562 (W 0.000159224) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.081838 ± 0.000484259 (W 0.000115153) | 0.271031 ± 0.0200211 (W 0.0227228) | 0.078868 ± 0.000102763 (W 0.00113007) | 🔵 colmat 3.31× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.193424 ± 0.000750089 (W 0.00138241) | 0.360139 ± 0.0600119 (W 0.0594272) | 0.267441 ± 0.00696932 (W 0.00176736) | 🔵 colmat 1.86× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.688319 ± 0.00120981 (W 0.00362317) | 0.806285 ± 0.00435604 (W 0.00635752) | 0.622061 ± 0.00895631 (W 0.00131819) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045578 ± 0.000122202 (W 8.29476e-05) | 0.385858 ± 0.00200192 (W 0.00503879) | 0.065378 ± 0.000266271 (W 0.000319812) | 🔵 colmat 8.47× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.028749 ± 0.000326241 (W 0.000182428) | 0.047429 ± 0.000205468 (W 0.00037957) | 0.033179 ± 0.000276225 (W 0.000409426) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.027409 ± 3.78594e-05 (W 8.66556e-05) | 0.039078 ± 0.00094865 (W 0.000588344) | 0.030919 ± 0.00182041 (W 0.000357487) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` (marginal: spread 0.92 of the difference) | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.0241 ± 3.15753e-05 (W 6.07964e-05) | 0.048698 ± 0.000497896 (W 0.00138891) | 0.025529 ± 0.000118462 (W 0.000134425) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00122 ± 2.64575e-05 (W 3.14197e-05) | 0.00302 ± 0.000190351 (W 0.000144153) | 0.002539 ± 5.50757e-06 (W 7.32612e-05) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00275 ± 4.16333e-05 (W 3.83406e-05) | 0.00765 ± 1.52753e-05 (W 0.00014973) | 0.00376 ± 2.51661e-05 (W 6.1887e-05) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00616 ± 0.000207926 (W 8.7876e-05) | 0.014639 ± 3.25115e-05 (W 0.000152063) | 0.00712 ± 0.000119304 (W 0.00010364) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0126 ± 3.64737e-05 (W 4.59053e-05) | 0.075598 ± 0.000456856 (W 0.0127908) | 0.01409 ± 7.63763e-05 (W 0.000142788) | 🔵 colmat 6.00× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039748 ± 0.00362069 (W 0.00106991) | 0.127586 ± 0.00954967 (W 0.0150973) | 0.040599 ± 0.000185689 (W 0.000247904) | 🔵 colmat 3.21× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.096687 ± 0.000122882 (W 0.000970507) | 0.161555 ± 0.0131902 (W 0.0169302) | 0.098317 ± 0.00382764 (W 0.00143917) | 🔵 colmat 1.67× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.30805 ± 0.000681293 (W 0.000950116) | 0.378928 ± 0.00247006 (W 0.00239658) | 0.311041 ± 0.0027479 (W 0.00183185) | 🔵 colmat 1.23× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.761836 ± 0.00161661 (W 0.00176112) | 0.785945 ± 0.00290936 (W 0.00499086) | 1.73282 ± 0.0316777 (W 0.0260692) | · | 🔵 colmat 2.27× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.51265 ± 0.00841847 (W 0.00953228) | 2.50703 ± 0.00274293 (W 0.00865714) | 2.65223 ± 0.0400361 (W 0.00844751) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102567 ± 0.000238118 (W 0.00020204) | 0.284491 ± 0.00126194 (W 0.00126612) | 0.108936 ± 0.000610063 (W 0.000892868) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.162075 ± 0.000835548 (W 0.00181645) | 0.172164 ± 0.000962511 (W 0.0013034) | 0.175254 ± 0.00077135 (W 0.00540088) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.097947 ± 0.000511892 (W 0.00018735) | 0.143186 ± 0.00240984 (W 0.00504057) | 0.093277 ± 0.000183394 (W 0.000119457) | 🔵 colmat 1.46× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096827 ± 0.000174356 (W 0.000184255) | 0.109867 ± 0.000174872 (W 0.000426571) | 0.123496 ± 9.64365e-05 (W 0.00150183) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00112 ± 1.52753e-05 (W 2.82843e-05) | 0.003099 ± 0.000101933 (W 0.000118929) | 0.00246 ± 3.78594e-05 (W 7.81025e-05) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00248 ± 2.08167e-05 (W 3.24037e-05) | 0.007719 ± 8.6122e-05 (W 8.70994e-05) | 0.003739 ± 6.06658e-05 (W 0.000101839) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006129 ± 1.51767e-05 (W 4.61107e-05) | 0.01461 ± 0.000140119 (W 0.000147649) | 0.00712 ± 2e-05 (W 6.5827e-05) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013149 ± 6.40859e-05 (W 3.68416e-05) | 0.074858 ± 0.0165747 (W 0.0157465) | 0.01403 ± 6.94286e-05 (W 0.000134359) | 🔵 colmat 5.69× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040009 ± 0.000164895 (W 4.89724e-05) | 0.127516 ± 0.0213702 (W 0.020051) | 0.040219 ± 0.000263881 (W 0.000115183) | 🔵 colmat 3.19× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.093887 ± 0.000935165 (W 0.000253772) | 0.183114 ± 0.0278774 (W 0.0144758) | 0.094217 ± 0.00233983 (W 0.000750267) | 🔵 colmat 1.95× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.31724 ± 0.000291433 (W 0.00102448) | 0.377778 ± 0.00155445 (W 0.00301522) | 0.3118 ± 0.000487579 (W 0.00177811) | 🔵 colmat 1.19× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.764366 ± 0.00354336 (W 0.00209449) | 0.794235 ± 0.00345252 (W 0.00440908) | 1.70452 ± 0.0191961 (W 0.0159341) | · | 🔵 colmat 2.23× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.51061 ± 0.00692242 (W 0.0073286) | 2.51061 ± 0.00423833 (W 0.00848968) | 2.65174 ± 0.00458944 (W 0.0107116) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109187 ± 0.000434316 (W 0.000243709) | 0.797445 ± 0.0145583 (W 0.0100592) | 0.094777 ± 0.000412432 (W 0.000302457) | 🔵 colmat 7.30× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.142016 ± 0.000811911 (W 0.00229693) | 0.166125 ± 0.000941754 (W 0.00185772) | 0.165085 ± 0.000140358 (W 0.00187162) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.096667 ± 0.00040501 (W 0.000113225) | 0.109736 ± 0.000279786 (W 0.000906899) | 0.123056 ± 0.00167964 (W 0.00126467) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097717 ± 0.000276827 (W 0.000136452) | 0.142926 ± 0.00243193 (W 0.00241389) | 0.093957 ± 0.000468722 (W 0.000871151) | 🔵 colmat 1.46× faster than `faer` | · |  |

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
- measured binary SHA-256: `33edeeb91b9a3c073a5e32f71b0ab91972ce22bf2737554a0e1282abd1fab417`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-aocl-8t --job-id 4627 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T064139Z-p281.5-before-colmat-kernels-aocl-8t/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2938632.657 kHz, median 2967475.5 kHz; max 53 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1153 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (45 sample(s) across 8 cell(s); recorded; run kept).**
</details>

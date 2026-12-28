# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T05:58:02.459306Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.01%, worst 79.50% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 33 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.75%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001249 ± 2.09841e-05 (W 3.78153e-05) | 0.00238 ± 5.2915e-05 (W 0.000184117) | 0.00077 ± 5.7735e-06 (W 3.04959e-05) | 🔵 colmat 1.91× faster than `faer` | 🔴 colmat 1.62× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00266 ± 8.0829e-05 (W 2.19089e-05) | 0.00475 ± 6.60328e-05 (W 0.000136906) | 0.00572 ± 1.1547e-05 (W 2.90207e-05) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00388 ± 5.56776e-05 (W 3.78153e-05) | 0.00935 ± 9.60902e-05 (W 8.17313e-05) | 0.019159 ± 6.95725e-05 (W 3.32911e-05) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 4.94× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007679 ± 6.1403e-05 (W 4.08656e-05) | 0.042358 ± 0.0165266 (W 0.0151066) | 0.013559 ± 0.000253923 (W 0.000656012) | 🔵 colmat 5.52× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021619 ± 0.000100732 (W 1.91128e-05) | 0.121706 ± 0.00346896 (W 0.00267756) | 0.035619 ± 0.000176163 (W 0.000367398) | 🔵 colmat 5.63× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.052488 ± 0.000416746 (W 0.000273612) | 0.115836 ± 0.0279559 (W 0.0331506) | 0.073648 ± 0.00063264 (W 0.00100485) | 🔵 colmat 2.21× faster than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 1.40× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.161434 ± 0.00031716 (W 0.000168908) | 0.241382 ± 0.000610901 (W 0.00397012) | 0.209653 ± 0.000110259 (W 0.00122071) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.413977 ± 0.00406318 (W 0.00380961) | 0.468905 ± 0.00205582 (W 0.0121861) | 0.492644 ± 0.00199555 (W 0.00211735) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.3448 ± 0.00234906 (W 0.00521248) | 1.34293 ± 0.00210364 (W 0.00613569) | 1.57719 ± 0.00300913 (W 0.00496522) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068338 ± 0.000292973 (W 0.000206543) | 0.188104 ± 0.000781366 (W 0.000701762) | 0.124326 ± 0.00105097 (W 0.000624557) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.128675 ± 0.0175747 (W 0.00147738) | 0.164645 ± 0.000245832 (W 0.00117235) | 0.147515 ± 0.00240084 (W 0.00152817) | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.86 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.051308 ± 0.000145225 (W 0.000172839) | 0.094767 ± 0.00102196 (W 0.00481872) | 0.079877 ± 0.000688573 (W 0.000213413) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053018 ± 0.000379566 (W 0.000122598) | 0.075108 ± 0.000160594 (W 0.000364661) | 0.086527 ± 0.000340735 (W 0.000349358) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00131 ± 1.52753e-05 (W 0.00067056) | 0.00237 ± 2.64575e-05 (W 0.000159763) | 0.00077 ± 5.7735e-06 (W 2.91548e-05) | 🔵 colmat 1.81× faster than `faer` (marginal: spread 0.63 of the difference) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.002889 ± 9.50438e-06 (W 2.40832e-05) | 0.00473 ± 7.63763e-05 (W 8.7225e-05) | 0.00575 ± 1.67432e-05 (W 3.1356e-05) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00376 ± 5.56776e-05 (W 4.29791e-05) | 0.009449 ± 5.2915e-05 (W 0.000100141) | 0.01952 ± 8.07486e-05 (W 7.13043e-05) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 5.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00844 ± 2.08167e-05 (W 5.86617e-05) | 0.041349 ± 0.0164433 (W 0.0161359) | 0.013679 ± 7.93725e-05 (W 0.000305492) | 🔵 colmat 4.90× faster than `faer` (marginal: spread 0.89 of the difference) | 🔵 colmat 1.62× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02296 ± 1.09697e-05 (W 9.29096e-05) | 0.121376 ± 0.000568888 (W 0.0203622) | 0.035699 ± 0.000355106 (W 0.000379249) | 🔵 colmat 5.29× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051668 ± 0.000853124 (W 0.0001339) | 0.152515 ± 0.0071264 (W 0.0330224) | 0.073197 ± 0.000266246 (W 0.000722423) | 🔵 colmat 2.95× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.167625 ± 0.000878873 (W 0.00128421) | 0.242863 ± 0.00172471 (W 0.00440208) | 0.210243 ± 0.000636579 (W 0.00113352) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.415036 ± 0.000248818 (W 0.00321929) | 0.471715 ± 0.00325945 (W 0.0126229) | 0.493414 ± 0.000856874 (W 0.00254705) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.34109 ± 0.00132327 (W 0.0081065) | 1.34364 ± 0.000772167 (W 0.00740412) | 1.58305 ± 0.00594923 (W 0.0194222) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052618 ± 0.000112117 (W 0.00028506) | 0.746816 ± 0.00888359 (W 0.00908549) | 0.102017 ± 0.000375992 (W 0.000154862) | 🔵 colmat 14.19× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.138995 ± 0.00589023 (W 0.000781315) | 0.167115 ± 0.000502504 (W 0.00145085) | 0.192744 ± 0.000454507 (W 0.00216553) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052838 ± 0.000444826 (W 8.27357e-05) | 0.075418 ± 0.000236432 (W 0.000376782) | 0.086257 ± 0.00088679 (W 0.000548998) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051108 ± 0.000151461 (W 0.000258622) | 0.095357 ± 0.00131348 (W 0.00560052) | 0.080687 ± 0.000232659 (W 0.000537672) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00184 ± 4.58258e-05 (W 0.000630849) | 0.00326 ± 1.1547e-05 (W 4.3359e-05) | 0.00457 ± 1.1547e-05 (W 2.55773e-05) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004289 ± 1.12694e-05 (W 3.70702e-05) | 0.01042 ± 9.64365e-05 (W 0.000167676) | 0.010789 ± 8.09135e-05 (W 0.000163527) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01145 ± 7.54983e-05 (W 6.32558e-05) | 0.015039 ± 0.000223681 (W 0.000128282) | 0.02281 ± 7.02163e-05 (W 0.000188746) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025929 ± 4.04145e-05 (W 4.24264e-05) | 0.061048 ± 0.00122598 (W 0.00790277) | 0.037449 ± 0.000165025 (W 0.000374787) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.079017 ± 0.0002582 (W 8.49429e-05) | 0.115907 ± 0.000782803 (W 0.00319249) | 0.114356 ± 0.000624593 (W 0.0011366) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.187384 ± 0.000372201 (W 0.000891164) | 0.219812 ± 0.00183787 (W 0.0038024) | 0.260392 ± 0.000302633 (W 0.000777619) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.62811 ± 0.00391988 (W 0.00379867) | 0.63218 ± 0.000615297 (W 0.00203091) | 0.809434 ± 0.00206979 (W 0.00401425) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.49658 ± 0.002045 (W 0.00503681) | 1.4966 ± 0.00134979 (W 0.00302815) | 1.89633 ± 0.00111103 (W 0.00460982) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.02354 ± 0.00683121 (W 0.00645805) | 5.02346 ± 0.00918531 (W 0.00679486) | 6.45784 ± 0.0374059 (W 0.00625355) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.218203 ± 0.00182705 (W 0.00118027) | 0.289561 ± 0.000849416 (W 0.00119165) | 0.379738 ± 0.000525642 (W 0.00111867) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.272301 ± 0.0234154 (W 0.0185801) | 0.31935 ± 0.000371663 (W 0.00135433) | 0.550902 ± 0.00343121 (W 0.00168965) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 2.02× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.190353 ± 0.000291491 (W 0.000735512) | 0.236442 ± 0.00870947 (W 0.0105542) | 0.260741 ± 0.000857811 (W 0.00110561) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196284 ± 0.000336839 (W 0.00133249) | 0.200114 ± 0.00114977 (W 0.0011664) | 0.2992 ± 0.000493862 (W 0.00158274) | · | 🔵 colmat 1.52× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00183 ± 4.50925e-05 (W 2.75899e-05) | 0.00326 ± 1.52753e-05 (W 4.20714e-05) | 0.00457 ± 3.21455e-05 (W 3.27109e-05) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004569 ± 5.74485e-05 (W 2.52428e-05) | 0.010499 ± 7.0946e-05 (W 0.000152752) | 0.01093 ± 1.47309e-05 (W 0.00016547) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01158 ± 7.50555e-05 (W 4.54346e-05) | 0.015009 ± 7.54983e-05 (W 5.82091e-05) | 0.022829 ± 8.06866e-05 (W 0.000237651) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024989 ± 0.000138601 (W 6.28673e-05) | 0.063328 ± 0.00364649 (W 0.00555226) | 0.037309 ± 8.02081e-05 (W 0.000118858) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.080338 ± 0.000512084 (W 0.000159478) | 0.117606 ± 0.00121583 (W 0.00318568) | 0.114417 ± 0.000517021 (W 0.00117996) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.198153 ± 0.00105507 (W 0.000695995) | 0.218773 ± 0.00221428 (W 0.00305918) | 0.261562 ± 0.00142557 (W 0.00103793) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.63187 ± 0.000366924 (W 0.00187871) | 0.63198 ± 0.00105691 (W 0.00295796) | 0.809984 ± 0.00086954 (W 0.00145611) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.50036 ± 0.00464914 (W 0.00281469) | 1.49542 ± 0.00359375 (W 0.00326513) | 1.90198 ± 0.00261319 (W 0.00323512) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.03127 ± 0.00664309 (W 0.00599978) | 5.01808 ± 0.00552066 (W 0.00636269) | 6.44614 ± 0.0241206 (W 0.0123021) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.187844 ± 0.000334515 (W 0.000224232) | 1.59149 ± 0.00786958 (W 0.0152361) | 0.32475 ± 0.000937795 (W 0.00148043) | 🔵 colmat 8.47× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.31815 ± 0.00054744 (W 0.00634672) | 0.3247 ± 0.00080829 (W 0.00741861) | 0.563642 ± 0.00183404 (W 0.0206707) | · | 🔵 colmat 1.77× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.195744 ± 0.00266659 (W 0.00122512) | 0.200743 ± 0.000501232 (W 0.00136309) | 0.300231 ± 0.000632851 (W 0.00203751) | · | 🔵 colmat 1.53× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.189324 ± 0.000215019 (W 0.000790462) | 0.223422 ± 0.00445224 (W 0.0169257) | 0.262951 ± 0.000699164 (W 0.00125102) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1.52753e-05 (W 3.11448e-05) | 0.00209 ± 7.37111e-05 (W 0.000141845) | 0.00043 ± 1.73205e-05 (W 2.69481e-05) | 🔵 colmat 3.27× faster than `faer` | 🔴 colmat 1.49× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00186 ± 2e-05 (W 3.56371e-05) | 0.0029 ± 0.000164621 (W 0.000143468) | 0.00288 ± 1.1547e-05 (W 2.39625e-05) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0042 ± 3.56417e-05 (W 3.97014e-05) | 0.0049 ± 9.84395e-05 (W 0.000137088) | 0.00956 ± 3.56417e-05 (W 2.88149e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00477 ± 7e-05 (W 0.000771506) | 0.045668 ± 0.00019975 (W 0.0046297) | 0.008229 ± 0.000269679 (W 0.000176457) | 🔵 colmat 9.57× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.0118 ± 7.59408e-05 (W 6.6793e-05) | 0.158875 ± 0.00129734 (W 0.034155) | 0.017599 ± 0.000247266 (W 0.000255709) | 🔵 colmat 13.46× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026169 ± 0.000166433 (W 7.23899e-05) | 0.093367 ± 0.0139133 (W 0.0634592) | 0.034139 ± 0.000140119 (W 0.000569807) | 🔵 colmat 3.57× faster than `faer` (marginal: spread 0.94 of the difference) | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.080337 ± 0.000193753 (W 0.000128399) | 0.270022 ± 0.00398189 (W 0.0519783) | 0.095987 ± 0.000596182 (W 0.000321356) | 🔵 colmat 3.36× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.198024 ± 0.000554737 (W 0.00116054) | 0.400367 ± 0.00827117 (W 0.0583646) | 0.228993 ± 0.00134508 (W 0.00176459) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 0.691359 ± 0.00188981 (W 0.00552963) | 0.805874 ± 0.00116047 (W 0.00850016) | 0.678948 ± 0.0035838 (W 0.0035724) | 🔵 colmat 1.17× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036769 ± 0.00038397 (W 0.000175449) | 0.179634 ± 0.000573835 (W 0.000913264) | 0.058278 ± 0.000802201 (W 0.000683289) | 🔵 colmat 4.89× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.027109 ± 0.000541972 (W 8.25239e-05) | 0.060928 ± 0.00178575 (W 0.00356568) | 0.047749 ± 0.000145717 (W 0.00103902) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.025289 ± 2.64575e-05 (W 6.83374e-05) | 0.047888 ± 0.000860971 (W 0.00145864) | 0.037188 ± 0.000140096 (W 0.000959271) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.0278 ± 0.000171485 (W 0.000195525) | 0.038239 ± 0.00073061 (W 0.000413546) | 0.058438 ± 0.00128772 (W 0.000982151) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.52753e-05 (W 3.4641e-05) | 0.00212 ± 0.000112398 (W 0.000176833) | 0.00043 ± 1.1547e-05 (W 1.43248e-05) | 🔵 colmat 3.42× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00193 ± 5.56776e-05 (W 6.94262e-05) | 0.00318 ± 0.000149332 (W 0.000476372) | 0.00288 ± 0 (W 2.34521e-05) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00301 ± 7.2111e-05 (W 3.36482e-05) | 0.00506 ± 6.97161e-05 (W 0.000147574) | 0.00958 ± 2.47049e-05 (W 2.52052e-05) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.004379 ± 4.50925e-05 (W 6.52702e-05) | 0.045558 ± 0.00026119 (W 0.00435428) | 0.00826 ± 0.000203126 (W 0.000231193) | 🔵 colmat 10.40× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01196 ± 8.07279e-05 (W 2.88496e-05) | 0.089107 ± 0.0407092 (W 0.0396059) | 0.018179 ± 0.000207445 (W 0.000299482) | 🔵 colmat 7.45× faster than `faer` (marginal: spread 0.92 of the difference) | 🔵 colmat 1.52× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027329 ± 4.72582e-05 (W 0.000105688) | 0.183394 ± 0.0537321 (W 0.0639455) | 0.034799 ± 9.0185e-05 (W 0.000769445) | 🔵 colmat 6.71× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.082087 ± 0.000189297 (W 0.00012938) | 0.28768 ± 0.00919126 (W 0.0239746) | 0.097247 ± 0.000422177 (W 0.000293716) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.194454 ± 0.000288444 (W 0.000911222) | 0.389238 ± 0.0145852 (W 0.0108722) | 0.237362 ± 0.00252767 (W 0.000920061) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.687367 ± 0.000553531 (W 0.00368966) | 0.811964 ± 0.00508526 (W 0.0087433) | 0.678178 ± 0.00435776 (W 0.00345519) | 🔵 colmat 1.18× faster than `faer` | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045788 ± 7.13933e-05 (W 7.0337e-05) | 0.387287 ± 0.00668325 (W 0.00457479) | 0.056009 ± 0.000271017 (W 0.000129839) | 🔵 colmat 8.46× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.030309 ± 0.000456545 (W 0.000244949) | 0.047078 ± 0.000343206 (W 0.00063445) | 0.082877 ± 0.00111778 (W 0.00100431) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.027689 ± 0.000715821 (W 0.000149833) | 0.038689 ± 0.000701855 (W 0.000504428) | 0.057728 ± 0.00262592 (W 0.000715563) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.025279 ± 0.000142945 (W 8.18425e-05) | 0.048339 ± 0.00057821 (W 0.00149428) | 0.036929 ± 0.000210713 (W 0.000175377) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00188 ± 1.73205e-05 (W 2.88097e-05) | 0.00315 ± 7.59408e-05 (W 0.00072) | 0.00224 ± 5.7735e-06 (W 3.1305e-05) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00451 ± 4.04145e-05 (W 3.93472e-05) | 0.00772 ± 4.74377e-05 (W 0.000117116) | 0.00524 ± 7.23418e-05 (W 0.000169617) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006089 ± 3.05014e-05 (W 5.49199e-05) | 0.01468 ± 8.0829e-05 (W 0.000155278) | 0.011029 ± 0.000110666 (W 0.000109719) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0131 ± 0.000168049 (W 6.83323e-05) | 0.050348 ± 0.0157371 (W 0.0158233) | 0.017659 ± 9.45163e-05 (W 0.000194287) | 🔵 colmat 3.84× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040288 ± 9.0813e-05 (W 2.85867e-05) | 0.130886 ± 0.00692143 (W 0.0222099) | 0.050879 ± 0.000304511 (W 0.000554469) | 🔵 colmat 3.25× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.097167 ± 6.96443e-05 (W 0.000130794) | 0.160944 ± 0.0246807 (W 0.0122856) | 0.113786 ± 0.000514578 (W 0.000951708) | 🔵 colmat 1.66× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 1.17× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.3086 ± 0.000205994 (W 0.000976181) | 0.380208 ± 0.000724523 (W 0.00384626) | 0.335299 ± 0.00120935 (W 0.00232732) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.764036 ± 0.00172806 (W 0.00263153) | 0.784965 ± 0.00270567 (W 0.00716873) | 0.814793 ± 0.00473373 (W 0.00403975) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.52171 ± 0.0101918 (W 0.00623994) | 2.50962 ± 0.00323403 (W 0.00577648) | 2.6119 ± 0.0107143 (W 0.00797235) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102417 ± 0.000347451 (W 0.000181734) | 0.284971 ± 0.000539556 (W 0.00126091) | 0.152737 ± 0.00126769 (W 0.000735063) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.162575 ± 0.000319191 (W 0.00117023) | 0.172717 ± 0.000183919 (W 0.000752653) | 0.255112 ± 0.000472038 (W 0.00137329) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.099507 ± 0.000187271 (W 8.70057e-05) | 0.141345 ± 0.00174769 (W 0.00570644) | 0.120457 ± 0.000455052 (W 0.000634022) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096307 ± 0.000268514 (W 0.000121984) | 0.109516 ± 0.000329257 (W 0.000163436) | 0.129056 ± 0.0003995 (W 0.00137035) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00151 ± 1.1547e-05 (W 1.92354e-05) | 0.003 ± 4.64794e-05 (W 0.000198947) | 0.00224 ± 1.73205e-05 (W 2.68328e-05) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00339 ± 3.78594e-05 (W 4.46565e-05) | 0.00766 ± 0.000143667 (W 0.000121508) | 0.00533 ± 0.000161205 (W 0.000199417) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00636 ± 2.47049e-05 (W 4.89101e-05) | 0.01463 ± 0.000122231 (W 0.000169226) | 0.01107 ± 0.000130908 (W 0.000188808) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01363 ± 2.08167e-05 (W 5.64562e-05) | 0.064748 ± 0.0167043 (W 0.0177188) | 0.018019 ± 3.19427e-05 (W 0.000133856) | 🔵 colmat 4.75× faster than `faer` (marginal: spread 0.64 of the difference) | 🔵 colmat 1.32× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040409 ± 4.53909e-05 (W 7.08534e-05) | 0.139425 ± 0.0060076 (W 0.00714693) | 0.051749 ± 0.000169343 (W 0.000960007) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.093297 ± 0.000434523 (W 0.000132401) | 0.179774 ± 0.00887788 (W 0.0185909) | 0.115986 ± 0.00067964 (W 0.000482813) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31267 ± 0.000981648 (W 0.00105697) | 0.379258 ± 0.0018766 (W 0.0029085) | 0.338029 ± 0.0008903 (W 0.00172024) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.764835 ± 0.00142073 (W 0.00232849) | 0.789204 ± 0.00616021 (W 0.0034959) | 0.858403 ± 0.00370766 (W 0.00167328) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.50611 ± 0.00958952 (W 0.0118988) | 2.50401 ± 0.00390465 (W 0.00492614) | 2.62241 ± 0.00124633 (W 0.00627739) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109086 ± 0.000130656 (W 0.000250079) | 0.799994 ± 0.00321637 (W 0.00893582) | 0.152465 ± 0.000807523 (W 0.000835828) | 🔵 colmat 7.33× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.141905 ± 0.000498163 (W 0.0020731) | 0.167457 ± 0.00139626 (W 0.00201846) | 0.266731 ± 0.000564505 (W 0.0018887) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.096439 ± 0.000434283 (W 0.000109179) | 0.109596 ± 0.000284628 (W 0.000265897) | 0.139435 ± 0.0014443 (W 0.00149212) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099227 ± 0.000147309 (W 9.98999e-05) | 0.134926 ± 0.0051195 (W 0.005907) | 0.120556 ± 0.000495076 (W 0.00099106) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | `!` between-start range over 5% |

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
- measured binary SHA-256: `5702a169472b545ca4ab202734717b1bf207879a45dfaec6f9d216445a281cdd`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-openblas-8t --job-id 4619 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T055138Z-p281.5-after-colmat-kernels-openblas-8t/`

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
  - 8T: min 2000000 kHz, mean 2922993.795 kHz, median 2969050.0 kHz; max 51.5 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1232 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (96 sample(s) across 7 cell(s); recorded; run kept).**
</details>

# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-29T17:37:53.156254Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.69%, worst 37.90% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 28 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 0.35%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 5.7735e-06 (W 2.28035e-05) | 0.00093 ± 5.7735e-06 (W 2.30261e-05) | 0.00077 ± 1.1547e-05 (W 3.11448e-05) | · | 🔴 colmat 1.26× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00621 ± 6.05007e-05 (W 5.30773e-05) | 0.00621 ± 5.68624e-05 (W 3.42053e-05) | 0.005779 ± 2.3094e-05 (W 2.12179e-05) | · | 🔴 colmat 1.07× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019919 ± 2.51064e-05 (W 2.55402e-05) | 0.019939 ± 5.50757e-05 (W 6.18894e-05) | 0.019519 ± 3.95011e-05 (W 4.40488e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047908 ± 9.54481e-05 (W 6.55233e-05) | 0.047879 ± 0.000137041 (W 0.000174629) | 0.060578 ± 6.4291e-05 (W 4.06202e-05) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.159925 ± 0.000157162 (W 0.00142055) | 0.160325 ± 0.000295376 (W 0.000960359) | 0.194634 ± 0.000275015 (W 0.00130193) | · | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.380728 ± 0.00128339 (W 0.0011003) | 0.379328 ± 0.00113618 (W 0.00107884) | 0.456946 ± 0.000245663 (W 0.00195445) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25403 ± 0.00685614 (W 0.000870114) | 1.26071 ± 0.00854711 (W 0.00186708) | 1.49058 ± 0.00113369 (W 0.00204831) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.95413 ± 0.00458468 (W 0.00148917) | 2.95214 ± 0.0342086 (W 0.00606425) | 3.52515 ± 0.00460924 (W 0.0025811) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.1266 ± 0.203426 (W 0.00937207) | 10.1179 ± 0.00509086 (W 0.00958289) | 11.6918 ± 0.0338269 (W 0.00960347) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.535603 ± 0.0015366 (W 0.00180202) | 0.534053 ± 0.0044554 (W 0.00263009) | 0.6417 ± 0.00268228 (W 0.00188747) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.497135 ± 0.00172026 (W 0.00333414) | 0.502284 ± 0.00447786 (W 0.00724107) | 0.801015 ± 0.0148456 (W 0.0299769) | · | 🔵 colmat 1.61× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.385127 ± 0.00557466 (W 0.0013169) | 0.385968 ± 0.00726555 (W 0.00110729) | 0.513354 ± 0.000516863 (W 0.00143034) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.412498 ± 0.000412553 (W 0.00166004) | 0.414307 ± 0.00224012 (W 0.00123933) | 0.513814 ± 0.00104371 (W 0.0011542) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 0 (W 2.16795e-05) | 0.00095 ± 2.08167e-05 (W 2.28035e-05) | 0.00077 ± 0 (W 2.23607e-05) | · | 🔴 colmat 1.25× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00623 ± 1e-05 (W 5.58408e-05) | 0.00617 ± 5.23482e-05 (W 2.29826e-05) | 0.00575 ± 1.1547e-05 (W 2.52626e-05) | · | 🔴 colmat 1.08× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01987 ± 5.7735e-06 (W 4.70978e-05) | 0.02009 ± 0.000109302 (W 3.66497e-05) | 0.01911 ± 3.72872e-05 (W 3.03364e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.048329 ± 0.000247502 (W 6.47943e-05) | 0.047879 ± 6.55744e-05 (W 0.000636485) | 0.060438 ± 0.000132035 (W 0.000100399) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.159975 ± 0.000636108 (W 0.000843428) | 0.160485 ± 0.000215019 (W 0.000855315) | 0.194933 ± 0.000289114 (W 0.0010855) | · | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.381098 ± 0.0023084 (W 0.00113217) | 0.380028 ± 0.00385648 (W 0.00143748) | 0.454535 ± 0.000125766 (W 0.00137848) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25568 ± 0.00193152 (W 0.00126947) | 1.25624 ± 0.00341422 (W 0.0013656) | 1.48828 ± 0.003117 (W 0.001671) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.95142 ± 0.00947813 (W 0.00216524) | 2.95195 ± 0.00551061 (W 0.010246) | 3.52863 ± 0.00233428 (W 0.00229494) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.1024 ± 0.0167512 (W 0.0127167) | 10.1017 ± 0.0261752 (W 0.0058969) | 11.6798 ± 0.0213811 (W 0.00548105) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.356199 ± 0.000355293 (W 0.00195827) | 0.348969 ± 0.00412858 (W 0.00166762) | 0.631271 ± 0.00241782 (W 0.000807606) | · | 🔵 colmat 1.77× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.511524 ± 0.00118042 (W 0.00306059) | 0.507734 ± 0.00195574 (W 0.00411057) | 0.660669 ± 0.00453152 (W 0.00587611) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.414997 ± 0.00342602 (W 0.0017617) | 0.414177 ± 0.00157674 (W 0.00180606) | 0.515903 ± 0.00122129 (W 0.00124618) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.386098 ± 0.00154047 (W 0.00148975) | 0.391798 ± 0.00707401 (W 0.0010118) | 0.513684 ± 0.00242908 (W 0.00192243) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.003269 ± 1.53948e-05 (W 3.36155e-05) | 0.00325 ± 1e-05 (W 3.03315e-05) | 0.00456 ± 1.73205e-05 (W 2.88097e-05) | · | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023379 ± 0.000195533 (W 5.24423e-05) | 0.023329 ± 6.40859e-05 (W 3.82649e-05) | 0.032609 ± 0.000120554 (W 9.57601e-05) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077797 ± 0.00017493 (W 6.50945e-05) | 0.077647 ± 0.000330419 (W 6.26355e-05) | 0.102097 ± 0.000128582 (W 0.000909386) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186804 ± 0.00144358 (W 0.0009243) | 0.186484 ± 0.000256321 (W 0.000878237) | 0.243023 ± 0.00115944 (W 0.00100279) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.615571 ± 0.00139637 (W 0.00228389) | 0.616471 ± 0.00242409 (W 0.00129995) | 0.788095 ± 0.00181937 (W 0.00152775) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.47598 ± 0.00263042 (W 0.0015002) | 1.46996 ± 0.00579021 (W 0.00180784) | 1.88072 ± 0.00370175 (W 0.0036225) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.87381 ± 0.0116297 (W 0.00818707) | 4.86964 ± 0.00209427 (W 0.00462085) | 6.21884 ± 0.0092034 (W 0.00384805) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5599 ± 0.0262938 (W 0.00681663) | 11.5452 ± 0.00834028 (W 0.00395345) | 14.7194 ± 0.0773877 (W 0.00886809) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.7006 ± 0.0633566 (W 0.0444726) | 39.7258 ± 0.0691548 (W 0.0364167) | 49.1599 ± 0.200735 (W 0.0256504) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.51946 ± 0.00596244 (W 0.00215348) | 1.51317 ± 0.0107766 (W 0.00328017) | 2.56974 ± 0.0138813 (W 0.00796558) | · | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.60094 ± 0.00437462 (W 0.00441077) | 1.60294 ± 0.0118028 (W 0.0104702) | 2.30894 ± 0.00348612 (W 0.00925058) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.48921 ± 0.00422909 (W 0.00173635) | 1.49858 ± 0.00329147 (W 0.00219659) | 1.96302 ± 0.00267139 (W 0.00137625) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51814 ± 0.0020499 (W 0.00202862) | 1.52408 ± 0.00718517 (W 0.00157929) | 2.13343 ± 0.00573213 (W 0.00297059) | · | 🔵 colmat 1.41× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00327 ± 2.3388e-05 (W 3.78153e-05) | 0.00326 ± 5.7735e-07 (W 3.11448e-05) | 0.004549 ± 1.0504e-05 (W 3.12122e-05) | · | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023409 ± 3.05505e-05 (W 3.89641e-05) | 0.023419 ± 0.000100167 (W 4.83136e-05) | 0.032599 ± 4.93288e-05 (W 6.64831e-05) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.078147 ± 0.0003892 (W 0.000849201) | 0.077798 ± 8.544e-05 (W 0.000684431) | 0.102237 ± 0.00012897 (W 0.000420007) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185695 ± 0.00103925 (W 0.000819351) | 0.185224 ± 0.000468583 (W 0.0010136) | 0.243482 ± 0.000854225 (W 0.00157473) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.615661 ± 0.0044539 (W 0.00142993) | 0.619711 ± 0.00392174 (W 0.00116974) | 0.788605 ± 0.000572975 (W 0.00126756) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.47224 ± 0.0023217 (W 0.00121356) | 1.47422 ± 0.00498079 (W 0.00174145) | 1.88053 ± 0.0128882 (W 0.00113226) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.87222 ± 0.00817842 (W 0.0100818) | 4.86977 ± 0.0100832 (W 0.00315234) | 6.21216 ± 0.0193366 (W 0.010179) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5547 ± 0.00808534 (W 0.0127827) | 11.5568 ± 0.0403594 (W 0.0142397) | 14.669 ± 0.0323258 (W 0.00868755) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.7402 ± 0.0328744 (W 0.0415172) | 39.6702 ± 0.0579759 (W 0.0209507) | 49.2223 ± 0.196383 (W 0.0427018) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35518 ± 0.00135808 (W 0.00101666) | 1.35587 ± 0.00226645 (W 0.00294671) | 2.02953 ± 0.00897979 (W 0.00248446) | · | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.60075 ± 0.00249288 (W 0.00268065) | 1.60634 ± 0.000900428 (W 0.0031052) | 2.32946 ± 0.0036693 (W 0.00308724) | · | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.51765 ± 0.00238968 (W 0.00162774) | 1.51611 ± 0.00512044 (W 0.00248676) | 2.12646 ± 0.00217503 (W 0.00208804) | · | 🔵 colmat 1.40× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.49092 ± 0.00804204 (W 0.00179331) | 1.50026 ± 0.00435645 (W 0.00297122) | 1.96243 ± 0.0018111 (W 0.00184566) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 5.7735e-06 (W 2.34521e-05) | 0.000549 ± 5.50757e-06 (W 2.38747e-05) | 0.00043 ± 5.7735e-06 (W 1.64317e-05) | · | 🔴 colmat 1.33× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00305 ± 0 (W 1.94936e-05) | 0.00305 ± 1.1547e-05 (W 1.94936e-05) | 0.00288 ± 5.7735e-06 (W 2.77705e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009809 ± 1.12694e-05 (W 2.5044e-05) | 0.0098 ± 1.57162e-05 (W 2.5499e-05) | 0.00954 ± 5.7735e-06 (W 2.62145e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024429 ± 7.53459e-05 (W 0.000201892) | 0.024579 ± 9.07377e-05 (W 0.000194243) | 0.027029 ± 7.57188e-05 (W 0.000204483) | · | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077848 ± 8.41249e-05 (W 6.29309e-05) | 0.077837 ± 0.000266478 (W 0.000654253) | 0.084638 ± 0.000580293 (W 0.000505587) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.186554 ± 0.000805129 (W 0.00101176) | 0.186335 ± 0.000405278 (W 0.000939202) | 0.198594 ± 0.000187262 (W 0.0012995) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.620251 ± 0.0010473 (W 0.00131254) | 0.622571 ± 0.00104711 (W 0.00157753) | 0.657419 ± 0.00274743 (W 0.00100551) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.46373 ± 0.00434973 (W 0.00204978) | 1.46666 ± 0.00499849 (W 0.00150343) | 1.55716 ± 0.0135114 (W 0.00142131) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.05018 ± 0.0433662 (W 0.00195473) | 4.99167 ± 0.0508056 (W 0.0144934) | 5.12979 ± 0.0362414 (W 0.00752196) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.228593 ± 0.00310936 (W 0.00139744) | 0.234443 ± 0.00679018 (W 0.000822166) | 0.297791 ± 0.00019 (W 0.00113258) | · | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.193384 ± 0.000510327 (W 0.00102566) | 0.195284 ± 0.000404846 (W 0.00146475) | 0.260682 ± 0.000706272 (W 0.00111058) | · | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.188584 ± 0.00267343 (W 0.00105888) | 0.186494 ± 0.00362265 (W 0.00120432) | 0.222023 ± 0.00427383 (W 0.00159199) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.207294 ± 0.000395892 (W 0.00107144) | 0.208264 ± 0.00129384 (W 0.00113358) | 0.258782 ± 0.0038866 (W 0.00105029) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 5.7735e-06 (W 3.04959e-05) | 0.00053 ± 1.1547e-05 (W 1.88468e-05) | 0.00045 ± 1.1547e-05 (W 1.78885e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.24× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00304 ± 1.1547e-05 (W 2.23875e-05) | 0.00303 ± 5.7735e-06 (W 2.34776e-05) | 0.00288 ± 1e-05 (W 2.54951e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00977 ± 8.66025e-05 (W 2.80571e-05) | 0.0098 ± 3.64737e-05 (W 3.56413e-05) | 0.00952 ± 2.25167e-05 (W 2.84658e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024329 ± 7.13933e-05 (W 7.47014e-05) | 0.0245 ± 0.000147604 (W 7.98073e-05) | 0.026429 ± 6.98594e-05 (W 8.9422e-05) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.078038 ± 0.000276388 (W 6.98019e-05) | 0.077998 ± 0.000214119 (W 0.00013872) | 0.083618 ± 0.000214119 (W 0.000117142) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.187134 ± 0.000627482 (W 0.000905108) | 0.186955 ± 0.000666371 (W 0.000851766) | 0.195774 ± 0.000424617 (W 0.000869227) | · | · |  |
| `gemm/384x384x384/b1` | 0.620831 ± 0.00174661 (W 0.00163429) | 0.623191 ± 0.00326437 (W 0.00106504) | 0.665269 ± 0.00462256 (W 0.00174763) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.46204 ± 0.0176938 (W 0.00167254) | 1.46659 ± 0.0102054 (W 0.00143719) | 1.52445 ± 0.00477484 (W 0.00157815) | · | · |  |
| `gemm/768x768x768/b1` | 5.10488 ± 0.0780009 (W 0.00251701) | 5.02826 ± 0.0230151 (W 0.00220432) | 5.06812 ± 0.0346997 (W 0.0144911) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.336019 ± 0.00101059 (W 0.00182515) | 0.33719 ± 0.00067278 (W 0.00184244) | 0.278011 ± 0.00382916 (W 0.00115213) | · | 🔴 colmat 1.21× slower than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.219333 ± 0.00020502 (W 0.00129904) | 0.217353 ± 0.000495614 (W 0.00141252) | 0.425236 ± 0.0202292 (W 0.00274246) | · | 🔵 colmat 1.94× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.207184 ± 0.00183088 (W 0.000925117) | 0.205953 ± 0.000448297 (W 0.00104124) | 0.259972 ± 0.00203328 (W 0.00162979) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.185664 ± 0.000714794 (W 0.00097697) | 0.184704 ± 0.000856524 (W 0.000715786) | 0.222073 ± 0.00476888 (W 0.00127144) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00164 ± 1.52753e-05 (W 1.73205e-05) | 0.0016 ± 1.52753e-05 (W 2.34521e-05) | 0.00223 ± 1.1547e-05 (W 2.94958e-05) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012219 ± 2.00083e-05 (W 4.13679e-05) | 0.01216 ± 1.78979e-05 (W 5.03617e-05) | 0.014839 ± 5.50757e-06 (W 4.73635e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038758 ± 2.62742e-05 (W 3.89897e-05) | 0.038649 ± 6.08276e-05 (W 4.75847e-05) | 0.044719 ± 9.01499e-05 (W 6.25803e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091217 ± 0.000101489 (W 9.8387e-05) | 0.091097 ± 0.000332616 (W 6.94982e-05) | 0.103687 ± 0.000193202 (W 0.00021443) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.30614 ± 0.000768802 (W 0.00108254) | 0.3067 ± 0.00094118 (W 0.000799213) | 0.33474 ± 0.000417553 (W 0.00119138) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.732747 ± 0.000892263 (W 0.00132434) | 0.735317 ± 0.00168049 (W 0.000999365) | 0.793075 ± 0.00552886 (W 0.00107733) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.44172 ± 0.00976246 (W 0.00190832) | 2.4394 ± 0.021869 (W 0.0028212) | 2.57047 ± 0.0028807 (W 0.00200372) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 5.74052 ± 0.0198497 (W 0.00146554) | 5.76634 ± 0.0202166 (W 0.00868284) | 6.11239 ± 0.013166 (W 0.00853705) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 19.6827 ± 0.036467 (W 0.0108613) | 19.6771 ± 0.0499615 (W 0.0146624) | 20.1111 ± 0.0582293 (W 0.0200521) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.769376 ± 0.00321296 (W 0.00153886) | 0.766926 ± 0.00174966 (W 0.00157686) | 0.899282 ± 0.0010916 (W 0.00148959) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.801095 ± 0.00357546 (W 0.00563683) | 0.804085 ± 0.00682178 (W 0.00150069) | 1.12352 ± 0.00247728 (W 0.00138544) | · | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.773155 ± 0.00202366 (W 0.00132519) | 0.769696 ± 0.000311341 (W 0.00143826) | 0.893472 ± 0.00151381 (W 0.000881539) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.769796 ± 0.00502308 (W 0.00210759) | 0.762836 ± 0.00516737 (W 0.001189) | 0.956319 ± 0.000691867 (W 0.000755828) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00163 ± 5.7735e-06 (W 2.94958e-05) | 0.0016 ± 1e-05 (W 2.34521e-05) | 0.00223 ± 0 (W 2.28954e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012189 ± 1.70392e-05 (W 4.19321e-05) | 0.012179 ± 1.12694e-05 (W 5.02125e-05) | 0.01484 ± 5.17397e-05 (W 3.75673e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038809 ± 9.16515e-05 (W 2.70185e-05) | 0.038679 ± 4.04145e-05 (W 2.8376e-05) | 0.044979 ± 6.95725e-05 (W 0.000100281) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091357 ± 0.000399137 (W 6.81909e-05) | 0.091228 ± 0.000188654 (W 0.000679303) | 0.102317 ± 0.000161967 (W 0.000749567) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.30624 ± 0.00134601 (W 0.00121446) | 0.30631 ± 0.00100777 (W 0.000932351) | 0.331899 ± 0.000564686 (W 0.0012788) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.735367 ± 0.00368744 (W 0.00117123) | 0.732436 ± 0.000245439 (W 0.00115997) | 0.795265 ± 0.00188446 (W 0.00118477) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.4413 ± 0.00268558 (W 0.00667034) | 2.44289 ± 0.0074141 (W 0.00220296) | 2.55602 ± 0.00990293 (W 0.0035028) | · | · |  |
| `gemm/512x512x512/b1` | 5.76 ± 0.00288804 (W 0.0023577) | 5.7562 ± 0.0078002 (W 0.00187056) | 6.02163 ± 0.0124251 (W 0.0106017) | · | · |  |
| `gemm/768x768x768/b1` | 19.7234 ± 0.0174029 (W 0.0172812) | 19.6708 ± 0.0427051 (W 0.0187181) | 20.356 ± 0.173461 (W 0.0129724) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.796975 ± 5.55908e-05 (W 0.00159637) | 0.800055 ± 0.00201148 (W 0.00138652) | 0.93932 ± 0.00388297 (W 0.00150094) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.807144 ± 0.00689335 (W 0.00198433) | 0.803335 ± 0.00301755 (W 0.00167309) | 1.14106 ± 0.00333242 (W 0.00137469) | · | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.761886 ± 0.00862211 (W 0.00171016) | 0.761066 ± 0.00310077 (W 0.00116169) | 0.95826 ± 0.00199956 (W 0.00185326) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.771246 ± 0.00595362 (W 0.00133439) | 0.773346 ± 0.00227888 (W 0.00153621) | 0.894521 ± 0.000209836 (W 0.00160821) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00447 ± 2e-05 (W 2.54008e-05) | 0.0053 ± 4.04145e-05 (W 2.2698e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00591 ± 2.08167e-05 (W 8.58673e-05) | 0.004889 ± 0.000162225 (W 5.6473e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01517 ± 5.55908e-05 (W 9.11499e-05) | 0.02218 ± 7.20902e-05 (W 7.89759e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.019709 ± 0.00015308 (W 9.09467e-05) | 0.016719 ± 0.000156526 (W 7.09317e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.033269 ± 6.65833e-05 (W 9.02452e-05) | 0.052268 ± 0.00122034 (W 0.00151571) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048739 ± 0.000196359 (W 0.00105246) | 0.041548 ± 0.000679353 (W 0.00145565) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.060358 ± 0.000226053 (W 9.78264e-05) | 0.164105 ± 0.00138377 (W 0.00132091) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.100976 ± 0.000469021 (W 0.000373809) | 0.105527 ± 0.00131628 (W 0.0014981) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.283662 ± 0.00211576 (W 0.00119898) | 1.61493 ± 0.0034975 (W 0.00639744) | - | 🔵 colmat 5.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.536154 ± 0.00460363 (W 0.00313191) | 0.622121 ± 0.00281976 (W 0.00224029) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.83797 ± 0.00605165 (W 0.00346756) | 13.5604 ± 0.0495415 (W 0.0451197) | - | 🔵 colmat 7.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.70954 ± 0.00712716 (W 0.00281167) | 5.31331 ± 0.0144335 (W 0.00833344) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.181764 ± 0.000376342 (W 0.00144053) | 0.551882 ± 0.0027566 (W 0.0023264) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.201663 ± 0.000981056 (W 0.00284079) | 0.284351 ± 0.00204804 (W 0.00355419) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.57126 ± 0.0170767 (W 0.0164864) | 25.0027 ± 0.070042 (W 0.0490005) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.97782 ± 0.0465831 (W 0.0533518) | 10.0743 ± 0.0393931 (W 0.0211907) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.10121 ± 0.0247728 (W 0.0136614) | 69.5591 ± 1.16041 (W 0.082742) | - | 🔵 colmat 13.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 8.00676 ± 0.0194469 (W 0.0671706) | 12.7092 ± 0.264092 (W 0.0201613) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.160405 ± 0.000666658 (W 0.00110968) | 2.09186 ± 0.0137112 (W 0.0132615) | - | 🔵 colmat 13.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.265002 ± 0.00187639 (W 0.00226881) | 0.31674 ± 0.00115214 (W 0.00151126) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00255 ± 5.7735e-06 (W 1.51658e-05) | 0.00266 ± 2.08167e-05 (W 1.22474e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00213 ± 2.3094e-05 (W 1.51658e-05) | 0.0023 ± 5.7735e-06 (W 2.42116e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008489 ± 7.19745e-05 (W 8.3721e-05) | 0.019049 ± 0.000141811 (W 3.59333e-05) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00747 ± 6.35085e-06 (W 4.83549e-05) | 0.01112 ± 6.08276e-06 (W 3.61843e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017909 ± 6.98594e-05 (W 5.32663e-05) | 0.101497 ± 0.000289885 (W 0.00103287) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.016379 ± 2.51064e-05 (W 5.89347e-05) | 0.020119 ± 0.000139177 (W 4.91253e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.031659 ± 3.51188e-05 (W 0.000131795) | 0.181514 ± 8.3668e-05 (W 0.000784321) | - | 🔵 colmat 5.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.033699 ± 9.53939e-05 (W 0.000356202) | 0.041079 ± 0.000206374 (W 0.000280018) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.160945 ± 0.000353836 (W 0.00168075) | 0.471926 ± 0.00139714 (W 0.0020313) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.175084 ± 0.000746458 (W 0.000963107) | 0.211183 ± 0.00231689 (W 0.000626528) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.02708 ± 0.0251591 (W 0.00425431) | 2.0731 ± 0.00192772 (W 0.00530013) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.04644 ± 0.002675 (W 0.00161031) | 1.79366 ± 0.0151636 (W 0.00305604) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0046 ± 2.3094e-05 (W 2.90379e-05) | 0.00569 ± 0.00013 (W 3.7446e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00668 ± 2.6839e-05 (W 4.29092e-05) | 0.00553 ± 4.58258e-05 (W 2.74991e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01409 ± 6.4291e-05 (W 6.00442e-05) | 0.022829 ± 1.52753e-05 (W 3.88098e-05) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02031 ± 8.72372e-05 (W 7.23001e-05) | 0.01731 ± 0.00014167 (W 0.000140304) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.029449 ± 5.2915e-05 (W 0.000106442) | 0.051408 ± 0.0003245 (W 0.000122553) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049138 ± 0.00106107 (W 0.00176313) | 0.040938 ± 0.000176976 (W 0.00166372) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.054078 ± 0.00013 (W 0.000262584) | 0.116026 ± 0.00287615 (W 0.002381) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.076257 ± 0.000331512 (W 0.000147008) | 0.106167 ± 0.000465081 (W 0.000985447) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.262232 ± 0.000942401 (W 0.00117632) | 1.15573 ± 0.00335466 (W 0.00553607) | - | 🔵 colmat 4.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.364909 ± 0.00162748 (W 0.00191276) | 0.440227 ± 0.00151054 (W 0.00219493) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.84542 ± 0.00497395 (W 0.00293986) | 9.06744 ± 0.0371571 (W 0.0265158) | - | 🔵 colmat 4.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.00844 ± 0.0429791 (W 0.00261726) | 4.39685 ± 0.0186087 (W 0.0108571) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00359 ± 3.05505e-05 (W 5.35724e-05) | 0.00395 ± 6.4291e-05 (W 1.78101e-05) | 0.00476 ± 6.02771e-05 (W 7.05691e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00453 ± 0.000193993 (W 9.91464e-05) | 0.00482 ± 4.04145e-05 (W 3.97492e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01315 ± 0.000131149 (W 0.000151282) | 0.01427 ± 9.83209e-05 (W 9.30231e-05) | 0.01852 ± 0.000115846 (W 9.95957e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01549 ± 0.000150932 (W 0.000141161) | 0.01619 ± 0.000244943 (W 7.81556e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.028999 ± 9.29157e-05 (W 0.000177116) | 0.031489 ± 7.50555e-05 (W 0.000157321) | 0.040719 ± 0.000115326 (W 9.98213e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037969 ± 6.18897e-05 (W 0.000360104) | 0.039889 ± 8.55395e-05 (W 0.00150337) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.054989 ± 0.000253687 (W 0.000207418) | 0.059889 ± 0.000349009 (W 0.0013726) | 0.079228 ± 0.0004895 (W 0.000814912) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.084997 ± 0.000424771 (W 0.00110288) | 0.091098 ± 0.00121248 (W 0.000303205) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.280391 ± 0.000537364 (W 0.00121003) | 0.364658 ± 0.00062586 (W 0.00241825) | 0.391938 ± 0.00172924 (W 0.00170943) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.467795 ± 0.00355683 (W 0.00159512) | 0.524174 ± 0.000903099 (W 0.00199153) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.66491 ± 0.00275915 (W 0.00203022) | 2.55435 ± 0.000767398 (W 0.00432624) | 2.2567 ± 0.00147227 (W 0.00175511) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 2.442 ± 0.0105258 (W 0.00453952) | 3.29974 ± 0.00824842 (W 0.00798896) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.122896 ± 0.000658405 (W 0.00100031) | 0.216433 ± 0.000661128 (W 0.00161362) | 0.123716 ± 0.000641327 (W 0.00121043) | 🔵 colmat 1.76× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129086 ± 0.00119039 (W 0.00135126) | 0.224643 ± 0.00108744 (W 0.00263421) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.49406 ± 0.0169825 (W 0.00392755) | 5.81361 ± 0.0195324 (W 0.00671247) | 4.7885 ± 0.0158097 (W 0.00211136) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 4.53275 ± 0.0210924 (W 0.00937243) | 5.91737 ± 0.000283438 (W 0.0112242) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.61004 ± 0.0112169 (W 0.00668774) | 7.24581 ± 0.0175952 (W 0.0160851) | 9.32576 ± 0.0447443 (W 0.00904214) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.74789 ± 0.0211036 (W 0.00773584) | 6.23926 ± 0.00926725 (W 0.0110044) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.179294 ± 0.00103123 (W 0.000881845) | 0.171905 ± 0.00101208 (W 0.00123737) | 0.399947 ± 0.000621316 (W 0.00142117) | · | 🔵 colmat 2.23× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.189224 ± 0.000879223 (W 0.00123247) | 0.177994 ± 0.000903929 (W 0.00184204) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00169 ± 1.1547e-05 (W 8.94427e-06) | 0.00184 ± 5.7735e-06 (W 8.94427e-06) | 0.00189 ± 5.03322e-05 (W 4.45107e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.002129 ± 1.70392e-05 (W 2.23607e-05) | 0.00226 ± 2.3094e-05 (W 2.91548e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00603 ± 0.000268887 (W 1.92925e-05) | 0.00994 ± 0.00117635 (W 2.61381e-05) | 0.00776 ± 9.60902e-05 (W 7.65389e-05) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0073 ± 0.000260576 (W 4.15114e-05) | 0.01097 ± 1.58219e-05 (W 2.9177e-05) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01364 ± 0.0004494 (W 3.82008e-05) | 0.01768 ± 0.000107037 (W 3.03364e-05) | 0.017679 ± 3.95011e-05 (W 7.5002e-05) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01601 ± 0.000431448 (W 5.81403e-05) | 0.019639 ± 7.37111e-05 (W 5.52114e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025939 ± 4.16333e-05 (W 3.42053e-05) | 0.033279 ± 0.000374477 (W 5.98331e-05) | 0.033349 ± 0.000136053 (W 8.84873e-05) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.029769 ± 6.02771e-05 (W 7.46994e-05) | 0.036889 ± 9.60902e-05 (W 5.33854e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.136636 ± 0.000134288 (W 0.00164722) | 0.148245 ± 0.000413482 (W 0.00102024) | 0.175274 ± 0.00025697 (W 0.00122424) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.147005 ± 8.95005e-05 (W 0.0010091) | 0.163485 ± 0.000537773 (W 0.00115837) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.937851 ± 0.00394078 (W 0.00150773) | 0.925881 ± 0.0122275 (W 0.0113523) | 1.1392 ± 0.00304751 (W 0.00253711) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.93322 ± 0.00186328 (W 0.0013199) | 0.973179 ± 0.00321644 (W 0.000670689) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00415 ± 1.73205e-05 (W 2.14523e-05) | 0.00419 ± 5.19615e-06 (W 2.04499e-05) | 0.004859 ± 2.62742e-05 (W 4.92869e-05) | · | 🔵 colmat 1.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005219 ± 2.0664e-05 (W 2.13354e-05) | 0.0052 ± 4.16333e-05 (W 7.61853e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01335 ± 8.5049e-05 (W 8.24154e-05) | 0.014149 ± 0.000209523 (W 3.66783e-05) | 0.01803 ± 0.000206495 (W 0.000871775) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01552 ± 0.000100002 (W 5.65712e-05) | 0.01644 ± 0.000119709 (W 9.86423e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02918 ± 5.87963e-05 (W 0.000115132) | 0.030859 ± 6.08276e-05 (W 8.13634e-05) | 0.040868 ± 0.000155725 (W 8.39536e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.038529 ± 0.000110151 (W 0.00154615) | 0.039479 ± 0.000143075 (W 0.00156701) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.054539 ± 0.00028724 (W 0.000730385) | 0.055678 ± 0.000783411 (W 0.000156186) | 0.077048 ± 0.000345302 (W 0.000100808) | · | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.058408 ± 0.000255572 (W 0.000150875) | 0.089457 ± 0.000951262 (W 0.00111399) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.276641 ± 0.0032482 (W 0.00123736) | 0.306691 ± 0.00124444 (W 0.00128305) | 0.385778 ± 0.00109891 (W 0.00102596) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.296281 ± 0.000357957 (W 0.00114536) | 0.343889 ± 0.00156195 (W 0.00168532) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.663 ± 0.0224437 (W 0.00378086) | 2.22777 ± 0.0041408 (W 0.00400807) | 2.2243 ± 0.00681407 (W 0.00295222) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.70828 ± 0.00295193 (W 0.0024953) | 2.38267 ± 0.00319508 (W 0.00469031) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0093 ± 7.93725e-05 (W 4.25817e-05) | 0.00695 ± 4.55741e-05 (W 3.1356e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01089 ± 0.000173926 (W 5.91126e-05) | 0.00761 ± 2.64575e-05 (W 4.83859e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.033138 ± 1.53948e-05 (W 0.000758307) | 0.031769 ± 0.00019975 (W 0.000126965) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039219 ± 9.55528e-05 (W 0.000238634) | 0.030829 ± 0.000211266 (W 0.00124339) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.077107 ± 0.000216703 (W 0.000822351) | 0.076688 ± 0.000224515 (W 0.000140272) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.126666 ± 0.000385746 (W 0.00179133) | 0.106667 ± 0.000570141 (W 0.00120611) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.144586 ± 0.000482321 (W 0.000775744) | 0.360649 ± 0.00175198 (W 0.00134163) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.248642 ± 0.000727003 (W 0.00164852) | 0.242442 ± 0.00164131 (W 0.00217072) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.839804 ± 0.00137049 (W 0.00312801) | 3.30337 ± 0.00720584 (W 0.0154842) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.28861 ± 0.00223502 (W 0.00267951) | 1.54352 ± 0.031559 (W 0.00285479) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.39533 ± 0.00662107 (W 0.00572464) | 17.2886 ± 0.0648598 (W 0.0260758) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 6.94204 ± 0.0200783 (W 0.00845764) | 8.86671 ± 0.0546552 (W 0.00804813) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.446236 ± 0.00359269 (W 0.00207775) | 0.918281 ± 0.0128048 (W 0.0115248) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.473205 ± 0.00316254 (W 0.0012086) | 0.533173 ± 0.00436524 (W 0.00118401) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 18.0099 ± 0.0816256 (W 0.0245412) | 51.0341 ± 0.234162 (W 0.1266) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 19.8303 ± 0.00581799 (W 0.0488342) | 26.0588 ± 0.132762 (W 0.0461222) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.2542 ± 0.020649 (W 0.0202454) | 81.2996 ± 9.26875 (W 0.0778337) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 20.9174 ± 0.133004 (W 0.0634067) | 25.8619 ± 2.6159 (W 0.0471233) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.451156 ± 0.00261815 (W 0.00128585) | 2.40243 ± 0.0138286 (W 0.00299232) | - | 🔵 colmat 5.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.541983 ± 0.00140522 (W 0.00168893) | 0.566642 ± 0.00366208 (W 0.00140179) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00392 ± 2.46374e-05 (W 2.09332e-05) | 0.00603 ± 1.73205e-05 (W 1.24579e-05) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00342 ± 1.73205e-05 (W 3.12282e-05) | 0.00352 ± 1.52753e-05 (W 2.53614e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018109 ± 1.47309e-05 (W 0.000111411) | 0.046359 ± 0.000173782 (W 0.000104629) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017149 ± 7.9689e-05 (W 0.000114286) | 0.02036 ± 7.91854e-05 (W 4.05869e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044498 ± 0.000301143 (W 8.97792e-05) | 0.267962 ± 0.00014376 (W 0.000655238) | - | 🔵 colmat 6.02× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.043668 ± 9.50281e-05 (W 8.76088e-05) | 0.047558 ± 0.000194679 (W 0.000104567) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.089327 ± 0.000387256 (W 0.00109544) | 0.487405 ± 0.00175503 (W 0.000970994) | - | 🔵 colmat 5.46× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.092047 ± 0.000420278 (W 5.22494e-05) | 0.101207 ± 0.000527671 (W 0.000749507) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.512904 ± 0.00184951 (W 0.00153689) | 1.32478 ± 0.00159421 (W 0.00102511) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.507814 ± 0.00374528 (W 0.0013874) | 0.610631 ± 0.00976325 (W 0.00194263) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 3.05517 ± 0.0101129 (W 0.00295001) | 4.70681 ± 0.0112123 (W 0.00391949) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 3.28034 ± 0.00986117 (W 0.0683975) | 3.78185 ± 0.00571503 (W 0.00536755) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00941 ± 3.751e-05 (W 2.17555e-05) | 0.00759 ± 8.18535e-05 (W 5.1674e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01189 ± 1.52753e-05 (W 5.14704e-05) | 0.00839 ± 3.76431e-05 (W 4.43757e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031879 ± 7.63763e-05 (W 4.9295e-05) | 0.032249 ± 0.000207926 (W 0.000188335) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.041199 ± 0.000177314 (W 9.64531e-05) | 0.032199 ± 0.000105357 (W 0.000163615) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.073408 ± 0.000186815 (W 0.000132077) | 0.078778 ± 0.000417165 (W 0.000326335) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.093727 ± 0.000156205 (W 0.000643623) | 0.109286 ± 0.00121533 (W 0.0016141) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.137346 ± 0.000252032 (W 0.000833857) | 0.251942 ± 0.000855005 (W 0.00162452) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.183124 ± 0.00131644 (W 0.00181113) | 0.238412 ± 0.000182155 (W 0.00284612) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.819094 ± 0.00370507 (W 0.00146558) | 2.55662 ± 0.0182117 (W 0.00843215) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.95702 ± 0.00211117 (W 0.0011761) | 1.13858 ± 0.0189406 (W 0.00196949) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.25931 ± 0.0119455 (W 0.00317474) | 13.2569 ± 0.00350288 (W 0.0318409) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 6.13014 ± 0.00541302 (W 0.0148454) | 7.28903 ± 0.00911317 (W 0.00785835) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008239 ± 9.54481e-05 (W 8.9617e-05) | 0.00652 ± 3.56417e-05 (W 4.43757e-05) | 0.0069 ± 5.55608e-05 (W 3.81733e-05) | 🔴 colmat 1.26× slower than `faer` | 🔴 colmat 1.19× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00962 ± 3.05505e-05 (W 5.56264e-05) | 0.00769 ± 2e-05 (W 5.22896e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030389 ± 0.00014 (W 0.000110995) | 0.026369 ± 2.60832e-05 (W 4.96608e-05) | 0.030279 ± 8.0829e-05 (W 8.59069e-05) | 🔴 colmat 1.15× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034699 ± 0.000510294 (W 0.000228044) | 0.029729 ± 0.000261024 (W 7.63544e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.073207 ± 0.000495086 (W 0.000781117) | 0.066548 ± 0.000215948 (W 0.000288409) | 0.078117 ± 0.000139787 (W 0.000110088) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.118037 ± 0.00125938 (W 0.00120704) | 0.106377 ± 0.00174561 (W 0.0028242) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.141096 ± 0.00148075 (W 0.000708838) | 0.138365 ± 0.000207534 (W 0.00058564) | 0.159955 ± 0.000345881 (W 0.00134917) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.231333 ± 0.00085049 (W 0.00138245) | 0.220123 ± 0.000448476 (W 0.00132224) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.819694 ± 0.00398323 (W 0.00109352) | 0.896642 ± 0.00462982 (W 0.00227913) | 1.00152 ± 0.00177945 (W 0.00287836) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 1.20859 ± 0.0051044 (W 0.00279009) | 1.28395 ± 0.00433085 (W 0.00758201) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.18568 ± 0.0189692 (W 0.0058705) | 5.46583 ± 0.01433 (W 0.00521868) | 6.46322 ± 0.0151709 (W 0.00778293) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 6.62612 ± 0.0265629 (W 0.00284552) | 7.02526 ± 0.00860143 (W 0.00598076) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.380748 ± 0.0026598 (W 0.00179571) | 0.435226 ± 0.00374247 (W 0.0017877) | 0.380408 ± 0.00129167 (W 0.00131039) | 🔵 colmat 1.14× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.397587 ± 0.000585603 (W 0.00140794) | 0.456706 ± 0.0142263 (W 0.00164057) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 15.4132 ± 0.0109226 (W 0.0134189) | 16.2572 ± 0.0228879 (W 0.0238448) | 17.6298 ± 0.0381428 (W 0.0120909) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 15.6753 ± 0.0396203 (W 0.0195866) | 16.6742 ± 0.0188846 (W 0.011503) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 17.1904 ± 0.133168 (W 0.0185567) | 18.0036 ± 0.0535693 (W 0.0336802) | 24.0307 ± 1.43079 (W 0.0240805) | · | 🔵 colmat 1.40× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 17.8179 ± 0.0389964 (W 0.0191886) | 17.0131 ± 0.0901013 (W 0.019856) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.451436 ± 0.0020151 (W 0.0013779) | 0.441597 ± 0.000914894 (W 0.00168857) | 0.62918 ± 0.00126718 (W 0.0012219) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.470325 ± 0.000846865 (W 0.00111884) | 0.462305 ± 0.000746291 (W 0.00137195) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.002809 ± 2.09841e-05 (W 2.07894e-05) | 0.00303 ± 3.05505e-05 (W 1.94936e-05) | 0.00321 ± 5.1316e-05 (W 4.17037e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00349 ± 7e-05 (W 2.80214e-05) | 0.00351 ± 5.7735e-06 (W 3.16228e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.014749 ± 3.45977e-05 (W 5.3715e-05) | 0.01886 ± 0.000335872 (W 3.52321e-05) | 0.014609 ± 4.12351e-05 (W 3.77929e-05) | 🔵 colmat 1.28× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01693 ± 4.7648e-05 (W 9.04837e-05) | 0.020079 ± 8.14453e-05 (W 4.57307e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038748 ± 0.000117205 (W 7.35677e-05) | 0.043608 ± 0.000408363 (W 4.34316e-05) | 0.039009 ± 0.000219317 (W 5.54977e-05) | 🔵 colmat 1.13× faster than `faer` | · |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043028 ± 5.55908e-05 (W 0.000113839) | 0.047158 ± 0.000126083 (W 9.71097e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077517 ± 0.000282011 (W 0.000101456) | 0.087987 ± 0.000161658 (W 0.000262746) | 0.081687 ± 6.20511e-05 (W 0.000214157) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.084357 ± 7.49689e-05 (W 0.000106261) | 0.093007 ± 0.000266333 (W 0.000618991) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.459315 ± 0.000950116 (W 0.00154419) | 0.505944 ± 0.00175392 (W 0.0032449) | 0.549573 ± 0.0014585 (W 0.00223435) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.480405 ± 0.00319751 (W 0.00127452) | 0.531743 ± 0.00612531 (W 0.00146249) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.89268 ± 0.00742242 (W 0.00307202) | 2.97606 ± 0.00454507 (W 0.00121455) | 3.73099 ± 0.011917 (W 0.00298093) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 3.13082 ± 0.00890463 (W 0.00551828) | 3.0609 ± 0.0042148 (W 0.0033759) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00901 ± 2.12211e-05 (W 2.04034e-05) | 0.00702 ± 2.64575e-05 (W 3.1132e-05) | 0.00762 ± 4.39356e-05 (W 4.39568e-05) | 🔴 colmat 1.28× slower than `faer` | 🔴 colmat 1.18× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01048 ± 4.32474e-05 (W 4.57624e-05) | 0.00827 ± 4.50925e-05 (W 4.98116e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032769 ± 0.000298664 (W 0.000117175) | 0.027809 ± 6e-05 (W 9.26024e-05) | 0.032599 ± 0.000115902 (W 5.89067e-05) | 🔴 colmat 1.18× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.036199 ± 8.55589e-05 (W 6e-05) | 0.030799 ± 0.000239653 (W 7.44997e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.076088 ± 0.000575876 (W 0.000133725) | 0.069548 ± 0.00167071 (W 0.000916288) | 0.082887 ± 0.00048775 (W 0.000138475) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.119486 ± 0.000447102 (W 0.00144412) | 0.107477 ± 0.000990505 (W 0.00170707) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.150225 ± 0.000777967 (W 0.00104535) | 0.135695 ± 0.00068133 (W 0.00176995) | 0.171444 ± 0.000475721 (W 0.00110705) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.234093 ± 0.00133402 (W 0.0017159) | 0.216233 ± 0.000811008 (W 0.00209641) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.849593 ± 0.00722454 (W 0.0014562) | 0.859973 ± 0.00170462 (W 0.00226374) | 1.06698 ± 0.0122554 (W 0.00198935) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.884941 ± 0.00907157 (W 0.00150474) | 0.864313 ± 0.000597286 (W 0.00142976) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.25055 ± 0.00346936 (W 0.00452168) | 5.42567 ± 0.0186417 (W 0.00898398) | 6.66199 ± 0.0636088 (W 0.00810818) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 5.55065 ± 0.00648815 (W 0.0260865) | 5.42729 ± 0.010228 (W 0.00967957) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00422 ± 3e-05 (W 4.3359e-05) | 0.005 ± 2.12211e-05 (W 2.53614e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00548 ± 4e-05 (W 5.3937e-05) | 0.00476 ± 3.49333e-05 (W 9.44458e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01295 ± 8.14453e-05 (W 4.98327e-05) | 0.021379 ± 0.000180943 (W 8.98677e-05) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017269 ± 6.05007e-05 (W 0.00012115) | 0.014849 ± 0.00011537 (W 0.000140336) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026929 ± 4.04145e-05 (W 7.93927e-05) | 0.050299 ± 0.000795542 (W 0.00158064) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036839 ± 5.7735e-05 (W 0.000212673) | 0.031119 ± 0.000213854 (W 0.0001396) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.044749 ± 0.000421545 (W 0.000192627) | 0.095477 ± 0.0026084 (W 0.000866643) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.061428 ± 0.00047606 (W 0.000237843) | 0.057228 ± 0.00028006 (W 0.000769123) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.192553 ± 0.000164895 (W 0.0010395) | 0.94831 ± 0.00385926 (W 0.0060458) | - | 🔵 colmat 4.92× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.346909 ± 0.00186492 (W 0.00156501) | 0.366709 ± 0.00172012 (W 0.00139689) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.97978 ± 0.00402405 (W 0.000684945) | 6.98961 ± 0.0251622 (W 0.0115046) | - | 🔵 colmat 7.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.72986 ± 0.00909252 (W 0.00705358) | 2.33246 ± 0.119869 (W 0.00404411) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.189634 ± 0.000765441 (W 0.00126454) | 0.506843 ± 0.00319529 (W 0.00137147) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.157805 ± 0.000632218 (W 0.00129137) | 0.194223 ± 0.00501837 (W 0.00561429) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.81459 ± 0.0222774 (W 0.00657468) | 17.0909 ± 0.117855 (W 0.0252243) | - | 🔵 colmat 4.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.97503 ± 0.0523762 (W 0.0583297) | 5.86245 ± 0.026587 (W 0.0147345) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.95254 ± 0.00162793 (W 0.00121525) | 42.8486 ± 0.405545 (W 0.0719132) | - | 🔵 colmat 14.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.94872 ± 0.00990986 (W 0.062411) | 10.5252 ± 2.00626 (W 0.020769) | - | 🔵 colmat 1.77× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.107007 ± 0.000365591 (W 0.00102611) | 2.05821 ± 0.00408828 (W 0.0201903) | - | 🔵 colmat 19.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.230483 ± 0.00187642 (W 0.000905043) | 0.287781 ± 0.00203158 (W 0.00170185) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00218 ± 9.29157e-05 (W 1.81659e-05) | 0.00262 ± 2.51661e-05 (W 1.51658e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00174 ± 1.1547e-05 (W 2.60768e-05) | 0.0017 ± 5.7735e-06 (W 2.07364e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00829 ± 0.000712068 (W 4.52902e-05) | 0.018899 ± 0.000168622 (W 2.1594e-05) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00673 ± 3.64737e-05 (W 1.28919e-05) | 0.00671 ± 3.05505e-05 (W 2.17071e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01683 ± 7.99396e-05 (W 6.4135e-05) | 0.099717 ± 0.000158219 (W 7.62509e-05) | - | 🔵 colmat 5.92× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013309 ± 4.39356e-05 (W 5.33132e-05) | 0.01289 ± 0.000100583 (W 4.10768e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.028809 ± 9.50438e-05 (W 3.53553e-05) | 0.176605 ± 0.0002005 (W 0.000661269) | - | 🔵 colmat 6.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.023629 ± 9.16515e-05 (W 6.9514e-05) | 0.023449 ± 0.00139087 (W 6.01598e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.116477 ± 0.00088088 (W 0.000169709) | 0.409497 ± 0.000462461 (W 0.000977753) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.124926 ± 0.000450592 (W 0.00163752) | 0.124456 ± 0.000352326 (W 0.00141198) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.678789 ± 0.00562515 (W 0.00663048) | 1.23291 ± 0.00368657 (W 0.00139783) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.62686 ± 0.00765456 (W 0.00165838) | 0.769106 ± 0.0352766 (W 0.00144063) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00475 ± 6.45781e-05 (W 2.64575e-05) | 0.0055 ± 0.000442233 (W 3.14674e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00645 ± 2.04206e-05 (W 3.28055e-05) | 0.00536 ± 3.60555e-05 (W 0.000103427) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012819 ± 0.000115182 (W 2.97708e-05) | 0.021799 ± 0.000627402 (W 0.00024855) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018589 ± 9.71253e-05 (W 5.0777e-05) | 0.015409 ± 4e-05 (W 4.82732e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024829 ± 0.000150111 (W 0.000108075) | 0.049599 ± 0.000469646 (W 7.28787e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.036659 ± 0.000185203 (W 6.06234e-05) | 0.031089 ± 0.000130767 (W 5.80517e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.039929 ± 0.000280416 (W 9.64427e-05) | 0.091537 ± 0.00239283 (W 0.000115677) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063098 ± 0.000207926 (W 0.000171006) | 0.057248 ± 0.000219393 (W 0.000126859) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.169725 ± 0.000164621 (W 0.00129156) | 0.518654 ± 0.00343008 (W 0.0031116) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.269351 ± 0.000622744 (W 0.00147659) | 0.291861 ± 0.00252237 (W 0.00200799) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.886742 ± 0.00840358 (W 0.00401458) | 5.12296 ± 0.0244545 (W 0.0123586) | - | 🔵 colmat 5.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.37544 ± 0.00296896 (W 0.00730918) | 1.91335 ± 0.00362986 (W 0.00294386) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00335 ± 2.51661e-05 (W 3.53553e-05) | 0.003619 ± 0.00013631 (W 1.92354e-05) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00422 ± 1.1547e-05 (W 3.11448e-05) | 0.0046 ± 6.75056e-05 (W 5.48835e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011589 ± 0.000178858 (W 5.83892e-05) | 0.012 ± 0.00011537 (W 0.000140699) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01301 ± 0.000147751 (W 0.00010053) | 0.014159 ± 0.000108214 (W 6.76631e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023549 ± 0.000234307 (W 0.000132617) | 0.02569 ± 0.000282348 (W 0.00149823) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.02635 ± 0.000179723 (W 0.000151974) | 0.029449 ± 7.63763e-05 (W 0.000125639) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.043179 ± 0.000261534 (W 0.000279904) | 0.046249 ± 0.000239563 (W 0.000186551) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.046728 ± 0.000281839 (W 0.000212662) | 0.052358 ± 0.000327415 (W 0.000287796) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.195704 ± 0.000381262 (W 0.00101391) | 0.204774 ± 0.000314325 (W 0.00113248) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.281361 ± 0.00264625 (W 0.00136326) | 0.299051 ± 0.00164746 (W 0.00141149) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.05098 ± 0.00271126 (W 0.00144634) | 1.25992 ± 0.00516296 (W 0.00327864) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.43183 ± 0.00173359 (W 0.00324532) | 1.68322 ± 0.0027446 (W 0.00302493) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085877 ± 9e-05 (W 0.00107205) | 0.149225 ± 0.000845833 (W 0.00198433) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.088967 ± 0.000560215 (W 0.00115219) | 0.153035 ± 0.000902334 (W 0.00214287) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.58311 ± 0.0113988 (W 0.00310447) | 3.51436 ± 0.0471784 (W 0.00843705) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.63116 ± 0.00506384 (W 0.00420208) | 3.57534 ± 0.0515202 (W 0.00809318) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 3.7379 ± 0.00761701 (W 0.00371917) | 3.47505 ± 0.00631697 (W 0.00472762) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.71853 ± 0.00948305 (W 0.00317641) | 3.4652 ± 0.0092115 (W 0.00642727) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.154635 ± 0.000895243 (W 0.00110786) | 0.147416 ± 0.00164819 (W 0.00126093) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.158125 ± 0.000181751 (W 0.00102302) | 0.152045 ± 0.00174548 (W 0.000623773) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00132 ± 0 (W 1.05451e-05) | 0.00108 ± 0.000109697 (W 8.94427e-06) | - | 🔴 colmat 1.22× slower than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00174 ± 5.7735e-06 (W 2.16795e-05) | 0.0017 ± 1.52753e-05 (W 3.74166e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00568 ± 0.000745426 (W 1.30384e-05) | 0.0056 ± 7.23418e-05 (W 1.37186e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.006679 ± 8.16721e-05 (W 2.4984e-05) | 0.00682 ± 2.08167e-05 (W 2.40666e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.011 ± 2.12211e-05 (W 3.09225e-05) | 0.010729 ± 5.74485e-05 (W 2.33302e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013049 ± 3.61985e-05 (W 5.88668e-05) | 0.0131 ± 0.000810514 (W 3.52179e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.019729 ± 4.89932e-05 (W 3.54725e-05) | 0.01939 ± 0.000181853 (W 3.55415e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.023219 ± 9.50438e-05 (W 3.99775e-05) | 0.023659 ± 0.000200749 (W 4.55653e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.089068 ± 0.00011358 (W 0.000904901) | 0.086677 ± 0.00227442 (W 0.000582871) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.100347 ± 0.000185831 (W 0.000862978) | 0.103317 ± 0.002467 (W 0.000188609) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.486735 ± 0.00246615 (W 0.00206174) | 0.474715 ± 0.00149369 (W 0.0014365) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.525144 ± 0.00251989 (W 0.00226669) | 0.538573 ± 0.00152542 (W 0.00148231) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00406 ± 4.16333e-05 (W 2.48837e-05) | 0.00395 ± 2.3094e-05 (W 1.83902e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00508 ± 1.1547e-05 (W 4.14729e-05) | 0.0049 ± 3.21455e-05 (W 3.96232e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01231 ± 0.000224812 (W 9.31198e-05) | 0.01233 ± 3.10966e-05 (W 3.61137e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01394 ± 9.71253e-05 (W 6.10762e-05) | 0.014439 ± 0.000149868 (W 5.0629e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024629 ± 0.000164895 (W 4.27691e-05) | 0.025389 ± 0.000204206 (W 5.60464e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.026739 ± 9.23418e-05 (W 0.00011556) | 0.0291 ± 0.000156387 (W 0.000116319) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.042399 ± 0.000751421 (W 0.000846501) | 0.044388 ± 0.000236897 (W 0.00172615) | - | · | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045858 ± 0.00081596 (W 0.00019697) | 0.050659 ± 0.000336299 (W 6.23001e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.192254 ± 0.000392088 (W 0.00125211) | 0.194233 ± 0.000917364 (W 0.00135204) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.199674 ± 0.00134101 (W 0.00126301) | 0.220023 ± 0.000716624 (W 0.000914189) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.0341 ± 0.000582933 (W 0.00179482) | 1.18632 ± 0.00402609 (W 0.00204137) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.06889 ± 0.00365065 (W 0.00297076) | 1.29658 ± 0.00835452 (W 0.00342772) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0069 ± 4.89932e-05 (W 2.22081e-05) | 0.00662 ± 5.45008e-05 (W 3.03315e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008259 ± 5.54106e-05 (W 4.45006e-05) | 0.00634 ± 2.51661e-05 (W 6.35232e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.023689 ± 0.000120652 (W 5.65093e-05) | 0.028039 ± 4.04145e-05 (W 0.000112086) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028549 ± 0.000150997 (W 0.000173387) | 0.022589 ± 2.64575e-05 (W 0.000125129) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.052768 ± 7.55667e-05 (W 8.00331e-05) | 0.067788 ± 0.000644438 (W 0.000214241) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.069477 ± 0.000276117 (W 0.00155616) | 0.055519 ± 7.3146e-05 (W 0.00259753) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.096397 ± 0.000210317 (W 0.000732004) | 0.189654 ± 0.000780833 (W 0.0012469) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.115816 ± 0.00027371 (W 0.000914708) | 0.135956 ± 0.000492826 (W 0.00115452) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.482815 ± 0.00141468 (W 0.00151292) | 1.74965 ± 0.0141644 (W 0.0061278) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.758486 ± 0.00130347 (W 0.00214377) | 0.766315 ± 0.00463729 (W 0.00350034) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.98074 ± 0.0105386 (W 0.00701208) | 14.3943 ± 0.0674123 (W 0.023905) | - | 🔵 colmat 4.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.14122 ± 0.0202608 (W 0.00947871) | 5.96742 ± 0.0287902 (W 0.00743161) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.359299 ± 0.00106422 (W 0.00142125) | 0.61152 ± 0.00356066 (W 0.00407958) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.340499 ± 0.00307756 (W 0.00136424) | 0.33954 ± 0.00257796 (W 0.00272307) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 10.025 ± 0.00466005 (W 0.0482469) | 26.5845 ± 0.119204 (W 0.0431144) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.4486 ± 0.0615764 (W 0.0623397) | 12.9423 ± 0.0262087 (W 0.0156984) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.2842 ± 0.0232258 (W 0.0135936) | 77.1637 ± 0.134337 (W 0.0985909) | - | 🔵 colmat 8.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 12.7245 ± 0.0218147 (W 0.0328493) | 15.533 ± 1.87227 (W 0.0273773) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.289751 ± 0.000888669 (W 0.00115947) | 2.34576 ± 0.00512769 (W 0.0106635) | - | 🔵 colmat 8.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.385668 ± 0.000218251 (W 0.00144708) | 0.440066 ± 0.0015601 (W 0.00154696) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00851 ± 6.08276e-06 (W 5.48835e-05) | 0.00599 ± 1.52753e-05 (W 1.3274e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0081 ± 3.21455e-05 (W 3.55851e-05) | 0.00805 ± 2.51661e-05 (W 4.77211e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047028 ± 6.86319e-05 (W 9.06879e-05) | 0.046099 ± 0.000119304 (W 0.000667314) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044698 ± 0.000115023 (W 0.000794246) | 0.044649 ± 7.3328e-05 (W 0.000151642) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070738 ± 0.000175024 (W 0.000831102) | 0.294581 ± 0.000350506 (W 0.00074437) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067038 ± 0.000165025 (W 0.000145534) | 0.067808 ± 9.96511e-05 (W 0.000661642) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.127676 ± 0.000417253 (W 0.000668939) | 0.529463 ± 0.00055981 (W 0.000982714) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.125106 ± 0.000482369 (W 0.000462846) | 0.126546 ± 0.000265651 (W 0.000378002) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.479325 ± 0.000568243 (W 0.00239631) | 1.24985 ± 0.00173146 (W 0.00173648) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.444946 ± 0.00190139 (W 0.0027703) | 0.474455 ± 0.00325982 (W 0.00142326) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.23263 ± 0.00184538 (W 0.00256513) | 3.75657 ± 0.00336608 (W 0.00428433) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 2.06768 ± 0.00292247 (W 0.00207871) | 2.79714 ± 0.00424007 (W 0.00490478) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00753 ± 1.73205e-05 (W 2.65744e-05) | 0.00722 ± 4.16333e-05 (W 2.30911e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00929 ± 1.00167e-05 (W 3.58232e-05) | 0.0072 ± 3.05505e-05 (W 1.95243e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.023379 ± 0.000136591 (W 5.72215e-05) | 0.029959 ± 0.000354284 (W 2.38747e-05) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.029589 ± 0.000145717 (W 5.36656e-05) | 0.023769 ± 7.14866e-05 (W 4.69915e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.051168 ± 0.000110604 (W 8.24093e-05) | 0.068568 ± 0.000525167 (W 0.00139238) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.069978 ± 0.000115036 (W 0.00167043) | 0.057078 ± 0.00074272 (W 0.0016049) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.091777 ± 0.000120139 (W 0.000880613) | 0.143195 ± 0.00142211 (W 0.00215736) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.116316 ± 0.000351046 (W 0.000703044) | 0.137676 ± 0.000740351 (W 0.000972478) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.463395 ± 0.000714521 (W 0.00141335) | 1.29372 ± 0.00313968 (W 0.00618048) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.582902 ± 0.00271552 (W 0.00136951) | 0.590681 ± 0.0017136 (W 0.00151042) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.9391 ± 0.00428132 (W 0.0019153) | 9.87151 ± 0.018033 (W 0.00836386) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.39611 ± 0.0122356 (W 0.0105985) | 5.13074 ± 0.00772792 (W 0.00699143) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.005919 ± 4.50592e-05 (W 5.21747e-05) | 0.0053 ± 2.85832e-05 (W 4.12335e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00696 ± 2.3094e-05 (W 4.5225e-05) | 0.00623 ± 4.04145e-05 (W 3.12922e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021559 ± 4.20357e-05 (W 0.000128831) | 0.019359 ± 7.81025e-05 (W 5.6527e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02404 ± 0.000148763 (W 0.000116083) | 0.021669 ± 0.000164794 (W 7.32687e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.048618 ± 0.000201272 (W 0.000215384) | 0.045269 ± 0.000235394 (W 0.00023191) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.057609 ± 0.000110123 (W 0.00175578) | 0.053888 ± 0.000103346 (W 0.00146242) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.093567 ± 0.000428291 (W 0.000306154) | 0.087467 ± 0.000340955 (W 0.000359785) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099247 ± 0.000281603 (W 0.0008071) | 0.120016 ± 0.0004405 (W 0.000133342) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.491794 ± 0.000721318 (W 0.00149714) | 0.473655 ± 0.00356556 (W 0.00194148) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.682099 ± 0.00104482 (W 0.00236275) | 0.665678 ± 0.00136481 (W 0.0016224) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.00677 ± 0.00753155 (W 0.00303138) | 3.24323 ± 0.00341539 (W 0.00467054) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.78591 ± 0.0149803 (W 0.00244887) | 3.95357 ± 0.011446 (W 0.0128389) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.256411 ± 0.000612968 (W 0.0013932) | 0.269512 ± 0.000606987 (W 0.00106624) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.269062 ± 0.000388887 (W 0.00134964) | 0.279212 ± 0.000345066 (W 0.00120902) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.50472 ± 0.000960397 (W 0.012275) | 8.70342 ± 0.0110784 (W 0.00881379) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.629 ± 0.0141689 (W 0.0119315) | 8.80395 ± 0.00931911 (W 0.0104747) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.78636 ± 0.00939712 (W 0.00985297) | 9.25216 ± 0.0341907 (W 0.00807149) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 9.9467 ± 0.0154413 (W 0.00904938) | 9.25589 ± 0.00315023 (W 0.0228876) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.30384 ± 0.00119978 (W 0.000955498) | 0.294651 ± 0.00150941 (W 0.00139316) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.31509 ± 0.000748086 (W 0.00115647) | 0.3034 ± 0.0017771 (W 0.0017141) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00764 ± 5.7735e-06 (W 3.62381e-05) | 0.007669 ± 3.51188e-05 (W 3.0532e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00806 ± 4.53909e-05 (W 4.21094e-05) | 0.00808 ± 3.78594e-05 (W 4.46229e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043379 ± 5.89661e-05 (W 0.000118369) | 0.043758 ± 0.000130462 (W 0.000132062) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044618 ± 9.02053e-05 (W 0.000110056) | 0.044859 ± 6.26126e-05 (W 0.000137802) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064278 ± 0.000148436 (W 0.000149097) | 0.065318 ± 0.00012741 (W 0.000161338) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066868 ± 0.000183394 (W 0.000168337) | 0.068138 ± 0.000126623 (W 0.000103345) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.117136 ± 8.7178e-05 (W 0.00074513) | 0.118467 ± 0.000184518 (W 0.00096306) | - | · | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120696 ± 0.000211866 (W 0.000661182) | 0.123626 ± 0.000186388 (W 0.000645678) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.402517 ± 0.00151462 (W 0.00170217) | 0.410967 ± 0.00112447 (W 0.00134042) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.415767 ± 0.000480715 (W 0.00125934) | 0.430816 ± 0.000411291 (W 0.0012952) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.88748 ± 0.0368086 (W 0.00146556) | 1.94003 ± 0.00945945 (W 0.0223141) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.93353 ± 0.00222432 (W 0.00302733) | 2.0044 ± 0.00365328 (W 0.00131091) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00676 ± 1.73205e-05 (W 7.77252e-05) | 0.005769 ± 5.50757e-06 (W 2.1661e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00792 ± 3.66106e-05 (W 8.24457e-05) | 0.00689 ± 2.64575e-05 (W 3.08091e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022479 ± 0.000137769 (W 4.29802e-05) | 0.020099 ± 2.88675e-05 (W 5.74125e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.0249 ± 4.59384e-05 (W 7.52808e-05) | 0.022659 ± 0.000100201 (W 5.81747e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.050068 ± 0.000140962 (W 0.000704434) | 0.046078 ± 0.000121657 (W 4.00787e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.059629 ± 0.000105311 (W 0.000172714) | 0.055268 ± 0.000143667 (W 0.000131226) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.093558 ± 0.000163586 (W 0.000116671) | 0.085958 ± 0.000278903 (W 0.000304576) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.098447 ± 0.000187705 (W 0.000707552) | 0.120247 ± 0.000257249 (W 0.00111288) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.484935 ± 0.00234506 (W 0.00110541) | 0.455635 ± 0.00147042 (W 0.00166972) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.510554 ± 0.00081224 (W 0.00127317) | 0.497384 ± 0.00180973 (W 0.00150987) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.93701 ± 0.00254918 (W 0.000816168) | 2.94434 ± 0.00180177 (W 0.00905628) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.03171 ± 0.00276421 (W 0.000991476) | 3.08868 ± 0.00657255 (W 0.00174424) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `solve/1024x64`, `solve/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `solve/256x4096`, `solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `8b60775fa138e4ce063958647f83c8643933a761`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `8e5f5915ecc8659f00af8155f6ef4edde0592c29c748f5958d642fb606d58a00`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms openblas --threads 1 --label p177.6-small-openblas-t1`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261229T171102Z-p177.6-small-openblas-t1/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 1T: min 2951739 kHz, mean 2972235.695 kHz, median 2972488.5 kHz; max 37 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 4344 sample(s))
</details>

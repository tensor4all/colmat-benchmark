# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T01:48:58.403017Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `mkl` 2026.2, linked shared, kernel not reported by the vendor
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.98%, worst 2821.34% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 241 of 1128 engine cells exceed 5% and carry `!`; median within-process relative SD 1.43%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 3e-05 (W 2.28035e-05) | 0.00497 ± 0.000139429 (W 0.000493731) | 0.005489 ± 0.000357081 (W 0.000197634) | 🔵 colmat 5.07× faster than `faer` | 🔵 colmat 5.60× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00326 ± 0.000126083 (W 0.000105595) | 0.006149 ± 0.000266584 (W 0.000375999) | 0.00721 ± 0.000523864 (W 0.000317101) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.004219 ± 0.000143643 (W 9.60843e-05) | 0.011929 ± 0.000690244 (W 0.000574355) | 0.009129 ± 0.000224916 (W 0.000388934) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0069 ± 0.000100848 (W 0.000189901) | 0.01521 ± 0.000368556 (W 0.000561856) | 0.019429 ± 0.000302379 (W 0.000719933) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01547 ± 0.000202724 (W 0.000264413) | 0.02136 ± 0.000207558 (W 0.000618557) | 0.032489 ± 9.96511e-05 (W 0.000186658) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030039 ± 0.000158745 (W 0.000199173) | 0.347129 ± 0.00173004 (W 0.00375757) | 0.071197 ± 0.000517755 (W 0.000839173) | 🔵 colmat 11.56× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.088037 ± 0.000105987 (W 0.000281637) | 0.488275 ± 0.000964006 (W 0.00415205) | 0.189934 ± 0.00336263 (W 0.00169162) | 🔵 colmat 5.55× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.486954 ± 0.00226236 (W 0.00561449) | 0.794325 ± 0.0268388 (W 0.04318) | 0.573992 ± 0.0123376 (W 0.00280526) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.18863 ± 0.0013715 (W 0.00613839) | 1.92141 ± 0.0202494 (W 0.0155064) | 1.35592 ± 0.0027239 (W 0.00782416) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037219 ± 0.000370405 (W 0.000372792) | 0.206683 ± 0.00327108 (W 0.00398418) | 0.128106 ± 0.000637414 (W 0.00188628) | 🔵 colmat 5.55× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.070798 ± 0.000875043 (W 0.00147252) | 0.148705 ± 0.00168338 (W 0.00522707) | 0.129066 ± 0.00673676 (W 0.000460163) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.037709 ± 0.000434665 (W 0.000449818) | 0.161184 ± 0.000769234 (W 0.0151039) | 0.093897 ± 0.000343264 (W 0.000898444) | 🔵 colmat 4.27× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038059 ± 0.00241017 (W 0.00184802) | 0.048099 ± 0.00156943 (W 0.00191129) | 0.087518 ± 0.00046016 (W 0.000723344) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 2.08167e-05 (W 2.72984e-05) | 0.00501 ± 0.000470886 (W 0.000362933) | 0.00549 ± 0.000211975 (W 0.000330645) | 🔵 colmat 5.27× faster than `faer` | 🔵 colmat 5.78× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00328 ± 3.56417e-05 (W 8.72926e-05) | 0.00646 ± 6.80686e-05 (W 0.000481308) | 0.00759 ± 0.000146732 (W 0.000384945) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00413 ± 0.000152753 (W 0.000109106) | 0.0118 ± 0.000351284 (W 0.000522895) | 0.00941 ± 0.000210239 (W 0.000374329) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00639 ± 0.00016563 (W 0.000136917) | 0.015219 ± 0.000362032 (W 0.000253817) | 0.019149 ± 0.000302655 (W 0.000780623) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01421 ± 0.000208295 (W 0.000197629) | 0.021999 ± 3.60555e-05 (W 0.000520067) | 0.032709 ± 0.00032187 (W 0.000271146) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.029669 ± 0.000168613 (W 0.000198671) | 0.344478 ± 0.000864047 (W 0.00707741) | 0.071497 ± 0.000418685 (W 0.000436005) | 🔵 colmat 11.61× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.085788 ± 0.000679073 (W 0.000531357) | 0.490144 ± 0.00148132 (W 0.0046869) | 0.192004 ± 0.00107685 (W 0.00170833) | 🔵 colmat 5.71× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.486693 ± 0.00350154 (W 0.00475273) | 0.798135 ± 0.00872951 (W 0.0212524) | 0.562572 ± 0.0184537 (W 0.00280788) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.189 ± 0.00602205 (W 0.00897886) | 1.92087 ± 0.00908429 (W 0.0359806) | 1.36466 ± 0.00179572 (W 0.00577442) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.027959 ± 0.000402036 (W 0.000284921) | 0.079458 ± 0.00312416 (W 0.00136613) | 0.134016 ± 0.00123439 (W 0.00266651) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 4.79× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.074138 ± 0.000265575 (W 0.000877251) | 0.193564 ± 0.00282986 (W 0.0085902) | 0.124276 ± 0.00107156 (W 0.0015247) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.035009 ± 0.00181674 (W 0.00205253) | 0.049019 ± 0.00091301 (W 0.00127045) | 0.087318 ± 0.000692835 (W 0.00156903) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037769 ± 0.000268576 (W 0.000557082) | 0.158635 ± 0.00155004 (W 0.0166135) | 0.094047 ± 0.000263881 (W 0.00875474) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00307 ± 6.1101e-05 (W 7.64474e-05) | 0.00325 ± 1.52753e-05 (W 2.86356e-05) | 0.01114 ± 0.000260634 (W 0.00063679) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.67 of the difference) | 🔵 colmat 3.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00461 ± 0.000221133 (W 8.8109e-05) | 0.01245 ± 0.000221428 (W 0.000441643) | 0.012509 ± 0.000404545 (W 0.000188932) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00838 ± 0.000120554 (W 0.000121829) | 0.017259 ± 0.000347247 (W 0.00027196) | 0.024839 ± 0.000508953 (W 0.000517958) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016229 ± 3.05505e-05 (W 9.45373e-05) | 0.021869 ± 9.30609e-05 (W 0.000208229) | 0.046658 ± 0.000241144 (W 0.00063207) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.87× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044288 ± 0.000462991 (W 0.000173684) | 0.058688 ± 0.000266646 (W 0.0012886) | 0.121616 ± 0.000589475 (W 0.00132511) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.100067 ± 0.00115509 (W 0.000216058) | 0.402697 ± 0.0013522 (W 0.00616382) | 0.29711 ± 0.000204378 (W 0.0015996) | 🔵 colmat 4.02× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.568401 ± 0.00214079 (W 0.00364344) | 0.926059 ± 0.0158327 (W 0.00773203) | 0.878373 ± 0.00544337 (W 0.00361146) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.09303 ± 0.0022535 (W 0.00393422) | 1.29244 ± 0.12628 (W 0.135341) | 2.03177 ± 0.0108591 (W 0.0114257) | · | 🔵 colmat 1.86× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.1766 ± 0.0412508 (W 0.0674949) | 3.18279 ± 0.0205454 (W 0.0459892) | 6.62206 ± 0.0132661 (W 0.0211671) | · | 🔵 colmat 2.08× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.110026 ± 0.000288028 (W 0.000388248) | 0.312059 ± 0.00110449 (W 0.00473392) | 0.474324 ± 0.00420162 (W 0.00186536) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 4.31× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.138215 ± 0.00138135 (W 0.00393454) | 0.268 ± 0.00138937 (W 0.00257016) | 0.428654 ± 0.00209225 (W 0.00460112) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.097987 ± 0.0016376 (W 0.00194187) | 0.26052 ± 0.0019002 (W 0.00629943) | 0.374366 ± 0.00229341 (W 0.0022433) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 3.82× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100787 ± 0.000510294 (W 0.000611678) | 0.117186 ± 0.000217601 (W 0.00203329) | 0.435536 ± 0.0533372 (W 0.0374929) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 4.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00322 ± 0.0524477 (W 6.3853e-05) | 0.00326 ± 5.7735e-06 (W 3.49285e-05) | 0.0116 ± 0.000466123 (W 0.000783365) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00462 ± 4.72582e-05 (W 9.00566e-05) | 0.01238 ± 0.00013 (W 0.000275035) | 0.01356 ± 0.000654688 (W 0.00104214) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00837 ± 0.000116435 (W 0.000161846) | 0.01701 ± 0.000360417 (W 0.000423636) | 0.024749 ± 0.000636653 (W 0.000488814) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01591 ± 0.000115659 (W 0.000134441) | 0.02178 ± 0.000334286 (W 0.000384929) | 0.046949 ± 0.000387114 (W 0.000690326) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 2.95× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043119 ± 0.000182008 (W 0.000171392) | 0.059288 ± 0.0144244 (W 0.00272706) | 0.123376 ± 0.000829928 (W 0.00206836) | · | 🔵 colmat 2.86× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.099396 ± 0.000655828 (W 0.00143226) | 0.403738 ± 0.0229214 (W 0.00581632) | 0.3117 ± 0.00103083 (W 0.00233968) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.567843 ± 0.00113813 (W 0.00278036) | 0.9332 ± 0.0011045 (W 0.00577163) | 0.889141 ± 0.00142415 (W 0.00448324) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.09565 ± 0.00270406 (W 0.00476741) | 1.09438 ± 0.156606 (W 0.140864) | 2.1609 ± 0.048813 (W 0.11457) | · | 🔵 colmat 1.97× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.11634 ± 0.0155622 (W 0.0709437) | 3.10619 ± 0.0396963 (W 0.0580542) | 6.6772 ± 0.0917995 (W 0.198101) | · | 🔵 colmat 2.14× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.100797 ± 0.000347707 (W 0.000568238) | 1.85635 ± 0.0769652 (W 0.108162) | 6.09247 ± 0.22468 (W 0.0107085) | 🔵 colmat 18.42× faster than `faer` | 🔵 colmat 60.44× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.147545 ± 0.00234155 (W 0.00270591) | 0.324709 ± 0.00505961 (W 0.0065194) | 0.512804 ± 0.00275632 (W 0.00456524) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 3.48× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.099906 ± 0.000333947 (W 0.00063974) | 0.115766 ± 0.000518382 (W 0.00141469) | 0.565669 ± 0.00133818 (W 0.00500084) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 5.66× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098657 ± 0.000546717 (W 0.000854196) | 0.251752 ± 0.00494555 (W 0.00724288) | 0.371999 ± 0.00303774 (W 0.00162677) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 3.77× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1e-05 (W 3.20936e-05) | 0.00503 ± 0.000259294 (W 0.000462235) | 0.00498 ± 0.000260097 (W 0.000129074) | 🔵 colmat 8.11× faster than `faer` | 🔵 colmat 8.03× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00317 ± 0.000125831 (W 5.00719e-05) | 0.00522 ± 0.000247588 (W 0.000593778) | 0.00587 ± 0.000115036 (W 0.000180123) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00422 ± 0.000163707 (W 0.000230608) | 0.00681 ± 0.000327159 (W 0.000715849) | 0.0089 ± 0.000177764 (W 0.000256613) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00476 ± 0 (W 0.000148762) | 0.01064 ± 0.000573963 (W 0.000556272) | 0.01267 ± 0.000264575 (W 0.000449341) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00852 ± 6.05007e-05 (W 0.000106791) | 0.02011 ± 8.01686e-05 (W 0.000453901) | 0.026689 ± 0.000293309 (W 0.000502863) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017459 ± 0.000115902 (W 0.00022743) | 0.394748 ± 0.00174979 (W 0.0110981) | 0.051759 ± 0.000223137 (W 0.000774415) | 🔵 colmat 22.61× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045258 ± 0.000254245 (W 0.000187431) | 0.64715 ± 0.00195932 (W 0.00482047) | 0.131806 ± 0.00157572 (W 0.00394557) | 🔵 colmat 14.30× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.104687 ± 0.000740023 (W 0.000217998) | 0.805684 ± 0.0297096 (W 0.0998197) | 0.31081 ± 0.00289013 (W 0.00281518) | 🔵 colmat 7.70× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.677007 ± 0.00275104 (W 0.00444428) | 1.15321 ± 0.00197327 (W 0.00877714) | 0.914381 ± 0.00119401 (W 0.00595528) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031359 ± 0.000200749 (W 0.000139032) | 0.200493 ± 0.00265377 (W 0.002487) | 0.072958 ± 0.000343856 (W 0.00109077) | 🔵 colmat 6.39× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.052749 ± 0.000100201 (W 0.000250338) | 0.081948 ± 0.00290439 (W 0.003966) | 0.110076 ± 0.00232406 (W 0.00374884) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.01855 ± 0.000633662 (W 0.000683844) | 0.081877 ± 0.000911391 (W 0.00260721) | 0.089177 ± 0.00339736 (W 0.00160796) | 🔵 colmat 4.41× faster than `faer` | 🔵 colmat 4.81× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.022609 ± 0.000413562 (W 0.000427951) | 0.029519 ± 0.00155289 (W 0.00141784) | 0.102126 ± 0.00104003 (W 0.000889483) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 4.52× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.1547e-05 (W 4.3359e-05) | 0.00466 ± 0.000308923 (W 0.000590118) | 0.00479 ± 3.49333e-05 (W 0.000157858) | 🔵 colmat 7.64× faster than `faer` | 🔵 colmat 7.85× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003169 ± 0.000122517 (W 7.43384e-05) | 0.00518 ± 0.000137961 (W 0.000399325) | 0.00648 ± 0.000320364 (W 0.000174883) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00391 ± 1.52753e-05 (W 5.91608e-05) | 0.006989 ± 0.000209667 (W 0.000506448) | 0.00907 ± 3.25115e-05 (W 0.000379329) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00458 ± 5.45924e-05 (W 7.24721e-05) | 0.01007 ± 0.000340162 (W 0.000347707) | 0.01249 ± 0.000405833 (W 0.000191082) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00854 ± 2.64575e-05 (W 0.000143422) | 0.01955 ± 0.00050659 (W 0.000425694) | 0.027839 ± 0.000466241 (W 0.000526944) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01632 ± 0.000289016 (W 0.000132156) | 0.391428 ± 0.00196868 (W 0.00581037) | 0.051788 ± 0.000461303 (W 0.00071291) | 🔵 colmat 23.98× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044728 ± 0.000293746 (W 0.000197282) | 0.642108 ± 0.000999814 (W 0.00610738) | 0.132685 ± 0.000250939 (W 0.000788431) | 🔵 colmat 14.36× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.104867 ± 0.000962684 (W 0.000292466) | 0.832804 ± 0.135268 (W 0.0709188) | 0.318079 ± 0.00300307 (W 0.00286237) | 🔵 colmat 7.94× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.677067 ± 0.00229311 (W 0.00544762) | 1.14819 ± 0.31916 (W 0.0107415) | 0.919781 ± 0.00268571 (W 0.00418673) | · | 🔵 colmat 1.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.026179 ± 5.19615e-05 (W 0.000174941) | 0.485614 ± 0.0218959 (W 0.0333151) | 0.179384 ± 0.000465489 (W 0.00148061) | 🔵 colmat 18.55× faster than `faer` | 🔵 colmat 6.85× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.056118 ± 0.00108565 (W 0.000501691) | 0.069658 ± 0.00573457 (W 0.00482239) | 0.156475 ± 0.00354443 (W 0.00703269) | 🔵 colmat 1.24× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 2.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.022769 ± 0.000287112 (W 0.000531841) | 0.027529 ± 0.00111545 (W 0.00102447) | 0.097247 ± 0.00461513 (W 0.000872201) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 4.27× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.018609 ± 0.0698259 (W 0.000319168) | 0.083497 ± 0.00140507 (W 0.00161119) | 0.086918 ± 0.000772956 (W 0.00214997) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.003 ± 8.3668e-05 (W 6.76018e-05) | 0.00525 ± 0.00016563 (W 0.000468478) | 0.00549 ± 0.000135769 (W 0.000192115) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00375 ± 4.58258e-05 (W 9.61728e-05) | 0.00957 ± 0.000310532 (W 0.000399157) | 0.00867 ± 0.000162891 (W 0.000264137) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005499 ± 1.95021e-05 (W 0.000102675) | 0.017579 ± 0.00167899 (W 0.000702991) | 0.016189 ± 0.000172434 (W 0.000237355) | 🔵 colmat 3.20× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010129 ± 0.000316223 (W 0.000148914) | 0.021409 ± 0.000186815 (W 0.000402833) | 0.028279 ± 0.00120799 (W 0.000425874) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023699 ± 0.000257676 (W 0.000169792) | 0.031369 ± 0.000492172 (W 0.000512126) | 0.064878 ± 0.000818719 (W 0.000608868) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051528 ± 0.000151327 (W 9.07193e-05) | 0.351509 ± 0.0039142 (W 0.0160126) | 0.149055 ± 0.00058046 (W 0.00166222) | 🔵 colmat 6.82× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.161145 ± 0.000413058 (W 0.00148653) | 0.552452 ± 0.00122035 (W 0.00361153) | 0.444244 ± 0.000307687 (W 0.0459416) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.668605 ± 0.00296474 (W 0.00322212) | 0.966734 ± 0.00688688 (W 0.0106189) | 1.00561 ± 0.000947408 (W 0.00367045) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.8556 ± 0.00487412 (W 0.00766503) | 2.5111 ± 0.00174672 (W 0.00969835) | 3.32933 ± 0.0178943 (W 0.0123643) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.065348 ± 0.000953642 (W 0.00124091) | 0.30833 ± 0.00685162 (W 0.00501366) | 0.226363 ± 0.000459805 (W 0.00129878) | 🔵 colmat 4.72× faster than `faer` | 🔵 colmat 3.46× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.071298 ± 0.000369504 (W 0.0005968) | 0.154366 ± 0.00115462 (W 0.00659951) | 0.215774 ± 0.00142303 (W 0.00627667) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.052688 ± 4.95008e-05 (W 0.000384226) | 0.174875 ± 0.00167097 (W 0.0138943) | 0.210953 ± 0.00419526 (W 0.00491097) | 🔵 colmat 3.32× faster than `faer` | 🔵 colmat 4.00× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052118 ± 0.00086031 (W 0.000114949) | 0.062968 ± 0.000873069 (W 0.00316096) | 0.225063 ± 0.00348976 (W 0.0128478) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 4.32× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00244 ± 5e-05 (W 6.38749e-05) | 0.00543 ± 0.000389915 (W 0.000522567) | 0.0056 ± 7.50555e-05 (W 0.000139026) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003809 ± 1.51767e-05 (W 9.73509e-05) | 0.00979 ± 0.000515073 (W 0.000589157) | 0.00875 ± 0.000429582 (W 0.00033657) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005369 ± 9.27739e-05 (W 7.96881e-05) | 0.01678 ± 0.000426662 (W 0.000526837) | 0.01656 ± 0.000219887 (W 0.000461293) | 🔵 colmat 3.13× faster than `faer` | 🔵 colmat 3.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00961 ± 7.55667e-05 (W 0.000109386) | 0.021329 ± 0.000192511 (W 0.000266858) | 0.02855 ± 0.000363346 (W 0.000511498) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023439 ± 0.000237136 (W 0.000190866) | 0.030829 ± 0.000117898 (W 0.000423474) | 0.065418 ± 0.00151542 (W 0.000660205) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051488 ± 0.000190474 (W 0.000278794) | 0.353179 ± 0.00339439 (W 0.00509472) | 0.149735 ± 0.00231726 (W 0.00204401) | 🔵 colmat 6.86× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.157534 ± 0.000198008 (W 0.0010742) | 0.55275 ± 0.000599357 (W 0.00307305) | 0.446765 ± 0.00140816 (W 0.00351533) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.666469 ± 0.00224645 (W 0.00308537) | 0.975063 ± 0.0121065 (W 0.0560383) | 1.06801 ± 0.0163629 (W 0.00503437) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.85695 ± 0.00319118 (W 0.00726477) | 2.50587 ± 0.00631199 (W 0.0169098) | 3.34923 ± 0.00767571 (W 0.0127192) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.058838 ± 0.000901628 (W 0.000347664) | 0.98688 ± 0.0577918 (W 0.0425791) | 0.358238 ± 0.000464145 (W 0.0408535) | 🔵 colmat 16.77× faster than `faer` | 🔵 colmat 6.09× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.074518 ± 0.00128216 (W 0.00128823) | 0.190895 ± 0.00775573 (W 0.00911714) | 0.265851 ± 0.00392154 (W 0.00600281) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 3.57× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052698 ± 0.000440428 (W 0.000195044) | 0.062998 ± 0.0031758 (W 0.00154329) | 0.30036 ± 0.0233488 (W 0.00336675) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.60 of the difference) | 🔵 colmat 5.70× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052268 ± 0.000145717 (W 0.000381357) | 0.177385 ± 0.0105221 (W 0.0132293) | 0.213553 ± 0.00308695 (W 0.00694434) | 🔵 colmat 3.39× faster than `faer` | 🔵 colmat 4.09× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.231833 ± 0.0016347 (W 0.00242175) | 0.717518 ± 0.010439 (W 0.0108176) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.242222 ± 0.00650994 (W 0.00193168) | 0.342879 ± 0.00464441 (W 0.00425131) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.21883 ± 0.00639905 (W 0.0079598) | 23.013 ± 0.129758 (W 0.119579) | - | 🔵 colmat 10.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.40695 ± 0.0557191 (W 0.0659765) | 8.56294 ± 0.0438781 (W 0.150478) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.19246 ± 0.023032 (W 0.0141422) | 12.1619 ± 0.742031 (W 0.38832) | - | 🔵 colmat 10.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.02199 ± 0.0164656 (W 0.161636) | 7.56307 ± 0.270024 (W 0.140869) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.073748 ± 0.000441626 (W 0.00163442) | 0.444037 ± 0.00931237 (W 0.0575612) | - | 🔵 colmat 6.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.126536 ± 0.00144549 (W 0.00106743) | 0.271692 ± 0.177996 (W 0.00828688) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.564352 ± 0.00456707 (W 0.00594701) | 0.780635 ± 0.00489984 (W 0.00430393) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.545263 ± 0.00542005 (W 0.0087779) | 0.545932 ± 0.00255861 (W 0.00827518) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.62924 ± 0.448756 (W 0.100836) | 28.6101 ± 0.114495 (W 1.1011) | - | 🔵 colmat 4.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 7.24715 ± 0.0797377 (W 0.116923) | 11.8383 ± 0.217518 (W 0.391848) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.08944 ± 0.0349346 (W 0.0580792) | 7.64426 ± 0.0234664 (W 0.0504082) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.2986 ± 0.0611036 (W 0.135999) | 26.6122 ± 0.865363 (W 0.43571) | - | 🔵 colmat 4.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.419396 ± 0.00831529 (W 0.00638435) | 0.505684 ± 0.0012228 (W 0.00253114) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.429267 ± 0.00787621 (W 0.00319561) | 0.833464 ± 0.00677259 (W 0.00221427) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.491774 ± 0.0381171 (W 0.26131) | 3.00416 ± 0.104051 (W 0.0793511) | - | 🔵 colmat 6.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 5.87382 ± 0.012887 (W 0.0135389) | 57.5249 ± 1.5129 (W 2.16839) | - | 🔵 colmat 9.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.71587 ± 0.247177 (W 0.0160805) | 7.41948 ± 0.0870714 (W 0.0829193) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.365928 ± 0.00525503 (W 0.0031667) | 0.675798 ± 0.00603799 (W 0.00767088) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.611091 ± 0.00345229 (W 0.00883049) | 3.10839 ± 0.0788226 (W 0.0685537) | - | 🔵 colmat 5.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.741567 ± 0.00288207 (W 0.0049091) | 1.56212 ± 0.126602 (W 0.017387) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 7.79458 ± 0.0470367 (W 0.102163) | 58.8744 ± 1.43199 (W 2.158) | - | 🔵 colmat 7.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 12.8237 ± 0.0891527 (W 0.676987) | 29.5772 ± 2.27739 (W 0.696556) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.84631 ± 0.556212 (W 0.0190995) | 8.02363 ± 0.112938 (W 0.130125) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.07245 ± 0.0276752 (W 0.178009) | 11.4635 ± 2.97157 (W 0.5462) | - | 🔵 colmat 2.81× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.386618 ± 0.00203868 (W 0.0042935) | 0.713188 ± 0.00562379 (W 0.0135745) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.209854 ± 0.00175966 (W 0.00210685) | 0.599151 ± 0.00799626 (W 0.00870136) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.666319 ± 0.00535937 (W 0.00428322) | 1.62386 ± 0.00877873 (W 0.0102858) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.670038 ± 0.00254081 (W 0.00408488) | 1.60833 ± 0.0112267 (W 0.0122138) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.8774 ± 0.0135181 (W 0.0292913) | 27.5409 ± 0.30891 (W 1.10543) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.8922 ± 14.4008 (W 0.649949) | 27.7137 ± 0.00961 (W 0.690758) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.8203 ± 0.0959517 (W 0.0256829) | 23.9311 ± 0.0482115 (W 0.380978) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.7998 ± 0.242796 (W 0.0166547) | 23.7674 ± 0.121984 (W 0.205764) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.63298 ± 0.00223133 (W 0.00279193) | 1.5969 ± 0.00683658 (W 0.00857909) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.6344 ± 0.00264071 (W 0.00184768) | 1.59443 ± 0.127006 (W 0.0202283) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.962909 ± 0.00294424 (W 0.00318079) | 2.0757 ± 0.0392704 (W 0.0799081) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.982388 ± 0.00772398 (W 0.00390879) | 2.08304 ± 0.0288048 (W 0.00888363) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 17.7546 ± 0.0673178 (W 0.789178) | 37.0436 ± 0.415554 (W 0.818426) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 17.7718 ± 0.0708421 (W 0.227638) | 39.3031 ± 0.49941 (W 2.83472) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 14.7812 ± 0.0510544 (W 0.0296237) | 34.4229 ± 5.04313 (W 0.820989) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 14.9575 ± 0.110873 (W 1.14794) | 35.3149 ± 0.304398 (W 3.06629) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.931651 ± 0.00221705 (W 0.0135605) | 2.05575 ± 0.0180003 (W 0.0118627) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.956189 ± 0.0026389 (W 0.00873142) | 2.07495 ± 0.0133256 (W 0.0142277) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.090177 ± 0.000280535 (W 0.0021568) | 0.100957 ± 0.00838259 (W 0.00697824) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.092237 ± 0.000867583 (W 0.00469679) | 0.100246 ± 0.00423277 (W 0.00524157) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.96455 ± 0.0723195 (W 0.140997) | 3.76207 ± 0.378207 (W 0.329193) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.95409 ± 0.131262 (W 0.136275) | 3.55644 ± 0.080539 (W 0.394129) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.154155 ± 0.000852193 (W 0.00126069) | 0.272582 ± 0.00153915 (W 0.00442088) | 0.163456 ± 0.000483529 (W 0.001174) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.192083 ± 0.000260711 (W 0.00171677) | 0.33256 ± 0.0119003 (W 0.00511204) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.78617 ± 0.0131266 (W 0.0082389) | 4.0625 ± 0.0586699 (W 0.0222065) | 1.48007 ± 0.0101812 (W 0.0112965) | 🔵 colmat 2.27× faster than `faer` | 🔴 colmat 1.21× slower than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.87003 ± 0.251065 (W 0.0222424) | 5.05679 ± 0.0670556 (W 0.0536305) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.684668 ± 0.013638 (W 0.00708598) | 1.64784 ± 0.0421024 (W 0.0984177) | 1.34248 ± 0.00751406 (W 0.00528142) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.13262 ± 0.00669441 (W 0.00518458) | 2.512 ± 0.0642433 (W 0.110146) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.047139 ± 0.0012075 (W 0.000876384) | 0.098967 ± 0.00155568 (W 0.00726628) | 0.106997 ± 0.00156904 (W 0.00582562) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.086757 ± 0.00186435 (W 0.00208262) | 0.141355 ± 0.00371876 (W 0.00702907) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.463586 ± 0.00656487 (W 0.00498025) | 0.527123 ± 0.0057252 (W 0.00322952) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.539023 ± 0.00410719 (W 0.00363133) | 0.488734 ± 0.00842835 (W 0.0074491) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.00358 ± 0.0656112 (W 0.0163299) | 7.57866 ± 0.0452989 (W 0.294254) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 7.50629 ± 0.284029 (W 0.352731) | 8.65964 ± 0.771536 (W 1.06794) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.96943 ± 0.0178785 (W 0.00753761) | 19.2302 ± 0.101063 (W 0.115153) | - | 🔵 colmat 4.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.19242 ± 0.0640918 (W 0.0337349) | 18.6282 ± 0.0476148 (W 1.01082) | - | 🔵 colmat 4.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.358499 ± 0.00445879 (W 0.00138147) | 0.715108 ± 0.00265854 (W 0.00250791) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.388517 ± 0.0136271 (W 0.00496598) | 0.692858 ± 0.00260618 (W 0.00244) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.385707 ± 0.00347935 (W 0.00348316) | 1.12162 ± 0.00876592 (W 0.0111916) | 0.240012 ± 0.137919 (W 0.00355619) | 🔵 colmat 2.91× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/4096x256/b1` | 5.17439 ± 0.00607491 (W 0.00608839) | 14.9527 ± 0.0154559 (W 0.152368) | 3.28101 ± 0.016287 (W 0.0658336) | 🔵 colmat 2.89× faster than `faer` | 🔴 colmat 1.58× slower than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.59622 ± 0.0435434 (W 0.0399979) | 4.64081 ± 0.0898202 (W 0.0818746) | 1.97484 ± 0.0045211 (W 0.00846767) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.110697 ± 0.00175665 (W 0.000917225) | 0.409158 ± 0.00305999 (W 0.00870472) | 0.103847 ± 0.00449147 (W 0.00402628) | 🔵 colmat 3.70× faster than `faer` | · | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.447336 ± 0.0198369 (W 0.067787) | 1.26704 ± 0.0062595 (W 0.0105119) | 0.343879 ± 0.00225918 (W 0.00195097) | 🔵 colmat 2.83× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.690698 ± 0.000870799 (W 0.003149) | 1.36127 ± 0.0137113 (W 0.0220793) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.79012 ± 0.054922 (W 0.0767028) | 20.9746 ± 10.5789 (W 2.56289) | 7.51707 ± 5.10711 (W 0.647243) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 11.0063 ± 0.162897 (W 0.552271) | 22.6335 ± 1.66831 (W 0.494049) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.6576 ± 0.0288282 (W 0.0384484) | 5.34994 ± 0.0914425 (W 0.154059) | 2.23912 ± 0.00469641 (W 0.0181348) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.43088 ± 0.0217808 (W 0.0400444) | 6.13906 ± 0.073888 (W 0.124302) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.126576 ± 0.00165016 (W 0.000970685) | 0.433637 ± 0.00972233 (W 0.0103792) | 0.126436 ± 0.0018469 (W 0.00488977) | 🔵 colmat 3.43× faster than `faer` | · |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.174074 ± 0.0043634 (W 0.00120272) | 0.499275 ± 0.002277 (W 0.00711336) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.62886 ± 0.00656996 (W 0.0411909) | 1.56118 ± 0.0328652 (W 0.00825596) | 0.553363 ± 0.00115003 (W 0.00521559) | 🔵 colmat 2.48× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.63534 ± 0.00618676 (W 0.00180744) | 1.54947 ± 0.0368128 (W 0.00945928) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.7398 ± 0.0361264 (W 0.0217856) | 23.8872 ± 0.288962 (W 2.03445) | 9.7226 ± 0.44169 (W 0.444893) | 🔵 colmat 2.22× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.7179 ± 0.0939953 (W 0.0921357) | 23.7896 ± 0.158056 (W 0.279453) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.7922 ± 0.0204289 (W 0.0343557) | 27.6242 ± 0.214671 (W 2.04584) | 55.3636 ± 0.333994 (W 1.64442) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 4.01× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.7897 ± 0.00861551 (W 0.336964) | 28.0134 ± 0.364303 (W 1.69605) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.658909 ± 0.00259483 (W 0.0021735) | 1.60122 ± 0.0439028 (W 0.00970909) | 1.63915 ± 0.0398888 (W 0.00443199) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.66235 ± 0.00336777 (W 0.0036619) | 1.60777 ± 0.0220034 (W 0.0149886) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.936399 ± 0.0024456 (W 0.00233373) | 2.05821 ± 0.0429447 (W 0.0146417) | 1.3343 ± 0.00521955 (W 0.0107778) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.95701 ± 0.0127243 (W 0.00385793) | 2.07344 ± 0.0227551 (W 0.0167304) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.0155 ± 0.110582 (W 1.13197) | 34.1729 ± 0.142414 (W 1.34311) | 22.1119 ± 0.0552568 (W 0.743695) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 14.9261 ± 0.0790832 (W 0.101381) | 34.6413 ± 0.22535 (W 1.24016) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 17.7789 ± 0.128076 (W 0.0959575) | 37.1178 ± 0.112132 (W 1.88379) | 68.0872 ± 2.34964 (W 2.25067) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 3.83× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 17.6757 ± 0.00177055 (W 0.0285477) | 37.6371 ± 0.837666 (W 1.72909) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.96178 ± 0.00460225 (W 0.00441385) | 2.06245 ± 0.0221167 (W 0.0128445) | 2.58345 ± 0.0123092 (W 0.0141371) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.98121 ± 0.0409699 (W 0.00453633) | 2.08119 ± 0.0210673 (W 0.0142785) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.067208 ± 0.00117628 (W 0.00103231) | 0.106297 ± 0.00295099 (W 0.00392976) | 0.299 ± 0.00143042 (W 0.00566641) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 4.45× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.066418 ± 0.00102825 (W 0.0008969) | 0.113307 ± 0.00445883 (W 0.0025423) | 0.101367 ± 0.00035949 (W 0.00131035) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.16699 ± 0.23973 (W 0.183865) | 3.86002 ± 0.0905964 (W 0.437144) | 5.34538 ± 1.1763 (W 0.0478353) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.84242 ± 0.267412 (W 0.14998) | 3.68061 ± 0.145056 (W 0.208004) | 3.6737 ± 0.0480153 (W 0.0079256) | · | · | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.474505 ± 0.000666658 (W 0.00103444) | 1.03806 ± 0.0264576 (W 0.00848056) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.468555 ± 0.00566951 (W 0.00381783) | 0.576381 ± 0.133483 (W 0.0860228) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.38477 ± 0.108373 (W 0.100071) | 41.2601 ± 0.0894775 (W 0.544332) | - | 🔵 colmat 6.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.35491 ± 0.0213788 (W 0.0941001) | 16.8497 ± 0.072738 (W 0.393343) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.5575 ± 0.0310646 (W 0.0151844) | 13.675 ± 0.148462 (W 0.374946) | - | 🔵 colmat 5.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.13082 ± 0.0397095 (W 0.0148675) | 8.57595 ± 5.48692 (W 0.201799) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.153325 ± 0.00384093 (W 0.00272951) | 0.479345 ± 0.00600493 (W 0.00855775) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.216243 ± 0.000711899 (W 0.00242831) | 0.291381 ± 0.248767 (W 0.00516034) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.776185 ± 0.00441781 (W 0.00434758) | 1.83243 ± 0.127251 (W 0.0158012) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.726647 ± 0.0136646 (W 0.004244) | 1.17654 ± 0.0196981 (W 0.00212915) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.866 ± 0.081293 (W 0.0630859) | 47.3213 ± 0.390139 (W 1.01971) | - | 🔵 colmat 4.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.8731 ± 0.134773 (W 0.0478505) | 20.4971 ± 0.524962 (W 0.116385) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.72268 ± 0.0223007 (W 0.300799) | 12.5543 ± 0.361182 (W 0.39451) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.5288 ± 0.0931954 (W 0.121516) | 39.9161 ± 4.23091 (W 0.954963) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.540813 ± 0.0212337 (W 0.00305958) | 1.06946 ± 0.00648855 (W 0.00240562) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.573752 ± 0.00401778 (W 0.0106052) | 1.61305 ± 0.045516 (W 0.00877352) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.839124 ± 0.00277111 (W 0.00214085) | 3.08977 ± 0.061314 (W 0.0466064) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 12.6694 ± 0.212499 (W 0.962665) | 86.4185 ± 4.62795 (W 2.20983) | - | 🔵 colmat 6.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.84395 ± 4.04599 (W 0.0207578) | 11.2701 ± 0.600977 (W 0.133677) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.425066 ± 0.00327234 (W 0.00299258) | 0.746967 ± 0.000684286 (W 0.0138373) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.983229 ± 0.00907502 (W 0.00595193) | 3.42773 ± 0.133537 (W 0.457887) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.36458 ± 0.00286504 (W 0.00432171) | 1.95312 ± 0.229264 (W 0.0231719) | - | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 18.399 ± 0.051218 (W 0.887606) | 98.5163 ± 1.52906 (W 2.56448) | - | 🔵 colmat 5.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 29.2179 ± 0.098578 (W 0.375565) | 54.8708 ± 2.96953 (W 2.69158) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.02616 ± 0.253773 (W 0.0560169) | 11.8415 ± 0.280197 (W 1.0591) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 7.35747 ± 0.0118748 (W 0.513951) | 14.9835 ± 0.260705 (W 1.07276) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.453006 ± 0.00060849 (W 0.00459958) | 0.820135 ± 0.0240394 (W 0.0116395) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.398337 ± 0.00197791 (W 0.00231326) | 0.769136 ± 0.601637 (W 0.0229828) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.11689 ± 0.00495687 (W 0.00274907) | 2.04454 ± 0.0997408 (W 0.0237695) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.11882 ± 0.00708854 (W 0.00355688) | 2.02013 ± 0.0166144 (W 0.0273514) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.1059 ± 0.138699 (W 0.837228) | 46.6699 ± 0.165906 (W 1.11649) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 26.9604 ± 0.10473 (W 0.932914) | 47.2903 ± 3.05379 (W 1.19242) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 20.2092 ± 0.0776269 (W 0.978081) | 40.289 ± 0.621881 (W 0.792284) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 20.01 ± 0.164687 (W 0.208472) | 41.0256 ± 0.705272 (W 1.522) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.1336 ± 0.00133111 (W 0.00644047) | 2.03147 ± 0.0215024 (W 0.0711348) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.13689 ± 0.0058117 (W 0.00616441) | 2.03372 ± 0.146209 (W 0.0331182) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.53331 ± 0.01151 (W 0.010979) | 2.8374 ± 0.0264539 (W 0.0331756) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.55681 ± 0.00618876 (W 0.0022612) | 2.77526 ± 0.0737367 (W 0.0123918) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 35.774 ± 0.297195 (W 0.627313) | 63.8096 ± 0.748527 (W 2.10931) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 36.2615 ± 0.0473123 (W 1.24455) | 68.8869 ± 2.28443 (W 4.00805) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 29.7562 ± 0.312231 (W 0.214227) | 60.0099 ± 0.761103 (W 2.59353) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 29.7354 ± 0.0635224 (W 0.902668) | 60.4096 ± 0.105482 (W 1.30723) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.5769 ± 0.0169079 (W 0.00700046) | 3.01616 ± 0.0284055 (W 0.325829) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.59168 ± 0.00176639 (W 0.00607188) | 2.97962 ± 0.0530251 (W 0.0300578) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.144725 ± 0.00261405 (W 0.00196315) | 0.201264 ± 0.00446521 (W 0.00545065) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.147285 ± 0.00177348 (W 0.00298119) | 0.193434 ± 0.00259192 (W 0.00762812) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 5.53494 ± 0.162309 (W 0.170219) | 5.57 ± 0.0293239 (W 0.476918) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 5.50912 ± 0.133722 (W 0.738528) | 5.43663 ± 0.208925 (W 0.314543) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.384288 ± 0.00258733 (W 0.00201031) | 0.455035 ± 0.116507 (W 0.00439902) | 0.61721 ± 0.0166947 (W 0.00221449) | · | 🔵 colmat 1.61× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.440216 ± 0.00182237 (W 0.002279) | 0.537712 ± 0.00229511 (W 0.00529228) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.17779 ± 0.0851355 (W 0.0088807) | 7.80102 ± 0.147735 (W 0.0317977) | 31.202 ± 3.6575 (W 0.0610227) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 6.03× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 7.15787 ± 0.0380728 (W 0.0286867) | 9.47634 ± 0.035458 (W 0.0316679) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.10242 ± 0.0953221 (W 0.0386341) | 3.31304 ± 0.121998 (W 0.218857) | 4.62606 ± 0.00678768 (W 0.0197773) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.89845 ± 0.0275553 (W 0.0175481) | 5.23693 ± 0.163038 (W 0.147319) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.104937 ± 0.0015978 (W 0.00231908) | 0.142126 ± 0.00341324 (W 0.0111875) | 0.155406 ± 0.00166397 (W 0.00354899) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.176684 ± 0.00105195 (W 0.000957407) | 0.236223 ± 0.00101162 (W 0.00884337) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.6047 ± 0.00280373 (W 0.00791715) | 1.10397 ± 0.00211591 (W 0.00212964) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.744596 ± 0.0151973 (W 0.082679) | 1.09745 ± 0.00312539 (W 0.0016339) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 9.80833 ± 0.409298 (W 0.753379) | 11.6313 ± 0.340564 (W 0.0890355) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.9057 ± 0.0650481 (W 0.10585) | 13.5692 ± 0.304379 (W 1.00467) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 7.78527 ± 0.144132 (W 0.12093) | 32.4361 ± 0.353681 (W 0.864845) | - | 🔵 colmat 4.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.40695 ± 0.544938 (W 0.012246) | 31.3407 ± 0.548789 (W 1.74758) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.471945 ± 0.00481443 (W 0.00310543) | 1.54529 ± 0.0412738 (W 0.00689116) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.522343 ± 0.00425983 (W 0.00582798) | 1.45446 ± 0.024532 (W 0.0116696) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.662698 ± 0.00173535 (W 0.00346499) | 1.43991 ± 0.0235868 (W 0.0192244) | 0.431317 ± 0.00300592 (W 0.00819707) | 🔵 colmat 2.17× faster than `faer` | 🔴 colmat 1.54× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 11.4889 ± 0.0572814 (W 0.0462634) | 26.3526 ± 0.658452 (W 1.53686) | 8.49618 ± 0.132498 (W 0.252607) | 🔵 colmat 2.29× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.78216 ± 0.0169163 (W 0.0112564) | 8.42374 ± 0.147073 (W 0.0985594) | 6.72977 ± 0.0823078 (W 0.0899488) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.247272 ± 0.0077345 (W 0.00197276) | 0.546203 ± 0.00179892 (W 0.0276211) | 0.276442 ± 0.00199919 (W 0.00314008) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.800164 ± 0.00319652 (W 0.00254738) | 1.74782 ± 0.258097 (W 0.328852) | 1.02347 ± 0.0112334 (W 0.0089946) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.30083 ± 0.0131494 (W 0.00341701) | 1.95515 ± 0.0416275 (W 0.0169224) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 16.8552 ± 0.941427 (W 0.812237) | 39.5193 ± 3.53722 (W 2.3585) | 21.0274 ± 0.187899 (W 0.274007) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 26.2776 ± 0.0550117 (W 1.02737) | 41.9761 ± 0.202301 (W 1.03405) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.09846 ± 0.0278726 (W 0.012937) | 9.40307 ± 1.50094 (W 0.985252) | 6.92455 ± 0.0666962 (W 0.329304) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 5.62864 ± 0.0960023 (W 0.0133919) | 10.8706 ± 0.166786 (W 0.262714) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.284481 ± 0.00596194 (W 0.00112243) | 0.60813 ± 0.00558235 (W 0.0148688) | 0.32344 ± 0.00134601 (W 0.00224609) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.369198 ± 0.0023295 (W 0.00363077) | 0.750206 ± 0.0175475 (W 0.0332502) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.12533 ± 0.00884263 (W 0.00765125) | 2.05198 ± 0.00434233 (W 0.01852) | 1.39993 ± 0.0122046 (W 0.0170975) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.11901 ± 0.00522133 (W 0.00327687) | 2.05679 ± 0.114962 (W 0.0257661) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 20.0023 ± 0.0367982 (W 0.791755) | 40.2113 ± 0.0452727 (W 0.940957) | 18.3742 ± 0.0113094 (W 0.14072) | 🔵 colmat 2.01× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 20.0121 ± 0.175867 (W 0.353174) | 40.9029 ± 0.301375 (W 1.39107) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.2706 ± 0.0708794 (W 0.13116) | 46.8891 ± 0.238928 (W 0.5738) | 37.9118 ± 0.292903 (W 1.13884) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.264 ± 1.47771 (W 0.561981) | 47.0179 ± 0.241386 (W 1.10736) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 1.12666 ± 0.00933936 (W 0.00430725) | 2.0265 ± 0.011962 (W 0.102249) | 2.28823 ± 0.00750754 (W 0.0144985) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.13274 ± 0.00638777 (W 0.00358598) | 2.04506 ± 0.0295828 (W 0.0134818) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.54638 ± 0.00423402 (W 0.0114202) | 2.90494 ± 0.0751368 (W 0.0830401) | 3.00362 ± 0.013236 (W 0.0101785) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.56281 ± 0.0118676 (W 0.0772139) | 2.86999 ± 0.0333472 (W 0.0233588) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 29.1425 ± 0.233768 (W 1.28227) | 58.3832 ± 0.851711 (W 0.764956) | 42.6147 ± 0.912616 (W 1.67002) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 29.2317 ± 0.230581 (W 0.823561) | 62.1759 ± 2.0025 (W 4.64717) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 36.4521 ± 0.390861 (W 0.833656) | 65.6797 ± 0.649748 (W 1.95585) | 76.0053 ± 0.524644 (W 1.22539) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 36.4485 ± 0.12324 (W 0.33244) | 66.2761 ± 3.07482 (W 4.51185) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.57477 ± 0.00175469 (W 0.0382574) | 2.95284 ± 0.0735553 (W 0.0220484) | 4.32303 ± 0.0364377 (W 0.00878584) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.59679 ± 0.0346374 (W 0.003871) | 2.89677 ± 0.191088 (W 0.0124692) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.151595 ± 0.000819573 (W 0.00129826) | 0.227683 ± 0.00541336 (W 0.00666503) | 0.381608 ± 0.0033573 (W 0.002248) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.151005 ± 0.0063379 (W 0.00237444) | 0.241183 ± 0.0206167 (W 0.00869709) | 0.590701 ± 0.0052408 (W 0.00471262) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 3.91× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 11.6129 ± 3.32585 (W 0.670095) | 5.74467 ± 0.204525 (W 0.519425) | 12.9855 ± 0.615574 (W 0.243909) | 🔴 colmat 2.02× slower than `faer` (marginal: spread 0.98 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 9.3782 ± 0.630387 (W 0.34186) | 5.78157 ± 0.388213 (W 0.363358) | 11.9863 ± 0.177734 (W 0.0262919) | 🔴 colmat 1.62× slower than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.187374 ± 0.000563235 (W 0.00160346) | 0.616021 ± 0.00934774 (W 0.00828386) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.197364 ± 0.000812533 (W 0.00149683) | 0.246883 ± 0.00322579 (W 0.0069346) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.81893 ± 0.0226815 (W 0.0263113) | 16.8817 ± 0.168424 (W 0.358041) | - | 🔵 colmat 9.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.89863 ± 0.150484 (W 0.0413141) | 5.33386 ± 0.020101 (W 0.0168207) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.831267 ± 0.0197129 (W 0.00824146) | 8.35997 ± 0.0573496 (W 0.18613) | - | 🔵 colmat 10.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.83862 ± 0.0569359 (W 0.236021) | 14.945 ± 12.9638 (W 0.189034) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.054478 ± 0.000631216 (W 0.000843594) | 0.438696 ± 0.00718964 (W 0.0153567) | - | 🔵 colmat 8.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.113417 ± 0.000702937 (W 0.000839928) | 0.242242 ± 0.00367032 (W 0.0336764) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.489264 ± 0.00558702 (W 0.00258583) | 0.607391 ± 0.00351801 (W 0.00563244) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.476374 ± 0.0102318 (W 0.00353434) | 0.341419 ± 0.00818466 (W 0.00546743) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.09492 ± 0.128224 (W 0.0951343) | 18.5729 ± 1.07722 (W 1.04011) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.82506 ± 0.0484342 (W 0.03803) | 8.72492 ± 0.626854 (W 0.460927) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.06485 ± 0.0635643 (W 0.0202703) | 6.81404 ± 0.521999 (W 0.674279) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.14883 ± 0.061814 (W 0.304899) | 16.778 ± 0.547908 (W 0.12108) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.36373 ± 0.0031237 (W 0.00369843) | 0.302362 ± 0.000695875 (W 0.00110081) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.413197 ± 0.00857314 (W 0.00276574) | 0.694811 ± 0.00448202 (W 0.00373308) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.373128 ± 0.00207313 (W 0.00277688) | 2.38652 ± 0.0749866 (W 0.0562638) | - | 🔵 colmat 6.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 3.92464 ± 0.0441607 (W 0.0433587) | 40.2362 ± 0.156073 (W 1.47049) | - | 🔵 colmat 10.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.82518 ± 0.0426464 (W 0.0143741) | 5.81263 ± 0.581322 (W 0.0938475) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.35478 ± 0.00300428 (W 0.00312333) | 0.653019 ± 0.00370445 (W 0.0056947) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.512116 ± 0.00554098 (W 0.00943001) | 2.56872 ± 0.0562078 (W 0.0661866) | - | 🔵 colmat 5.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.510824 ± 0.00368295 (W 0.00187086) | 1.25745 ± 0.00956298 (W 0.0132481) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 5.37065 ± 0.259706 (W 0.417747) | 43.7199 ± 0.659734 (W 1.39845) | - | 🔵 colmat 8.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 7.26491 ± 0.035469 (W 0.0196276) | 18.8823 ± 0.173451 (W 0.33165) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.00581 ± 0.0423295 (W 0.0161399) | 6.35428 ± 0.0593891 (W 0.0675578) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.48949 ± 0.0436527 (W 0.0739414) | 10.0852 ± 0.135788 (W 0.975004) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.375278 ± 0.00330269 (W 0.00403828) | 0.706377 ± 0.00882353 (W 0.0100445) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.233163 ± 0.00266065 (W 0.00439555) | 0.583061 ± 0.00527706 (W 0.00625106) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.509546 ± 0.00268404 (W 0.00279404) | 1.40626 ± 0.135467 (W 0.246843) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.513224 ± 0.0019954 (W 0.00233804) | 1.38475 ± 0.0107379 (W 0.00918153) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.92842 ± 0.0344097 (W 0.0227303) | 20.7372 ± 0.238448 (W 0.281437) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.93639 ± 0.146025 (W 0.364644) | 20.3441 ± 0.326829 (W 1.34995) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 7.10762 ± 0.00660371 (W 0.012935) | 18.2966 ± 0.13714 (W 1.2523) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 7.09685 ± 0.0421704 (W 0.0496542) | 18.1618 ± 0.0922015 (W 0.147516) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.487227 ± 0.366762 (W 0.00377527) | 1.42396 ± 0.074617 (W 0.0114387) | - | 🔵 colmat 2.92× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.485857 ± 0.0830744 (W 0.00585206) | 1.43104 ± 0.618577 (W 0.0085129) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.707548 ± 0.00198219 (W 0.00235703) | 1.66059 ± 0.00533692 (W 0.0436035) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.719488 ± 0.000900778 (W 0.00209562) | 1.67039 ± 0.0208191 (W 0.0159473) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 10.801 ± 0.043211 (W 0.346036) | 25.9536 ± 1.01959 (W 1.05876) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 10.9876 ± 0.00903767 (W 0.127605) | 25.9835 ± 0.133286 (W 1.89222) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 8.95555 ± 0.0227907 (W 0.120576) | 23.8505 ± 0.275493 (W 0.242683) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.1804 ± 0.0336605 (W 0.0241494) | 23.8016 ± 0.263642 (W 2.33744) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.695438 ± 0.0020044 (W 0.00257091) | 1.67174 ± 0.0334133 (W 0.0159263) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.705858 ± 0.0023018 (W 0.00283966) | 1.69552 ± 0.0154822 (W 0.0713345) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.101057 ± 0.00230747 (W 0.00264963) | 0.090047 ± 0.00266061 (W 0.00367529) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.101447 ± 0.000585263 (W 0.00387182) | 0.091377 ± 0.00298635 (W 0.00346879) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.29854 ± 0.0605845 (W 0.0499322) | 3.23695 ± 0.516184 (W 0.495615) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.2808 ± 0.22626 (W 0.156659) | 3.43066 ± 0.494642 (W 0.757503) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.118836 ± 0.00139202 (W 0.00141483) | 0.207494 ± 0.00230052 (W 0.00657673) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.136216 ± 0.000524595 (W 0.000826872) | 0.220113 ± 0.0121943 (W 0.0062333) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.35684 ± 0.0117664 (W 0.00449847) | 3.0012 ± 0.015074 (W 0.0256763) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.79687 ± 0.00598126 (W 0.00654584) | 3.72505 ± 0.23125 (W 0.245899) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.445336 ± 0.00290354 (W 0.00289723) | 1.2695 ± 0.0533687 (W 0.0652501) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 0.677689 ± 0.00740416 (W 0.00286595) | 1.99256 ± 0.0226858 (W 0.0503144) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.034379 ± 0.000621316 (W 0.0010578) | 0.095137 ± 0.00258535 (W 0.00800388) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.056958 ± 0.000554311 (W 0.00201466) | 0.113506 ± 0.00423993 (W 0.00590957) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.403717 ± 0.0177219 (W 0.0925979) | 0.32054 ± 0.000126623 (W 0.00129727) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.432956 ± 0.0410682 (W 0.00527265) | 0.30322 ± 0.000983209 (W 0.00168589) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 4.62042 ± 0.731683 (W 0.205372) | 6.06549 ± 0.0353619 (W 0.0847119) | - | 🔵 colmat 1.31× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.99255 ± 0.749473 (W 0.0677311) | 6.83262 ± 0.428492 (W 0.499757) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 2.90402 ± 0.181645 (W 0.0135179) | 11.4521 ± 0.030124 (W 0.160109) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.93694 ± 0.151607 (W 0.0241881) | 11.5716 ± 0.223421 (W 0.640254) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.349901 ± 0.00193033 (W 0.00177473) | 0.564052 ± 0.00615474 (W 0.00321559) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.355041 ± 0.00126893 (W 0.00131806) | 0.552173 ± 0.0024976 (W 0.00561711) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.289991 ± 0.00379833 (W 0.00323466) | 1.07601 ± 0.00249158 (W 0.01488) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.33951 ± 0.0199626 (W 0.00770946) | 12.9306 ± 0.0464217 (W 0.140587) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 0.991818 ± 0.00313951 (W 0.00687874) | 3.88015 ± 0.0188082 (W 0.0508704) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.085977 ± 0.000141774 (W 0.00106518) | 0.37146 ± 0.00658798 (W 0.00520329) | - | 🔵 colmat 4.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.328741 ± 0.00351957 (W 0.00197306) | 1.15639 ± 0.0107873 (W 0.0166566) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.454466 ± 0.00247298 (W 0.00299887) | 1.20281 ± 0.0158854 (W 0.0132884) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 4.1536 ± 0.322589 (W 0.0187883) | 16.1467 ± 0.22554 (W 1.09977) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 6.10579 ± 0.0194463 (W 0.0114565) | 16.7872 ± 0.343996 (W 0.186412) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.08839 ± 0.0394467 (W 0.0259944) | 4.62043 ± 0.31238 (W 0.236089) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 1.40046 ± 0.00664581 (W 0.00442168) | 4.99703 ± 0.315631 (W 0.125128) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.100128 ± 0.000987195 (W 0.00113409) | 0.425808 ± 0.000739138 (W 0.00757838) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.165525 ± 0.00244115 (W 0.00147172) | 0.461385 ± 0.00137894 (W 0.00368824) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.488444 ± 0.00204814 (W 0.00102346) | 1.4261 ± 0.0134718 (W 0.0111652) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.489825 ± 0.0028841 (W 0.00276485) | 1.41575 ± 0.0130906 (W 0.0134774) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.99228 ± 0.0323133 (W 0.0138254) | 18.2731 ± 0.0301518 (W 0.121213) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 7.0104 ± 0.00490346 (W 0.0111812) | 18.4399 ± 0.163517 (W 1.23592) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.16943 ± 0.748993 (W 0.589877) | 20.8539 ± 0.369451 (W 1.44749) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.83794 ± 0.0315169 (W 0.0171845) | 20.5922 ± 0.173831 (W 0.236875) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.505567 ± 0.00148652 (W 0.00268362) | 1.4106 ± 0.0163601 (W 0.00976726) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.508164 ± 0.0167234 (W 0.002223) | 1.43897 ± 0.0224921 (W 0.010454) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.692238 ± 0.0039055 (W 0.00184458) | 1.68761 ± 0.0216126 (W 0.00734995) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.705337 ± 0.00267232 (W 0.185123) | 1.69368 ± 0.0126429 (W 0.0496286) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 8.98027 ± 0.0353889 (W 0.0134442) | 24.1146 ± 2.95359 (W 0.238228) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.19027 ± 0.0414432 (W 0.557163) | 24.1766 ± 0.399736 (W 1.95546) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 12.0872 ± 0.316262 (W 0.44644) | 26.0643 ± 0.657705 (W 0.181611) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 10.8892 ± 0.0759938 (W 0.0874051) | 26.2745 ± 0.111373 (W 0.446769) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.707978 ± 0.00504948 (W 0.00333713) | 1.66823 ± 0.0069602 (W 0.0105105) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.721037 ± 0.00402322 (W 0.00225663) | 1.6867 ± 0.012706 (W 0.0135696) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.038458 ± 0.000311079 (W 0.000627176) | 0.090677 ± 0.000998524 (W 0.00216944) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.039278 ± 0.000696771 (W 0.000842346) | 0.095017 ± 0.00141302 (W 0.00280827) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.77796 ± 0.0184199 (W 0.307928) | 3.4287 ± 0.157578 (W 0.456091) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.77994 ± 0.0314933 (W 0.179323) | 3.69347 ± 0.312594 (W 0.629919) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.36897 ± 0.00549591 (W 0.00330833) | 0.743426 ± 0.00388702 (W 0.00610178) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.351099 ± 0.000843825 (W 0.00175947) | 0.388957 ± 0.000972293 (W 0.00665734) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.66491 ± 0.0138887 (W 0.44106) | 22.2871 ± 0.022226 (W 0.630544) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.92231 ± 0.0283035 (W 0.0212442) | 9.29782 ± 0.189492 (W 0.246236) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.63841 ± 0.0366534 (W 0.0114987) | 13.0715 ± 0.317084 (W 1.84805) | - | 🔵 colmat 7.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 4.12347 ± 0.0147734 (W 0.0216142) | 8.07702 ± 2.29896 (W 0.401693) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.106927 ± 0.00241214 (W 0.00202224) | 0.477425 ± 0.000292883 (W 0.0587205) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.162085 ± 0.000318199 (W 0.000851213) | 0.29214 ± 0.0104926 (W 0.00792255) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.64905 ± 0.00404373 (W 0.00262406) | 0.886265 ± 0.00685858 (W 0.00263851) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.619483 ± 0.00394152 (W 0.00331078) | 0.667382 ± 0.00417064 (W 0.00325263) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 7.6469 ± 0.0175558 (W 0.0186977) | 28.4737 ± 0.130249 (W 0.83429) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.78721 ± 0.0207593 (W 0.0374657) | 12.6148 ± 0.123931 (W 0.0810217) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.72869 ± 0.00418524 (W 0.00963996) | 7.91562 ± 0.145237 (W 0.0215701) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.34573 ± 0.0722696 (W 0.073388) | 25.1262 ± 0.243564 (W 1.06897) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.448076 ± 0.00259523 (W 0.00442459) | 0.567093 ± 0.000937474 (W 0.00199558) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.451976 ± 0.00346041 (W 0.00353531) | 0.94496 ± 0.00686442 (W 0.00227193) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.606441 ± 0.00204898 (W 0.00386287) | 2.81819 ± 0.0819291 (W 0.12894) | - | 🔵 colmat 4.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 9.04094 ± 0.00339698 (W 0.0276318) | 53.368 ± 0.349323 (W 1.97214) | - | 🔵 colmat 5.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.54455 ± 0.191717 (W 0.0586812) | 7.59243 ± 0.22559 (W 0.0798631) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.361588 ± 0.00281017 (W 0.00303857) | 0.65912 ± 0.0114663 (W 0.0961048) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.781275 ± 0.0479231 (W 0.00862109) | 3.01938 ± 0.0255776 (W 0.0882783) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.874162 ± 0.00508693 (W 0.00355462) | 1.61264 ± 0.0150046 (W 0.109967) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 11.7637 ± 0.223621 (W 0.241395) | 63.8443 ± 1.18862 (W 2.29928) | - | 🔵 colmat 5.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 16.4223 ± 0.0293083 (W 0.137209) | 35.3077 ± 1.48183 (W 1.98941) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.69487 ± 0.250756 (W 0.194501) | 8.29915 ± 0.129242 (W 0.113896) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 5.4336 ± 0.0148471 (W 0.0238876) | 13.374 ± 0.27003 (W 0.542623) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.384568 ± 0.00272883 (W 0.0021343) | 0.669709 ± 0.000491762 (W 0.00653195) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.269271 ± 0.0017352 (W 0.0016441) | 0.665959 ± 0.00675099 (W 0.0139599) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.763886 ± 0.00495326 (W 0.00229191) | 1.73377 ± 0.0114649 (W 0.0140201) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.772175 ± 0.0105802 (W 0.0065055) | 1.745 ± 0.0164065 (W 0.0168933) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 16.7187 ± 1.70251 (W 1.02923) | 31.718 ± 0.156503 (W 1.07388) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 16.736 ± 0.0468599 (W 0.0323865) | 31.9865 ± 0.303372 (W 1.26301) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.8345 ± 0.0925107 (W 0.501263) | 28.045 ± 0.357557 (W 0.548677) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.9662 ± 0.162201 (W 0.0996025) | 28.3361 ± 0.329783 (W 0.604045) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.744566 ± 0.00672033 (W 0.00550483) | 1.715 ± 0.00576261 (W 0.0986515) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.745987 ± 0.00172098 (W 0.00346611) | 1.69216 ± 0.00756008 (W 0.0147936) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.07109 ± 0.00273759 (W 0.00341747) | 2.05472 ± 0.107667 (W 0.103482) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.0904 ± 0.00400201 (W 0.00375762) | 2.04724 ± 0.0149791 (W 0.0175366) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.4542 ± 0.025915 (W 0.165735) | 42.847 ± 0.433914 (W 2.20652) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.4846 ± 0.0631128 (W 0.140123) | 44.6021 ± 0.0350413 (W 2.79802) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 18.6666 ± 0.139781 (W 1.10671) | 39.8753 ± 0.179541 (W 0.705848) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.0812 ± 0.312426 (W 0.73587) | 42.4923 ± 1.40343 (W 3.74446) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.06852 ± 0.00566916 (W 0.00319371) | 2.08061 ± 0.023914 (W 0.0105272) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.07957 ± 0.00441976 (W 0.00335706) | 2.09478 ± 0.0377509 (W 0.01491) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.124677 ± 0.000663981 (W 0.00272173) | 0.125106 ± 0.00258043 (W 0.00395215) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.125326 ± 0.00161109 (W 0.00153089) | 0.125836 ± 0.000293655 (W 0.0038701) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.82663 ± 0.010267 (W 0.104578) | 4.2428 ± 0.121292 (W 0.461211) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.82723 ± 0.0138666 (W 0.153524) | 4.09158 ± 0.482337 (W 0.368825) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.265662 ± 0.00109006 (W 0.00101263) | 0.31501 ± 0.00247382 (W 0.0075415) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31107 ± 0.00182424 (W 0.00153924) | 0.368639 ± 0.00532805 (W 0.0389762) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.84742 ± 0.0612945 (W 0.0128453) | 4.76939 ± 0.286101 (W 0.317224) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 4.76376 ± 0.0123198 (W 0.00513601) | 5.64216 ± 0.0662033 (W 0.0332116) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.15837 ± 0.00199111 (W 0.0111516) | 1.99959 ± 0.0640426 (W 0.120669) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.09768 ± 0.0632274 (W 0.0109899) | 2.75011 ± 0.00894073 (W 0.129898) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.070267 ± 0.000535824 (W 0.00107222) | 0.117776 ± 0.00232661 (W 0.00466863) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.108927 ± 0.000984598 (W 0.00185541) | 0.155425 ± 0.00362811 (W 0.00841737) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.517984 ± 0.00298212 (W 0.00344227) | 0.602324 ± 0.00171746 (W 0.00261587) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.599654 ± 0.00358111 (W 0.005499) | 0.60977 ± 0.00113096 (W 0.00163155) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.79891 ± 0.0404684 (W 0.0937313) | 8.06915 ± 0.0801578 (W 0.0171516) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 7.96649 ± 0.284662 (W 0.332542) | 8.97327 ± 0.370429 (W 0.398687) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.30681 ± 0.0265398 (W 0.00601411) | 19.9217 ± 0.0810904 (W 0.845289) | - | 🔵 colmat 4.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.76185 ± 0.0388117 (W 0.0134634) | 19.0527 ± 0.159111 (W 0.111224) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.382978 ± 0.115774 (W 0.0049186) | 0.809225 ± 0.00482647 (W 0.00135684) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.403967 ± 0.00738374 (W 0.00328357) | 0.803634 ± 0.00183085 (W 0.00149555) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.482785 ± 0.00443658 (W 0.0039552) | 1.2876 ± 0.0414287 (W 0.0144339) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 8.2554 ± 0.161305 (W 0.639617) | 19.2938 ± 0.239364 (W 1.27276) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.19732 ± 0.0149445 (W 0.0858216) | 5.42267 ± 0.0689151 (W 0.106114) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.150625 ± 0.00210715 (W 0.00212814) | 0.460696 ± 0.00496798 (W 0.0796587) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.561802 ± 0.00736759 (W 0.00755866) | 1.47844 ± 0.031001 (W 0.013507) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.820834 ± 0.00418145 (W 0.00697113) | 1.57288 ± 0.0183265 (W 0.0272876) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.6049 ± 0.140662 (W 0.659154) | 26.7264 ± 0.219686 (W 1.29513) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 14.8399 ± 0.314598 (W 0.42767) | 27.9358 ± 2.63522 (W 1.5698) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.35181 ± 0.00460677 (W 0.0117933) | 6.2044 ± 0.0579144 (W 0.0629248) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.03043 ± 0.0161353 (W 0.00653558) | 7.06112 ± 0.0630752 (W 0.123382) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.173894 ± 0.00125709 (W 0.0020621) | 0.502184 ± 0.00809923 (W 0.0111979) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.223623 ± 0.000720208 (W 0.00174437) | 0.566252 ± 0.00587715 (W 0.0149089) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.751086 ± 0.00342063 (W 0.00193519) | 1.70007 ± 0.0355208 (W 0.0143767) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.751606 ± 0.00605191 (W 0.00711312) | 1.69121 ± 0.0793954 (W 0.0142283) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 13.7923 ± 0.00520997 (W 0.0268229) | 28.2053 ± 0.196075 (W 0.347892) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.7647 ± 0.0332055 (W 0.0932418) | 28.544 ± 0.304013 (W 0.231483) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 16.8724 ± 0.0681689 (W 1.0865) | 31.6869 ± 0.278329 (W 1.0157) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 16.885 ± 0.190559 (W 0.123744) | 31.8761 ± 0.158075 (W 1.23735) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.777166 ± 0.00289296 (W 0.00451692) | 1.71019 ± 0.0394396 (W 0.0120416) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.773466 ± 0.00196943 (W 0.00247439) | 1.72385 ± 0.0246271 (W 0.0138505) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.05014 ± 0.0033614 (W 0.00308473) | 2.02167 ± 0.0244039 (W 0.0174814) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.06457 ± 0.00437797 (W 0.00353249) | 2.09358 ± 0.0157123 (W 0.0391618) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 18.1654 ± 0.171777 (W 0.0768293) | 39.8389 ± 0.425923 (W 1.39594) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 18.3226 ± 0.339202 (W 0.286369) | 39.9311 ± 0.484762 (W 2.75067) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 21.8718 ± 0.107367 (W 0.407671) | 42.9793 ± 0.097561 (W 0.947951) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 21.9357 ± 0.0680402 (W 0.188393) | 45.103 ± 1.80805 (W 2.63127) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.09879 ± 0.0851156 (W 0.00559657) | 2.0856 ± 0.0138149 (W 0.0166085) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.11402 ± 0.00668589 (W 0.00406534) | 2.11763 ± 0.0261607 (W 0.0104516) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.076367 ± 0.000400924 (W 0.000903844) | 0.142036 ± 0.00337635 (W 0.00295703) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.079747 ± 0.00146472 (W 0.00096366) | 0.144236 ± 0.0053311 (W 0.00392431) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.93336 ± 0.276825 (W 0.108235) | 4.33236 ± 0.124447 (W 0.362738) | - | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.30475 ± 0.355215 (W 0.0984883) | 4.53075 ± 0.296911 (W 0.535902) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- harness commit: `b21e217ba50db8272ba0fc9c7cb542c4bbf1168f`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `41a404dc419a8332a7adbce11c347efa7b348b0f7ab05300ca04e3c2a16a5007`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-small-mkl-t16-a --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T012047Z-p276.2-small-mkl-t16-a/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2026.2; kernel not reported by the vendor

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
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2933254.456 kHz, median 2972067.5 kHz; max 56.75 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (18 cell(s), 5100 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (275 sample(s) across 15 cell(s); recorded; run kept).**
</details>

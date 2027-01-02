# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T01:39:24.715503Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.19%, worst 101.70% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 50 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.79%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00099 ± 3.60555e-05 (W 9.17606e-05) | 0.00231 ± 0.000122202 (W 0.000140026) | 0.00328 ± 7.81025e-05 (W 0.00011077) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00172 ± 7e-05 (W 4.08656e-05) | 0.00454 ± 0.000116762 (W 0.000136821) | 0.00654 ± 5.2915e-05 (W 7.64147e-05) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 3.80× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0035 ± 3e-05 (W 1.30384e-05) | 0.009569 ± 0.000129732 (W 8.60541e-05) | 0.009489 ± 4.55741e-05 (W 5.59464e-05) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0073 ± 0.000231884 (W 6.4181e-05) | 0.067398 ± 0.0096559 (W 0.0148419) | 0.02059 ± 0.000144108 (W 0.000147774) | 🔵 colmat 9.23× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020929 ± 7.57188e-05 (W 5.18382e-05) | 0.122026 ± 0.00219293 (W 0.0223467) | 0.049409 ± 0.000111132 (W 0.000104858) | 🔵 colmat 5.83× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052629 ± 0.000170119 (W 0.000866696) | 0.144955 ± 0.031081 (W 0.0308545) | 0.121816 ± 0.000454569 (W 0.000130576) | 🔵 colmat 2.75× faster than `faer` (marginal: spread 0.63 of the difference) | 🔵 colmat 2.31× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.160365 ± 0.000368284 (W 0.00159466) | 0.243652 ± 0.00142643 (W 0.00281838) | 0.345429 ± 0.000420357 (W 0.00139721) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.417776 ± 0.000309689 (W 0.00248152) | 0.474215 ± 0.000726659 (W 0.00604322) | 1.19032 ± 0.0358668 (W 0.00271212) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.33894 ± 0.000834738 (W 0.00393486) | 1.3422 ± 0.00209142 (W 0.00559827) | 2.67382 ± 0.00415386 (W 0.0162996) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068108 ± 0.00625573 (W 0.000356679) | 0.188964 ± 0.000388501 (W 0.000970428) | 0.154185 ± 0.00117222 (W 0.000585401) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.138316 ± 0.0129965 (W 0.00220651) | 0.140556 ± 0.000509912 (W 0.00182819) | 0.244882 ± 0.000160032 (W 0.024586) | · | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.050348 ± 0.000446766 (W 0.000121788) | 0.097627 ± 0.00129778 (W 0.00209714) | 0.138475 ± 0.00048816 (W 0.00109214) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052468 ± 0.000473262 (W 0.000117462) | 0.075247 ± 0.00024934 (W 0.000802789) | 0.121426 ± 0.000420357 (W 0.000908146) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 1.52753e-05 (W 3.53582e-05) | 0.00223 ± 9.53939e-05 (W 0.000139642) | 0.00348 ± 0.000144362 (W 9.92381e-05) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00178 ± 1e-05 (W 2.40832e-05) | 0.0046 ± 0.000104083 (W 0.000119592) | 0.00649 ± 5.68624e-05 (W 9.6001e-05) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00341 ± 4.46132e-05 (W 2.59654e-05) | 0.009469 ± 2.6839e-05 (W 0.000215653) | 0.00956 ± 3.60555e-05 (W 0.000115101) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00799 ± 7e-05 (W 2.93292e-05) | 0.068238 ± 0.0164087 (W 0.013203) | 0.02076 ± 0.000119039 (W 0.000130604) | 🔵 colmat 8.54× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02253 ± 6.32218e-05 (W 8.6454e-05) | 0.121367 ± 0.0027518 (W 0.00296348) | 0.049618 ± 0.000144684 (W 6.02926e-05) | 🔵 colmat 5.39× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051218 ± 0.000828599 (W 0.000172137) | 0.156725 ± 0.00292718 (W 0.0326397) | 0.121516 ± 0.00062482 (W 0.00102084) | 🔵 colmat 3.06× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.167075 ± 0.000665232 (W 0.000918508) | 0.240963 ± 0.00142777 (W 0.0059579) | 0.345819 ± 0.00031749 (W 0.00114344) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.418677 ± 0.00184232 (W 0.00325571) | 0.471875 ± 0.00442955 (W 0.0113254) | 1.23386 ± 0.00396032 (W 0.00189828) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.95× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.33847 ± 0.00474342 (W 0.00803061) | 1.3439 ± 0.00489361 (W 0.00327009) | 2.68479 ± 0.00564748 (W 0.0185143) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.051919 ± 0.000589845 (W 0.00025183) | 0.752786 ± 0.00239532 (W 0.0070458) | 0.222853 ± 0.000915369 (W 0.00130086) | 🔵 colmat 14.50× faster than `faer` | 🔵 colmat 4.29× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.138875 ± 0.00585135 (W 0.00200324) | 0.143446 ± 0.0135614 (W 0.00247013) | 0.248002 ± 0.000177858 (W 0.0027663) | · | 🔵 colmat 1.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.052779 ± 0.000573638 (W 0.000165349) | 0.075358 ± 0.000137961 (W 0.000382649) | 0.120886 ± 0.00054879 (W 0.00123164) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.050278 ± 0.000492128 (W 0.000161348) | 0.096017 ± 0.00119113 (W 0.00415985) | 0.138296 ± 0.000144222 (W 0.00110547) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00145 ± 1.1547e-05 (W 3.36155e-05) | 0.00323 ± 1.52753e-05 (W 3.1305e-05) | 0.00956 ± 0.000311866 (W 0.000492916) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 6.59× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00418 ± 0.000111505 (W 4.58388e-05) | 0.01043 ± 9.75551e-05 (W 9.05826e-05) | 0.01052 ± 0.000130128 (W 8.37813e-05) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01094 ± 4.53909e-05 (W 4.90133e-05) | 0.014949 ± 0.0001367 (W 0.000230836) | 0.028259 ± 0.000161658 (W 0.000296827) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025779 ± 0.000427902 (W 6.36396e-05) | 0.068818 ± 0.00346108 (W 0.00973623) | 0.062688 ± 0.000601775 (W 0.000775996) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078278 ± 0.000150401 (W 0.000155786) | 0.116097 ± 0.000716722 (W 0.00296095) | 0.196824 ± 0.00229348 (W 0.00200641) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186904 ± 0.000340984 (W 0.00092516) | 0.219623 ± 0.0021867 (W 0.0044707) | 0.469305 ± 0.000400666 (W 0.00228174) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.62833 ± 0.00104616 (W 0.0021983) | 0.63216 ± 0.00109665 (W 0.00404776) | 1.4918 ± 0.0024193 (W 0.00487255) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49833 ± 0.00205099 (W 0.00376721) | 1.49694 ± 0.00274708 (W 0.00395372) | 3.48271 ± 0.00815875 (W 0.0104023) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.02512 ± 0.0116617 (W 0.00841717) | 5.01712 ± 0.00457806 (W 0.00571181) | 11.84 ± 0.0246529 (W 0.0159685) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.217423 ± 0.00252518 (W 0.000895952) | 0.289421 ± 0.00131478 (W 0.00148647) | 0.536133 ± 0.00173601 (W 0.00147227) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.3136 ± 0.0243148 (W 0.00279539) | 0.290081 ± 0.0199138 (W 0.00192912) | 0.705568 ± 0.000888848 (W 0.00278337) | · | 🔵 colmat 2.25× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.188744 ± 0.0010062 (W 0.00136925) | 0.236383 ± 0.00227024 (W 0.0148428) | 0.483635 ± 0.000196044 (W 0.00114061) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196804 ± 0.000489932 (W 0.00111636) | 0.201094 ± 0.000543081 (W 0.0010979) | 0.557992 ± 0.021123 (W 0.0118834) | · | 🔵 colmat 2.84× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00133 ± 1.52753e-05 (W 3.76829e-05) | 0.00325 ± 1.52753e-05 (W 3.12922e-05) | 0.009459 ± 0.000160935 (W 0.000553367) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 7.11× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004189 ± 2.51064e-05 (W 3.67451e-05) | 0.010499 ± 2.51064e-05 (W 0.00013305) | 0.010689 ± 0.000102144 (W 0.000104495) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011129 ± 5.89661e-05 (W 2.42136e-05) | 0.015009 ± 2.52389e-05 (W 0.000187593) | 0.02842 ± 0.000186065 (W 0.000198868) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024719 ± 4.62637e-05 (W 7.95814e-05) | 0.070497 ± 0.00521705 (W 0.00392901) | 0.064128 ± 0.000330202 (W 0.000631601) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.079877 ± 0.000406735 (W 0.000149212) | 0.115096 ± 0.000848322 (W 0.00355218) | 0.196654 ± 0.0017352 (W 0.00195996) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.198174 ± 0.00128345 (W 0.000941546) | 0.219853 ± 0.00247367 (W 0.00492304) | 0.484354 ± 0.00187793 (W 0.00264351) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.627 ± 0.0041755 (W 0.002851) | 0.63255 ± 0.000799771 (W 0.00232019) | 1.49676 ± 0.0032985 (W 0.00298539) | · | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49724 ± 0.0019847 (W 0.00352827) | 1.49643 ± 0.000506794 (W 0.00216235) | 3.57637 ± 0.0118446 (W 0.00936561) | · | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.02239 ± 0.0209528 (W 0.00448943) | 5.0247 ± 0.00222578 (W 0.00813161) | 11.8622 ± 0.0223659 (W 0.0157606) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.187174 ± 0.000574195 (W 0.00124293) | 1.59653 ± 0.00446869 (W 0.015883) | 6.53033 ± 0.216683 (W 0.0058426) | 🔵 colmat 8.53× faster than `faer` | 🔵 colmat 34.89× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.31704 ± 0.000888775 (W 0.0206955) | 0.32437 ± 0.00124981 (W 0.00164242) | 0.699838 ± 0.0024561 (W 0.00463217) | · | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.195594 ± 0.00040104 (W 0.000776085) | 0.200104 ± 0.0010452 (W 0.00100572) | 0.567112 ± 0.00281904 (W 0.00398054) | · | 🔵 colmat 2.90× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.187544 ± 0.000674191 (W 0.001035) | 0.242722 ± 0.0140755 (W 0.0141107) | 0.481505 ± 0.000900722 (W 0.00172264) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.52753e-05 (W 3.27109e-05) | 0.00217 ± 0.000115326 (W 0.000129789) | 0.00253 ± 0.000159594 (W 0.000111845) | 🔵 colmat 3.56× faster than `faer` | 🔵 colmat 4.15× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00159 ± 1e-05 (W 4.27785e-05) | 0.00306 ± 8.5049e-05 (W 0.00017126) | 0.00363 ± 7.23418e-05 (W 0.000148092) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00291 ± 2.08167e-05 (W 4.20714e-05) | 0.00493 ± 6.55744e-05 (W 0.000142419) | 0.00704 ± 0.000145717 (W 6.3649e-05) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00481 ± 4.3589e-05 (W 0.000104881) | 0.044758 ± 0.0025947 (W 0.00369306) | 0.010599 ± 0.000105642 (W 0.000103384) | 🔵 colmat 9.31× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01137 ± 0.000134288 (W 6.12062e-05) | 0.159615 ± 0.00207072 (W 0.0335463) | 0.028579 ± 0.000181475 (W 0.000199123) | 🔵 colmat 14.04× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.0252 ± 0.000135709 (W 6.08383e-05) | 0.101376 ± 0.0582516 (W 0.0688173) | 0.061758 ± 0.000440341 (W 0.000253239) | · | 🔵 colmat 2.45× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.079347 ± 0.000328817 (W 8.55815e-05) | 0.29214 ± 0.0122451 (W 0.0219121) | 0.195394 ± 0.000779981 (W 0.00154657) | 🔵 colmat 3.68× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.197573 ± 0.000395462 (W 0.0012291) | 0.397287 ± 0.00403452 (W 0.0522458) | 0.463645 ± 0.00145357 (W 0.00212297) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 0.687678 ± 0.00405184 (W 0.00398846) | 0.803245 ± 0.00281805 (W 0.00351319) | 1.48227 ± 0.00149304 (W 0.00391012) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036279 ± 0.000281017 (W 0.000223851) | 0.179815 ± 0.000319954 (W 0.00122752) | 0.081977 ± 0.000293258 (W 0.000983272) | 🔵 colmat 4.96× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.026659 ± 0.000372201 (W 0.000163686) | 0.059408 ± 0.00116367 (W 0.00251197) | 0.075968 ± 0.00330633 (W 0.0011964) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.02462 ± 0.000315685 (W 9.10725e-05) | 0.048029 ± 0.000295111 (W 0.00160294) | 0.081067 ± 0.000551145 (W 0.000614296) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027789 ± 0.000115036 (W 0.000122185) | 0.039048 ± 0.00061709 (W 0.000385487) | 0.097406 ± 0.001306 (W 0.000701233) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0006 ± 4.16333e-05 (W 3.27109e-05) | 0.00223 ± 0.000120968 (W 0.000173436) | 0.0025 ± 0.000130512 (W 0.000119917) | 🔵 colmat 3.72× faster than `faer` | 🔵 colmat 4.17× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00139 ± 1e-05 (W 2.38747e-05) | 0.00292 ± 2.88675e-05 (W 5.91118e-05) | 0.00358 ± 0.000160104 (W 0.000104976) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00225 ± 3.21455e-05 (W 2.50998e-05) | 0.0049 ± 6.65833e-05 (W 0.000152601) | 0.00695 ± 0.000122882 (W 4.8551e-05) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 3.09× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.004069 ± 1.51767e-05 (W 2.75536e-05) | 0.045129 ± 0.00567805 (W 0.00370642) | 0.010649 ± 0.000108029 (W 7.56657e-05) | 🔵 colmat 11.09× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011359 ± 6.68356e-05 (W 2.09595e-05) | 0.158485 ± 0.00143674 (W 0.0402139) | 0.028889 ± 6.55744e-05 (W 0.00029117) | 🔵 colmat 13.95× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.02665 ± 0.000147751 (W 7.32346e-05) | 0.096677 ± 0.00653142 (W 0.0650109) | 0.062198 ± 0.000250067 (W 0.000326833) | 🔵 colmat 3.63× faster than `faer` (marginal: spread 0.93 of the difference) | 🔵 colmat 2.33× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.081287 ± 0.000105357 (W 0.000139055) | 0.293761 ± 0.0233056 (W 0.062357) | 0.196863 ± 0.00122366 (W 0.00109644) | 🔵 colmat 3.61× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.195243 ± 0.00284944 (W 0.00125366) | 0.387047 ± 0.0649655 (W 0.0663085) | 0.466975 ± 0.00132827 (W 0.0015625) | 🔵 colmat 1.98× faster than `faer` (marginal: spread 0.63 of the difference) | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.688908 ± 0.00348685 (W 0.00411199) | 0.806715 ± 0.00324084 (W 0.00640643) | 1.4888 ± 0.000589661 (W 0.00256237) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045728 ± 0.00034668 (W 8.03511e-05) | 0.387807 ± 0.00129178 (W 0.0067684) | 0.258132 ± 0.0013983 (W 0.00169844) | 🔵 colmat 8.48× faster than `faer` | 🔵 colmat 5.64× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.030539 ± 0.000793494 (W 0.000503309) | 0.047289 ± 0.000204042 (W 0.000707252) | 0.161345 ± 0.0010263 (W 0.00199468) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 5.28× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.027559 ± 0.000277369 (W 9.02175e-05) | 0.039578 ± 0.000392072 (W 0.000621543) | 0.096987 ± 0.0121711 (W 0.000791049) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.024689 ± 0.000344287 (W 6.45755e-05) | 0.048668 ± 0.000291376 (W 0.0013208) | 0.080517 ± 0.00110473 (W 0.000320358) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0012 ± 3.4641e-05 (W 3.2912e-05) | 0.00296 ± 4.58258e-05 (W 9.39149e-05) | 0.00296 ± 8.77895e-05 (W 5.10607e-05) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00263 ± 3.05505e-05 (W 3.42053e-05) | 0.00765 ± 6.05007e-05 (W 9.03454e-05) | 0.00627 ± 9.0185e-05 (W 0.000124644) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00579 ± 1.73205e-05 (W 2.90207e-05) | 0.01457 ± 0.000129384 (W 0.000149864) | 0.01519 ± 6.35085e-06 (W 0.000113936) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.012609 ± 4.20357e-05 (W 5.13829e-05) | 0.073047 ± 0.0158905 (W 0.0147355) | 0.032519 ± 0.000356791 (W 0.000304516) | 🔵 colmat 5.79× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039579 ± 7.55667e-05 (W 3.60597e-05) | 0.129966 ± 0.00243644 (W 0.00856033) | 0.099587 ± 0.0004764 (W 0.000380303) | 🔵 colmat 3.28× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.096887 ± 0.000503422 (W 0.00026414) | 0.160375 ± 0.00199188 (W 0.0142635) | 0.230173 ± 0.00187463 (W 0.00185479) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.30776 ± 0.00026142 (W 0.00102346) | 0.378758 ± 0.00274137 (W 0.0029564) | 0.746306 ± 0.000826632 (W 0.00437076) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.763326 ± 0.00181169 (W 0.00248825) | 0.791085 ± 0.003606 (W 0.0042116) | 1.75216 ± 0.0104374 (W 0.0043057) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.50222 ± 0.00326646 (W 0.00811205) | 2.50658 ± 0.00275609 (W 0.00918072) | 5.82268 ± 0.00554083 (W 0.0114795) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102156 ± 0.000939218 (W 0.00020388) | 0.285811 ± 0.00150646 (W 0.000759124) | 0.268992 ± 0.000506113 (W 0.00162496) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.160795 ± 0.000783135 (W 0.00116294) | 0.172325 ± 0.000577148 (W 0.00183452) | 0.366489 ± 0.0102535 (W 0.0116291) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.097616 ± 0.000226974 (W 0.000102859) | 0.140066 ± 0.0014376 (W 0.00603017) | 0.252802 ± 0.000238607 (W 0.00134331) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096717 ± 0.00131325 (W 0.000163646) | 0.109466 ± 0.000246881 (W 0.000396816) | 0.3146 ± 0.00570494 (W 0.00225621) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 2.64575e-05 (W 2.73861e-05) | 0.00297 ± 0.00011 (W 8.35057e-05) | 0.00293 ± 0.00012741 (W 4.80853e-05) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0025 ± 1e-05 (W 3.42053e-05) | 0.00761 ± 7.76745e-05 (W 0.000147072) | 0.00608 ± 9.32577e-05 (W 0.000103948) | 🔵 colmat 3.04× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00599 ± 4e-05 (W 4.42289e-05) | 0.014639 ± 0.000103636 (W 0.000141104) | 0.015359 ± 0.00012287 (W 0.000145699) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013139 ± 6.09945e-05 (W 3.34858e-05) | 0.076118 ± 0.0028722 (W 0.0166145) | 0.032449 ± 5.03322e-05 (W 0.000411969) | 🔵 colmat 5.79× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039969 ± 0.000118899 (W 7.16464e-05) | 0.140986 ± 0.0010403 (W 0.00880115) | 0.099987 ± 6.97878e-05 (W 0.00104471) | 🔵 colmat 3.53× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.093427 ± 0.000650026 (W 0.000195141) | 0.169905 ± 0.00782168 (W 0.0164077) | 0.229523 ± 0.000428848 (W 0.0015472) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31164 ± 0.00200081 (W 0.00122435) | 0.380048 ± 0.00149413 (W 0.00547538) | 0.743546 ± 0.00294385 (W 0.00486486) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.763966 ± 0.000796513 (W 0.00224974) | 0.789555 ± 0.0031557 (W 0.00740312) | 1.80868 ± 0.00811971 (W 0.00275085) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.49768 ± 0.00246784 (W 0.00793908) | 2.50628 ± 0.00766359 (W 0.00542813) | 5.83138 ± 0.00894113 (W 0.00907404) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.108776 ± 0.000344428 (W 0.000197773) | 0.779276 ± 0.00759143 (W 0.0170209) | 0.502704 ± 0.00230186 (W 0.00263247) | 🔵 colmat 7.16× faster than `faer` | 🔵 colmat 4.62× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.142075 ± 0.000543314 (W 0.0018549) | 0.169054 ± 0.00237501 (W 0.0026469) | 0.360279 ± 0.0159307 (W 0.0162212) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.097017 ± 0.000381881 (W 0.000130077) | 0.109437 ± 0.000296873 (W 0.000969491) | 0.31142 ± 0.0133669 (W 0.00246737) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097627 ± 0.000781748 (W 6.65582e-05) | 0.139736 ± 0.00347656 (W 0.00563518) | 0.252762 ± 0.000617441 (W 0.0012961) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `75a502ed5241bf88aaaf98575949fae957512fdc877ba2b901b2d7cdbe86220b`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-mkl-8t --job-id 10948 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T013317Z-p281.6-before-colmat-kernels-mkl-8t/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2955169.898 kHz, median 2968060.0 kHz; max 51.375 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1174 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (23 sample(s) across 7 cell(s); recorded; run kept).**
</details>

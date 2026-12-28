# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T04:17:56.029622Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.90%, worst 118.29% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 224 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.51%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00126 ± 2.08167e-05 (W 2.44949e-05) | 0.00242 ± 3.60555e-05 (W 0.000113886) | 0.00331 ± 1e-05 (W 8.52643e-05) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00267 ± 2.64575e-05 (W 3.67423e-05) | 0.00463 ± 0.000168662 (W 0.000182565) | 0.00663 ± 5.23482e-05 (W 0.000116932) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003909 ± 2.28108e-05 (W 2.92438e-05) | 0.0094 ± 0.000155671 (W 0.000127013) | 0.00921 ± 5.80259e-05 (W 7.04791e-05) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00775 ± 2.62742e-05 (W 4.04129e-05) | 0.041299 ± 0.00232032 (W 0.0150061) | 0.02075 ± 5.45619e-05 (W 7.86276e-05) | 🔵 colmat 5.33× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02172 ± 3.751e-05 (W 4.43757e-05) | 0.122027 ± 0.00231972 (W 0.0207552) | 0.049639 ± 0.000187751 (W 0.000121788) | 🔵 colmat 5.62× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052788 ± 2.64575e-05 (W 0.000177599) | 0.150346 ± 0.0334929 (W 0.0364553) | 0.122386 ± 0.00020664 (W 0.00100441) | 🔵 colmat 2.85× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.162115 ± 0.000244199 (W 0.000218632) | 0.242072 ± 0.00177223 (W 0.00225435) | 0.34605 ± 0.000785638 (W 0.00151641) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.418077 ± 0.00228955 (W 0.00382366) | 0.463795 ± 0.00998849 (W 0.0179269) | 1.25358 ± 0.0237883 (W 0.00215279) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.34292 ± 0.00422536 (W 0.00401457) | 1.34735 ± 0.00178094 (W 0.00331043) | 2.67867 ± 0.00454051 (W 0.0243416) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068518 ± 0.000427707 (W 0.000409538) | 0.188904 ± 0.000749867 (W 0.00159405) | 0.160825 ± 0.00174116 (W 0.000836558) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.138106 ± 0.000430372 (W 0.00145909) | 0.146295 ± 0.00308277 (W 0.00282942) | 0.244532 ± 0.000370045 (W 0.0234576) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.051548 ± 0.000152317 (W 0.000277765) | 0.095017 ± 0.000479618 (W 0.00431953) | 0.138386 ± 0.000352501 (W 0.000715366) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052878 ± 0.000161298 (W 0.000818935) | 0.075408 ± 0.000318957 (W 0.000294719) | 0.120426 ± 0.00124425 (W 0.000630132) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00128 ± 5.7735e-06 (W 1.24579e-05) | 0.00235 ± 8.88819e-05 (W 0.000129993) | 0.00329 ± 6.02771e-05 (W 8.59069e-05) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00285 ± 1.52753e-05 (W 2.38747e-05) | 0.00466 ± 0.000196044 (W 0.000119708) | 0.00673 ± 0.000228108 (W 0.000299834) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003729 ± 1.67432e-05 (W 3.91433e-05) | 0.00966 ± 0.000153731 (W 0.000620382) | 0.00942 ± 9.07377e-05 (W 0.000103098) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00846 ± 6.39296e-05 (W 5.4472e-05) | 0.047889 ± 0.0159458 (W 0.0158654) | 0.02071 ± 4.74377e-05 (W 6.96147e-05) | 🔵 colmat 5.66× faster than `faer` (marginal: spread 0.79 of the difference) | 🔵 colmat 2.45× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022989 ± 4.04145e-05 (W 3.07604e-05) | 0.077497 ± 0.0263165 (W 0.0227957) | 0.049409 ± 9.65764e-05 (W 0.000105661) | 🔵 colmat 3.37× faster than `faer` (marginal: spread 0.85 of the difference) | 🔵 colmat 2.15× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.052698 ± 0.000625844 (W 0.000144735) | 0.156675 ± 0.0062904 (W 0.0290821) | 0.121646 ± 0.000190788 (W 0.000894695) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.168054 ± 0.00235356 (W 0.000595484) | 0.242002 ± 0.00245734 (W 0.00545221) | 0.346769 ± 0.000276225 (W 0.00126306) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.417177 ± 0.00218898 (W 0.00298877) | 0.470595 ± 0.00521242 (W 0.00878756) | 1.266 ± 0.0128834 (W 0.00316323) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.3446 ± 0.00296185 (W 0.00730934) | 1.35133 ± 0.00326661 (W 0.00351464) | 2.68431 ± 0.00553672 (W 0.0051654) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052898 ± 6.67108e-05 (W 0.000185254) | 0.749466 ± 0.00407633 (W 0.0081475) | 0.222683 ± 0.000824035 (W 0.00112466) | 🔵 colmat 14.17× faster than `faer` | 🔵 colmat 4.21× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.138146 ± 0.00106579 (W 0.00867637) | 0.148055 ± 0.0124507 (W 0.00156547) | 0.247612 ± 5.50757e-05 (W 0.00611937) | · | 🔵 colmat 1.79× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053148 ± 0.000276816 (W 6.38764e-05) | 0.075668 ± 9.79302e-05 (W 0.000537969) | 0.118666 ± 0.000168622 (W 0.00101536) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051519 ± 0.000449889 (W 0.000219632) | 0.094787 ± 0.000474377 (W 0.00347609) | 0.138386 ± 0.00024392 (W 0.000772695) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00189 ± 6.97639e-05 (W 2.70592e-05) | 0.00323 ± 1e-05 (W 2.60768e-05) | 0.009739 ± 0.000850651 (W 0.000601078) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 5.15× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00424 ± 3.78594e-05 (W 2.70185e-05) | 0.01036 ± 4.04145e-05 (W 0.000159073) | 0.01037 ± 6.37992e-05 (W 8.7534e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011569 ± 7.40968e-05 (W 5.0451e-05) | 0.01492 ± 7.26659e-05 (W 8.77571e-05) | 0.028519 ± 5.68624e-05 (W 0.000192042) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025909 ± 2.0502e-05 (W 8.60233e-05) | 0.063048 ± 0.00643612 (W 0.0112759) | 0.063758 ± 0.000747061 (W 0.000574152) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078927 ± 0.00013027 (W 0.000111357) | 0.115226 ± 0.00200611 (W 0.00276392) | 0.198554 ± 0.0020602 (W 0.00489021) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.187174 ± 0.000459366 (W 0.001108) | 0.219573 ± 0.00365194 (W 0.00450973) | 0.492784 ± 0.00207529 (W 0.00333564) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.63187 ± 0.0020753 (W 0.00228772) | 0.63242 ± 0.00222815 (W 0.00242517) | 1.49804 ± 0.000909731 (W 0.0044241) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49929 ± 0.0042194 (W 0.00347907) | 1.49789 ± 0.00037581 (W 0.00201864) | 3.57799 ± 0.00996527 (W 0.00840532) | · | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.04937 ± 0.0188197 (W 0.0065086) | 5.02919 ± 0.00965202 (W 0.00651976) | 11.8905 ± 0.0373587 (W 0.0163569) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.219163 ± 0.000927146 (W 0.00124595) | 0.289221 ± 0.000249065 (W 0.00168743) | 0.536723 ± 0.00768204 (W 0.00173414) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.31458 ± 0.022652 (W 0.0253403) | 0.286691 ± 0.000190875 (W 0.00225687) | 0.706448 ± 0.000437722 (W 0.00216198) | · | 🔵 colmat 2.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.191144 ± 0.000657951 (W 0.00105862) | 0.237842 ± 0.0119814 (W 0.0143058) | 0.489495 ± 0.000445186 (W 0.00175793) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194174 ± 0.00240717 (W 0.00140575) | 0.201334 ± 0.000707672 (W 0.00119115) | 0.567752 ± 0.00501753 (W 0.00640129) | · | 🔵 colmat 2.92× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00192 ± 5.50757e-05 (W 3.08221e-05) | 0.00326 ± 3.21455e-05 (W 4.26521e-05) | 0.0092 ± 0.000368619 (W 0.000389003) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 4.79× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00454 ± 8.7178e-05 (W 3.57771e-05) | 0.010419 ± 0.000145935 (W 0.000123868) | 0.01053 ± 1.09697e-05 (W 0.000105633) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011459 ± 2.52389e-05 (W 2.81301e-05) | 0.01506 ± 0.000115326 (W 8.18676e-05) | 0.028449 ± 0.000183785 (W 0.000208519) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024879 ± 2.12211e-05 (W 4.65833e-05) | 0.070818 ± 0.00333562 (W 0.00573094) | 0.063358 ± 0.000502693 (W 0.000665259) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.080507 ± 0.000552847 (W 0.000136288) | 0.116646 ± 0.00355213 (W 0.00261785) | 0.198784 ± 0.00138515 (W 0.00140881) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.197824 ± 0.000280238 (W 0.000894233) | 0.220713 ± 0.000241316 (W 0.00297165) | 0.473305 ± 0.00193094 (W 0.00242442) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.63206 ± 0.00193846 (W 0.00357923) | 0.63369 ± 0.0013112 (W 0.0025542) | 1.50075 ± 0.00174645 (W 0.00466754) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49838 ± 0.00256186 (W 0.00249438) | 1.49766 ± 0.00154049 (W 0.00451719) | 3.50408 ± 0.00897537 (W 0.0112225) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03178 ± 0.00676785 (W 0.00431132) | 5.02447 ± 0.00319908 (W 0.00547531) | 11.8547 ± 0.0252697 (W 0.0201477) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188574 ± 0.000543722 (W 0.00106572) | 1.60147 ± 0.0044495 (W 0.0148467) | 2.50494 ± 0.324386 (W 0.00426874) | 🔵 colmat 8.49× faster than `faer` | 🔵 colmat 13.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.31714 ± 0.0242248 (W 0.00205995) | 0.32232 ± 0.0197176 (W 0.00712922) | 0.699188 ± 0.0012929 (W 0.00479802) | · | 🔵 colmat 2.20× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.196033 ± 0.000738794 (W 0.00112711) | 0.200984 ± 0.000583467 (W 0.00108313) | 0.548213 ± 0.0153404 (W 0.00461989) | · | 🔵 colmat 2.80× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.190404 ± 0.000742765 (W 0.0011494) | 0.241042 ± 0.00472812 (W 0.0135915) | 0.490794 ± 0.00010982 (W 0.00205453) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 5.7735e-06 (W 3.39116e-05) | 0.0021 ± 7.50555e-05 (W 0.000162942) | 0.00262 ± 9.55353e-05 (W 9.47101e-05) | 🔵 colmat 3.33× faster than `faer` | 🔵 colmat 4.16× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00194 ± 3.27159e-05 (W 5.41295e-05) | 0.00328 ± 7.56329e-05 (W 0.000165569) | 0.00356 ± 0.00012741 (W 8.04363e-05) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0042 ± 3.99625e-05 (W 4.08191e-05) | 0.00499 ± 4e-05 (W 0.000127323) | 0.006879 ± 6.02771e-05 (W 9.57925e-05) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00476 ± 5.68624e-05 (W 5.38516e-05) | 0.044749 ± 0.000317123 (W 0.00539415) | 0.010829 ± 5.80259e-05 (W 0.000114439) | 🔵 colmat 9.40× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011749 ± 2.52389e-05 (W 3.03859e-05) | 0.160525 ± 0.00256691 (W 0.0349523) | 0.028899 ± 0.000134536 (W 0.000281253) | 🔵 colmat 13.66× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026269 ± 4.50925e-05 (W 4.5607e-05) | 0.097797 ± 0.0651662 (W 0.0616258) | 0.063698 ± 0.00020108 (W 0.000659985) | · | 🔵 colmat 2.42× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.080528 ± 4.0501e-05 (W 0.000125962) | 0.274332 ± 0.0109315 (W 0.0541165) | 0.198434 ± 0.00152634 (W 0.00141728) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.197614 ± 0.000280416 (W 0.000808624) | 0.376078 ± 0.05608 (W 0.0596172) | 0.471335 ± 0.00225037 (W 0.00170885) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.689039 ± 0.000460941 (W 0.00329855) | 0.805915 ± 0.00170849 (W 0.00535558) | 1.49566 ± 0.000457857 (W 0.00275526) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036649 ± 0.000231805 (W 0.000238756) | 0.178584 ± 0.000518167 (W 0.00078908) | 0.088047 ± 0.000384318 (W 0.00047662) | 🔵 colmat 4.87× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.026939 ± 0.000244043 (W 0.000203269) | 0.059268 ± 0.000881495 (W 0.00246756) | 0.073388 ± 0.00138714 (W 0.000488367) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.02516 ± 0.000149823 (W 7.73964e-05) | 0.049838 ± 0.000391932 (W 0.000958772) | 0.076697 ± 0.000195372 (W 0.000558222) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 3.05× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027529 ± 0.000538733 (W 9.41807e-05) | 0.038458 ± 0.000586884 (W 0.000223522) | 0.083677 ± 0.000730776 (W 0.000439454) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.04× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1e-05 (W 3.34664e-05) | 0.00214 ± 1.09697e-05 (W 8.32466e-05) | 0.00252 ± 0.000115902 (W 8.38451e-05) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 3.94× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00187 ± 2.08167e-05 (W 3.39116e-05) | 0.00322 ± 0.000165025 (W 0.000193298) | 0.00361 ± 4.50925e-05 (W 0.000154013) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00299 ± 5.68624e-05 (W 4.08656e-05) | 0.00491 ± 4.6188e-05 (W 0.000162696) | 0.006899 ± 7.47685e-05 (W 0.000110951) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00441 ± 4.04145e-05 (W 4.63681e-05) | 0.045459 ± 0.00168219 (W 0.00407513) | 0.01072 ± 2.04206e-05 (W 0.000127759) | 🔵 colmat 10.31× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01184 ± 2.13776e-05 (W 3.54584e-05) | 0.138495 ± 0.0429584 (W 0.0357601) | 0.028869 ± 8.0829e-05 (W 0.00021342) | 🔵 colmat 11.70× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 2.44× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027319 ± 3.05505e-05 (W 0.000113429) | 0.094987 ± 0.0102561 (W 0.0580849) | 0.063797 ± 0.000489326 (W 0.000277849) | 🔵 colmat 3.48× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 2.34× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.082567 ± 0.000412731 (W 0.00011176) | 0.287641 ± 0.0472572 (W 0.0507928) | 0.198334 ± 0.000722795 (W 0.00146914) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.194754 ± 0.000509346 (W 0.00116682) | 0.357589 ± 0.0448414 (W 0.0574174) | 0.469035 ± 0.00277399 (W 0.00145109) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.689679 ± 0.00452859 (W 0.00195052) | 0.801235 ± 0.00311365 (W 0.00612099) | 1.49716 ± 0.000504857 (W 0.00304765) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045809 ± 4.07063e-05 (W 6.31372e-05) | 0.385088 ± 0.00483467 (W 0.00595662) | 0.249622 ± 0.00457331 (W 0.000997571) | 🔵 colmat 8.41× faster than `faer` | 🔵 colmat 5.45× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.030539 ± 0.000554346 (W 0.000265744) | 0.047749 ± 0.000182483 (W 0.000759227) | 0.122606 ± 0.000763151 (W 0.00402031) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 4.01× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.027599 ± 0.000680612 (W 0.000114788) | 0.039248 ± 0.000565612 (W 0.000410684) | 0.084097 ± 0.000831625 (W 0.000758439) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 3.05× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.025219 ± 9.07377e-05 (W 5.18286e-05) | 0.050448 ± 0.00025482 (W 0.00171773) | 0.077107 ± 0.00018791 (W 0.000575473) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00188 ± 1.52753e-05 (W 1.78885e-05) | 0.00295 ± 0.000100664 (W 0.000192339) | 0.003 ± 5.56776e-05 (W 7.69415e-05) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00443 ± 6.70099e-05 (W 3.28207e-05) | 0.00767 ± 0.000115327 (W 0.000161617) | 0.00641 ± 0.000150997 (W 8.88324e-05) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00612 ± 2.88675e-05 (W 3.90922e-05) | 0.01461 ± 5.1449e-05 (W 0.000107454) | 0.015299 ± 4.7648e-05 (W 0.000161816) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01305 ± 0.000256691 (W 3.31693e-05) | 0.073287 ± 0.0159968 (W 0.0135383) | 0.032419 ± 0.000266333 (W 0.000390602) | 🔵 colmat 5.62× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040309 ± 2.64575e-05 (W 8.79386e-05) | 0.119396 ± 0.00223688 (W 0.0170998) | 0.100057 ± 0.000649333 (W 0.000980547) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.097386 ± 0.000506271 (W 0.000132027) | 0.164104 ± 0.0165315 (W 0.011191) | 0.230843 ± 0.00287456 (W 0.00219784) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.30932 ± 0.00010504 (W 0.00117464) | 0.382108 ± 0.000897459 (W 0.00299967) | 0.748196 ± 0.00324868 (W 0.00285146) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.763825 ± 0.00112892 (W 0.00319667) | 0.785565 ± 0.00428824 (W 0.00517373) | 1.81716 ± 0.00445949 (W 0.00381331) | · | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.51326 ± 0.00540883 (W 0.00503675) | 2.50925 ± 0.00311019 (W 0.00450016) | 5.84738 ± 0.0024787 (W 0.0114945) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102926 ± 0.000391242 (W 0.000195139) | 0.284841 ± 0.000888388 (W 0.00173453) | 0.268411 ± 0.00029344 (W 0.00139204) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.162365 ± 0.000104403 (W 0.00175768) | 0.172454 ± 0.000860721 (W 0.00135009) | 0.365129 ± 0.000401966 (W 0.0101254) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.099506 ± 0.000429081 (W 0.00061115) | 0.142805 ± 0.00537281 (W 0.00523985) | 0.246922 ± 0.000731733 (W 0.00113561) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096417 ± 0.00030271 (W 0.000191494) | 0.109247 ± 0.000186405 (W 0.000272331) | 0.281291 ± 0.00508009 (W 0.00293874) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00151 ± 1.52753e-05 (W 3.11448e-05) | 0.00301 ± 6.11583e-05 (W 0.000191048) | 0.00302 ± 0.000112694 (W 8.05742e-05) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00342 ± 2.08167e-05 (W 2.96648e-05) | 0.00776 ± 0.000160104 (W 0.00016422) | 0.00635 ± 2.64575e-05 (W 0.000177989) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00634 ± 6.02771e-05 (W 3.42812e-05) | 0.014539 ± 2.51661e-05 (W 0.000159663) | 0.01519 ± 0.000135769 (W 0.000227535) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01368 ± 7.25282e-05 (W 4.6479e-05) | 0.074458 ± 0.0166164 (W 0.0168134) | 0.032539 ± 9.84886e-05 (W 0.000272085) | 🔵 colmat 5.44× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040418 ± 6.37207e-05 (W 6.92481e-05) | 0.139766 ± 0.00318153 (W 0.00840653) | 0.100347 ± 0.00046285 (W 0.00104795) | 🔵 colmat 3.46× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.093977 ± 0.000329237 (W 0.00014398) | 0.168305 ± 0.0111215 (W 0.012872) | 0.230483 ± 0.00125381 (W 0.00125999) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31331 ± 0.000583773 (W 0.00117033) | 0.379618 ± 0.00285213 (W 0.00214501) | 0.750187 ± 0.00347091 (W 0.00762549) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.764236 ± 0.00148094 (W 0.00192284) | 0.787306 ± 0.00465458 (W 0.00621653) | 1.76022 ± 0.00128092 (W 0.0030032) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.5095 ± 0.00945988 (W 0.00941109) | 2.5079 ± 0.00700515 (W 0.00661821) | 5.83484 ± 0.0035039 (W 0.00907221) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109036 ± 0.000181348 (W 0.000277044) | 0.795015 ± 0.00311795 (W 0.00791304) | 0.495534 ± 0.000983992 (W 0.00213919) | 🔵 colmat 7.29× faster than `faer` | 🔵 colmat 4.54× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.141136 ± 0.000900019 (W 0.00147045) | 0.169415 ± 0.00141228 (W 0.00193987) | 0.356069 ± 0.0110411 (W 0.0123375) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.095947 ± 0.00041138 (W 8.16701e-05) | 0.109376 ± 0.000115529 (W 0.000183265) | 0.279751 ± 0.0018259 (W 0.00139428) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100107 ± 0.000403968 (W 0.000309839) | 0.142535 ± 0.00097341 (W 0.0028299) | 0.249242 ± 0.000135769 (W 0.00230633) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00445 ± 5.05008e-05 (W 2.94958e-05) | 0.00531 ± 6.35085e-05 (W 3.70702e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00584 ± 3.4641e-05 (W 5.80448e-05) | 0.00508 ± 0.000158273 (W 6.90232e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01664 ± 8.66622e-05 (W 0.000144102) | 0.024339 ± 0.000110151 (W 0.000191372) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020039 ± 7.59408e-05 (W 0.000109719) | 0.020339 ± 0.000151327 (W 0.000343798) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.038529 ± 0.000675618 (W 0.000315216) | 0.058878 ± 0.000194114 (W 0.000977215) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040478 ± 7.76745e-05 (W 0.000176783) | 0.049999 ± 0.00037018 (W 0.00148361) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077128 ± 0.000675747 (W 0.00101417) | 0.176265 ± 0.000945368 (W 0.00221492) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070638 ± 0.0012462 (W 0.000729713) | 0.092837 ± 0.000240278 (W 0.00187299) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.205294 ± 0.0008075 (W 0.00141363) | 1.51733 ± 0.0132471 (W 0.0152253) | - | 🔵 colmat 7.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.425927 ± 0.00415687 (W 0.00236686) | 0.510544 ± 0.0100131 (W 0.0160934) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.743917 ± 0.00380016 (W 0.00251253) | 8.58059 ± 0.0865692 (W 0.130113) | - | 🔵 colmat 11.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.72379 ± 0.0395919 (W 0.00303317) | 3.9014 ± 0.0374354 (W 0.0495517) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.158535 ± 0.000739347 (W 0.000506823) | 0.618 ± 0.00211115 (W 0.00617209) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.191174 ± 0.00537513 (W 0.00113116) | 0.279401 ± 0.00407836 (W 0.00202004) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.8981 ± 0.0172466 (W 0.00592587) | 22.0749 ± 0.0483184 (W 0.0435209) | - | 🔵 colmat 11.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.94985 ± 0.0250117 (W 0.0571328) | 7.73898 ± 0.0180281 (W 0.0222895) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.01854 ± 0.0127303 (W 0.00772134) | 20.2661 ± 0.419366 (W 3.80364) | - | 🔵 colmat 19.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.13504 ± 0.0290904 (W 0.0405926) | 7.26159 ± 0.548361 (W 0.412722) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.061688 ± 0.000406325 (W 0.000973098) | 0.633 ± 0.00116715 (W 0.101544) | - | 🔵 colmat 10.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.115876 ± 0.00253795 (W 0.000307407) | 0.247652 ± 0.01817 (W 0.00306591) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00677 ± 3.60555e-05 (W 4.50577e-05) | 0.00613 ± 6.80686e-05 (W 2.39625e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00848 ± 4e-05 (W 6.62888e-05) | 0.00725 ± 0.000126623 (W 9.51168e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030019 ± 0.000220681 (W 5.14607e-05) | 0.030569 ± 0.000165025 (W 6.65582e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035709 ± 0.000485833 (W 6.47163e-05) | 0.031299 ± 0.000330051 (W 0.000109545) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100147 ± 0.000125033 (W 0.00102145) | 0.088217 ± 0.000176918 (W 6.9629e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.118907 ± 0.000403543 (W 0.00140611) | 0.089797 ± 0.000141067 (W 0.00151142) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.190134 ± 0.0022643 (W 0.00101925) | 0.218123 ± 0.000830321 (W 0.00144742) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.203624 ± 0.000852819 (W 0.00199306) | 0.207863 ± 0.000508193 (W 0.00214384) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.693988 ± 0.00300879 (W 0.00187749) | 2.14614 ± 0.00160206 (W 0.00794926) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.908382 ± 0.00261748 (W 0.00391598) | 1.84818 ± 0.0144951 (W 0.0050952) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.56672 ± 0.0128778 (W 0.0130411) | 11.9305 ± 0.155501 (W 0.0109371) | - | 🔵 colmat 4.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.37633 ± 0.00979467 (W 0.00737092) | 11.3602 ± 0.713658 (W 0.0191229) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.322969 ± 0.00196628 (W 0.00194274) | 0.827054 ± 0.00333356 (W 0.00301799) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.343509 ± 0.000364966 (W 0.00220419) | 0.544813 ± 0.00939193 (W 0.00314152) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.69006 ± 0.0192864 (W 0.0261915) | 27.7556 ± 0.0499924 (W 0.0193923) | - | 🔵 colmat 4.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.55472 ± 0.0370173 (W 0.047245) | 10.8095 ± 0.0182604 (W 0.0400852) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.83506 ± 0.0083741 (W 0.0067905) | 7.12382 ± 0.035602 (W 0.0135306) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.93101 ± 0.0633233 (W 0.0330781) | 23.6169 ± 2.23584 (W 0.0458164) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.234412 ± 0.000816578 (W 0.00111755) | 0.515914 ± 0.00163231 (W 0.00203626) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.364498 ± 0.00750059 (W 0.00162404) | 0.834923 ± 0.0113247 (W 0.00300234) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00254 ± 0.000141774 (W 1.78885e-05) | 0.00267 ± 1.1547e-05 (W 1.94936e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00218 ± 5.2915e-05 (W 2.54951e-05) | 0.00214 ± 0.00011547 (W 1.94936e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00852 ± 4.72582e-05 (W 3.04007e-05) | 0.019079 ± 0.000100167 (W 2.93138e-05) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00759 ± 5.50757e-05 (W 5.35742e-05) | 0.0113 ± 0.000736274 (W 2.65763e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01893 ± 7.95634e-05 (W 6.09204e-05) | 0.032369 ± 0.00013 (W 0.000947296) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.018119 ± 6.61589e-05 (W 8.8923e-05) | 0.025239 ± 0.000972471 (W 0.000364463) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029939 ± 0.000220303 (W 0.000111965) | 0.064968 ± 0.0364287 (W 0.00146982) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034659 ± 0.000274287 (W 0.000162481) | 0.043579 ± 0.00135975 (W 0.000487315) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.095717 ± 0.000365011 (W 0.000709662) | 0.349709 ± 0.0029382 (W 0.0139699) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.124266 ± 0.00039145 (W 0.000754586) | 0.220353 ± 0.00106039 (W 0.0156701) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.31741 ± 0.0022427 (W 0.000945783) | 1.21092 ± 0.0240483 (W 0.0162363) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.461275 ± 0.00894633 (W 0.00181286) | 1.4511 ± 0.0235404 (W 0.0199421) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00053 ± 1.1547e-05 (W 2.54951e-05) | 0.00045 ± 1.1547e-05 (W 1.09545e-05) | 0.00035 ± 5.19615e-06 (W 7.94984e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.51× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00112 ± 1.52753e-05 (W 2.48998e-05) | 0.001 ± 1.1547e-05 (W 1.64317e-05) | 0.00073 ± 5.7735e-06 (W 1.41421e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.53× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00191 ± 2.64575e-05 (W 3.03315e-05) | 0.00181 ± 1.73205e-05 (W 2.60768e-05) | 0.00123 ± 1e-05 (W 1.30384e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.55× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00305 ± 3.60555e-05 (W 4.10755e-05) | 0.00285 ± 3.00056e-05 (W 2.58844e-05) | 0.00183 ± 5.7735e-06 (W 1.67332e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.67× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00793 ± 5.19615e-05 (W 5.93734e-05) | 0.00771 ± 6.9282e-05 (W 6.55614e-05) | 0.005239 ± 1.12694e-05 (W 1.64682e-05) | · | 🔴 colmat 1.51× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.019589 ± 0.000126623 (W 0.000145819) | 0.018979 ± 0.000251197 (W 0.000119755) | 0.02123 ± 8.56174e-05 (W 0.000337613) | · | 🔵 colmat 1.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004909 ± 4.0129e-05 (W 3.84708e-05) | 0.00564 ± 7.57188e-05 (W 6.39625e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00679 ± 5.19615e-06 (W 4.8859e-05) | 0.005689 ± 8.38272e-05 (W 0.000104222) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01588 ± 6.75056e-05 (W 0.000119993) | 0.024789 ± 0.000241634 (W 0.000178648) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021589 ± 0.000128829 (W 9.7572e-05) | 0.020189 ± 0.000126361 (W 0.000269114) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.032499 ± 0.000655464 (W 0.000477106) | 0.054879 ± 0.000103055 (W 0.000867978) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.041919 ± 0.000283608 (W 0.000177209) | 0.047249 ± 0.000240069 (W 0.00153958) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.058418 ± 0.000490544 (W 0.000682369) | 0.136396 ± 0.000804508 (W 0.0015511) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071578 ± 0.000690097 (W 0.000329044) | 0.091917 ± 0.000410366 (W 0.000801667) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.203334 ± 0.00202336 (W 0.00208892) | 1.09578 ± 0.0127109 (W 0.0164597) | - | 🔵 colmat 5.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.252002 ± 0.0078229 (W 0.00178494) | 0.472805 ± 0.00795007 (W 0.0135846) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.702768 ± 0.00263444 (W 0.00255417) | 6.52311 ± 0.0502652 (W 0.0839221) | - | 🔵 colmat 9.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.991978 ± 0.0119354 (W 0.00201395) | 3.63404 ± 0.01143 (W 0.0529191) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01321 ± 0.000338098 (W 5.90788e-05) | 0.034518 ± 0.000552205 (W 0.000692835) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.026779 ± 5.2915e-05 (W 0.000190636) | 0.167974 ± 0.00187768 (W 0.0015145) | - | 🔵 colmat 6.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.060458 ± 0.000121655 (W 0.000158997) | 0.34066 ± 0.00468181 (W 0.00400053) | - | 🔵 colmat 5.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.116996 ± 0.000298463 (W 0.000394386) | 0.545983 ± 0.00770153 (W 0.00300565) | - | 🔵 colmat 4.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.421647 ± 0.000960505 (W 0.00162803) | 2.22559 ± 0.00810558 (W 0.0126486) | - | 🔵 colmat 5.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.25969 ± 0.00311559 (W 0.0044534) | 12.7608 ± 0.0766677 (W 0.0491203) | - | 🔵 colmat 10.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.34253 ± 0.000380732 (W 0.00162621) | 2.06441 ± 0.0454416 (W 0.0871545) | - | 🔵 colmat 6.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.21494 ± 0.02356 (W 0.0135201) | 47.5858 ± 0.169953 (W 0.135356) | - | 🔵 colmat 11.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.3314 ± 0.0534365 (W 0.0177234) | 5.28364 ± 0.112846 (W 0.0562073) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.359608 ± 0.0024483 (W 0.00394855) | 0.480654 ± 0.0017405 (W 0.0042469) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021239 ± 0.0001155 (W 8.56639e-05) | 0.041249 ± 0.000881533 (W 0.000462219) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01386 ± 7.68136e-05 (W 6.40102e-05) | 0.036039 ± 0.000510294 (W 0.000559312) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.055128 ± 0.000534893 (W 0.000919982) | 0.186554 ± 0.00454028 (W 0.00204118) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.051508 ± 0.000272666 (W 0.000159032) | 0.151056 ± 0.00320143 (W 0.00132673) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.114746 ± 0.00055003 (W 0.000636615) | 0.382258 ± 0.00633521 (W 0.00305538) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.132385 ± 0.000342667 (W 0.00101765) | 0.3244 ± 0.00403397 (W 0.00249005) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.214113 ± 0.00100246 (W 0.00105139) | 0.632271 ± 0.0100755 (W 0.00353822) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.263342 ± 0.00512823 (W 0.00110761) | 0.506194 ± 0.00976384 (W 0.00358419) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.561522 ± 0.00241664 (W 0.00291332) | 2.45917 ± 0.0237502 (W 0.0108605) | - | 🔵 colmat 4.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.899402 ± 0.00670659 (W 0.00372031) | 1.425 ± 0.050766 (W 0.0374023) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.23221 ± 0.0105952 (W 0.00749174) | 13.9605 ± 0.060189 (W 0.0242734) | - | 🔵 colmat 6.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.29972 ± 0.0120755 (W 0.00822723) | 6.3398 ± 0.0485666 (W 0.0206638) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.485555 ± 0.00579595 (W 0.00529742) | 2.0549 ± 0.0656368 (W 0.0794608) | - | 🔵 colmat 4.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.63107 ± 0.00695484 (W 0.00246943) | 0.773275 ± 0.0175112 (W 0.0194007) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 8.04346 ± 0.0430042 (W 0.0206892) | 50.9179 ± 0.0328978 (W 0.115794) | - | 🔵 colmat 6.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 11.2393 ± 0.0665589 (W 0.0275752) | 18.1349 ± 0.341645 (W 0.355283) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.52279 ± 0.094917 (W 0.0199958) | 5.53561 ± 0.555423 (W 0.0801369) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.42292 ± 0.0340263 (W 0.0390409) | 8.66947 ± 0.027736 (W 0.0715894) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.372628 ± 0.00136361 (W 0.00387234) | 0.493484 ± 0.00871184 (W 0.00427898) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.195464 ± 0.00105496 (W 0.00149543) | 0.382108 ± 0.00498791 (W 0.00349586) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039709 ± 0.000195517 (W 0.00011607) | 0.094047 ± 0.000392301 (W 0.000549454) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039939 ± 0.000173494 (W 7.64997e-05) | 0.094217 ± 0.000395095 (W 0.00016947) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.144526 ± 0.00087174 (W 0.000304538) | 0.343969 ± 0.00127735 (W 0.00108454) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144945 ± 0.00045595 (W 0.000829931) | 0.343289 ± 0.000888988 (W 0.00242149) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.35615 ± 0.00186616 (W 0.00182867) | 0.791918 ± 0.000558754 (W 0.00149794) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.356309 ± 0.0010295 (W 0.000771367) | 0.790415 ± 0.0020736 (W 0.00143817) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.686248 ± 0.000563401 (W 0.00234798) | 1.43982 ± 0.00216012 (W 0.00454981) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.685189 ± 0.00131495 (W 0.00176726) | 1.44405 ± 0.000835005 (W 0.00499239) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.94561 ± 0.00461015 (W 0.00532382) | 6.94221 ± 0.0236589 (W 0.00579695) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.94207 ± 0.0132501 (W 0.00770601) | 6.95864 ± 0.0155997 (W 0.0117394) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.2715 ± 0.015612 (W 0.0244641) | 29.3486 ± 0.117618 (W 0.0163153) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 13.2378 ± 0.0393056 (W 0.0104949) | 29.3493 ± 0.0140827 (W 0.0251518) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.572462 ± 0.00330748 (W 0.00385412) | 1.04704 ± 0.00648331 (W 0.00887837) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.573622 ± 0.00319055 (W 0.00306347) | 1.06229 ± 0.00893034 (W 0.00452405) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.1982 ± 0.0305396 (W 0.0243674) | 20.7696 ± 0.02427 (W 0.0615845) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.1789 ± 0.00366605 (W 0.0264124) | 20.8419 ± 1.2426 (W 0.0584433) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.06911 ± 0.0106885 (W 0.0141501) | 16.6723 ± 0.12569 (W 0.0511908) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.06963 ± 0.0152009 (W 0.0103947) | 16.7441 ± 0.107878 (W 0.0235703) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.518603 ± 0.00214297 (W 0.00146237) | 1.00239 ± 0.000991178 (W 0.00308249) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.521164 ± 0.000161494 (W 0.00159704) | 1.00322 ± 0.00468847 (W 0.0044804) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095148 ± 0.00126476 (W 0.000241723) | 0.121186 ± 0.000216564 (W 0.000811464) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.095958 ± 0.00177321 (W 0.000239347) | 0.121936 ± 0.00022942 (W 0.000772944) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.314001 ± 0.0109825 (W 0.00137485) | 0.601293 ± 0.0019693 (W 0.00210064) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31504 ± 0.00429857 (W 0.00132915) | 0.607913 ± 0.000664365 (W 0.000915112) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.64101 ± 0.00243243 (W 0.00173092) | 1.39197 ± 0.00178075 (W 0.00261663) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.645672 ± 0.00167579 (W 0.00207829) | 1.40295 ± 0.00318631 (W 0.00172327) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.13938 ± 0.00423717 (W 0.00441201) | 1.83064 ± 0.00161521 (W 0.00180797) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.14353 ± 0.00439573 (W 0.00205607) | 1.83772 ± 0.0107684 (W 0.00426477) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.16322 ± 0.0142362 (W 0.00629638) | 8.58276 ± 0.0171962 (W 0.0126318) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.17146 ± 0.0265196 (W 0.0054846) | 8.54879 ± 0.00961296 (W 0.0165806) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.9088 ± 0.0196795 (W 0.0263391) | 35.825 ± 0.0104149 (W 0.0610277) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 17.993 ± 0.68422 (W 0.0235631) | 37.3666 ± 0.852112 (W 0.687265) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.763766 ± 0.00951771 (W 0.00541962) | 1.43738 ± 0.0118746 (W 0.00684373) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.772025 ± 0.00283673 (W 0.00556103) | 1.44657 ± 0.00901815 (W 0.0055489) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.309 ± 0.0276701 (W 0.0240625) | 27.2341 ± 0.0519696 (W 0.0374359) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.4598 ± 0.00215381 (W 0.0207062) | 28.6436 ± 0.732667 (W 1.54904) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.2467 ± 0.00862735 (W 0.0217931) | 23.2987 ± 0.097448 (W 0.0893547) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 11.4328 ± 0.0175808 (W 0.0223497) | 23.3516 ± 0.207951 (W 0.755897) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.712417 ± 0.00101871 (W 0.00202613) | 1.39765 ± 0.00362915 (W 0.00482364) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.723587 ± 0.0024506 (W 0.00194467) | 1.41549 ± 0.000879744 (W 0.00975082) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041529 ± 1.18462e-05 (W 0.000148645) | 0.075447 ± 0.000145741 (W 0.000721173) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.041579 ± 0.000150401 (W 7.52609e-05) | 0.075888 ± 0.000140607 (W 0.000183929) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112567 ± 0.00028536 (W 0.0004114) | 0.32225 ± 0.000435121 (W 0.0014311) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.120137 ± 0.00370994 (W 0.000594741) | 0.32243 ± 0.00132587 (W 0.00162856) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 0.218043 ± 0.000906521 (W 0.00148719) | 0.761246 ± 0.0027961 (W 0.00276817) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.217473 ± 0.000359662 (W 0.00141643) | 0.760998 ± 0.000997266 (W 0.00206517) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.376448 ± 0.000736365 (W 0.00157011) | 1.44978 ± 0.00202596 (W 0.00334798) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.381368 ± 0.00133147 (W 0.00139346) | 1.45372 ± 0.00274491 (W 0.00442022) | - | 🔵 colmat 3.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.23831 ± 0.00363724 (W 0.00291645) | 4.44182 ± 0.0101539 (W 0.0141543) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.23883 ± 0.00666049 (W 0.00309033) | 4.4433 ± 0.00685045 (W 0.0131387) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.54928 ± 0.0242401 (W 0.00462603) | 15.8278 ± 0.319974 (W 0.0270685) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.56777 ± 0.0325702 (W 0.00552055) | 15.4597 ± 0.321935 (W 0.0938668) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.188784 ± 0.000172946 (W 0.000816382) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.92584 ± 0.00153643 (W 0.00156575) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.18273 ± 0.0150591 (W 0.00438689) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.35164 ± 0.012219 (W 0.00485985) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.8541 ± 0.055223 (W 0.0238021) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 150.081 ± 1.87858 (W 0.758153) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.005249 ± 0.000151086 (W 0.000144745) | 0.0046 ± 3e-05 (W 3.66224e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00536 ± 8.0829e-05 (W 0.000154707) | 0.00463 ± 2.51661e-05 (W 8e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01084 ± 0.000110151 (W 0.000247476) | 0.01314 ± 0.000165772 (W 0.000391674) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00968 ± 0.000110636 (W 0.000108858) | 0.01298 ± 0.000172975 (W 0.000265344) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.021159 ± 0.00021931 (W 0.000636498) | 0.034139 ± 0.000814514 (W 0.000785697) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.020289 ± 9.65764e-05 (W 0.000620137) | 0.034028 ± 0.00052281 (W 0.00117644) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.035829 ± 0.000370045 (W 0.000641989) | 0.054938 ± 0.00103737 (W 0.00104316) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.036229 ± 0.000172143 (W 0.000878088) | 0.056338 ± 0.000628517 (W 0.00114811) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.144716 ± 0.00102489 (W 0.00104972) | 0.222683 ± 0.000659621 (W 0.00528281) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.146325 ± 0.00046694 (W 0.00258092) | 0.220223 ± 0.00225545 (W 0.00631437) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.9362 ± 0.00639429 (W 0.00379267) | 1.29691 ± 0.119066 (W 0.125508) | - | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.930351 ± 0.00478709 (W 0.00356362) | 1.32267 ± 0.0261527 (W 0.105398) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.063538 ± 0.0007494 (W 0.00262277) | 0.072767 ± 0.000478435 (W 0.00247037) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.065008 ± 0.00244046 (W 0.00254638) | 0.071597 ± 0.00219757 (W 0.00283646) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.16813 ± 0.00685639 (W 0.032405) | 2.24174 ± 0.283194 (W 0.246667) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.17526 ± 0.0214205 (W 0.0186053) | 2.71476 ± 0.00958808 (W 0.246497) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00366 ± 3.66106e-05 (W 3.71914e-05) | 0.00398 ± 2.88675e-05 (W 1.71231e-05) | 0.007119 ± 7.19745e-05 (W 9.63857e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00468 ± 2.64575e-05 (W 5.68331e-05) | 0.00504 ± 1e-05 (W 5.76194e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014159 ± 0.00016563 (W 0.000129732) | 0.01659 ± 6.06658e-05 (W 0.000238913) | 0.02297 ± 7.83603e-05 (W 0.000113597) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016449 ± 0.000117898 (W 9.69345e-05) | 0.019469 ± 8.0829e-05 (W 0.000715236) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026869 ± 5.68624e-05 (W 0.000253634) | 0.037529 ± 0.000185203 (W 0.00109125) | 0.051468 ± 0.000166233 (W 0.000239786) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032179 ± 0.000176163 (W 0.000295415) | 0.048548 ± 0.000240306 (W 0.00201721) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050708 ± 0.000447758 (W 0.000353485) | 0.069827 ± 0.00073952 (W 0.000531836) | 0.093107 ± 0.00021166 (W 0.00020647) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057038 ± 0.000196554 (W 0.000331135) | 0.079448 ± 0.000483829 (W 0.000554823) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.175025 ± 0.00104862 (W 0.00141651) | 0.386518 ± 0.0189694 (W 0.0201662) | 0.187274 ± 0.00166197 (W 0.00126452) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.368228 ± 0.00560741 (W 0.00197223) | 0.421117 ± 0.0147248 (W 0.017436) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.64483 ± 0.00641656 (W 0.00245634) | 1.81829 ± 0.0307315 (W 0.0323104) | 0.736276 ± 0.00230143 (W 0.00631021) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.4322 ± 0.00735715 (W 0.00436154) | 1.84573 ± 0.0245047 (W 0.0572847) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.109637 ± 0.000762011 (W 0.000643627) | 0.211663 ± 0.000797089 (W 0.00165843) | 0.161165 ± 0.000565715 (W 0.00134119) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128356 ± 0.000113315 (W 0.000531325) | 0.231123 ± 0.00138753 (W 0.00120724) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.49893 ± 0.00165929 (W 0.00346983) | 3.36081 ± 0.00447305 (W 0.0106926) | 1.36171 ± 0.00557455 (W 0.00348424) | 🔵 colmat 2.24× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.78133 ± 0.00109457 (W 0.00340745) | 3.66218 ± 0.000540771 (W 0.0122313) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.870712 ± 0.00252174 (W 0.0066227) | 1.76021 ± 0.0495538 (W 0.0740209) | 1.57418 ± 0.00169818 (W 0.00319158) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.13991 ± 0.00241099 (W 0.00646087) | 1.91986 ± 0.059255 (W 0.044718) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.039338 ± 9.75722e-05 (W 0.000309531) | 0.071388 ± 0.000900428 (W 0.00125075) | 0.068138 ± 0.000612318 (W 0.00119262) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.056349 ± 0.000430047 (W 0.000421756) | 0.088337 ± 0.00377366 (W 0.0028894) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00653 ± 7e-05 (W 2.955e-05) | 0.00615 ± 0.00010583 (W 3.95879e-05) | 0.01662 ± 7.0946e-05 (W 7.00093e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007519 ± 1.47309e-05 (W 4.9368e-05) | 0.00726 ± 0.000286764 (W 6.73365e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029809 ± 0.000133167 (W 6.10737e-05) | 0.030429 ± 0.000215174 (W 4.88293e-05) | 0.128106 ± 0.000127671 (W 0.00033411) | · | 🔵 colmat 4.30× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.032469 ± 0.000162583 (W 6.02495e-05) | 0.030889 ± 8.02081e-05 (W 7.98123e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.101087 ± 0.000352326 (W 0.000658969) | 0.088287 ± 0.000551181 (W 0.000130001) | 0.432447 ± 0.000881505 (W 0.000981014) | 🔴 colmat 1.14× slower than `faer` | 🔵 colmat 4.28× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.109496 ± 0.00136289 (W 0.00068194) | 0.088157 ± 0.000246591 (W 0.001418) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.192964 ± 0.00106888 (W 0.0015317) | 0.212623 ± 0.000749865 (W 0.00149844) | 1.03521 ± 0.00112829 (W 0.00127088) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 5.36× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.189024 ± 0.00252011 (W 0.00144614) | 0.191084 ± 0.000242693 (W 0.00175731) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.712437 ± 0.00187094 (W 0.00204575) | 1.9492 ± 0.0172907 (W 0.00829092) | 8.8481 ± 0.0287433 (W 0.0068432) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 12.42× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.852693 ± 0.00337005 (W 0.00232373) | 1.74775 ± 0.00356245 (W 0.00674928) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.52602 ± 0.0192772 (W 0.00770792) | 10.0466 ± 0.00503771 (W 0.0129097) | 70.7994 ± 0.1886 (W 0.0863609) | 🔵 colmat 3.98× faster than `faer` | 🔵 colmat 28.03× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.10939 ± 0.0108899 (W 0.00816271) | 9.33678 ± 0.0216655 (W 0.0373618) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.266332 ± 0.00230628 (W 0.00110619) | 0.533183 ± 0.0008807 (W 0.00184084) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.285011 ± 0.00146462 (W 0.00214135) | 0.488625 ± 0.00205003 (W 0.00699705) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.30055 ± 0.0169009 (W 0.0232659) | 6.96302 ± 0.0158703 (W 0.034493) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.18579 ± 0.0312868 (W 0.0234568) | 6.73324 ± 0.0285582 (W 0.0790354) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.25028 ± 0.0862165 (W 0.015789) | 18.531 ± 0.0311503 (W 0.0298439) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.76105 ± 0.0335319 (W 0.0073419) | 17.1741 ± 0.018377 (W 0.0212538) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.3168 ± 0.00130931 (W 0.00179678) | 0.762066 ± 0.0026869 (W 0.00166181) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31083 ± 0.00202139 (W 0.00131007) | 0.689018 ± 0.00980922 (W 0.00294802) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00166 ± 0.000160935 (W 1.51658e-05) | 0.00191 ± 0.000147422 (W 3.28634e-05) | 0.00199 ± 5.2915e-05 (W 4.43847e-05) | · | 🔵 colmat 1.20× faster than `lapack-mkl` (marginal: spread 0.94 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0021 ± 1.52753e-05 (W 1.94936e-05) | 0.00232 ± 0.000112694 (W 2.84113e-05) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00615 ± 4.3589e-05 (W 2.94143e-05) | 0.00885 ± 0.000779423 (W 3.95626e-05) | 0.007989 ± 2.52389e-05 (W 3.04007e-05) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007509 ± 4.12351e-05 (W 5.38999e-05) | 0.0101 ± 0.000759232 (W 3.0005e-05) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01432 ± 0.000408363 (W 7.92168e-05) | 0.01988 ± 0.000506968 (W 0.000285109) | 0.0224 ± 0.00038106 (W 9.22188e-05) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01775 ± 3.56417e-05 (W 0.000122993) | 0.02351 ± 0.000406899 (W 0.000234297) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025129 ± 0.000224656 (W 0.000114149) | 0.034079 ± 3.05505e-05 (W 0.000296103) | 0.059058 ± 0.000646452 (W 0.000531808) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.030249 ± 0.000153948 (W 0.000140961) | 0.040518 ± 0.000223137 (W 0.000458081) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.081378 ± 0.000200001 (W 0.000486385) | 0.156365 ± 0.0138106 (W 0.0165653) | 0.164405 ± 0.00108206 (W 0.00368989) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.101306 ± 0.000856468 (W 0.000440375) | 0.180845 ± 0.00223463 (W 0.0147152) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.300961 ± 0.000465758 (W 0.000909262) | 0.537793 ± 0.0162317 (W 0.0187136) | 0.663939 ± 0.00240813 (W 0.0224587) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.371409 ± 0.00157731 (W 0.00383526) | 0.64317 ± 0.0225412 (W 0.0250258) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 1e-05 (W 2.50839e-05) | 0.00052 ± 1e-05 (W 1.30384e-05) | 0.00034 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.68× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00131 ± 1e-05 (W 2.07364e-05) | 0.00122 ± 5.7735e-06 (W 1.34164e-05) | 0.00069 ± 0 (W 2.38747e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.90× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00224 ± 2.3094e-05 (W 3.98648e-05) | 0.00211 ± 1.1547e-05 (W 2.10523e-05) | 0.00115 ± 1.1547e-05 (W 1.51658e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.95× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00355 ± 4.32474e-05 (W 3.11448e-05) | 0.00334 ± 2.5632e-05 (W 2.43967e-05) | 0.00173 ± 0 (W 1.24579e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 2.05× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00854 ± 8.34286e-05 (W 6.00433e-05) | 0.00827 ± 2.60832e-05 (W 5.43709e-05) | 0.0051 ± 2.64575e-05 (W 1.63768e-05) | · | 🔴 colmat 1.67× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.023259 ± 0.000592993 (W 0.000621404) | 0.022459 ± 0.000490306 (W 0.000297507) | 0.021319 ± 0.000709993 (W 0.000214264) | · | 🔴 colmat 1.09× slower than `lapack-mkl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00437 ± 6.35085e-05 (W 3.07929e-05) | 0.00422 ± 2e-05 (W 2.58844e-05) | 0.00714 ± 4.03361e-05 (W 7.95563e-05) | · | 🔵 colmat 1.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00547 ± 3.9879e-05 (W 2.79321e-05) | 0.00528 ± 3.05014e-05 (W 3.74192e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01525 ± 0.00011632 (W 6.30183e-05) | 0.01627 ± 0.000155027 (W 9.886e-05) | 0.022599 ± 6e-05 (W 0.000124271) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01743 ± 8.50706e-05 (W 9.03842e-05) | 0.01942 ± 0.000133167 (W 0.000221396) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028939 ± 4.93288e-05 (W 0.000100648) | 0.034859 ± 0.000168028 (W 0.000501827) | 0.050629 ± 0.000228321 (W 0.000106322) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033619 ± 0.0001253 (W 0.00010015) | 0.046359 ± 0.000199149 (W 0.00153786) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047398 ± 0.000285255 (W 0.000216532) | 0.066457 ± 0.000680196 (W 0.000445549) | 0.091917 ± 9.50438e-05 (W 0.00014758) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057709 ± 0.000196011 (W 0.000248331) | 0.076368 ± 0.000147604 (W 0.00129099) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.169125 ± 0.000247857 (W 0.000752511) | 0.31319 ± 0.0138276 (W 0.0149453) | 0.178194 ± 0.000612944 (W 0.00135633) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.365718 ± 0.00093643 (W 0.00343369) | 0.355449 ± 0.011038 (W 0.0179103) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.60734 ± 0.00310656 (W 0.00280467) | 1.40603 ± 0.0242503 (W 0.0269614) | 0.704878 ± 0.00651747 (W 0.00667749) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.41552 ± 0.00575277 (W 0.00390423) | 1.60011 ± 0.01839 (W 0.0415227) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00575 ± 5.56776e-05 (W 2.61763e-05) | 0.026809 ± 0.000209667 (W 0.000699072) | 0.00698 ± 0.000116234 (W 6.51322e-05) | 🔵 colmat 4.66× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02065 ± 0.000121655 (W 6.31767e-05) | 0.125986 ± 0.00222127 (W 0.00144168) | 0.035589 ± 0.000242487 (W 0.000906874) | 🔵 colmat 6.10× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.051988 ± 0.00016137 (W 5.63853e-05) | 0.244303 ± 0.00607811 (W 0.00166588) | 0.109586 ± 0.000810578 (W 0.00103153) | 🔵 colmat 4.70× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107757 ± 0.000429395 (W 0.000765379) | 0.352159 ± 0.000384318 (W 0.0025257) | 0.090957 ± 0.000912228 (W 0.000865893) | 🔵 colmat 3.27× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.389618 ± 0.00222208 (W 0.00205726) | 1.02025 ± 0.00163775 (W 0.00545484) | 0.32253 ± 0.0010735 (W 0.00140517) | 🔵 colmat 2.62× faster than `faer` | 🔴 colmat 1.21× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 1.14845 ± 0.00274698 (W 0.00194029) | 2.91008 ± 0.039322 (W 0.0148595) | 1.36327 ± 0.00428349 (W 0.00359448) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.31067 ± 0.0010982 (W 0.00172795) | 0.586172 ± 0.0090687 (W 0.0035829) | 0.167415 ± 0.00068942 (W 0.000764081) | 🔵 colmat 1.89× faster than `faer` | 🔴 colmat 1.86× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 4.08497 ± 0.023349 (W 0.00610703) | 9.25481 ± 0.0115691 (W 0.0293895) | 3.80253 ± 0.014998 (W 0.0246222) | 🔵 colmat 2.27× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.80785 ± 0.00362046 (W 0.00243959) | 2.64847 ± 0.030563 (W 0.0451624) | 3.47836 ± 0.00563364 (W 0.00705323) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.105856 ± 0.00117554 (W 0.00044896) | 0.202223 ± 0.00347231 (W 0.00221036) | 0.129566 ± 0.00111544 (W 0.00105546) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01116 ± 4.10731e-05 (W 5.23001e-05) | 0.033869 ± 0.000428291 (W 0.0012877) | 0.01411 ± 0.000107503 (W 7.89576e-05) | 🔵 colmat 3.03× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012759 ± 0.000136273 (W 5.57162e-05) | 0.035649 ± 0.000374927 (W 0.000266974) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.043679 ± 0.000140275 (W 0.000215834) | 0.144526 ± 0.000786321 (W 0.00172316) | 0.056728 ± 0.000347755 (W 0.000344186) | 🔵 colmat 3.31× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.047808 ± 0.000430732 (W 0.000148025) | 0.150536 ± 0.000530874 (W 0.00197876) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.094907 ± 0.000480729 (W 0.000253614) | 0.289601 ± 0.00691976 (W 0.00171082) | 0.144975 ± 0.000161091 (W 0.000952628) | 🔵 colmat 3.05× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.124336 ± 0.000181751 (W 0.000953598) | 0.32223 ± 0.00629713 (W 0.00247386) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.178314 ± 0.000551936 (W 0.000829983) | 0.427826 ± 0.00260937 (W 0.00212287) | 0.150625 ± 0.00119672 (W 0.00159804) | 🔵 colmat 2.40× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.248083 ± 0.000733335 (W 0.0013219) | 0.491464 ± 0.00212854 (W 0.00247852) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.511024 ± 0.00219227 (W 0.0016338) | 1.28933 ± 0.0238369 (W 0.00983536) | 0.64288 ± 0.00252164 (W 0.00340169) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.837874 ± 0.00506303 (W 0.0032841) | 1.35625 ± 0.0283406 (W 0.0074986) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.81022 ± 0.00118627 (W 0.0035281) | 4.11553 ± 0.0158349 (W 0.0174355) | 3.42211 ± 0.00286346 (W 0.0150315) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.05139 ± 0.0174655 (W 0.00657538) | 4.28709 ± 0.0168796 (W 0.0253515) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.375568 ± 0.00209529 (W 0.00198271) | 0.684358 ± 0.00742044 (W 0.00533286) | 0.30768 ± 0.00105384 (W 0.00153974) | 🔵 colmat 1.82× faster than `faer` | 🔴 colmat 1.22× slower than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.567262 ± 0.0025982 (W 0.00206178) | 0.705447 ± 0.02777 (W 0.0207136) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 6.48058 ± 0.0835714 (W 0.0194652) | 13.2907 ± 0.0273469 (W 0.0482035) | 9.38431 ± 0.0214227 (W 0.0169311) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 9.76245 ± 0.0397226 (W 0.0197177) | 14.2232 ± 0.0376005 (W 0.359398) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.93061 ± 0.00408782 (W 0.00667132) | 2.95365 ± 0.011549 (W 0.0399983) | 3.78729 ± 0.000717031 (W 0.0103136) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.23151 ± 0.00125999 (W 0.00546185) | 3.24884 ± 0.0304184 (W 0.0766824) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.118696 ± 0.000416474 (W 0.000443574) | 0.220754 ± 0.000771188 (W 0.00237721) | 0.150655 ± 0.000949553 (W 0.00123818) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.136406 ± 0.00185506 (W 0.0009923) | 0.247992 ± 0.00279153 (W 0.00246271) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039838 ± 0.000148763 (W 8.7426e-05) | 0.095117 ± 0.000294618 (W 0.000130652) | 0.036909 ± 3.05505e-05 (W 0.000236449) | 🔵 colmat 2.39× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040008 ± 0.00017361 (W 0.000118623) | 0.095337 ± 0.000237557 (W 0.000662782) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.146536 ± 0.000248898 (W 0.000184017) | 0.356328 ± 0.000945615 (W 0.00116203) | 0.162895 ± 0.000145041 (W 0.000484899) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.147356 ± 0.00119378 (W 0.000186433) | 0.356469 ± 0.00108807 (W 0.00162633) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.362459 ± 0.000900367 (W 0.00163071) | 0.796148 ± 0.000788691 (W 0.00079995) | 0.378228 ± 0.000841737 (W 0.001137) | 🔵 colmat 2.20× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.36214 ± 0.00120632 (W 0.00100378) | 0.789975 ± 0.000834016 (W 0.000932025) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.672449 ± 0.000784863 (W 0.00126315) | 1.3959 ± 0.00204228 (W 0.00475073) | 0.710558 ± 0.000922323 (W 0.00191424) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.670919 ± 0.00169164 (W 0.0018238) | 1.39933 ± 0.00144087 (W 0.00432385) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.86985 ± 0.00572002 (W 0.0146883) | 6.83815 ± 0.00121266 (W 0.00605593) | 3.85574 ± 0.017051 (W 0.00679477) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.86543 ± 0.00314776 (W 0.00654135) | 6.84848 ± 0.0098169 (W 0.0117749) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.3123 ± 0.0603767 (W 0.0141756) | 28.081 ± 0.431858 (W 0.0229616) | 15.8841 ± 0.711812 (W 0.0122922) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 11.277 ± 0.0260859 (W 0.0155455) | 27.3745 ± 0.356775 (W 0.0219156) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.519093 ± 0.0010496 (W 0.00258261) | 1.00283 ± 0.00404208 (W 0.00392526) | 0.466135 ± 0.00109121 (W 0.00267753) | 🔵 colmat 1.93× faster than `faer` | 🔴 colmat 1.11× slower than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.519834 ± 0.0004955 (W 0.00246802) | 1.00597 ± 0.00161146 (W 0.00360282) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 7.99647 ± 0.00783179 (W 0.0155393) | 16.7444 ± 0.0713926 (W 0.0499925) | 9.68617 ± 0.0262438 (W 0.0291808) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.00947 ± 0.00874894 (W 0.0163823) | 16.7206 ± 0.0457581 (W 0.0552957) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.0946 ± 0.00877837 (W 0.022312) | 20.8694 ± 0.052302 (W 0.0664889) | 54.6812 ± 0.0286634 (W 0.0775358) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 4.52× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.0979 ± 0.00889693 (W 0.0511413) | 20.8487 ± 0.0453834 (W 0.068631) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.566222 ± 0.000441173 (W 0.00247146) | 1.04272 ± 0.00498575 (W 0.00383229) | 1.37869 ± 0.00702123 (W 0.00331257) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.566522 ± 0.00857758 (W 0.00270227) | 1.04871 ± 0.00681651 (W 0.00562257) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.096537 ± 0.000297153 (W 0.000138305) | 0.123906 ± 0.000677687 (W 0.000616466) | 0.117076 ± 0.000153657 (W 0.00125328) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097007 ± 0.000250267 (W 0.000209765) | 0.124626 ± 0.00100153 (W 0.000906824) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31518 ± 0.000896073 (W 0.00130661) | 0.632372 ± 0.00127578 (W 0.00161808) | 0.417336 ± 0.000999054 (W 0.00195885) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31646 ± 0.00141638 (W 0.00135441) | 0.637422 ± 0.00205646 (W 0.00205006) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.641502 ± 0.00493014 (W 0.00312169) | 1.39177 ± 0.00166167 (W 0.00360694) | 0.850953 ± 0.0011273 (W 0.00206857) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.64244 ± 0.00144571 (W 0.00165478) | 1.39969 ± 0.00214313 (W 0.0037333) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.1205 ± 0.00220776 (W 0.00271979) | 1.82154 ± 0.00385938 (W 0.00304963) | 1.60269 ± 0.00280054 (W 0.00379631) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.12786 ± 0.00283619 (W 0.00257488) | 1.82008 ± 0.00362729 (W 0.00497088) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.07755 ± 0.007795 (W 0.00698043) | 8.4949 ± 0.0117133 (W 0.0158853) | 7.50463 ± 0.0208765 (W 0.012265) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.09175 ± 0.0095155 (W 0.00451342) | 8.49688 ± 0.0222586 (W 0.0195882) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 15.9035 ± 0.0343788 (W 0.018841) | 33.9244 ± 0.162306 (W 0.112868) | 37.987 ± 0.157836 (W 0.0948619) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 15.9707 ± 0.0914039 (W 0.0269814) | 34.0807 ± 0.524746 (W 0.227638) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.714008 ± 0.00209326 (W 0.00276315) | 1.39002 ± 0.00143977 (W 0.0115182) | 1.05279 ± 0.00299219 (W 0.0030081) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.725247 ± 0.00164734 (W 0.00115871) | 1.40941 ± 0.00424712 (W 0.00731721) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.2822 ± 0.0344331 (W 0.0157613) | 23.1556 ± 0.058812 (W 0.0371959) | 22.1277 ± 0.032483 (W 0.0301698) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 11.4847 ± 0.0201248 (W 0.0184749) | 23.2949 ± 1.32702 (W 2.17761) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.3325 ± 0.0255666 (W 0.0551588) | 27.2495 ± 0.125321 (W 0.0509441) | 67.6733 ± 0.364512 (W 0.257768) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 4.41× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.4463 ± 0.048031 (W 0.0268122) | 27.2998 ± 0.057466 (W 0.0825904) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.770835 ± 0.00955349 (W 0.0044538) | 1.44152 ± 0.00393236 (W 0.00661236) | 1.99698 ± 0.00871671 (W 0.0184399) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.770066 ± 0.00397558 (W 0.00611643) | 1.45395 ± 0.0062387 (W 0.00589142) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041529 ± 0.000277308 (W 0.000172969) | 0.075738 ± 9.29157e-05 (W 0.000110744) | 0.067918 ± 5.56776e-05 (W 0.0013011) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.041819 ± 0.000291605 (W 0.000114417) | 0.076008 ± 0.000384162 (W 0.00026769) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112146 ± 0.000445085 (W 0.000522657) | 0.32026 ± 0.000840825 (W 0.00105379) | 0.169465 ± 0.00023596 (W 0.00105229) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.119466 ± 0.00439962 (W 0.00183961) | 0.322259 ± 0.000334128 (W 0.000914913) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 0.215683 ± 0.00186277 (W 0.00102992) | 0.757276 ± 0.00222051 (W 0.00176362) | 0.3704 ± 0.000818235 (W 0.000888433) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.218253 ± 0.000937598 (W 0.00152909) | 0.760079 ± 0.00110937 (W 0.00126368) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.372368 ± 0.00138374 (W 0.00176206) | 1.4471 ± 0.00466549 (W 0.00303043) | 0.656879 ± 0.00301812 (W 0.00159718) | 🔵 colmat 3.89× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.375438 ± 0.00126279 (W 0.00189029) | 1.45171 ± 0.00324062 (W 0.00263046) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.211 ± 0.0110859 (W 0.00301902) | 4.41144 ± 0.00816274 (W 0.0129397) | 2.55845 ± 0.00664787 (W 0.00246475) | 🔵 colmat 3.64× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.20861 ± 0.00559434 (W 0.00232715) | 4.40291 ± 0.00685832 (W 0.0166545) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.4274 ± 0.0093803 (W 0.00401533) | 14.5639 ± 0.0196499 (W 0.026079) | 9.45471 ± 0.106357 (W 0.0158024) | 🔵 colmat 3.29× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 4.42695 ± 0.00849644 (W 0.00910534) | 14.7084 ± 0.0692225 (W 0.0208419) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.203525 ± 0.000625068 (W 0.000934741) | - | 0.206033 ± 0.000130539 (W 0.00120825) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.916981 ± 0.0027537 (W 0.00197124) | - | 1.2036 ± 0.000556044 (W 0.0015833) | - | 🔵 colmat 1.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.02499 ± 0.00389621 (W 0.00587268) | - | 3.61405 ± 0.00707959 (W 0.00974129) | - | 🔵 colmat 1.19× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.16769 ± 0.0236209 (W 0.0103371) | - | 6.76134 ± 0.00771109 (W 0.0142338) | - | 🔵 colmat 1.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 22.2447 ± 0.0170138 (W 0.0276608) | - | 26.4271 ± 0.0079567 (W 0.0285739) | - | 🔵 colmat 1.19× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 149.856 ± 1.15166 (W 0.0976797) | - | 315.981 ± 0.718332 (W 1.06478) | - | 🔵 colmat 2.11× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00487 ± 1e-05 (W 8.63093e-05) | 0.00462 ± 2.13776e-05 (W 6.1059e-05) | 0.017909 ± 0.000350072 (W 0.000778213) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 3.68× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0048 ± 0.000132288 (W 9.2132e-05) | 0.00456 ± 1.1547e-05 (W 8.16841e-05) | 0.00795 ± 0.00023084 (W 1.56589e-05) | · | 🔵 colmat 1.66× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00987 ± 5.5109e-05 (W 0.000253847) | 0.0121 ± 6.97878e-05 (W 0.000272748) | 0.083837 ± 0.00286637 (W 0.00281239) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 8.49× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.009829 ± 0.000136847 (W 0.000175449) | 0.01238 ± 0.000221886 (W 0.000236348) | 0.020109 ± 0.000193822 (W 0.000196156) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.018609 ± 4.46132e-05 (W 0.000229807) | 0.032429 ± 0.00020664 (W 0.000865546) | 0.066098 ± 0.00137022 (W 0.00262774) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 3.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.018419 ± 0.000188654 (W 0.00016623) | 0.032039 ± 0.000437878 (W 0.00128604) | 0.033369 ± 0.00028746 (W 0.000226539) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.033529 ± 0.000423202 (W 0.000420333) | 0.054988 ± 0.000542863 (W 0.000659862) | 0.210134 ± 0.00106555 (W 0.0015209) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 6.27× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.033829 ± 0.000216564 (W 0.000392849) | 0.055088 ± 0.000432782 (W 0.000657898) | 0.059889 ± 0.000244357 (W 0.000757983) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.142866 ± 0.00112694 (W 0.00157761) | 0.213053 ± 0.000863153 (W 0.0062742) | 1.18016 ± 0.0016106 (W 0.00253186) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 8.26× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.143315 ± 0.000685609 (W 0.000978194) | 0.217313 ± 0.00110313 (W 0.00435988) | 0.32222 ± 0.00142117 (W 0.00195949) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.906132 ± 0.001211 (W 0.00436869) | 1.35263 ± 0.0165949 (W 0.161837) | 9.5507 ± 0.0532417 (W 0.0595151) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 10.54× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.906762 ± 0.00263723 (W 0.00291847) | 1.35589 ± 0.145734 (W 0.142294) | 2.08462 ± 0.00312235 (W 0.0109484) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.070998 ± 0.00281358 (W 0.000615289) | 0.097587 ± 0.000840555 (W 0.00269042) | 0.233413 ± 0.00227055 (W 0.00415083) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.072288 ± 0.00220688 (W 0.000758959) | 0.098997 ± 0.000390043 (W 0.00337403) | 0.141765 ± 0.000540833 (W 0.000821712) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.8625 ± 0.0454237 (W 0.00397214) | 3.16613 ± 0.263591 (W 0.263172) | 6.37189 ± 0.318795 (W 0.0167724) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.86362 ± 0.045414 (W 0.0116218) | 3.18789 ± 0.013869 (W 0.22901) | 5.54807 ± 0.0471639 (W 0.00751676) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.98× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.009339 ± 3.09892e-05 (W 6.31126e-05) | 0.006959 ± 4.95681e-05 (W 3.12122e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01078 ± 4.45758e-05 (W 3.7486e-05) | 0.007509 ± 7.23418e-05 (W 4.96518e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.034069 ± 0.000238607 (W 0.000153575) | 0.031899 ± 0.000119304 (W 0.000895807) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038799 ± 0.000242261 (W 0.000207784) | 0.031069 ± 0.000739752 (W 7.12741e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.080638 ± 0.0004255 (W 0.000741893) | 0.079017 ± 0.000412747 (W 0.00110549) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.118086 ± 0.00132719 (W 0.000834072) | 0.078937 ± 0.000621737 (W 0.000686406) | - | 🔴 colmat 1.50× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.129046 ± 0.00159177 (W 0.00112448) | 0.360138 ± 0.000358079 (W 0.00299951) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.212554 ± 0.0012137 (W 0.00264393) | 0.170035 ± 0.000462093 (W 0.00126235) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.406037 ± 0.0103541 (W 0.00163719) | 2.72134 ± 0.00439454 (W 0.0117135) | - | 🔵 colmat 6.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.848273 ± 0.00222317 (W 0.00277722) | 0.991229 ± 0.0975731 (W 0.00711346) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.54406 ± 0.0189597 (W 0.00388021) | 9.18881 ± 0.00965707 (W 0.127258) | - | 🔵 colmat 5.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.22041 ± 0.0430645 (W 0.00516299) | 4.46316 ± 0.0262288 (W 0.0199382) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.32397 ± 0.0016526 (W 0.00202905) | 0.875522 ± 0.0229125 (W 0.00564176) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.364658 ± 0.00463793 (W 0.00131154) | 0.450345 ± 0.000990269 (W 0.0024554) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.8273 ± 0.0147164 (W 0.0225407) | 40.2251 ± 0.139948 (W 0.0894108) | - | 🔵 colmat 6.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 9.15789 ± 0.0730314 (W 0.0831889) | 15.9009 ± 0.0143322 (W 0.02949) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.6363 ± 0.0263303 (W 0.00602172) | 22.1527 ± 0.128869 (W 3.45781) | - | 🔵 colmat 8.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.83832 ± 0.0735842 (W 0.0231398) | 9.46747 ± 0.352377 (W 0.134444) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.115916 ± 0.000166433 (W 0.000464365) | 0.698358 ± 0.00829973 (W 0.0102681) | - | 🔵 colmat 6.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.181205 ± 0.00072111 (W 0.00099714) | 0.281711 ± 0.00562627 (W 0.010279) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01013 ± 7.10422e-05 (W 2.53041e-05) | 0.009599 ± 9.88956e-05 (W 5.15393e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01293 ± 4.04145e-05 (W 3.84617e-05) | 0.01051 ± 1.52753e-05 (W 6.77813e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.066998 ± 0.0004996 (W 0.000737719) | 0.059918 ± 0.000251834 (W 0.000137838) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.080847 ± 0.000493721 (W 0.0014138) | 0.060398 ± 0.000257099 (W 0.000148425) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.167514 ± 0.00327847 (W 0.0012963) | 0.174555 ± 0.000457012 (W 0.000977227) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.223793 ± 0.00138976 (W 0.00254539) | 0.176114 ± 0.000579802 (W 0.00114332) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.274001 ± 0.00831059 (W 0.00176595) | 0.543693 ± 0.0032546 (W 0.00705521) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.374548 ± 0.00200276 (W 0.00196904) | 0.511454 ± 0.0012122 (W 0.00451866) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.00358 ± 0.00523237 (W 0.00264641) | 4.38756 ± 0.00978351 (W 0.0117556) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.40263 ± 0.0110605 (W 0.0029306) | 4.1676 ± 0.108149 (W 0.00524516) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.27804 ± 0.0028911 (W 0.00935671) | 17.4375 ± 0.155379 (W 0.0189783) | - | 🔵 colmat 4.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.80661 ± 0.0176735 (W 0.0129767) | 16.6652 ± 0.681308 (W 0.0200465) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.483425 ± 0.00642555 (W 0.00225036) | 1.8614 ± 0.0358909 (W 0.0158251) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.532313 ± 0.00539694 (W 0.00277403) | 1.19416 ± 0.0100656 (W 0.00175368) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 12.1412 ± 0.0420833 (W 0.03226) | 47.0149 ± 0.12928 (W 0.216216) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.2548 ± 0.0219053 (W 0.0327067) | 22.0197 ± 2.73894 (W 0.0430248) | - | 🔵 colmat 1.54× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 10.007 ± 0.0136386 (W 0.0180924) | 12.8655 ± 0.0176747 (W 0.0176189) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.6198 ± 0.0155334 (W 0.0253338) | 37.3013 ± 0.524384 (W 1.41161) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.356129 ± 0.00241422 (W 0.00195153) | 1.0688 ± 0.00230985 (W 0.00209571) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.441216 ± 0.0138234 (W 0.0021177) | 1.56503 ± 0.0227166 (W 0.00860981) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00412 ± 3.05505e-05 (W 2.63097e-05) | 0.00603 ± 2e-05 (W 1.95755e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00384 ± 2.88675e-05 (W 3.78153e-05) | 0.00351 ± 5.7735e-06 (W 3.04171e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01905 ± 6.84617e-05 (W 0.00013344) | 0.046599 ± 0.000172975 (W 0.000110237) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018769 ± 4.50925e-05 (W 5.13741e-05) | 0.020439 ± 0.000142584 (W 6.11498e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044759 ± 0.000548933 (W 0.000103481) | 0.078967 ± 0.000149623 (W 0.000141277) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.045578 ± 0.000158935 (W 0.000131834) | 0.050939 ± 0.000415368 (W 0.000293585) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.078697 ± 0.000254572 (W 0.00121759) | 0.32852 ± 0.159579 (W 0.134675) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.085097 ± 0.00019975 (W 0.000338357) | 0.098787 ± 0.000194251 (W 0.000746535) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.246222 ± 0.000760022 (W 0.00137599) | 0.716357 ± 0.0959109 (W 0.090862) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.282231 ± 0.00169418 (W 0.00327582) | 0.502925 ± 0.0440797 (W 0.0140574) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.758116 ± 0.00182812 (W 0.00154834) | 2.23257 ± 0.180993 (W 0.13571) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.19526 ± 0.00590725 (W 0.0292814) | 1.91796 ± 0.0270783 (W 0.0172965) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00085 ± 1.52753e-05 (W 1.78885e-05) | 0.00072 ± 0 (W 1.78885e-05) | 0.00065 ± 0 (W 1.22474e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00201 ± 1.52753e-05 (W 3.03315e-05) | 0.00175 ± 2.12211e-05 (W 2.40832e-05) | 0.00168 ± 1.1547e-05 (W 2.38747e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0036 ± 1.78979e-05 (W 1.64317e-05) | 0.00319 ± 2.64575e-05 (W 3.39116e-05) | 0.00312 ± 5.7735e-06 (W 1.67332e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00532 ± 5.68624e-05 (W 3.78576e-05) | 0.00482 ± 5.7735e-06 (W 4.26615e-05) | 0.005029 ± 1.53948e-05 (W 2.38747e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.06× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01365 ± 3.55012e-05 (W 6.83396e-05) | 0.015329 ± 9.0185e-05 (W 0.000101549) | 0.017609 ± 5.00033e-05 (W 6.06572e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.033989 ± 0.000192959 (W 0.000285517) | 0.038649 ± 0.00044238 (W 0.000351198) | 0.064948 ± 0.00012 (W 0.000139284) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00947 ± 5.08626e-05 (W 3.5303e-05) | 0.00759 ± 2.3388e-05 (W 4.15716e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011999 ± 0.000116991 (W 7.15835e-05) | 0.00844 ± 3.05505e-05 (W 4.14753e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031039 ± 0.000125831 (W 0.000103102) | 0.032229 ± 0.000182483 (W 0.000962627) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.039918 ± 0.000112962 (W 0.000155587) | 0.032559 ± 0.000127017 (W 0.000209476) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.069848 ± 0.000225462 (W 0.00037792) | 0.081148 ± 0.000326241 (W 0.000535225) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.078018 ± 0.000326492 (W 0.000904127) | 0.080627 ± 0.000169214 (W 0.00202974) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108316 ± 0.000547896 (W 0.000555951) | 0.247052 ± 0.00183524 (W 0.00110269) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.131516 ± 0.000325556 (W 0.000765834) | 0.164905 ± 0.000836798 (W 0.0014091) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.388208 ± 0.00170823 (W 0.00148976) | 2.14385 ± 0.032855 (W 0.0233229) | - | 🔵 colmat 5.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.493714 ± 0.00118908 (W 0.00175085) | 0.906001 ± 0.110235 (W 0.0113021) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.46251 ± 0.00394244 (W 0.00322433) | 7.52448 ± 0.0657511 (W 0.0814885) | - | 🔵 colmat 5.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.29325 ± 0.0166915 (W 0.0234169) | 4.31634 ± 0.0112136 (W 0.0121305) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024749 ± 0.000145029 (W 0.000186709) | 0.044918 ± 0.000246408 (W 0.000542284) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.059308 ± 0.000280416 (W 0.000178522) | 0.209013 ± 0.00148294 (W 0.00358048) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.175784 ± 0.000412432 (W 0.000919487) | 0.410597 ± 0.00480927 (W 0.00651406) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.273091 ± 0.00116792 (W 0.00116413) | 0.703058 ± 0.00512425 (W 0.00428311) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.872842 ± 0.00197698 (W 0.00186288) | 3.31 ± 0.0756804 (W 0.0116275) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.54236 ± 0.00708551 (W 0.00541539) | 13.102 ± 0.011165 (W 0.0373298) | - | 🔵 colmat 5.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.580991 ± 0.00349181 (W 0.00298172) | 2.39061 ± 0.0583434 (W 0.0478744) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 10.2563 ± 0.0394478 (W 0.0219904) | 80.6475 ± 0.724909 (W 0.143901) | - | 🔵 colmat 7.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.35513 ± 0.0552313 (W 0.0286769) | 9.63854 ± 0.189374 (W 0.286933) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.428956 ± 0.00170462 (W 0.00390129) | 0.597891 ± 0.00519295 (W 0.00974559) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.046149 ± 0.000323002 (W 0.000319275) | 0.066808 ± 0.000522015 (W 0.000615029) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024549 ± 8.0829e-05 (W 7.24652e-05) | 0.059839 ± 0.000706364 (W 0.00036711) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.105757 ± 0.000389033 (W 0.00048104) | 0.272481 ± 0.0012979 (W 0.0028002) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.121996 ± 0.000346458 (W 0.0010894) | 0.241042 ± 0.00148301 (W 0.00248041) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.253772 ± 0.0010151 (W 0.000952407) | 0.508624 ± 0.00358233 (W 0.00412322) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.326189 ± 0.000593622 (W 0.000914005) | 0.484245 ± 0.00496784 (W 0.00194061) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.398537 ± 0.00145124 (W 0.00140022) | 0.884882 ± 0.0012579 (W 0.00453322) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.532493 ± 0.0012246 (W 0.00183372) | 0.798985 ± 0.00270271 (W 0.00309637) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.23408 ± 0.00498461 (W 0.00178969) | 3.86459 ± 0.0726649 (W 0.0193513) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.89871 ± 0.00984388 (W 0.00868608) | 2.67031 ± 0.086429 (W 0.182175) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 5.09544 ± 0.0209868 (W 0.00808396) | 16.433 ± 0.0710561 (W 0.0810171) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 7.30632 ± 0.0399237 (W 0.0261585) | 10.5121 ± 1.08276 (W 0.351633) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.762676 ± 0.00287887 (W 0.00285055) | 2.59309 ± 0.0563288 (W 0.0411804) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.16873 ± 0.00396777 (W 0.00496205) | 1.36486 ± 0.0330772 (W 0.157613) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 21.6489 ± 0.0540048 (W 0.0738581) | 89.6463 ± 0.607266 (W 0.975414) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 28.5012 ± 0.0646951 (W 0.0445364) | 41.4757 ± 4.52475 (W 0.53886) | - | 🔵 colmat 1.46× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.73952 ± 0.295833 (W 0.0174678) | 9.89412 ± 0.156387 (W 0.324749) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.45723 ± 0.042817 (W 0.0367547) | 13.4853 ± 0.712904 (W 0.445814) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.452285 ± 0.00150418 (W 0.00214178) | 0.6433 ± 0.00479832 (W 0.00777391) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.346559 ± 0.00112767 (W 0.00199339) | 0.569372 ± 0.00541082 (W 0.00910106) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049328 ± 0.000152753 (W 0.0001911) | 0.107637 ± 0.000465224 (W 0.000183118) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049878 ± 0.000112694 (W 7.12341e-05) | 0.107916 ± 0.000477808 (W 0.000850792) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.217603 ± 0.000559732 (W 0.000831487) | 0.434446 ± 0.00104499 (W 0.00111903) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.216973 ± 0.000825611 (W 0.00104452) | 0.434646 ± 0.000753746 (W 0.00173677) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.540133 ± 0.00140998 (W 0.00129266) | 1.01404 ± 0.00173554 (W 0.00193576) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.538453 ± 0.00219684 (W 0.00117988) | 1.01966 ± 0.0027117 (W 0.00197399) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.993469 ± 0.00309075 (W 0.00275549) | 2.02982 ± 0.00301179 (W 0.00510614) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.992168 ± 0.00190269 (W 0.00271662) | 2.02896 ± 0.00318645 (W 0.00487514) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.21984 ± 0.0177941 (W 0.0331301) | 11.363 ± 0.0304232 (W 0.0132677) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 4.21975 ± 0.123606 (W 0.00896687) | 11.3197 ± 0.0169264 (W 0.020333) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 20.2664 ± 0.0505146 (W 0.0805477) | 35.8382 ± 0.855979 (W 0.301123) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 20.3198 ± 0.0648463 (W 0.0609705) | 35.795 ± 0.0479134 (W 0.0364846) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.906411 ± 0.00200945 (W 0.00179489) | 1.50553 ± 0.00647735 (W 0.00450178) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.903521 ± 0.00678492 (W 0.00287941) | 1.52797 ± 0.0298911 (W 0.00518384) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 23.7693 ± 0.0716775 (W 0.0417493) | 44.4791 ± 2.49305 (W 1.93999) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 23.7113 ± 0.0634288 (W 0.0678831) | 40.3111 ± 0.133389 (W 0.119437) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 15.2154 ± 0.0137136 (W 0.0333965) | 31.215 ± 0.14137 (W 0.132963) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 15.2117 ± 0.018528 (W 0.0260662) | 31.1991 ± 0.0349815 (W 0.0820459) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.848674 ± 0.00163871 (W 0.00239218) | 1.4424 ± 0.00883665 (W 0.00671988) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.848973 ± 0.00263913 (W 0.00147722) | 1.44357 ± 0.00711219 (W 0.0034455) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.125136 ± 0.00162312 (W 0.000266702) | 0.155755 ± 0.00193269 (W 0.000999585) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.127436 ± 0.0013415 (W 0.000166673) | 0.156345 ± 0.00188566 (W 0.000929086) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.435237 ± 0.00170109 (W 0.00190972) | 0.743826 ± 0.000513907 (W 0.00101689) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.439056 ± 0.00434838 (W 0.00212393) | 0.744767 ± 0.000713763 (W 0.00143896) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.912992 ± 0.00148309 (W 0.0015633) | 1.82486 ± 0.00234096 (W 0.00343583) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.918331 ± 0.0046774 (W 0.00868451) | 1.82117 ± 0.00318277 (W 0.00231308) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.58536 ± 0.0103997 (W 0.00357968) | 2.62974 ± 0.00653435 (W 0.00457828) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.58752 ± 0.00188341 (W 0.00276084) | 2.63866 ± 0.00376544 (W 0.00544207) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.03798 ± 0.112919 (W 0.0114782) | 13.837 ± 0.0949467 (W 0.0184987) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.06876 ± 0.15994 (W 0.0217638) | 13.8485 ± 0.0183331 (W 0.0342453) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 28.9123 ± 0.155501 (W 0.0936138) | 46.8433 ± 0.120983 (W 0.205811) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 28.8747 ± 0.257165 (W 0.0665227) | 48.6287 ± 0.817688 (W 0.626488) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.25116 ± 0.000833979 (W 0.00328964) | 2.11874 ± 0.00910127 (W 0.00905409) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.26656 ± 0.00109701 (W 0.00281818) | 2.13889 ± 0.015599 (W 0.006787) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 33.7067 ± 0.0587732 (W 0.0340942) | 55.4986 ± 0.0843031 (W 0.421885) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 33.9687 ± 0.0436167 (W 0.0649222) | 56.1587 ± 0.337381 (W 1.49602) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 25.647 ± 0.102271 (W 0.0617158) | 47.2481 ± 0.247405 (W 0.315326) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 25.7098 ± 0.0290524 (W 0.0452444) | 47.4663 ± 0.0392153 (W 0.233582) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.21377 ± 0.00383743 (W 0.00257546) | 2.08396 ± 0.0126125 (W 0.00923607) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.22213 ± 0.00613256 (W 0.00302276) | 2.10743 ± 0.00863695 (W 0.209297) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052258 ± 0.000275923 (W 0.000141878) | 0.094117 ± 0.000399291 (W 0.000203052) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052668 ± 0.000391089 (W 0.000923233) | 0.094407 ± 0.000268576 (W 0.000893159) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.167125 ± 0.000580201 (W 0.000638544) | 0.395908 ± 0.000605929 (W 0.00127095) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.168105 ± 0.000170442 (W 0.000706798) | 0.397847 ± 0.00130679 (W 0.00134982) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.330729 ± 0.0008078 (W 0.0018342) | 0.929831 ± 0.00132666 (W 0.00188457) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.332069 ± 0.00208259 (W 0.00131247) | 0.932771 ± 0.00268006 (W 0.00147107) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.553562 ± 0.00271352 (W 0.00124891) | 1.82495 ± 0.00463374 (W 0.00494724) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.559742 ± 0.00360151 (W 0.00206721) | 1.81978 ± 0.000419476 (W 0.00382597) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.92643 ± 0.00512467 (W 0.00528354) | 7.03005 ± 0.0273156 (W 0.0103448) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.94037 ± 0.00412462 (W 0.00354326) | 7.07933 ± 0.0588374 (W 0.013716) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.5382 ± 0.0111523 (W 0.0110884) | 24.0621 ± 0.0667435 (W 0.0591603) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.59517 ± 0.00503477 (W 0.0139439) | 23.6179 ± 0.0451842 (W 0.0606202) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.412057 ± 0.000817394 (W 0.00151315) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.20639 ± 0.00150158 (W 0.00356926) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.75414 ± 0.0129541 (W 0.00818149) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3231 ± 0.0275108 (W 0.0101067) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 44.4144 ± 0.250837 (W 0.0724709) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 177.193 ± 1.3548 (W 0.397376) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00946 ± 5.45924e-05 (W 9.85561e-05) | 0.013869 ± 4.07063e-05 (W 3.95133e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009439 ± 4.04145e-05 (W 6.90818e-05) | 0.01388 ± 4.98698e-05 (W 4.49477e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.023019 ± 4.62637e-05 (W 0.000205886) | 0.036789 ± 2.08167e-05 (W 0.000287106) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022629 ± 4.58258e-05 (W 0.000215059) | 0.037019 ± 5e-05 (W 0.000255871) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.048088 ± 8.94446e-05 (W 0.000599134) | 0.079107 ± 0.00038947 (W 0.00120576) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.048499 ± 0.000215144 (W 0.000277177) | 0.078638 ± 0.000531072 (W 0.000347153) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.098027 ± 0.000816823 (W 0.000769847) | 0.126856 ± 0.000491664 (W 0.00128953) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.099026 ± 0.000904644 (W 0.000893295) | 0.128726 ± 0.00173529 (W 0.0018021) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.437056 ± 0.00168021 (W 0.00191249) | 0.525674 ± 0.0227048 (W 0.0271876) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.439766 ± 0.00296446 (W 0.00236172) | 0.527293 ± 0.0244682 (W 0.0265969) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.77809 ± 0.0124892 (W 0.00697432) | 3.50314 ± 0.00986926 (W 0.42153) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.78092 ± 0.00469734 (W 0.00525477) | 2.82161 ± 0.399783 (W 0.402049) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.122506 ± 0.000532572 (W 0.00124636) | 0.191734 ± 0.00190161 (W 0.0109042) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.122646 ± 0.00091309 (W 0.000821511) | 0.190214 ± 0.00988311 (W 0.0110308) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 9.12983 ± 0.0940549 (W 0.0967262) | 9.24386 ± 0.0091734 (W 0.749515) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 9.1754 ± 0.0571991 (W 0.227154) | 9.11054 ± 1.14774 (W 1.16598) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008239 ± 3.06649e-05 (W 6.18401e-05) | 0.006499 ± 3.50761e-05 (W 2.54794e-05) | 0.010639 ± 3.5171e-05 (W 7.03719e-05) | 🔴 colmat 1.27× slower than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009649 ± 4.09512e-05 (W 6.501e-05) | 0.007649 ± 2.51064e-05 (W 7.27475e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.03047 ± 0.000125048 (W 0.000356132) | 0.026459 ± 0.000110077 (W 0.000674452) | 0.052688 ± 8.71799e-05 (W 0.00010541) | 🔴 colmat 1.15× slower than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.035069 ± 0.000177764 (W 0.000198997) | 0.029559 ± 6.07481e-05 (W 7.21886e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061058 ± 0.000286898 (W 0.000506537) | 0.069098 ± 0.000232466 (W 0.000350413) | 0.133256 ± 0.000497605 (W 0.00068854) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107427 ± 0.000547449 (W 0.000858164) | 0.076517 ± 0.000452913 (W 0.000198973) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.103656 ± 0.000596113 (W 0.000485575) | 0.139166 ± 0.000982726 (W 0.00153491) | 0.284251 ± 0.000255799 (W 0.00154397) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.196814 ± 0.000792275 (W 0.00213401) | 0.148976 ± 0.00104633 (W 0.00182453) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.378088 ± 0.000626977 (W 0.00181747) | 0.691648 ± 0.000765789 (W 0.0111009) | 0.378168 ± 0.00361625 (W 0.00204864) | 🔵 colmat 1.83× faster than `faer` | · |  |
| `lu/n256/b1 [api-inclusive]` | 0.783856 ± 0.00109179 (W 0.00256121) | 0.748596 ± 0.0040656 (W 0.00948047) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.41065 ± 0.0021844 (W 0.00307036) | 2.45691 ± 0.00229829 (W 0.0179302) | 2.01935 ± 0.000734085 (W 0.00776834) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.96331 ± 0.0276759 (W 0.00484963) | 2.63581 ± 0.0180767 (W 0.0222142) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.269572 ± 0.000600156 (W 0.00105737) | 0.349469 ± 0.00209347 (W 0.00205028) | 0.604191 ± 0.00787405 (W 0.00138012) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.308391 ± 0.00119853 (W 0.00087156) | 0.388778 ± 0.00245066 (W 0.00111508) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.53586 ± 0.00117758 (W 0.00623706) | 6.39316 ± 0.0261365 (W 0.00966176) | 31.2962 ± 0.10407 (W 0.0408525) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 6.90× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 5.17432 ± 0.0083502 (W 0.0131263) | 7.01337 ± 0.0160396 (W 0.013485) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.44588 ± 0.00702778 (W 0.0062592) | 4.3816 ± 0.0556688 (W 0.0832412) | 6.57074 ± 0.00262505 (W 0.00878571) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 2.98591 ± 0.0091656 (W 0.00779719) | 4.699 ± 0.038594 (W 0.19503) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.086327 ± 0.000298385 (W 0.000507254) | 0.124976 ± 0.00342779 (W 0.00339148) | 0.211553 ± 0.000532673 (W 0.00132375) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.120276 ± 0.00119274 (W 0.000334664) | 0.158205 ± 0.00222592 (W 0.00323846) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010379 ± 4.57202e-05 (W 5.30971e-05) | 0.009679 ± 3.19427e-05 (W 3.91446e-05) | 0.01464 ± 5.55908e-05 (W 3.92721e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01181 ± 8.32666e-05 (W 7.17726e-05) | 0.01046 ± 2.04206e-05 (W 4.25464e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.068088 ± 0.000819018 (W 0.00029292) | 0.059798 ± 0.000461628 (W 0.000391247) | 0.098377 ± 0.000368284 (W 0.000610437) | 🔴 colmat 1.14× slower than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.076088 ± 0.000410342 (W 0.00024733) | 0.059178 ± 0.000331813 (W 0.000299567) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.172215 ± 0.00165502 (W 0.000741572) | 0.175354 ± 0.000119304 (W 0.000828921) | 0.31151 ± 0.000872296 (W 0.00112102) | · | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.213723 ± 0.0017725 (W 0.00226368) | 0.174504 ± 0.00050079 (W 0.000173808) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.283371 ± 0.00107126 (W 0.00116864) | 0.515533 ± 0.00134677 (W 0.00389698) | 0.809875 ± 0.00126369 (W 0.00445731) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.358178 ± 0.00864212 (W 0.00189329) | 0.490094 ± 0.00377551 (W 0.00408781) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.971319 ± 0.00402916 (W 0.00253647) | 4.06245 ± 0.0252441 (W 0.00409347) | 6.63467 ± 0.0232732 (W 0.0163889) | 🔵 colmat 4.18× faster than `faer` | 🔵 colmat 6.83× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.331 ± 0.00956589 (W 0.00350085) | 3.85796 ± 0.0174678 (W 0.00452553) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.1963 ± 0.0285246 (W 0.00627188) | 15.7238 ± 0.0166693 (W 0.0104447) | 49.4497 ± 0.0942413 (W 0.0337726) | 🔵 colmat 3.75× faster than `faer` | 🔵 colmat 11.78× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.56925 ± 0.0231894 (W 0.00762318) | 14.686 ± 0.0455765 (W 0.0222578) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.422437 ± 0.00524835 (W 0.00198816) | 1.12404 ± 0.0027417 (W 0.00204982) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.467875 ± 0.00230934 (W 0.00191172) | 1.12397 ± 0.00340112 (W 0.00110202) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0592 ± 0.0142337 (W 0.0134157) | 13.3134 ± 0.0686363 (W 0.0195469) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3866 ± 0.0257893 (W 0.0231241) | 13.5487 ± 0.0203742 (W 0.0202562) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 11.3163 ± 0.086018 (W 0.00989445) | 32.5182 ± 0.107339 (W 0.0758438) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.6905 ± 0.09058 (W 0.0153767) | 30.7464 ± 0.159435 (W 0.175294) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.368668 ± 0.00605681 (W 0.00158986) | 1.61726 ± 0.0328091 (W 0.00475611) | - | 🔵 colmat 4.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.382148 ± 0.00086031 (W 0.00180821) | 1.4936 ± 0.0236967 (W 0.00777271) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00297 ± 3.05505e-05 (W 1.14978e-05) | 0.00303 ± 3.05505e-05 (W 1.81439e-05) | 0.00474 ± 7.23418e-05 (W 3.67315e-05) | · | 🔵 colmat 1.60× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00373 ± 4.04145e-05 (W 4.53894e-05) | 0.0035 ± 2.51661e-05 (W 3.08221e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015759 ± 6.97161e-05 (W 8.80699e-05) | 0.01861 ± 6.82422e-05 (W 3.76072e-05) | 0.027579 ± 0.000265393 (W 6.12062e-05) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018429 ± 0.000118899 (W 6.75374e-05) | 0.020109 ± 8.32666e-05 (W 6.08712e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039029 ± 0.000248797 (W 0.000124387) | 0.045149 ± 3.64737e-05 (W 0.000265799) | 0.079307 ± 0.000152808 (W 0.000770063) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.045149 ± 0.000155885 (W 0.000166251) | 0.050108 ± 0.000560892 (W 0.000556878) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.067888 ± 0.000291433 (W 0.000970339) | 0.081948 ± 0.000159897 (W 0.000896768) | 0.263912 ± 0.000989647 (W 0.00123284) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 3.89× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.078097 ± 0.000275953 (W 0.000167294) | 0.090117 ± 0.000117189 (W 0.000423547) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.219223 ± 0.000535288 (W 0.001125) | 0.361528 ± 0.0183644 (W 0.0201707) | 0.257612 ± 0.00292524 (W 0.00342615) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.253612 ± 0.000703017 (W 0.000945266) | 0.405877 ± 0.00207246 (W 0.0101259) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.732137 ± 0.0025609 (W 0.00132622) | 1.03117 ± 0.00425685 (W 0.0134146) | 1.04079 ± 0.0108775 (W 0.0153903) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.999418 ± 0.00545229 (W 0.00829272) | 1.17359 ± 0.00276676 (W 0.0202901) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00095 ± 5.7735e-06 (W 1.30384e-05) | 0.00085 ± 0 (W 1.41421e-05) | 0.00064 ± 0 (W 2.24767e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.48× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0023 ± 1.1547e-05 (W 3.05483e-05) | 0.00217 ± 1.18462e-05 (W 1.37186e-05) | 0.00165 ± 0 (W 2.38747e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00368 ± 2.13776e-05 (W 3.57771e-05) | 0.00355 ± 1.73205e-05 (W 1.41421e-05) | 0.00313 ± 0 (W 1.52709e-05) | · | 🔴 colmat 1.18× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00551 ± 4.50925e-05 (W 3.75926e-05) | 0.00545 ± 1.73205e-05 (W 2.1822e-05) | 0.00509 ± 5.7735e-06 (W 1.52709e-05) | · | 🔴 colmat 1.08× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.014589 ± 0.000177596 (W 0.000240932) | 0.016729 ± 4.09919e-05 (W 9.31091e-05) | 0.017719 ± 0.000222037 (W 6.22117e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.043698 ± 0.000394711 (W 0.00097312) | 0.042939 ± 0.00048631 (W 0.00016741) | 0.066698 ± 0.000103923 (W 0.000107331) | · | 🔵 colmat 1.53× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00917 ± 6.02771e-05 (W 5.14325e-05) | 0.0071 ± 1.52753e-05 (W 3.69486e-05) | 0.01061 ± 3.50761e-05 (W 4.38668e-05) | 🔴 colmat 1.29× slower than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010609 ± 7.22519e-05 (W 8.66504e-05) | 0.00833 ± 4.50925e-05 (W 3.52307e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030989 ± 0.000176918 (W 0.000250859) | 0.027899 ± 0.000532948 (W 0.000103296) | 0.051159 ± 3.50761e-05 (W 0.0001418) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.035849 ± 0.000168226 (W 0.000193442) | 0.031249 ± 0.000142945 (W 6.53452e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.061148 ± 0.000408575 (W 0.000147377) | 0.073107 ± 0.000440031 (W 0.00084111) | 0.129055 ± 0.00022304 (W 0.000217796) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.068527 ± 0.000370199 (W 0.000503042) | 0.079388 ± 0.0004993 (W 0.000877672) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.103437 ± 0.000455009 (W 0.000470925) | 0.133526 ± 0.000882175 (W 0.00152153) | 0.274762 ± 0.000975433 (W 0.00101116) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.195464 ± 0.000286182 (W 0.00171201) | 0.144425 ± 0.00114121 (W 0.00129423) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.365488 ± 0.0019713 (W 0.000785541) | 0.612361 ± 0.00250593 (W 0.00504171) | 0.356039 ± 0.00308389 (W 0.00177579) | 🔵 colmat 1.68× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.776935 ± 0.00717142 (W 0.00361415) | 0.65584 ± 0.00564098 (W 0.00840595) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.38232 ± 0.00887502 (W 0.00245281) | 2.29249 ± 0.00918506 (W 0.020229) | 1.874 ± 0.00200764 (W 0.00425367) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 2.85744 ± 0.00647199 (W 0.00451876) | 2.5027 ± 0.0184401 (W 0.0145602) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.010029 ± 5.85947e-05 (W 2.76641e-05) | 0.036199 ± 0.000285365 (W 0.000366546) | 0.017089 ± 0.000168049 (W 6.16952e-05) | 🔵 colmat 3.61× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052748 ± 0.00076592 (W 4.71094e-05) | 0.159965 ± 0.00395792 (W 0.00147184) | 0.100627 ± 0.000523864 (W 0.000126674) | 🔵 colmat 3.03× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.164505 ± 0.000541972 (W 0.000540865) | 0.31426 ± 0.00114765 (W 0.00235753) | 0.309251 ± 0.000833263 (W 0.00116242) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.255422 ± 0.00151026 (W 0.00136735) | 0.473615 ± 0.00580904 (W 0.00138624) | 0.194274 ± 0.000169214 (W 0.00200406) | 🔵 colmat 1.85× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.829623 ± 0.00354117 (W 0.00156323) | 1.56977 ± 0.00590676 (W 0.00898298) | 0.94626 ± 0.00330368 (W 0.00238277) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 2.47129 ± 0.0111028 (W 0.00506664) | 5.10335 ± 0.020639 (W 0.0202261) | 3.64025 ± 0.00490612 (W 0.00592763) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.531353 ± 0.000808538 (W 0.00204646) | 0.95011 ± 0.00110735 (W 0.00283532) | 0.486235 ± 0.000635531 (W 0.00164314) | 🔵 colmat 1.79× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 9.01439 ± 0.022209 (W 0.0098227) | 19.1389 ± 0.00843623 (W 0.0573853) | 10.505 ± 0.0136688 (W 0.0518104) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.39405 ± 0.0732751 (W 0.00977013) | 7.14949 ± 0.0759025 (W 0.291445) | 11.7643 ± 0.0111643 (W 0.00856664) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.223043 ± 0.000554737 (W 0.00061027) | 0.367398 ± 0.00423195 (W 0.00689961) | 0.428017 ± 0.00045352 (W 0.0021096) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021139 ± 4.32474e-05 (W 2.2742e-05) | 0.057478 ± 0.000331376 (W 0.000547692) | 0.034349 ± 0.000219393 (W 0.000127083) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023439 ± 9.26661e-05 (W 5.56525e-05) | 0.060308 ± 0.000470319 (W 0.000488445) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.094237 ± 0.000255408 (W 0.000221923) | 0.217913 ± 0.00295345 (W 0.00163032) | 0.151765 ± 0.000856524 (W 0.000552205) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.117946 ± 0.000120139 (W 0.00125596) | 0.242243 ± 0.00163315 (W 0.00154849) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.233362 ± 0.00162924 (W 0.0012163) | 0.411437 ± 0.00449124 (W 0.00379798) | 0.405657 ± 0.000532259 (W 0.00142939) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.31812 ± 0.00123423 (W 0.00172846) | 0.485135 ± 0.0035361 (W 0.00152576) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.364999 ± 0.000178158 (W 0.00194898) | 0.63415 ± 0.00647633 (W 0.00212187) | 0.360259 ± 0.00118647 (W 0.00130255) | 🔵 colmat 1.74× faster than `faer` | · |  |
| `qr/n128/b1 [api-inclusive]` | 0.516523 ± 0.00142804 (W 0.00207743) | 0.785386 ± 0.00581572 (W 0.00232108) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.16537 ± 0.00133348 (W 0.00909435) | 2.17434 ± 0.00549937 (W 0.0126853) | 1.87618 ± 0.00266856 (W 0.00842917) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.82138 ± 0.000939048 (W 0.0063052) | 2.43216 ± 0.278868 (W 0.186157) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.53295 ± 0.010045 (W 0.00754168) | 8.18614 ± 0.0640845 (W 0.0764785) | 8.95745 ± 0.0127167 (W 0.0104306) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 7.04233 ± 0.0189352 (W 0.00438199) | 10.1989 ± 1.23733 (W 0.092958) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.687388 ± 0.00729431 (W 0.00220347) | 1.19679 ± 0.00708021 (W 0.00743907) | 1.25324 ± 0.00313331 (W 0.00142647) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.104 ± 0.00573889 (W 0.00278597) | 1.26208 ± 0.00485204 (W 0.0237759) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.2679 ± 0.148255 (W 0.0216661) | 31.2722 ± 0.104486 (W 0.244723) | 28.0685 ± 0.0110598 (W 0.119517) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 25.4854 ± 0.247183 (W 0.0594819) | 35.3423 ± 1.6289 (W 1.44974) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.75352 ± 0.00904429 (W 0.00924416) | 7.48564 ± 0.323073 (W 0.295102) | 12.8741 ± 0.0148071 (W 0.0162952) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 6.22917 ± 0.0159484 (W 0.00732389) | 8.64376 ± 0.0649996 (W 0.327343) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.246752 ± 0.000390282 (W 0.00141532) | 0.420567 ± 0.00117356 (W 0.00728893) | 0.478155 ± 0.00324126 (W 0.00104902) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.287151 ± 0.00162923 (W 0.00132566) | 0.475475 ± 0.00558024 (W 0.00560578) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050138 ± 0.000144627 (W 5.14811e-05) | 0.105757 ± 8.73689e-05 (W 0.000164287) | 0.064307 ± 0.000505045 (W 0.000980597) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050339 ± 9.50807e-05 (W 9.85053e-05) | 0.106327 ± 0.000320952 (W 0.000936333) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.217374 ± 0.00177952 (W 0.000963668) | 0.416877 ± 0.00212933 (W 0.00150002) | 0.30493 ± 7.22519e-05 (W 0.00130998) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.215183 ± 0.00107937 (W 0.00118869) | 0.417457 ± 0.000143643 (W 0.00114553) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.537843 ± 0.00126623 (W 0.00180265) | 0.998429 ± 0.00191477 (W 0.00184171) | 0.856753 ± 0.00187471 (W 0.00106622) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.538693 ± 0.00175768 (W 0.00292499) | 1.00007 ± 0.00352204 (W 0.00424269) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.981069 ± 0.000684807 (W 0.00254647) | 2.00753 ± 0.00355896 (W 0.0069033) | 1.21472 ± 0.00241521 (W 0.00340367) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.980099 ± 0.00265332 (W 0.0026169) | 2.00437 ± 0.00269185 (W 0.00509585) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.98494 ± 0.0182529 (W 0.024275) | 10.9066 ± 0.0486057 (W 0.0183296) | 6.73308 ± 0.0241161 (W 0.0201589) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.97909 ± 0.00518961 (W 0.0394891) | 11.0885 ± 0.0237832 (W 0.0195293) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 17.1943 ± 0.0362466 (W 0.046793) | 34.4323 ± 0.379692 (W 0.0278705) | 31.6974 ± 0.0814169 (W 0.0250849) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 17.106 ± 0.0127824 (W 0.0374449) | 34.0205 ± 0.0176646 (W 0.0310082) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.855073 ± 0.00316282 (W 0.00220459) | 1.45274 ± 0.00355329 (W 0.005575) | 1.43058 ± 0.00865048 (W 0.00254131) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.853193 ± 0.00328757 (W 0.00184882) | 1.44876 ± 0.00441209 (W 0.00465382) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 15.1412 ± 0.0246459 (W 0.015269) | 31.1976 ± 0.0342968 (W 0.046878) | 19.6333 ± 0.178208 (W 0.0313716) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 15.1596 ± 0.0917825 (W 0.055047) | 31.2767 ± 0.0384576 (W 0.141844) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 23.804 ± 2.72766 (W 0.0567672) | 39.9744 ± 0.358031 (W 0.107975) | 42.3849 ± 0.540152 (W 0.74439) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 23.8164 ± 0.0232744 (W 0.0583056) | 40.2982 ± 0.219985 (W 0.0987822) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.911681 ± 0.00262336 (W 0.00185958) | 1.49753 ± 0.0083855 (W 0.00455495) | 2.13312 ± 0.0413208 (W 0.00751797) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.910412 ± 0.00585897 (W 0.00139894) | 1.50936 ± 0.00193122 (W 0.0036981) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.127226 ± 0.00240287 (W 0.000306513) | 0.153785 ± 0.000338674 (W 0.000152709) | 0.171275 ± 0.00125467 (W 0.000824593) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.125746 ± 0.000588586 (W 0.000200449) | 0.154356 ± 0.000791745 (W 0.000274735) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.432546 ± 0.00146539 (W 0.00258485) | 0.765406 ± 9.12159e-05 (W 0.00223359) | 0.63106 ± 0.00256527 (W 0.00172332) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.434756 ± 0.0036625 (W 0.000907882) | 0.766156 ± 0.000265016 (W 0.00132111) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.907871 ± 0.0025551 (W 0.00463953) | 1.7969 ± 0.00366036 (W 0.00465255) | 1.49689 ± 0.00302497 (W 0.0032649) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.914652 ± 0.00295634 (W 0.00281723) | 1.79492 ± 0.0010631 (W 0.00180813) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.56636 ± 0.00341408 (W 0.00427847) | 2.62193 ± 0.00171192 (W 0.0063564) | 2.31371 ± 0.00208043 (W 0.00574024) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.57584 ± 0.0017939 (W 0.00348661) | 2.62978 ± 0.00194795 (W 0.00489021) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 5.80245 ± 0.0184271 (W 0.0119548) | 13.574 ± 0.0201695 (W 0.0233917) | 11.687 ± 0.0402038 (W 0.026452) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 5.84439 ± 0.0133073 (W 0.0133687) | 13.5569 ± 0.0347277 (W 0.0901235) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 26.0594 ± 0.311539 (W 0.0614228) | 44.9929 ± 0.0422449 (W 0.0631035) | 62.4584 ± 1.06738 (W 0.072913) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 25.7406 ± 0.0725559 (W 0.0396472) | 45.3932 ± 0.08735 (W 0.258954) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.19525 ± 0.00468757 (W 0.00317587) | 2.05441 ± 0.0105576 (W 0.0103286) | 2.74685 ± 0.0164401 (W 0.00728287) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.2001 ± 0.00144696 (W 0.00317111) | 2.09108 ± 0.00684129 (W 0.197087) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 25.2227 ± 0.0254133 (W 0.0221187) | 46.5481 ± 0.142734 (W 0.405252) | 44.622 ± 0.144842 (W 0.0702566) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 25.4165 ± 0.0322792 (W 0.0984498) | 47.3428 ± 1.82443 (W 4.83206) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 34.0731 ± 0.142938 (W 0.0365878) | 55.9091 ± 0.29125 (W 0.307055) | 76.3489 ± 2.40968 (W 0.687281) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 34.2296 ± 0.0834965 (W 0.096608) | 56.7202 ± 1.75495 (W 4.72899) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.26883 ± 0.00554285 (W 0.00289443) | 2.15513 ± 0.00613032 (W 0.00689502) | 4.08259 ± 0.0623437 (W 0.0113644) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.27768 ± 0.00947607 (W 0.00260675) | 2.18008 ± 0.00728721 (W 0.00657623) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052318 ± 0.00032451 (W 0.000223216) | 0.093907 ± 0.000115902 (W 0.000194088) | 0.099016 ± 0.000657929 (W 0.000740939) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.052838 ± 0.000238118 (W 0.000266616) | 0.094747 ± 0.00044238 (W 0.000981845) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.168205 ± 0.00131925 (W 0.00044143) | 0.397807 ± 0.00131336 (W 0.00178025) | 0.331979 ± 0.00156076 (W 0.00104577) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.168484 ± 0.000781927 (W 0.000806556) | 0.397718 ± 0.0010247 (W 0.00122198) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.32987 ± 0.000507248 (W 0.000819155) | 0.931361 ± 0.00127178 (W 0.00211387) | 0.65055 ± 0.00107947 (W 0.00288563) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.333359 ± 0.00154357 (W 0.00155759) | 0.932951 ± 0.00139636 (W 0.000975537) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.542993 ± 0.000981575 (W 0.00259416) | 1.81719 ± 0.00186014 (W 0.0100379) | 1.04632 ± 0.00234268 (W 0.00453305) | 🔵 colmat 3.35× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.550513 ± 0.00176845 (W 0.0017024) | 1.81717 ± 0.00434251 (W 0.00399484) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.89268 ± 0.00158266 (W 0.00211913) | 6.88417 ± 0.00919 (W 0.00993455) | 4.85626 ± 0.00439634 (W 0.00706985) | 🔵 colmat 3.64× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.90925 ± 0.00911711 (W 0.00510911) | 6.91058 ± 0.00227353 (W 0.00892857) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.40554 ± 0.0257845 (W 0.0255068) | 22.7459 ± 0.196523 (W 0.0645931) | 21.5448 ± 0.0406357 (W 0.029972) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 8.46954 ± 0.0188047 (W 0.0136962) | 22.975 ± 0.110739 (W 0.0691775) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.412757 ± 0.000634114 (W 0.00100055) | - | 0.63133 ± 0.00311872 (W 0.00152441) | - | 🔵 colmat 1.53× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.18968 ± 0.00433571 (W 0.00523903) | - | 3.49017 ± 0.0590475 (W 0.00199703) | - | 🔵 colmat 1.59× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.91043 ± 0.0103504 (W 0.00536603) | - | 8.71294 ± 0.0157292 (W 0.0147509) | - | 🔵 colmat 1.47× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3116 ± 0.0220775 (W 0.0169804) | - | 16.7931 ± 0.0118011 (W 0.0132012) | - | 🔵 colmat 1.63× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 43.5454 ± 0.053262 (W 0.0480397) | - | 62.3804 ± 0.322789 (W 0.0428746) | - | 🔵 colmat 1.43× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 170.236 ± 0.0388004 (W 0.421197) | - | 398.676 ± 3.8967 (W 0.959569) | - | 🔵 colmat 2.34× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.009289 ± 3.59212e-05 (W 9.39532e-05) | 0.01375 ± 4.53909e-05 (W 5.45921e-05) | 0.012489 ± 0.000182511 (W 0.000682647) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009269 ± 3.21455e-05 (W 9.01787e-05) | 0.013849 ± 3.49333e-05 (W 3.79645e-05) | 0.02097 ± 0.000178691 (W 1.91128e-05) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.02311 ± 0.000150123 (W 0.000194186) | 0.036669 ± 0.000329697 (W 0.000247409) | 0.065238 ± 0.000165227 (W 0.000926618) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.023249 ± 0.000125033 (W 0.000168298) | 0.036889 ± 0.000184752 (W 0.000221699) | 0.052869 ± 8.41249e-05 (W 0.000218571) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.047058 ± 0.000469394 (W 0.000185958) | 0.077707 ± 0.000150533 (W 0.000519607) | 0.086267 ± 0.00137143 (W 0.000422211) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.046928 ± 5.95007e-05 (W 0.000290271) | 0.077918 ± 0.000207926 (W 0.000630007) | 0.091757 ± 0.000533573 (W 0.000897302) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.098217 ± 0.00115993 (W 0.000458747) | 0.123296 ± 0.000654752 (W 0.000995073) | 0.338329 ± 0.000837483 (W 0.00166541) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.097547 ± 7.50555e-05 (W 0.00057057) | 0.123256 ± 0.000843224 (W 0.00223344) | 0.174014 ± 0.000643996 (W 0.00106191) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.433646 ± 0.00391787 (W 0.00235975) | 0.570162 ± 0.034915 (W 0.027346) | 2.56272 ± 0.0126617 (W 0.0094642) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 5.91× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.441426 ± 0.00575538 (W 0.00210862) | 0.564922 ± 0.0222699 (W 0.0293165) | 0.97789 ± 0.000363764 (W 0.0035394) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.79291 ± 0.00573975 (W 0.00528171) | 3.70596 ± 0.531297 (W 0.487482) | 13.652 ± 0.0494758 (W 0.0129962) | · | 🔵 colmat 4.89× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.79702 ± 0.00632368 (W 0.00594361) | 2.77924 ± 0.417986 (W 0.41454) | 5.45082 ± 0.0459311 (W 0.0130929) | · | 🔵 colmat 1.95× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.126766 ± 0.000299054 (W 0.000555325) | 0.221883 ± 0.0165031 (W 0.0119427) | 0.395168 ± 0.0014604 (W 0.00207172) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 3.12× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.126586 ± 0.000590706 (W 0.00152054) | 0.221173 ± 0.0142205 (W 0.0115211) | 0.772825 ± 0.00520702 (W 0.00174686) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 6.11× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 7.57716 ± 0.0665564 (W 0.0406587) | 10.6805 ± 0.0332417 (W 0.921858) | 17.9938 ± 0.762467 (W 0.127347) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 7.62283 ± 0.105132 (W 0.053691) | 10.6779 ± 0.0280942 (W 0.0389484) | 17.3495 ± 0.0680113 (W 0.0329938) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00426 ± 2.64575e-05 (W 2.05718e-05) | 0.00512 ± 2.25167e-05 (W 2.40832e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00573 ± 2.13776e-05 (W 6.48861e-05) | 0.004869 ± 3.59212e-05 (W 9.54987e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01303 ± 6.05007e-05 (W 5.31347e-05) | 0.023339 ± 4.56107e-05 (W 0.0001512) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017639 ± 2.62742e-05 (W 0.000115699) | 0.01725 ± 0.000158219 (W 0.000201088) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.029699 ± 0.000320052 (W 0.000233345) | 0.059278 ± 0.000492443 (W 0.000542062) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036949 ± 0.000206478 (W 0.000275079) | 0.041189 ± 0.000295517 (W 0.000458187) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.047688 ± 0.000276225 (W 0.000339603) | 0.117537 ± 0.00282484 (W 0.000999964) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.064738 ± 0.000292973 (W 0.00022421) | 0.075068 ± 0.000564323 (W 0.00117031) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.151435 ± 0.000819532 (W 0.00105338) | 0.969649 ± 0.00299735 (W 0.0178929) | - | 🔵 colmat 6.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.289091 ± 0.00147833 (W 0.00135202) | 0.377178 ± 0.00174138 (W 0.00716005) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.556033 ± 0.00328755 (W 0.00359732) | 4.91632 ± 0.108471 (W 0.139265) | - | 🔵 colmat 8.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.1295 ± 0.0016581 (W 0.00259616) | 2.1984 ± 0.0742458 (W 0.0213239) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.130396 ± 0.000251661 (W 0.000973749) | 0.544573 ± 0.00496071 (W 0.00833042) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160845 ± 0.000620967 (W 0.000901515) | 0.198914 ± 0.0062899 (W 0.0059303) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.54223 ± 0.00139735 (W 0.00651711) | 15.9378 ± 0.0556337 (W 0.0195041) | - | 🔵 colmat 10.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.51146 ± 0.00245988 (W 0.0308648) | 4.74869 ± 0.013135 (W 0.0383876) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.649879 ± 0.00937555 (W 0.00307794) | 12.9126 ± 0.251174 (W 0.071619) | - | 🔵 colmat 19.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.86763 ± 0.0721465 (W 0.142152) | 9.10091 ± 2.65938 (W 0.0466173) | - | 🔵 colmat 3.17× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.044008 ± 7.50355e-05 (W 0.00064509) | 0.62584 ± 0.00373731 (W 0.10763) | - | 🔵 colmat 14.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110727 ± 0.000361649 (W 0.000612085) | 0.207793 ± 0.00269506 (W 0.00307199) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00703 ± 0.000102031 (W 2.83584e-05) | 0.005519 ± 2.09841e-05 (W 2.56749e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00868 ± 7.50555e-05 (W 6.28745e-05) | 0.00691 ± 0.000126361 (W 5.69842e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025799 ± 0.0003177 (W 7.9594e-05) | 0.023679 ± 0.000160416 (W 3.19875e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030339 ± 4.58258e-05 (W 0.000105594) | 0.02603 ± 0.000358255 (W 0.000202369) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062308 ± 0.000636286 (W 8.544e-05) | 0.059138 ± 0.00058046 (W 0.000149861) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071388 ± 0.000255799 (W 0.000123641) | 0.061328 ± 0.0011898 (W 0.000534116) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134796 ± 0.00140319 (W 0.00106332) | 0.124636 ± 0.000258908 (W 0.000687328) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.157745 ± 0.00080928 (W 0.000341541) | 0.136106 ± 0.000800075 (W 0.00124808) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.578001 ± 0.000761755 (W 0.00282147) | 0.893231 ± 0.00581358 (W 0.00918806) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.687099 ± 0.00202448 (W 0.00216716) | 0.842603 ± 0.00440625 (W 0.00665506) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.98329 ± 0.0102303 (W 0.0056444) | 6.61082 ± 0.0210201 (W 0.010267) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.42941 ± 0.0155728 (W 0.0104109) | 6.04386 ± 0.0165877 (W 0.0120833) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.254922 ± 0.00120216 (W 0.00187672) | 0.608671 ± 0.0057467 (W 0.00281435) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.287401 ± 0.000803513 (W 0.0013723) | 0.337399 ± 0.00377177 (W 0.00348481) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.87041 ± 0.0341198 (W 0.0612137) | 16.8199 ± 0.0741005 (W 0.0289181) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.56938 ± 0.038959 (W 0.074823) | 6.88898 ± 0.0361069 (W 0.0163427) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.00318 ± 0.00760379 (W 0.00518644) | 4.72604 ± 0.0137779 (W 0.00504118) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.06875 ± 0.0252817 (W 0.136945) | 14.7763 ± 0.234078 (W 0.0325072) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.183474 ± 0.000996544 (W 0.000679342) | 0.30483 ± 0.000946425 (W 0.00151136) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.372849 ± 0.00187452 (W 0.00117614) | 0.699738 ± 0.0137593 (W 0.00126359) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00219 ± 2e-05 (W 1.30384e-05) | 0.00267 ± 3.56417e-05 (W 1.93442e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0018 ± 5.19615e-05 (W 3.57771e-05) | 0.00172 ± 5.7735e-06 (W 2.34521e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00925 ± 0.000187172 (W 2.85359e-05) | 0.019039 ± 0.000165227 (W 2.68011e-05) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00677 ± 1.47309e-05 (W 4.44545e-05) | 0.006759 ± 1.70392e-05 (W 4.31428e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.016149 ± 0.000555041 (W 3.80697e-05) | 0.030589 ± 0.000369639 (W 0.000704613) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013309 ± 0.000843771 (W 8.2688e-05) | 0.017759 ± 0.000180906 (W 0.000288348) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029089 ± 0.00020502 (W 0.000213588) | 0.058318 ± 0.000306649 (W 0.000656407) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.024539 ± 0.00019218 (W 9.03892e-05) | 0.031209 ± 0.000155242 (W 0.000431856) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.084767 ± 0.00314875 (W 0.000302908) | 0.272881 ± 0.006234 (W 0.0279698) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.105537 ± 4.7085e-05 (W 0.00120955) | 0.181694 ± 0.00368897 (W 0.00946481) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.32186 ± 0.0057768 (W 0.00204067) | 0.889111 ± 0.0107568 (W 0.0689839) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.357608 ± 0.000815408 (W 0.00136508) | 0.732806 ± 0.020451 (W 0.0386913) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00052 ± 0 (W 2.16795e-05) | 0.00047 ± 5.7735e-06 (W 1.30384e-05) | 0.00031 ± 0 (W 2.16795e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.68× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00107 ± 1.73205e-05 (W 1.78885e-05) | 0.00097 ± 5.7735e-06 (W 1.34164e-05) | 0.0006 ± 5.7735e-06 (W 1.94936e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.78× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00181 ± 2.51661e-05 (W 2.38747e-05) | 0.00166 ± 5.7735e-06 (W 1.17558e-05) | 0.00094 ± 1e-05 (W 1.6947e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.93× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00244 ± 2.08167e-05 (W 2.16795e-05) | 0.00227 ± 1.1547e-05 (W 1.64317e-05) | 0.00132 ± 5.7735e-06 (W 2.28035e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.85× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.006429 ± 4.0129e-05 (W 6.13449e-05) | 0.00593 ± 5e-05 (W 5.42421e-05) | 0.00339 ± 1.52753e-05 (W 0.000116705) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.90× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01492 ± 0.000125381 (W 4.57417e-05) | 0.01357 ± 0.000117189 (W 0.000158361) | 0.01072 ± 0.000282902 (W 7.62778e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00492 ± 9.53939e-05 (W 4.63487e-05) | 0.00553 ± 0.000118462 (W 3.64582e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006819 ± 9.70069e-05 (W 7.89639e-05) | 0.005479 ± 6.03352e-05 (W 3.03513e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012799 ± 6.37207e-05 (W 4.67151e-05) | 0.023989 ± 0.000277549 (W 0.000133496) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01858 ± 0.000133717 (W 5.7778e-05) | 0.01781 ± 7.01926e-05 (W 0.000243138) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.027099 ± 7e-05 (W 0.000154337) | 0.056168 ± 0.00100218 (W 0.000413623) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037889 ± 8.544e-05 (W 0.000128016) | 0.038959 ± 0.000357258 (W 0.000626833) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041539 ± 0.000480451 (W 0.000255543) | 0.105867 ± 0.00175054 (W 0.000558182) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062798 ± 0.000327159 (W 0.000327384) | 0.076707 ± 0.00231134 (W 0.000614526) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.153185 ± 9.57096e-05 (W 0.00128182) | 0.706377 ± 0.00699358 (W 0.00686138) | - | 🔵 colmat 4.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.211154 ± 0.00105292 (W 0.00127428) | 0.361968 ± 0.00928732 (W 0.0050205) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.537793 ± 0.00299654 (W 0.00194949) | 3.85709 ± 0.0674875 (W 0.0625661) | - | 🔵 colmat 7.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.774745 ± 0.00386738 (W 0.00224744) | 1.82976 ± 0.0190727 (W 0.0504797) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.012649 ± 4.09512e-05 (W 9.83682e-05) | 0.031109 ± 0.000231805 (W 0.000740047) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02389 ± 0.000715821 (W 0.000128383) | 0.153415 ± 0.00230999 (W 0.00319833) | - | 🔵 colmat 6.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.049259 ± 0.000325781 (W 0.000307724) | 0.3135 ± 0.00223813 (W 0.00434513) | - | 🔵 colmat 6.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.088268 ± 0.000958129 (W 0.000323339) | 0.511944 ± 0.00726507 (W 0.00346974) | - | 🔵 colmat 5.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.357568 ± 0.000373551 (W 0.00122822) | 1.72608 ± 0.0101353 (W 0.0127002) | - | 🔵 colmat 4.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.04492 ± 0.00224636 (W 0.00145262) | 7.90327 ± 0.116014 (W 0.0241124) | - | 🔵 colmat 7.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.286711 ± 0.00150673 (W 0.00150006) | 1.44976 ± 0.0112838 (W 0.0334022) | - | 🔵 colmat 5.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.28785 ± 0.00911524 (W 0.00609066) | 33.4673 ± 0.158295 (W 0.158888) | - | 🔵 colmat 10.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.24384 ± 0.044954 (W 0.0138142) | 4.23558 ± 0.0206034 (W 0.0252377) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.354589 ± 0.00455988 (W 0.00357913) | 0.467785 ± 0.00133809 (W 0.00337667) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01953 ± 0.000224678 (W 9.03897e-05) | 0.037609 ± 0.000679289 (W 0.000477001) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01393 ± 0.000356918 (W 0.000107477) | 0.034099 ± 0.000282902 (W 0.00054978) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.047848 ± 0.000448104 (W 0.000848889) | 0.179045 ± 0.00311681 (W 0.0028949) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.047348 ± 0.00044411 (W 0.000298094) | 0.146396 ± 0.0014361 (W 0.00164894) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.099247 ± 0.000475114 (W 0.00110658) | 0.368538 ± 0.00894973 (W 0.00611722) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.100177 ± 0.000283078 (W 0.000270705) | 0.29744 ± 0.00561363 (W 0.00287476) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.177045 ± 0.0002498 (W 0.0023774) | 0.62475 ± 0.00259819 (W 0.00885117) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.186544 ± 0.00069217 (W 0.00228303) | 0.497094 ± 0.00485842 (W 0.00415312) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.462375 ± 0.00180073 (W 0.00234885) | 1.96286 ± 0.0250245 (W 0.01164) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.64578 ± 0.00103665 (W 0.00297305) | 1.29389 ± 0.0234344 (W 0.00606448) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.49122 ± 0.00759386 (W 0.00294508) | 8.69914 ± 0.159804 (W 0.0273477) | - | 🔵 colmat 5.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.28334 ± 0.000975838 (W 0.00518212) | 4.23998 ± 0.268785 (W 0.126777) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.431107 ± 0.00759 (W 0.0121203) | 1.528 ± 0.0183285 (W 0.0274992) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.450726 ± 0.000911378 (W 0.00171325) | 0.665909 ± 0.00829034 (W 0.0145709) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 5.98659 ± 0.0524935 (W 0.0179007) | 35.4012 ± 0.068799 (W 0.0969076) | - | 🔵 colmat 5.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.15694 ± 0.0294484 (W 0.0174033) | 12.2005 ± 0.162926 (W 0.248744) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.32691 ± 0.0541337 (W 0.00796097) | 4.47171 ± 0.0557171 (W 0.037838) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.64257 ± 0.0412706 (W 0.100548) | 7.89115 ± 0.412567 (W 0.0497257) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.368568 ± 0.00463093 (W 0.00356786) | 0.491435 ± 0.00243237 (W 0.0044554) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.213624 ± 0.000752474 (W 0.00311787) | 0.358899 ± 0.00614967 (W 0.00221803) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032699 ± 0.000235867 (W 0.000104307) | 0.073198 ± 0.000270986 (W 8.65407e-05) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032849 ± 0.000224796 (W 9.8387e-05) | 0.073568 ± 0.000253837 (W 0.000150941) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115236 ± 0.000183058 (W 0.000314686) | 0.263662 ± 0.000658817 (W 0.0011909) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115006 ± 0.000383536 (W 0.000418621) | 0.264752 ± 0.000154791 (W 0.000922904) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.258832 ± 0.00123314 (W 0.00101586) | 0.587821 ± 0.00218858 (W 0.00158468) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.257832 ± 0.00108501 (W 0.00110876) | 0.586551 ± 0.000916093 (W 0.0015939) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.477245 ± 0.000425793 (W 0.00196912) | 0.95297 ± 0.000159478 (W 0.0016817) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.478065 ± 0.000765911 (W 0.00109794) | 0.95282 ± 0.0011308 (W 0.00267764) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.02863 ± 0.00540117 (W 0.0043987) | 4.40405 ± 0.00741449 (W 0.0116488) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.03836 ± 0.00770879 (W 0.00519825) | 4.4065 ± 0.024476 (W 0.00745544) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.14199 ± 0.0285378 (W 0.0113326) | 18.2871 ± 0.264843 (W 0.0128111) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.19524 ± 0.0364984 (W 0.0119512) | 18.4932 ± 0.157238 (W 0.0255868) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.456765 ± 0.00364325 (W 0.00328479) | 0.892702 ± 0.00800564 (W 0.0077704) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.460446 ± 0.00338082 (W 0.00544421) | 0.894722 ± 0.00856269 (W 0.00857047) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.25033 ± 0.0129981 (W 0.0169102) | 14.4084 ± 0.0754237 (W 0.0446979) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.25809 ± 0.0157668 (W 0.00754791) | 14.3414 ± 0.0671324 (W 0.0280981) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.11519 ± 0.00732484 (W 0.00660388) | 12.2156 ± 0.0441142 (W 0.0435058) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.11203 ± 0.0138627 (W 0.00294477) | 12.1752 ± 0.0299497 (W 0.027407) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.422996 ± 0.00106819 (W 0.00177969) | 0.873003 ± 0.00767039 (W 0.00385847) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.421557 ± 0.00097535 (W 0.00176022) | 0.871093 ± 0.00755026 (W 0.00199384) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.082797 ± 0.00126345 (W 0.000325818) | 0.090677 ± 0.000695529 (W 0.00010945) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082578 ± 0.00029023 (W 0.000277435) | 0.091287 ± 0.000653376 (W 0.000629508) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.241803 ± 0.000529774 (W 0.00103687) | 0.363179 ± 0.0025865 (W 0.00153607) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.249423 ± 0.00104504 (W 0.00124256) | 0.361929 ± 0.000439356 (W 0.00179823) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.462446 ± 0.00102696 (W 0.00245762) | 1.03262 ± 0.00152739 (W 0.0035497) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.461986 ± 0.00137714 (W 0.00173292) | 1.03726 ± 0.00199731 (W 0.00335305) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.794535 ± 0.00370935 (W 0.00198392) | 1.28977 ± 0.00287523 (W 0.00619659) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.799024 ± 0.00369009 (W 0.0013943) | 1.30359 ± 0.00732941 (W 0.00718689) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.67374 ± 0.0043703 (W 0.00714843) | 5.60576 ± 0.00979588 (W 0.0137963) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.675 ± 0.00273659 (W 0.00562503) | 5.63313 ± 0.0125052 (W 0.0143714) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 10.6438 ± 0.127707 (W 0.0216188) | 22.4831 ± 0.0456858 (W 0.0250169) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 10.4753 ± 0.0209377 (W 0.0158983) | 22.543 ± 0.0312662 (W 0.0307244) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.600781 ± 0.00140524 (W 0.00111293) | 1.04639 ± 0.00350465 (W 0.00543051) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.605991 ± 0.00156941 (W 0.0035274) | 1.05643 ± 0.0194355 (W 0.00244749) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.48196 ± 0.0483342 (W 0.0146833) | 17.7386 ± 0.752208 (W 0.0524837) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.64952 ± 0.00702142 (W 0.00996129) | 17.7806 ± 0.102037 (W 0.0549501) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 7.37955 ± 0.00482474 (W 0.0116806) | 15.9569 ± 0.00719556 (W 0.0406453) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 7.55404 ± 0.0364868 (W 0.0081995) | 16.0567 ± 0.394175 (W 0.126279) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.561522 ± 0.00123475 (W 0.00172948) | 1.05441 ± 0.0067056 (W 0.0135628) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.565233 ± 0.00820023 (W 0.00174342) | 1.0558 ± 0.017418 (W 0.00497176) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037709 ± 9.29157e-05 (W 0.000139489) | 0.058008 ± 0.000110604 (W 0.000236791) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.037889 ± 0.000245832 (W 0.000181954) | 0.058768 ± 0.000283078 (W 8.27055e-05) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.102177 ± 0.000880852 (W 0.000310749) | 0.217663 ± 0.000741013 (W 0.00148431) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.103177 ± 0.000523673 (W 0.00055533) | 0.220923 ± 0.000132288 (W 0.00102364) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.214323 ± 0.00153027 (W 0.00223504) | 0.510354 ± 0.00317901 (W 0.00344683) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.215233 ± 0.00510632 (W 0.0020807) | 0.511964 ± 6.08276e-05 (W 0.00248082) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.334299 ± 0.000787363 (W 0.00109918) | 1.01286 ± 0.00380653 (W 0.00363225) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.335539 ± 0.000508813 (W 0.00194494) | 1.01461 ± 0.00220123 (W 0.00427407) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.07075 ± 0.00260325 (W 0.00409144) | 2.78106 ± 0.00200452 (W 0.0124364) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.07559 ± 0.00154108 (W 0.00246158) | 2.79438 ± 0.0196361 (W 0.0130891) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.67099 ± 0.00567061 (W 0.00888321) | 9.32561 ± 0.00420378 (W 0.037643) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.685 ± 0.00875193 (W 0.00441483) | 9.25061 ± 0.0334033 (W 0.0332978) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004389 ± 7.16961e-05 (W 8.05624e-05) | 0.00404 ± 1.51767e-05 (W 1.94936e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.004279 ± 1.00167e-05 (W 0.000181742) | 0.00404 ± 5.08953e-05 (W 4.49444e-05) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01042 ± 0.000365267 (W 0.000373975) | 0.017619 ± 0.000522274 (W 0.00119221) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01067 ± 0.000266521 (W 0.000383211) | 0.017289 ± 0.000511752 (W 0.00073776) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01672 ± 9.86577e-05 (W 0.000425506) | 0.02846 ± 0.000296514 (W 0.000662925) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01681 ± 0.00025658 (W 0.000364581) | 0.027409 ± 0.000211866 (W 0.000957307) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.026369 ± 0.000193993 (W 0.000468654) | 0.043419 ± 0.000386808 (W 0.000857789) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.024539 ± 0.000215174 (W 0.000457217) | 0.043209 ± 0.000379329 (W 0.000987369) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.088967 ± 0.00215639 (W 0.00155517) | 0.173525 ± 0.00442327 (W 0.00693276) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.092037 ± 0.00108724 (W 0.00129203) | 0.174554 ± 0.00341577 (W 0.00455349) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.474145 ± 0.00165486 (W 0.00393976) | 0.700527 ± 0.0619933 (W 0.0650426) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.474255 ± 0.000805846 (W 0.00303458) | 0.714968 ± 0.0736997 (W 0.0634951) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.049068 ± 0.000235818 (W 0.00179941) | 0.052269 ± 0.00159301 (W 0.00253643) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.048489 ± 0.00112629 (W 0.00110705) | 0.052128 ± 0.000410163 (W 0.0018058) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 0.944 ± 0.003104 (W 0.00401466) | 1.32723 ± 0.0987931 (W 0.103236) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.94722 ± 0.0028772 (W 0.0036872) | 1.33398 ± 0.106481 (W 0.0908287) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00327 ± 7.17658e-05 (W 5.06952e-05) | 0.00366 ± 1e-05 (W 2.79142e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00431 ± 0 (W 4.08069e-05) | 0.004469 ± 2.0664e-05 (W 3.37224e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01153 ± 9.11062e-05 (W 0.000117142) | 0.014309 ± 3.00056e-05 (W 0.00011124) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013209 ± 0.000110259 (W 0.00011328) | 0.01643 ± 6.70099e-05 (W 0.000207592) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.024069 ± 0.000141846 (W 0.000224217) | 0.035699 ± 0.00026 (W 0.000371793) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026709 ± 9.86577e-05 (W 0.000236749) | 0.038959 ± 0.000167004 (W 0.000382837) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039689 ± 0.000401099 (W 0.000258322) | 0.064358 ± 0.000551483 (W 0.000493325) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.049129 ± 0.000364637 (W 0.00145372) | 0.073518 ± 0.00188472 (W 0.000969127) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.126926 ± 0.000638514 (W 0.000610057) | 0.290601 ± 0.00460598 (W 0.00602904) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.221293 ± 0.00141732 (W 0.00151303) | 0.305881 ± 0.00127996 (W 0.00517) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.455496 ± 0.00141132 (W 0.0026767) | 1.28928 ± 0.056278 (W 0.0687296) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.853143 ± 0.00359323 (W 0.00106177) | 1.29177 ± 0.0110858 (W 0.0682902) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.087117 ± 0.000830251 (W 0.000392772) | 0.157555 ± 0.00102132 (W 0.00223343) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095687 ± 0.000340783 (W 0.000837992) | 0.166415 ± 0.000577105 (W 0.000966271) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.12543 ± 0.00204908 (W 0.00312504) | 2.39074 ± 0.00673974 (W 0.00790753) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.28399 ± 0.00310241 (W 0.0025353) | 2.52711 ± 0.0102787 (W 0.0105921) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.584861 ± 0.0011592 (W 0.00185876) | 1.10354 ± 0.0213602 (W 0.0509767) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.695838 ± 0.00542141 (W 0.0014892) | 1.27164 ± 0.0116284 (W 0.0438359) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.035009 ± 7.2111e-05 (W 0.000367684) | 0.062998 ± 0.000621638 (W 0.00264816) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043369 ± 0.000143493 (W 0.000313683) | 0.071367 ± 0.000658802 (W 0.00144142) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00643 ± 7.76745e-05 (W 2.05475e-05) | 0.00546 ± 9.53939e-05 (W 3.03315e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007269 ± 0.000106068 (W 5.54635e-05) | 0.00643 ± 7.54983e-05 (W 5.3406e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.02418 ± 0.000141599 (W 3.02357e-05) | 0.02368 ± 0.000290035 (W 2.20273e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025869 ± 0.000118731 (W 4.91243e-05) | 0.025909 ± 0.000681493 (W 0.00013561) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.058838 ± 0.00051449 (W 0.000337349) | 0.058638 ± 0.000364966 (W 0.000927238) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061998 ± 0.000480867 (W 0.000338305) | 0.060718 ± 0.000383536 (W 0.000600499) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.138106 ± 0.00151005 (W 0.00090863) | 0.123016 ± 0.000621316 (W 0.000782221) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.140946 ± 0.000386307 (W 0.000655993) | 0.129896 ± 0.00143786 (W 0.0017254) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.552733 ± 0.00945203 (W 0.00241663) | 0.838363 ± 0.00141903 (W 0.00289107) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.618911 ± 0.0167204 (W 0.00386755) | 0.780594 ± 0.00127851 (W 0.00434445) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.85983 ± 0.0162712 (W 0.00521187) | 5.62803 ± 0.00904713 (W 0.0118175) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.15071 ± 0.018322 (W 0.00674387) | 5.40905 ± 0.0114561 (W 0.00814894) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.212373 ± 0.00082662 (W 0.00159039) | 0.31838 ± 0.00150742 (W 0.00222819) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.223253 ± 0.00118811 (W 0.00496256) | 0.302211 ± 0.000875842 (W 0.0034865) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.4332 ± 0.0073726 (W 0.0245732) | 4.73644 ± 0.021299 (W 0.0235614) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.35503 ± 0.0397193 (W 0.0687849) | 4.63253 ± 0.0243918 (W 0.0202019) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.11965 ± 0.00335435 (W 0.0063828) | 10.1788 ± 0.013051 (W 0.0181664) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 3.14964 ± 0.11398 (W 0.004453) | 9.82682 ± 0.0253163 (W 0.023229) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.308511 ± 0.0030472 (W 0.000856065) | 0.561782 ± 0.00936876 (W 0.00732033) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.301261 ± 0.00394022 (W 0.00116242) | 0.550232 ± 0.00957735 (W 0.00377023) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00132 ± 0.000118462 (W 1.67332e-05) | 0.00129 ± 2e-05 (W 1.64317e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00175 ± 1.52753e-05 (W 2.89862e-05) | 0.00166 ± 1.09697e-05 (W 2.30217e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00569 ± 0.000796994 (W 1.28919e-05) | 0.00567 ± 2.08167e-05 (W 1.52381e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00672 ± 5.7735e-06 (W 4.28859e-05) | 0.00663 ± 0.000138564 (W 3.94994e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01107 ± 0.000877572 (W 6.25396e-05) | 0.01484 ± 7.22519e-05 (W 0.000192037) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013199 ± 6.29312e-05 (W 6.90312e-05) | 0.01735 ± 5.50757e-05 (W 0.000291857) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.019919 ± 2.0502e-05 (W 8.45003e-05) | 0.026269 ± 0.000217792 (W 0.000360343) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.02406 ± 5.00033e-05 (W 0.000175354) | 0.030279 ± 0.000230072 (W 0.000419082) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.067718 ± 0.000181475 (W 0.000502239) | 0.140835 ± 0.00469092 (W 0.00249305) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.082057 ± 0.00032872 (W 0.00063043) | 0.156195 ± 0.000302875 (W 0.00769168) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.202974 ± 0.00102051 (W 0.00116529) | 0.458326 ± 0.0322365 (W 0.0457366) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.259102 ± 0.000661539 (W 0.00167613) | 0.509754 ± 0.0186421 (W 0.0336849) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 5.7735e-06 (W 1.78885e-05) | 0.0005 ± 0 (W 1.09545e-05) | 0.0003 ± 1.52753e-05 (W 1.92354e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.90× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00126 ± 1.52753e-05 (W 2.16795e-05) | 0.00113 ± 1.1547e-05 (W 1.67332e-05) | 0.00057 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 2.21× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00191 ± 5.7735e-06 (W 2.70185e-05) | 0.00174 ± 5.7735e-06 (W 1.94936e-05) | 0.00089 ± 1.1547e-05 (W 1.78885e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00294 ± 4.16333e-05 (W 2.70185e-05) | 0.00271 ± 1.73205e-05 (W 1.81659e-05) | 0.00125 ± 1.1547e-05 (W 1.68879e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 2.35× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00767 ± 4.72582e-05 (W 3.53723e-05) | 0.00729 ± 1.52753e-05 (W 3.68416e-05) | 0.00323 ± 5.7735e-06 (W 1.10091e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 2.37× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01791 ± 0.000414585 (W 0.000308426) | 0.01713 ± 7.54343e-05 (W 0.000135238) | 0.010039 ± 0.000220878 (W 8.37986e-05) | · | 🔴 colmat 1.78× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00416 ± 3.60555e-05 (W 2.38747e-05) | 0.00397 ± 2.3094e-05 (W 3.84708e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00526 ± 4.58258e-05 (W 5.61445e-05) | 0.00492 ± 6.08276e-05 (W 4.29209e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012159 ± 0.000200749 (W 7.89449e-05) | 0.0149 ± 7.91854e-05 (W 9.1969e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01397 ± 9.49228e-05 (W 8.55996e-05) | 0.01686 ± 0.000269679 (W 0.000277464) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025289 ± 8.73689e-05 (W 0.000176466) | 0.033359 ± 0.000247588 (W 0.000381077) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027739 ± 2.46374e-05 (W 0.000183929) | 0.037429 ± 0.000155242 (W 0.000554527) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040889 ± 0.000313337 (W 0.000208666) | 0.061188 ± 0.000258134 (W 0.00153469) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045349 ± 0.000428867 (W 0.000409627) | 0.067268 ± 0.0001367 (W 0.00036694) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.121726 ± 0.000439705 (W 0.000878053) | 0.276801 ± 0.00581392 (W 0.00443487) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.221803 ± 0.000765398 (W 0.00184902) | 0.29647 ± 0.00319107 (W 0.0108391) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.435187 ± 0.00148998 (W 0.00264814) | 1.09837 ± 0.0728926 (W 0.0655909) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.842533 ± 0.000560476 (W 0.00911971) | 1.2302 ± 0.0629047 (W 0.0721803) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00571 ± 1.48436e-05 (W 5.0012e-05) | 0.024839 ± 0.00023029 (W 0.000651197) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01864 ± 0.000127986 (W 0.000194505) | 0.119856 ± 0.00122315 (W 0.00151697) | - | 🔵 colmat 6.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042009 ± 0.000352184 (W 0.00024637) | 0.236212 ± 0.00320807 (W 0.0016064) | - | 🔵 colmat 5.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.078477 ± 0.000208663 (W 0.000508714) | 0.361268 ± 0.00687393 (W 0.00264361) | - | 🔵 colmat 4.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.327499 ± 0.000216865 (W 0.00131567) | 0.94278 ± 0.00933022 (W 0.00411379) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 0.93482 ± 0.00682825 (W 0.00203639) | 2.66516 ± 0.0196952 (W 0.0176279) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.241313 ± 0.000762911 (W 0.00111681) | 0.553772 ± 0.00340938 (W 0.00243086) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 2.9481 ± 0.00433491 (W 0.00376732) | 7.48034 ± 0.0496822 (W 0.0262264) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.19495 ± 0.0029743 (W 0.00153481) | 2.18039 ± 0.0331492 (W 0.0321983) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.082888 ± 0.000271754 (W 0.00018606) | 0.179915 ± 0.00258096 (W 0.00306849) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01124 ± 6.86319e-05 (W 0.000131963) | 0.030909 ± 0.000280416 (W 0.000655683) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01274 ± 0.000270463 (W 0.000197677) | 0.032729 ± 0.000175024 (W 0.000480344) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.039958 ± 0.000277417 (W 7.96442e-05) | 0.140676 ± 0.00334836 (W 0.00151541) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.043089 ± 0.000399074 (W 0.00015482) | 0.146215 ± 0.00373006 (W 0.00187417) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.085227 ± 0.000212211 (W 0.000250014) | 0.282221 ± 0.00713197 (W 0.0021031) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.090177 ± 0.000242143 (W 0.000324073) | 0.295941 ± 0.00592408 (W 0.00242612) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.145826 ± 0.000304024 (W 0.000413156) | 0.473955 ± 0.00227532 (W 0.00263066) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.171245 ± 0.0017365 (W 0.00129684) | 0.492674 ± 0.00230201 (W 0.0027229) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.423767 ± 0.0023334 (W 0.00225232) | 1.17899 ± 0.0101192 (W 0.00399159) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.575902 ± 0.00397287 (W 0.0026126) | 1.22215 ± 0.00430763 (W 0.0110156) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.35548 ± 0.00388284 (W 0.00359946) | 3.4492 ± 0.0359496 (W 0.0164139) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 1.99938 ± 0.0061058 (W 0.00480789) | 3.60291 ± 0.128928 (W 0.0157816) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.286531 ± 0.000325115 (W 0.00149215) | 0.60875 ± 0.00712334 (W 0.00346086) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.379759 ± 0.000733499 (W 0.00217379) | 0.62515 ± 0.00441655 (W 0.012753) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 4.4551 ± 0.0452957 (W 0.00951292) | 9.66714 ± 0.0464113 (W 0.0309155) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 6.04629 ± 0.0158571 (W 0.00894196) | 10.1112 ± 0.217895 (W 0.388559) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.28575 ± 0.00279123 (W 0.00542148) | 2.4114 ± 0.0174319 (W 0.0329461) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 1.44788 ± 0.00748122 (W 0.00393696) | 2.58014 ± 0.0216285 (W 0.0448953) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.093587 ± 0.000261024 (W 0.000237592) | 0.205474 ± 0.00259009 (W 0.00249912) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.144646 ± 0.000242776 (W 0.00260192) | 0.222363 ± 0.00334428 (W 0.00292539) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033279 ± 8.7178e-05 (W 8.55231e-05) | 0.072878 ± 0.000385876 (W 0.000520835) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033759 ± 0.000177455 (W 0.000120955) | 0.072598 ± 0.000445309 (W 0.000163515) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.116687 ± 0.000753897 (W 0.000238783) | 0.265542 ± 0.00086068 (W 0.0010622) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.117256 ± 0.000504777 (W 0.000307121) | 0.266012 ± 0.00117461 (W 0.00114235) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.261191 ± 0.000240056 (W 0.0010417) | 0.574042 ± 0.0015245 (W 0.00140573) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.261362 ± 0.00148156 (W 0.000609051) | 0.574252 ± 0.000631295 (W 0.00116939) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.472295 ± 0.00107946 (W 0.00224314) | 0.93031 ± 0.00124443 (W 0.00323035) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.471785 ± 0.00250814 (W 0.00129083) | 0.933211 ± 0.00357834 (W 0.00319311) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.95986 ± 0.00498704 (W 0.0058559) | 4.29873 ± 0.00511649 (W 0.00677009) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.95694 ± 0.00471461 (W 0.00320104) | 4.29916 ± 0.00405179 (W 0.00801383) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.60459 ± 0.00918218 (W 0.0183274) | 17.7438 ± 0.0307291 (W 0.0178828) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.6163 ± 0.00714422 (W 0.0110195) | 17.7333 ± 0.058037 (W 0.0836888) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.424226 ± 0.000914662 (W 0.0014429) | 0.859703 ± 0.00324187 (W 0.0105574) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.425037 ± 0.00131958 (W 0.00158791) | 0.867243 ± 0.00663087 (W 0.00362076) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.05138 ± 0.0045105 (W 0.00364706) | 12.1925 ± 0.0241578 (W 0.0485108) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.06214 ± 0.00451403 (W 0.00580529) | 12.2466 ± 0.109476 (W 0.0745513) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.15529 ± 0.00564992 (W 0.00728009) | 14.4354 ± 0.586312 (W 0.0394447) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.17435 ± 0.000623878 (W 0.0123607) | 14.3839 ± 0.0718474 (W 0.0714334) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.456706 ± 0.00287061 (W 0.00380454) | 0.895842 ± 0.00935202 (W 0.00265315) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.460236 ± 0.000944368 (W 0.00247687) | 0.893962 ± 0.00867404 (W 0.00362004) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085578 ± 0.000702667 (W 0.000274939) | 0.096576 ± 0.000292763 (W 0.000200699) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.086297 ± 0.00359984 (W 0.000455113) | 0.097687 ± 0.000225906 (W 0.000831655) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.238862 ± 0.00041138 (W 0.00119178) | 0.363948 ± 0.0010473 (W 0.00269786) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.246952 ± 0.000402782 (W 0.00133767) | 0.362888 ± 0.000436357 (W 0.0019359) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.466455 ± 0.00143042 (W 0.00134743) | 1.03007 ± 0.00108581 (W 0.00320208) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.467865 ± 0.000727748 (W 0.00200038) | 1.03428 ± 0.00162213 (W 0.00229753) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.791515 ± 0.000685638 (W 0.00176273) | 1.29732 ± 0.00356439 (W 0.00734217) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.788585 ± 0.00154971 (W 0.00227641) | 1.30017 ± 0.00179591 (W 0.00652493) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.60984 ± 0.00659943 (W 0.00630823) | 5.60531 ± 0.012092 (W 0.0169743) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.6101 ± 0.00401777 (W 0.00370554) | 5.63341 ± 0.0161023 (W 0.0190404) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 9.82661 ± 0.0132439 (W 0.0214366) | 21.9297 ± 0.0368454 (W 0.0348808) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 9.82524 ± 0.0220646 (W 0.0116023) | 22.0189 ± 0.0615326 (W 0.0722678) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.565673 ± 0.000953193 (W 0.00217523) | 1.05493 ± 0.0124659 (W 0.0123694) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.572152 ± 0.00284771 (W 0.00189499) | 1.05419 ± 0.00902197 (W 0.0110132) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 7.37061 ± 0.0368832 (W 0.0141587) | 15.9931 ± 0.120812 (W 0.044415) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 7.58878 ± 0.0217679 (W 0.0180498) | 15.9912 ± 0.168989 (W 0.0628305) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.41466 ± 0.061692 (W 0.00936736) | 17.7048 ± 0.0843717 (W 0.0935177) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.62316 ± 0.0160013 (W 0.013415) | 17.7822 ± 0.0748543 (W 0.0699431) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.601122 ± 0.00207179 (W 0.00685385) | 1.05175 ± 0.0157319 (W 0.00622789) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.600631 ± 0.00506852 (W 0.00297463) | 1.05663 ± 0.0115333 (W 0.0076904) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037618 ± 0.000407579 (W 0.000194526) | 0.058028 ± 0.000577264 (W 0.00107623) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038138 ± 0.000126623 (W 0.000188179) | 0.058609 ± 0.000262222 (W 0.000105736) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.102377 ± 0.000211266 (W 0.000431277) | 0.217963 ± 0.000973362 (W 0.0005753) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.104707 ± 0.00135426 (W 0.000440934) | 0.219423 ± 0.000561629 (W 0.00106665) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.211453 ± 0.00139528 (W 0.00144615) | 0.509714 ± 0.00240284 (W 0.00210184) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.223463 ± 0.00643932 (W 0.00260148) | 0.512053 ± 0.00234369 (W 0.00110133) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.33538 ± 0.00247262 (W 0.0019209) | 1.00773 ± 0.0030339 (W 0.0037669) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.33699 ± 0.000613455 (W 0.00133524) | 1.01368 ± 0.00313957 (W 0.00634459) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.04808 ± 0.00319848 (W 0.00279686) | 2.77328 ± 0.0093449 (W 0.014449) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.04901 ± 0.00260703 (W 0.00174961) | 2.78654 ± 0.00751118 (W 0.019452) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.54856 ± 0.00627967 (W 0.0107702) | 9.1225 ± 0.0100459 (W 0.0238802) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.58246 ± 0.0141959 (W 0.00509447) | 9.0395 ± 0.064783 (W 0.0255141) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00433 ± 6.7159e-05 (W 7.7982e-05) | 0.00444 ± 5.2915e-05 (W 5.50454e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.004189 ± 9.17624e-05 (W 0.000104519) | 0.00446 ± 3.60555e-05 (W 2.10523e-05) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00869 ± 3.05505e-05 (W 9.29204e-05) | 0.017489 ± 0.000145029 (W 0.00152637) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00862 ± 0.000177858 (W 0.000132379) | 0.016759 ± 0.000277909 (W 0.000741095) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.014109 ± 5.25389e-05 (W 0.000189982) | 0.026189 ± 0.000635531 (W 0.000955997) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.014029 ± 0.00026292 (W 0.000239207) | 0.025789 ± 0.000460326 (W 0.00058338) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.023179 ± 0.000328649 (W 0.000450407) | 0.043539 ± 0.000446576 (W 0.000579237) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.022819 ± 0.000641665 (W 0.000453674) | 0.044119 ± 0.000265016 (W 0.00147094) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.093077 ± 0.00119202 (W 0.00147881) | 0.182574 ± 0.00172988 (W 0.00394304) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.092367 ± 0.000320468 (W 0.00157692) | 0.182764 ± 0.00245895 (W 0.00707041) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.498044 ± 0.00362619 (W 0.00224165) | 0.690838 ± 0.0143862 (W 0.0566223) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.500174 ± 0.000954376 (W 0.00293088) | 0.696428 ± 0.057829 (W 0.0494295) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.039899 ± 0.000380395 (W 0.000736101) | 0.062488 ± 0.000692917 (W 0.000917644) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.040578 ± 0.000155597 (W 0.000420293) | 0.060868 ± 0.000118462 (W 0.000847496) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 0.9408 ± 0.00611206 (W 0.00189479) | 1.58732 ± 0.00514572 (W 0.133408) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.934251 ± 0.0043465 (W 0.0016978) | 1.59271 ± 0.00269995 (W 0.125177) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006989 ± 4.17971e-05 (W 4.35339e-05) | 0.00659 ± 5.7735e-06 (W 2.98027e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00847 ± 1.73205e-05 (W 6.80022e-05) | 0.00623 ± 4.16333e-05 (W 4.91935e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02868 ± 0.000379329 (W 0.000520269) | 0.030959 ± 0.000242143 (W 0.000482784) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029419 ± 0.00243311 (W 0.000165922) | 0.025269 ± 5.55608e-05 (W 0.000250298) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.060728 ± 0.000299388 (W 0.000579198) | 0.073358 ± 0.000292775 (W 0.000632188) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.059888 ± 0.000361432 (W 0.000273222) | 0.061958 ± 0.000605337 (W 0.000663415) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.099107 ± 0.000430117 (W 0.0010792) | 0.196883 ± 0.0010661 (W 0.000948488) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099606 ± 0.000770641 (W 0.000678439) | 0.115156 ± 0.000763001 (W 0.00196097) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.3008 ± 0.000705989 (W 0.00155552) | 1.54578 ± 0.0168613 (W 0.0264963) | - | 🔵 colmat 5.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.536143 ± 0.00159536 (W 0.00215901) | 0.559163 ± 0.0139399 (W 0.00423271) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.13105 ± 0.00849292 (W 0.00283463) | 8.43587 ± 0.175346 (W 0.141995) | - | 🔵 colmat 7.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.1424 ± 0.00280128 (W 0.00632238) | 3.85946 ± 0.0238759 (W 0.0438566) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.267282 ± 0.00128099 (W 0.00111588) | 0.627301 ± 0.0038918 (W 0.00631157) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.30946 ± 0.00133717 (W 0.00142102) | 0.31259 ± 0.0059601 (W 0.00145646) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.96585 ± 0.0102494 (W 0.00502801) | 21.3197 ± 0.0258757 (W 0.0700659) | - | 🔵 colmat 5.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.54065 ± 0.0855223 (W 0.0946278) | 8.39055 ± 0.0222776 (W 0.0350983) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.56266 ± 0.00347247 (W 0.00608114) | 21.5527 ± 0.311485 (W 3.47102) | - | 🔵 colmat 13.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 4.37662 ± 0.0121184 (W 0.0172519) | 7.83785 ± 2.4104 (W 0.4346) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.087067 ± 0.000461844 (W 0.000625743) | 0.692738 ± 0.0051463 (W 0.11161) | - | 🔵 colmat 7.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.155105 ± 8.75233e-05 (W 0.000718428) | 0.245463 ± 0.0148615 (W 0.00152327) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00827 ± 0.000165862 (W 2.37529e-05) | 0.007249 ± 6.40859e-05 (W 2.1429e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01097 ± 0.000126361 (W 6.93924e-05) | 0.00821 ± 0.000100167 (W 3.44413e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037169 ± 0.000329697 (W 0.000764452) | 0.035509 ± 1.52753e-05 (W 5.78896e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045678 ± 0.000182008 (W 0.000204854) | 0.037889 ± 0.000224522 (W 9.80775e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.115266 ± 0.000145717 (W 0.00110699) | 0.101876 ± 0.000249754 (W 0.000156825) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.140206 ± 0.00192001 (W 0.00156516) | 0.109007 ± 0.000449926 (W 0.00152654) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.207213 ± 0.0157746 (W 0.0012295) | 0.238862 ± 0.00147859 (W 0.000905391) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.230983 ± 0.0015388 (W 0.00124665) | 0.253672 ± 0.000901628 (W 0.00150275) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.802875 ± 0.00803604 (W 0.00216834) | 2.28943 ± 0.00539993 (W 0.00591729) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.0086 ± 0.00257318 (W 0.00177574) | 2.17065 ± 0.00981784 (W 0.00720291) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.83954 ± 0.0094945 (W 0.00921543) | 12.1349 ± 0.0574634 (W 0.0151501) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.75257 ± 0.0210783 (W 0.00804011) | 12.2932 ± 0.0216328 (W 0.0121625) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.374539 ± 0.00118201 (W 0.00143383) | 0.896132 ± 0.00481348 (W 0.00406457) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.418036 ± 0.000848623 (W 0.00230351) | 0.671059 ± 0.00370829 (W 0.0052574) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.82449 ± 0.0164139 (W 0.015343) | 27.9223 ± 0.148691 (W 0.0502393) | - | 🔵 colmat 4.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.18212 ± 0.0238702 (W 0.0579541) | 11.8981 ± 0.00990512 (W 0.0303694) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.31923 ± 0.0108293 (W 0.00717684) | 7.60645 ± 0.0958049 (W 0.0128968) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.24871 ± 0.0372524 (W 0.197963) | 25.2603 ± 2.05055 (W 0.0210138) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.251522 ± 0.000498558 (W 0.00163867) | 0.574122 ± 0.000811316 (W 0.00180968) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.398418 ± 0.00388575 (W 0.00229632) | 0.96047 ± 0.0113147 (W 0.00417293) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0085 ± 9.50438e-06 (W 3.02043e-05) | 0.00601 ± 3.15753e-05 (W 1.17132e-05) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0081 ± 4.16333e-05 (W 2.2698e-05) | 0.00808 ± 6.76782e-05 (W 4.04623e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046959 ± 4.07063e-05 (W 0.000124231) | 0.046319 ± 0.000205013 (W 9.8419e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044588 ± 0.000129114 (W 0.000838383) | 0.044519 ± 9.9985e-05 (W 0.000129024) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070398 ± 0.000335012 (W 0.0001947) | 0.072077 ± 0.000302187 (W 0.000300859) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068338 ± 7.81025e-05 (W 0.000211661) | 0.072277 ± 0.000243064 (W 0.000766097) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122246 ± 0.000494874 (W 0.000363261) | 0.131846 ± 0.001265 (W 0.000960004) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121406 ± 0.000385357 (W 0.000405193) | 0.128566 ± 0.000427707 (W 0.00070828) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.356459 ± 0.00103058 (W 0.00116472) | 0.63725 ± 0.00164999 (W 0.0155125) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.342539 ± 0.000341223 (W 0.0009987) | 0.423006 ± 0.0152789 (W 0.0150903) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.96501 ± 0.00125636 (W 0.00246629) | 1.80861 ± 0.0640292 (W 0.099628) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.985369 ± 0.00898727 (W 0.00211635) | 1.87239 ± 0.0187829 (W 0.0201329) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00076 ± 5.7735e-06 (W 2.01047e-05) | 0.00065 ± 0 (W 1.51658e-05) | 0.00068 ± 0 (W 1.73205e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00172 ± 1e-05 (W 1.51658e-05) | 0.00146 ± 1.1547e-05 (W 1.41421e-05) | 0.00151 ± 6.08276e-06 (W 2.17761e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00294 ± 1e-05 (W 1.93442e-05) | 0.00258 ± 3.60555e-05 (W 1.81659e-05) | 0.00254 ± 6.08276e-06 (W 1.09545e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00421 ± 3.05014e-05 (W 2.07894e-05) | 0.00371 ± 3.4641e-05 (W 1.94936e-05) | 0.00382 ± 5.7735e-07 (W 1.30384e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01064 ± 6.4291e-05 (W 5.22044e-05) | 0.00997 ± 2.08167e-05 (W 0.000152494) | 0.01118 ± 6.08276e-06 (W 3.05008e-05) | 🔴 colmat 1.07× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.025649 ± 0.000321299 (W 0.000135241) | 0.024019 ± 0.000170098 (W 0.000249163) | 0.037258 ± 0.000235903 (W 0.000128554) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00763 ± 3.56417e-05 (W 8.09395e-05) | 0.00719 ± 7.84241e-05 (W 5.26897e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0096 ± 5.03322e-05 (W 8.08783e-05) | 0.00714 ± 1.48436e-05 (W 2.55186e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026369 ± 0.000136504 (W 0.000363781) | 0.031019 ± 0.000172434 (W 0.000449856) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030449 ± 0.000100664 (W 0.00012548) | 0.026089 ± 0.000240069 (W 0.000126681) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053068 ± 0.00010982 (W 0.000554448) | 0.070358 ± 0.000365559 (W 0.00124869) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068098 ± 0.00134833 (W 0.00169953) | 0.061308 ± 0.000158219 (W 0.00157422) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.077068 ± 0.000271478 (W 0.000237692) | 0.157265 ± 0.00146029 (W 0.00190302) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.101207 ± 0.000978724 (W 0.000766333) | 0.115257 ± 0.00060136 (W 0.000624432) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.292261 ± 0.00536025 (W 0.00111943) | 1.13278 ± 0.00411415 (W 0.0179164) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.359298 ± 0.00508965 (W 0.00102592) | 0.520784 ± 0.0116252 (W 0.0154485) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.04783 ± 0.00894253 (W 0.00146584) | 6.35658 ± 0.0762396 (W 0.0408005) | - | 🔵 colmat 6.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.38653 ± 0.0148651 (W 0.00250728) | 3.67946 ± 0.0252841 (W 0.0270429) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.020349 ± 0.00023 (W 8.0581e-05) | 0.038228 ± 0.000729288 (W 0.00032268) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.046708 ± 0.000703342 (W 0.000207259) | 0.182015 ± 0.00135879 (W 0.00369194) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.132846 ± 0.000634061 (W 0.000370223) | 0.362659 ± 0.00564785 (W 0.00617489) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.199964 ± 0.000846424 (W 0.0014509) | 0.563292 ± 0.00422356 (W 0.00908441) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.594471 ± 0.0013482 (W 0.00334624) | 2.1868 ± 0.0118157 (W 0.0118043) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.80422 ± 0.00273656 (W 0.00324696) | 11.8803 ± 0.348347 (W 0.0459828) | - | 🔵 colmat 6.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.458596 ± 0.000508082 (W 0.00124825) | 2.07893 ± 0.0812453 (W 0.115155) | - | 🔵 colmat 4.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 6.78397 ± 0.0122344 (W 0.0146562) | 45.8048 ± 0.494361 (W 0.188794) | - | 🔵 colmat 6.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.15079 ± 0.0872131 (W 0.0215145) | 6.44873 ± 0.072889 (W 0.111968) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.364018 ± 0.000950235 (W 0.00363802) | 0.481265 ± 0.00149938 (W 0.00947172) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034549 ± 0.000141067 (W 0.000143154) | 0.052138 ± 0.000587055 (W 0.00111338) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024439 ± 0.000210792 (W 9.9223e-05) | 0.047379 ± 0.000498468 (W 0.000454239) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.083798 ± 0.00102538 (W 0.00060192) | 0.229082 ± 0.00272316 (W 0.00374012) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.082478 ± 0.000594088 (W 0.000274864) | 0.183385 ± 0.00197198 (W 0.00189394) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.200103 ± 0.000660596 (W 0.000989852) | 0.436806 ± 0.00493411 (W 0.00526946) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.225133 ± 0.000764221 (W 0.00208134) | 0.378848 ± 0.00544283 (W 0.00259756) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.30969 ± 0.000744849 (W 0.00238709) | 0.690659 ± 0.0091866 (W 0.00692682) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.374298 ± 0.00118235 (W 0.00249839) | 0.591451 ± 0.00480179 (W 0.00339878) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.792275 ± 0.00135471 (W 0.00178256) | 2.561 ± 0.0225537 (W 0.0116964) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.17605 ± 0.00459548 (W 0.00334824) | 1.74409 ± 0.0647908 (W 0.0813844) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 3.12671 ± 0.0168834 (W 0.00350771) | 13.806 ± 0.470906 (W 0.0529229) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 4.3788 ± 0.00742386 (W 0.00918214) | 7.82486 ± 0.615195 (W 0.141074) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.588501 ± 0.000729587 (W 0.00241483) | 2.14973 ± 0.0316525 (W 0.109194) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.791515 ± 0.00299126 (W 0.00303478) | 1.03378 ± 0.0358074 (W 0.0285184) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 11.93 ± 0.0278432 (W 0.0178446) | 52.7195 ± 0.119383 (W 0.263921) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 15.7748 ± 0.156539 (W 0.0308206) | 25.3301 ± 1.08609 (W 1.93146) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.40321 ± 0.138758 (W 0.0197669) | 6.81754 ± 0.0758811 (W 0.125341) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 6.25792 ± 0.0558028 (W 0.173603) | 10.5562 ± 3.30064 (W 0.0969723) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.387138 ± 0.000398937 (W 0.00302942) | 0.497614 ± 0.00487244 (W 0.00398113) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.272481 ± 0.00331427 (W 0.00121906) | 0.484965 ± 0.0156599 (W 0.00535662) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039519 ± 0.000393743 (W 0.000118099) | 0.078458 ± 0.000135277 (W 8.60366e-05) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039898 ± 0.000416053 (W 8.40494e-05) | 0.078367 ± 0.000260615 (W 0.000754148) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.151155 ± 0.00126383 (W 0.000720599) | 0.297391 ± 0.00053494 (W 0.00102511) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.150855 ± 0.00117623 (W 0.000408402) | 0.297901 ± 0.000193753 (W 0.000684859) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.365658 ± 0.00331589 (W 0.00132415) | 0.689908 ± 0.000560268 (W 0.00115374) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.366068 ± 0.00183538 (W 0.00132024) | 0.686898 ± 0.00250133 (W 0.00128841) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.705458 ± 0.00500931 (W 0.00368859) | 1.205 ± 0.00171471 (W 0.00334093) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.700398 ± 0.00200526 (W 0.00229552) | 1.20962 ± 0.00327143 (W 0.00460548) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.89024 ± 0.00714525 (W 0.0568654) | 6.39521 ± 0.00296589 (W 0.00676874) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.89671 ± 0.00824519 (W 0.0217181) | 6.40161 ± 0.0051821 (W 0.00862928) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.3281 ± 0.652107 (W 0.155215) | 27.6639 ± 1.20068 (W 0.0232592) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 14.3364 ± 0.786662 (W 0.171189) | 27.6406 ± 0.0573091 (W 0.0342283) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.676898 ± 0.00238937 (W 0.00341417) | 1.20778 ± 0.0101425 (W 0.00463889) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.678858 ± 0.0031228 (W 0.00517708) | 1.21345 ± 0.0139104 (W 0.00427265) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.4345 ± 0.039581 (W 0.106901) | 24.758 ± 0.0335875 (W 0.099029) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.4859 ± 0.106449 (W 0.0996885) | 24.816 ± 0.0422182 (W 0.0429508) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.4857 ± 0.0296628 (W 0.0595249) | 20.7032 ± 0.029284 (W 0.0637756) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.5117 ± 0.0843357 (W 0.10872) | 20.7311 ± 0.0364289 (W 0.0572619) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.63895 ± 0.00106359 (W 0.00147354) | 1.14527 ± 0.002975 (W 0.00744091) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.63909 ± 0.00126201 (W 0.00165134) | 1.14574 ± 0.00307827 (W 0.0046897) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100577 ± 0.000200301 (W 0.000154919) | 0.112167 ± 0.00117608 (W 0.000855757) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102047 ± 0.000643739 (W 0.000144393) | 0.112756 ± 4.39356e-05 (W 0.00108106) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.30359 ± 0.00127999 (W 0.00151883) | 0.419107 ± 0.00259744 (W 0.00151723) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.30437 ± 0.00151131 (W 0.00193808) | 0.420647 ± 0.000770487 (W 0.00142505) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.618901 ± 0.00148655 (W 0.00164805) | 1.1962 ± 0.00239237 (W 0.00268915) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.621751 ± 0.000200067 (W 0.00188721) | 1.19561 ± 0.000979405 (W 0.00237468) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.09152 ± 0.00154905 (W 0.00456877) | 1.60369 ± 0.00162473 (W 0.00310104) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.09723 ± 0.00720902 (W 0.00396527) | 1.61263 ± 0.00621698 (W 0.00233046) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.93654 ± 0.0565702 (W 0.0350774) | 8.06577 ± 0.00703577 (W 0.0176314) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.93702 ± 0.0274952 (W 0.0577607) | 8.11149 ± 0.0105411 (W 0.0175697) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.3455 ± 0.0831932 (W 0.117381) | 34.2921 ± 0.0247455 (W 0.0573333) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 18.6354 ± 0.756319 (W 0.159571) | 34.7753 ± 0.743719 (W 0.0908032) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.894742 ± 0.00161703 (W 0.00311773) | 1.47592 ± 0.0078018 (W 0.00343838) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.906422 ± 0.00203325 (W 0.00488811) | 1.48274 ± 0.00531961 (W 0.00752418) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 19.1642 ± 0.0602119 (W 0.0555609) | 32.825 ± 0.112622 (W 0.10846) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 19.2714 ± 0.0707105 (W 0.0665752) | 33.2529 ± 0.944754 (W 0.833124) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.2982 ± 0.0792994 (W 0.112369) | 28.9875 ± 0.158824 (W 0.13134) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.4665 ± 0.0725321 (W 0.0895414) | 29.0424 ± 0.10675 (W 0.128098) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.867692 ± 0.000546105 (W 0.0020055) | 1.47042 ± 0.00651304 (W 0.00366128) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.875703 ± 0.000561456 (W 0.00294136) | 1.47506 ± 0.0127355 (W 0.0026574) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047919 ± 0.000384097 (W 0.000158636) | 0.068698 ± 0.000335311 (W 9.31139e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.048059 ± 0.000389744 (W 0.000163864) | 0.069028 ± 0.000410528 (W 0.000110748) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.135706 ± 0.000442267 (W 0.000536508) | 0.256192 ± 0.000710422 (W 0.00100902) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.136255 ± 0.000300633 (W 0.00025641) | 0.258312 ± 0.000209523 (W 0.00121397) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.287961 ± 0.000261534 (W 0.00175499) | 0.578711 ± 0.00200849 (W 0.00213623) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.288891 ± 0.000926409 (W 0.00181392) | 0.580842 ± 0.00199986 (W 0.00156248) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.474055 ± 7.02377e-05 (W 0.00192735) | 1.17122 ± 0.000632211 (W 0.00735829) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.477155 ± 0.00192835 (W 0.0025136) | 1.17494 ± 0.00187663 (W 0.00221883) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.56521 ± 0.0116272 (W 0.00322662) | 4.12858 ± 0.00681723 (W 0.0173728) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.57112 ± 0.00543234 (W 0.00211783) | 4.13564 ± 0.00457379 (W 0.0690454) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.02117 ± 0.0100299 (W 0.0146918) | 15.2552 ± 0.0816397 (W 0.0390233) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.04571 ± 0.00954564 (W 0.00689316) | 14.7266 ± 0.0808017 (W 0.0369448) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0068 ± 8.14453e-05 (W 0.000171843) | 0.009259 ± 1e-05 (W 8.01704e-05) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00695 ± 0.000155349 (W 0.000188407) | 0.00932 ± 2.58908e-05 (W 6.54217e-05) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01557 ± 5.55608e-05 (W 0.000258668) | 0.022459 ± 0.000277128 (W 0.000505964) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.015389 ± 0.000205208 (W 0.000182248) | 0.022369 ± 0.000195986 (W 0.000336125) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.032859 ± 0.000257164 (W 0.000545344) | 0.054178 ± 0.000378453 (W 0.000738069) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.031689 ± 6.08276e-05 (W 0.000229935) | 0.053538 ± 0.000626304 (W 0.000892765) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.057468 ± 0.000400658 (W 0.000657841) | 0.085077 ± 0.000704718 (W 0.00101971) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.057788 ± 0.000244199 (W 0.000486361) | 0.085157 ± 0.000245561 (W 0.000829924) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.227133 ± 0.00204062 (W 0.00235765) | 0.33854 ± 0.00922829 (W 0.0086227) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.232503 ± 0.00139658 (W 0.00254159) | 0.33228 ± 0.0120124 (W 0.0128303) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.49899 ± 0.00403446 (W 0.00390097) | 1.99813 ± 0.043586 (W 0.245501) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.50359 ± 0.0033806 (W 0.00307413) | 1.94063 ± 0.261017 (W 0.207416) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.097537 ± 0.0015969 (W 0.00199351) | 0.118086 ± 0.000415812 (W 0.0052157) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.098457 ± 0.00152179 (W 0.00167405) | 0.109607 ± 0.000430895 (W 0.00419366) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.47202 ± 0.042046 (W 0.0160378) | 4.44335 ± 0.0176241 (W 0.471853) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.47056 ± 0.0248602 (W 0.0141267) | 4.43767 ± 0.53939 (W 0.512572) | - | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006 ± 1.12694e-05 (W 3.77121e-05) | 0.00527 ± 6.50641e-05 (W 2.72617e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.007079 ± 3.80832e-05 (W 5.18006e-05) | 0.006129 ± 2.13776e-05 (W 3.70972e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021399 ± 0.000136137 (W 0.000117266) | 0.021429 ± 0.000100167 (W 0.000498278) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023919 ± 5.74195e-05 (W 0.000207729) | 0.024709 ± 9.11062e-05 (W 0.00020459) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.043259 ± 0.000388429 (W 0.000209326) | 0.050108 ± 0.000390628 (W 0.000222446) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048348 ± 0.000117347 (W 0.000178396) | 0.060638 ± 0.00032187 (W 0.00131935) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073697 ± 0.000175586 (W 0.000281185) | 0.091458 ± 0.000403894 (W 0.00118514) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.080647 ± 0.000677272 (W 0.000471573) | 0.101707 ± 0.000317962 (W 0.00170195) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.264642 ± 0.000566922 (W 0.00111349) | 0.440367 ± 0.014562 (W 0.0153792) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.457716 ± 0.00303643 (W 0.00324375) | 0.476835 ± 0.0161967 (W 0.0165814) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.01035 ± 0.000548462 (W 0.00256232) | 1.78639 ± 0.0113257 (W 0.0238408) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.80972 ± 0.0243504 (W 0.00409533) | 1.86765 ± 0.0136404 (W 0.0327569) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.218663 ± 0.000493997 (W 0.000616246) | 0.240042 ± 0.000343123 (W 0.00120858) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.237392 ± 0.00104518 (W 0.0011822) | 0.257552 ± 0.000684203 (W 0.00174954) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.47102 ± 0.00220944 (W 0.00438283) | 4.03337 ± 0.00213996 (W 0.00715632) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.76498 ± 0.00434508 (W 0.00677692) | 4.3182 ± 0.0118413 (W 0.00930001) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.46962 ± 0.00176658 (W 0.00710377) | 2.00695 ± 0.0442546 (W 0.0638374) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.73303 ± 0.00535969 (W 0.00486066) | 2.26061 ± 0.0127568 (W 0.0846557) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.061149 ± 0.000580715 (W 0.00022753) | 0.096877 ± 0.000329242 (W 0.00146283) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.077357 ± 0.000478383 (W 0.000249107) | 0.114657 ± 0.000703612 (W 0.00218247) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00829 ± 0.000162666 (W 2.47022e-05) | 0.00725 ± 6e-05 (W 2.81816e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00941 ± 0.000173811 (W 5.10225e-05) | 0.00804 ± 4.04145e-05 (W 3.58929e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.038048 ± 0.000295669 (W 6.53238e-05) | 0.035519 ± 0.0001861 (W 4.3763e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040569 ± 6.65833e-05 (W 0.00011704) | 0.037049 ± 0.000242502 (W 0.000733312) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.119116 ± 0.00076173 (W 0.000234824) | 0.101727 ± 0.000317228 (W 6.7618e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.129026 ± 0.000781198 (W 0.00146532) | 0.108057 ± 0.00037099 (W 0.00151066) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.210073 ± 0.00465174 (W 0.00137069) | 0.237532 ± 0.00105237 (W 0.001724) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.213633 ± 0.000665928 (W 0.0014401) | 0.236892 ± 0.000518167 (W 0.00119482) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.762796 ± 0.00635154 (W 0.00176159) | 2.1093 ± 0.00350047 (W 0.00824898) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.928991 ± 0.002261 (W 0.00214348) | 2.06844 ± 0.00652006 (W 0.00347014) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.75032 ± 0.0207856 (W 0.00942359) | 10.668 ± 0.0731182 (W 0.0172518) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.44861 ± 0.0166093 (W 0.00964966) | 10.279 ± 0.130409 (W 0.021263) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.316111 ± 0.000578446 (W 0.00146397) | 0.608861 ± 0.000380614 (W 0.0015542) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.33578 ± 0.00152952 (W 0.00212933) | 0.612241 ± 0.000807372 (W 0.00227073) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.35611 ± 0.0117923 (W 0.00615622) | 7.83523 ± 0.00873977 (W 0.0115574) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.53271 ± 0.0141118 (W 0.0129086) | 7.88103 ± 0.0219491 (W 0.00672877) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.82366 ± 0.510152 (W 0.0182731) | 19.103 ± 0.129021 (W 0.150938) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.59368 ± 0.0636215 (W 0.00890928) | 18.3472 ± 0.0179855 (W 0.0181782) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.3223 ± 0.092253 (W 0.00132576) | 0.833483 ± 0.0112645 (W 0.00273272) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.326059 ± 0.000726698 (W 0.00145402) | 0.807175 ± 0.00203748 (W 0.00251689) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00764 ± 1.51767e-05 (W 2.29826e-05) | 0.00772 ± 2.13776e-05 (W 2.56574e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00812 ± 2.6839e-05 (W 3.48468e-05) | 0.00806 ± 2.51661e-05 (W 4.90337e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043339 ± 4.33628e-05 (W 9.84799e-05) | 0.043559 ± 0.000159124 (W 0.000101554) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044788 ± 6.64605e-05 (W 0.000127273) | 0.044618 ± 0.0001205 (W 0.00011006) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064708 ± 0.000271539 (W 0.000159625) | 0.068858 ± 0.000191364 (W 0.000179269) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068237 ± 3.19427e-05 (W 0.000248057) | 0.072338 ± 5.56776e-05 (W 0.000936309) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112816 ± 7.15565e-05 (W 0.000214159) | 0.118296 ± 0.00032247 (W 0.000384613) | - | · | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.118046 ± 5.31068e-05 (W 0.00024067) | 0.124636 ± 0.000415251 (W 0.000179065) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.288501 ± 0.000438786 (W 0.00118719) | 0.356899 ± 0.013815 (W 0.0140129) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.31288 ± 0.000586174 (W 0.00120004) | 0.380468 ± 0.0176403 (W 0.0123218) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.772905 ± 0.00271838 (W 0.00124239) | 0.95614 ± 0.0052259 (W 0.0235434) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.859973 ± 0.00204989 (W 0.00206182) | 1.04041 ± 0.0285962 (W 0.0279791) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00082 ± 5.7735e-06 (W 2.04939e-05) | 0.00077 ± 5.7735e-06 (W 1.09545e-05) | 0.00063 ± 0 (W 2.60768e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00182 ± 2.51661e-05 (W 2.19089e-05) | 0.00175 ± 2e-05 (W 2.19089e-05) | 0.0014 ± 5.7735e-06 (W 2.23607e-05) | · | 🔴 colmat 1.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00298 ± 3.05505e-05 (W 2.5044e-05) | 0.00287 ± 5.50757e-06 (W 1.14018e-05) | 0.00242 ± 0 (W 1.54013e-05) | · | 🔴 colmat 1.23× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0046 ± 2.66521e-05 (W 3.50457e-05) | 0.00447 ± 1.52753e-05 (W 2.89862e-05) | 0.003659 ± 5.50757e-06 (W 1.30077e-05) | · | 🔴 colmat 1.26× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01072 ± 0.00017 (W 0.000115426) | 0.010419 ± 4.08697e-05 (W 3.95891e-05) | 0.010939 ± 6.35085e-06 (W 1.89526e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.029769 ± 0.00308374 (W 0.000670992) | 0.027799 ± 0.000648563 (W 0.000262545) | 0.037628 ± 3.27159e-05 (W 9.98509e-05) | · | 🔵 colmat 1.26× faster than `lapack-mkl` (marginal: spread 0.72 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00678 ± 4.72582e-05 (W 3.36036e-05) | 0.005829 ± 5.74195e-05 (W 2.5499e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00812 ± 4.95681e-05 (W 4.78351e-05) | 0.00686 ± 1e-05 (W 3.10998e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02248 ± 0.000201495 (W 0.000101115) | 0.022459 ± 0.000110151 (W 0.000145747) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025039 ± 5.85947e-05 (W 0.00013381) | 0.024999 ± 0.000122882 (W 0.000175183) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.043898 ± 0.000370045 (W 0.000131876) | 0.048798 ± 0.000268217 (W 0.000733109) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.056648 ± 0.000318172 (W 0.00177202) | 0.060809 ± 0.000335008 (W 0.00167408) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.071107 ± 0.0019108 (W 0.00126301) | 0.091277 ± 0.000341223 (W 0.000318748) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.081378 ± 0.000458167 (W 0.000292035) | 0.100017 ± 0.000217025 (W 0.00075499) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.256352 ± 0.000707036 (W 0.00151442) | 0.390217 ± 0.0159251 (W 0.0142682) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.284111 ± 0.00133553 (W 0.00122814) | 0.437786 ± 0.0189831 (W 0.0193184) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.937621 ± 0.00452584 (W 0.00238007) | 1.49239 ± 0.0291 (W 0.0257033) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.769 ± 0.00935846 (W 0.00445159) | 1.68851 ± 0.0257149 (W 0.0271916) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00907 ± 3.72872e-05 (W 2.35627e-05) | 0.031639 ± 0.000727942 (W 0.000515432) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040429 ± 0.000418219 (W 3.93738e-05) | 0.139726 ± 0.00256277 (W 0.00149018) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.124386 ± 0.000535942 (W 0.000274864) | 0.270401 ± 0.00265425 (W 0.00157039) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.189034 ± 0.000468081 (W 0.00113956) | 0.398487 ± 0.00296584 (W 0.00243999) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.556103 ± 0.000953258 (W 0.0012499) | 1.21501 ± 0.0108922 (W 0.00510896) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.67725 ± 0.00280404 (W 0.00196068) | 3.73006 ± 0.0167277 (W 0.0292362) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.411247 ± 0.00157615 (W 0.00186355) | 0.810755 ± 0.00444178 (W 0.00449066) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.32717 ± 0.0142406 (W 0.00467614) | 14.0025 ± 0.10212 (W 0.046267) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.14574 ± 0.00587272 (W 0.00188223) | 4.41963 ± 0.00900152 (W 0.0744321) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.156175 ± 0.000554346 (W 0.000368348) | 0.280431 ± 0.00156302 (W 0.00416381) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021319 ± 0.000122202 (W 3.24684e-05) | 0.044608 ± 0.000681973 (W 0.000335582) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.023139 ± 0.000616523 (W 7.10366e-05) | 0.046539 ± 0.000219317 (W 0.00022663) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.072288 ± 0.0026184 (W 0.000174543) | 0.172224 ± 0.00412914 (W 0.00192601) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.077068 ± 0.00332618 (W 0.000173989) | 0.178204 ± 0.00364177 (W 0.00170224) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.180944 ± 0.000478017 (W 0.00136381) | 0.3339 ± 0.00125995 (W 0.00189309) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.212903 ± 0.000971665 (W 0.00299437) | 0.367498 ± 0.000830829 (W 0.00283037) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.280221 ± 0.000491359 (W 0.00156778) | 0.506784 ± 0.00438213 (W 0.00173642) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.352879 ± 0.00109986 (W 0.00153469) | 0.571812 ± 0.000867468 (W 0.00160077) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.754686 ± 0.000829237 (W 0.00114483) | 1.5674 ± 0.00278987 (W 0.00993832) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.09312 ± 0.00688513 (W 0.00228604) | 1.64004 ± 0.00595094 (W 0.0090326) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.81567 ± 0.00700637 (W 0.00480067) | 5.56261 ± 0.0135152 (W 0.0238023) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.05689 ± 0.00976838 (W 0.00561459) | 5.68283 ± 0.0146481 (W 0.0406751) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.501814 ± 0.00313583 (W 0.00163636) | 0.96419 ± 0.0101578 (W 0.00250305) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.714568 ± 0.00211463 (W 0.00215747) | 0.991128 ± 0.022427 (W 0.00574179) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.3915 ± 0.0345236 (W 0.015957) | 19.975 ± 0.0346708 (W 0.125982) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 13.9149 ± 0.0885956 (W 0.0202817) | 21.0591 ± 0.684746 (W 0.990831) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.35766 ± 0.00901722 (W 0.00530437) | 4.81256 ± 0.0782197 (W 0.0978443) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.62332 ± 0.0249063 (W 0.00526763) | 5.19301 ± 0.0905464 (W 0.182244) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.175465 ± 0.000279344 (W 0.000982761) | 0.31043 ± 0.00430375 (W 0.00656095) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.193414 ± 0.00140535 (W 0.00141798) | 0.33921 ± 0.00274682 (W 0.00588743) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040459 ± 8.5049e-05 (W 6.32234e-05) | 0.078207 ± 0.000246982 (W 0.000759672) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040639 ± 0.000108167 (W 5.00729e-05) | 0.078157 ± 6.12127e-05 (W 0.000248528) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.149285 ± 0.00117698 (W 0.000289137) | 0.292801 ± 0.000166433 (W 0.00110804) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.150405 ± 0.000626418 (W 0.000169862) | 0.293141 ± 0.0013185 (W 0.000861951) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.368478 ± 0.00233671 (W 0.000931725) | 0.688248 ± 0.000238132 (W 0.00126376) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.368189 ± 0.00261931 (W 0.0013531) | 0.686428 ± 0.00163736 (W 0.00201955) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.688748 ± 0.00206003 (W 0.00206503) | 1.1917 ± 0.00415933 (W 0.00305943) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.689608 ± 0.00244365 (W 0.00189925) | 1.19348 ± 0.00395692 (W 0.00360974) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.81417 ± 0.0328265 (W 0.0760261) | 6.32224 ± 0.0201779 (W 0.0133947) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.81437 ± 0.0573941 (W 0.057741) | 6.33813 ± 0.0144601 (W 0.0113645) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.2965 ± 0.198615 (W 0.137935) | 26.279 ± 0.379598 (W 0.0241741) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.4786 ± 0.171793 (W 0.252096) | 25.6727 ± 0.405415 (W 0.0202152) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.63953 ± 0.00042194 (W 0.00178532) | 1.14907 ± 0.00792043 (W 0.00467876) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.63959 ± 0.00145216 (W 0.00216585) | 1.16049 ± 0.00596921 (W 0.00549514) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.5512 ± 0.0688421 (W 0.114574) | 20.7729 ± 0.0625277 (W 0.115639) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.5711 ± 0.054431 (W 0.0545295) | 20.8058 ± 0.0542551 (W 0.0893617) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.4712 ± 0.0463506 (W 0.108435) | 24.8277 ± 0.032296 (W 0.0613436) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.4009 ± 0.047808 (W 0.0848504) | 24.8608 ± 0.0157372 (W 0.0938856) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.683769 ± 0.00222753 (W 0.00402651) | 1.20398 ± 0.0114566 (W 0.00377112) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.686218 ± 0.000930161 (W 0.00312712) | 1.20566 ± 0.0118441 (W 0.0057667) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100057 ± 7.02377e-05 (W 0.000140724) | 0.113967 ± 0.000809593 (W 0.00090039) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100257 ± 0.000280416 (W 0.000212857) | 0.115206 ± 0.000943038 (W 0.000600935) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.304181 ± 0.00092978 (W 0.00141643) | 0.425736 ± 0.00407814 (W 0.00123772) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.304621 ± 0.0017257 (W 0.000986315) | 0.424197 ± 0.00111046 (W 0.00199362) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.61987 ± 0.00160999 (W 0.00274061) | 1.20715 ± 0.000424158 (W 0.00256591) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.624731 ± 0.00370006 (W 0.0020569) | 1.20484 ± 0.00273321 (W 0.00283809) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.08037 ± 0.00295101 (W 0.00276339) | 1.58896 ± 0.00177632 (W 0.00368733) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.08738 ± 0.00293072 (W 0.00192064) | 1.59653 ± 0.00248761 (W 0.00426768) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.83798 ± 0.0892617 (W 0.100084) | 7.99955 ± 0.000792314 (W 0.0223503) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.89887 ± 0.0459822 (W 0.0852537) | 8.01667 ± 0.00620664 (W 0.0351856) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 16.347 ± 0.0949507 (W 0.161629) | 32.6161 ± 0.299059 (W 0.0495507) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 16.4583 ± 0.0811848 (W 0.200585) | 32.5723 ± 0.110847 (W 0.285048) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.852343 ± 0.00292018 (W 0.00154618) | 1.45176 ± 0.00787722 (W 0.00709073) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.862823 ± 0.000757914 (W 0.00168071) | 1.45981 ± 0.00635661 (W 0.00597902) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.0923 ± 0.0890873 (W 0.113128) | 28.783 ± 0.0323399 (W 0.0769575) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.2802 ± 0.0187008 (W 0.0590495) | 29.035 ± 0.0379031 (W 0.910954) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 19.3895 ± 0.0651589 (W 0.0578469) | 32.9757 ± 0.101391 (W 0.114692) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.4917 ± 0.0161028 (W 0.0473371) | 33.3277 ± 0.773433 (W 2.28201) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.917391 ± 0.00262258 (W 0.00298042) | 1.48666 ± 0.00303517 (W 0.00513923) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.921541 ± 0.00588996 (W 0.0034713) | 1.49542 ± 0.00184032 (W 0.00576253) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047929 ± 0.000131226 (W 0.000161041) | 0.068837 ± 0.000431127 (W 9.37294e-05) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047838 ± 0.000207052 (W 8.58505e-05) | 0.069118 ± 0.000236348 (W 0.00010247) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.135086 ± 0.000566092 (W 0.000206877) | 0.256762 ± 0.00103549 (W 0.00088638) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.135905 ± 0.000278604 (W 0.000833658) | 0.256882 ± 0.000647791 (W 0.000852801) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.288351 ± 0.00113707 (W 0.0010735) | 0.578692 ± 0.00103797 (W 0.00209041) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.288951 ± 0.000272274 (W 0.00127184) | 0.579161 ± 0.00219166 (W 0.00106093) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.470875 ± 0.00127292 (W 0.00379498) | 1.16628 ± 0.00199637 (W 0.00300335) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.471455 ± 0.00125033 (W 0.00187745) | 1.17034 ± 0.000556687 (W 0.00332252) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.53124 ± 0.00183579 (W 0.00394664) | 4.09108 ± 0.00297324 (W 0.0722859) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.53564 ± 0.00478348 (W 0.00354611) | 4.1054 ± 0.0133529 (W 0.0714212) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.8618 ± 0.0145451 (W 0.00821895) | 13.8375 ± 0.0258705 (W 0.0285507) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 5.90374 ± 0.0276422 (W 0.00672502) | 13.9381 ± 0.0456838 (W 0.0383496) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.006909 ± 7.55667e-05 (W 0.000155371) | 0.00945 ± 5.47449e-05 (W 5.97854e-05) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00698 ± 0.000195533 (W 9.16859e-05) | 0.00947 ± 8.5049e-05 (W 5.71778e-05) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01561 ± 0.000146766 (W 0.000191925) | 0.0218 ± 0.000234564 (W 0.000150104) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01546 ± 9.29157e-05 (W 0.000219719) | 0.021539 ± 0.000130577 (W 0.000699263) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.029729 ± 0.000109697 (W 0.000267451) | 0.052748 ± 0.000164895 (W 0.00161708) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.029869 ± 0.000492443 (W 0.000356808) | 0.052609 ± 0.000444024 (W 0.00102394) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.055349 ± 0.000271975 (W 0.000239145) | 0.086467 ± 0.000252389 (W 0.000813602) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.055448 ± 0.000473994 (W 0.000424778) | 0.086747 ± 0.000363501 (W 0.00100831) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.233113 ± 0.00155766 (W 0.0013811) | 0.32789 ± 0.00952001 (W 0.0123809) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.233412 ± 0.000223361 (W 0.00145834) | 0.335919 ± 0.000249754 (W 0.0156596) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.52305 ± 0.00352256 (W 0.00496802) | 2.00328 ± 0.0310431 (W 0.21118) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.52251 ± 0.00397027 (W 0.00492344) | 1.55852 ± 0.287418 (W 0.264453) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.099427 ± 0.00127892 (W 0.00117986) | 0.142496 ± 0.00310002 (W 0.00670731) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.095447 ± 0.00315273 (W 0.000430987) | 0.137856 ± 0.00596976 (W 0.00599204) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.38469 ± 0.0494216 (W 0.00511852) | 5.00299 ± 0.0241111 (W 0.0321901) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.32244 ± 0.0259466 (W 0.0108225) | 4.95122 ± 0.530307 (W 0.526106) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-small: Not applicable to this population's shapes and reported as skipped: `upgrade_factor/32`, `upgrade_factor/64`, `upgrade_factor/96`.

linalg-mid: Not applicable to this population's shapes and reported as skipped: `upgrade_factor/128`, `upgrade_factor/256`, `upgrade_factor/512`.

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `f7dbd45eadc05dc09be24f07822ecbabe7c2cc40b28f87a52c5adda6ce350c5c`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/extern/upstream-faer --label evo2-small-mkl-j8571 --reps 5 --aa 3 --prime-ms 250 --threads 8 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T032402Z-evo2-small-mkl-j8571/`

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
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2949516.95 kHz, median 2969367.0 kHz; max 55.25 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 13306 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (548 sample(s) across 17 cell(s); recorded; run kept).**
</details>

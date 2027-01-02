# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T01:45:40.714313Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.20%, worst 83.78% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 44 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.84%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00124 ± 1.1547e-05 (W 1.78885e-05) | 0.00229 ± 2.64575e-05 (W 0.000206519) | 0.00327 ± 3.99625e-05 (W 0.000141018) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0027 ± 2.51661e-05 (W 6.53452e-05) | 0.00464 ± 6.60076e-05 (W 8.33918e-05) | 0.00646 ± 0.000107364 (W 0.000118959) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00388 ± 4.53909e-05 (W 3.9714e-05) | 0.00938 ± 0.000121655 (W 9.36173e-05) | 0.00948 ± 0.000167661 (W 9.0111e-05) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00776 ± 6.37207e-05 (W 4.95409e-05) | 0.041559 ± 0.0160312 (W 0.015916) | 0.02046 ± 0.000130193 (W 0.000118437) | 🔵 colmat 5.36× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 2.64× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021539 ± 9.50438e-05 (W 6.07231e-05) | 0.118986 ± 0.0152628 (W 0.0284705) | 0.049468 ± 0.000155307 (W 0.000129338) | 🔵 colmat 5.52× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.052319 ± 0.000125033 (W 0.000173794) | 0.155495 ± 0.0106115 (W 0.0206048) | 0.121696 ± 0.00037 (W 0.000831535) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.161395 ± 0.00083865 (W 0.000260058) | 0.243873 ± 0.0015738 (W 0.00693736) | 0.344789 ± 0.000961475 (W 0.00129083) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.418257 ± 0.0023673 (W 0.00528032) | 0.471835 ± 0.00435959 (W 0.0115011) | 1.21293 ± 0.0188029 (W 0.00374018) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.90× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.34164 ± 0.00235406 (W 0.00633981) | 1.33868 ± 0.00278021 (W 0.00402685) | 2.67573 ± 0.00727575 (W 0.0256729) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.069138 ± 0.00653373 (W 0.000292005) | 0.188414 ± 0.000431084 (W 0.00140208) | 0.155025 ± 0.000678319 (W 0.00106262) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.158315 ± 0.0173445 (W 0.00250396) | 0.140985 ± 0.00452007 (W 0.0025902) | 0.244722 ± 0.000149332 (W 0.0238936) | · | 🔵 colmat 1.55× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.051498 ± 0.000144915 (W 0.000239559) | 0.094347 ± 0.00158859 (W 0.00594029) | 0.139466 ± 0.000872716 (W 0.00098026) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052948 ± 0.000835783 (W 0.000134474) | 0.075437 ± 0.000241662 (W 0.000428742) | 0.119947 ± 0.000257372 (W 0.000594407) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00127 ± 1.52753e-05 (W 1.14018e-05) | 0.00233 ± 6.1101e-05 (W 0.00012112) | 0.003249 ± 4.07063e-05 (W 0.000113403) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00286 ± 2.08167e-05 (W 3.66497e-05) | 0.004529 ± 0.000185392 (W 0.000179558) | 0.00647 ± 9.07377e-05 (W 0.000115664) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00381 ± 2.02567e-05 (W 2.86356e-05) | 0.00948 ± 7.51465e-05 (W 0.000185117) | 0.00962 ± 0.000130577 (W 9.52743e-05) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00839 ± 6.1101e-05 (W 5.02991e-05) | 0.068988 ± 0.000738535 (W 0.0168938) | 0.020779 ± 0.000144535 (W 0.000130565) | 🔵 colmat 8.22× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02293 ± 2.70247e-05 (W 4.73951e-05) | 0.124276 ± 0.00436374 (W 0.0119886) | 0.049779 ± 0.000107503 (W 0.00016184) | 🔵 colmat 5.42× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.051738 ± 0.000265141 (W 0.000212599) | 0.151065 ± 0.0331278 (W 0.0340618) | 0.122096 ± 0.000300888 (W 0.000284429) | 🔵 colmat 2.92× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.167555 ± 0.00124896 (W 0.000702042) | 0.246932 ± 0.00948801 (W 0.00761166) | 0.345949 ± 0.000508462 (W 0.00121753) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.416047 ± 0.00347018 (W 0.00382656) | 0.466415 ± 0.00346786 (W 0.00970199) | 1.26603 ± 0.0304118 (W 0.00382596) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.04× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.34627 ± 0.00226698 (W 0.00625669) | 1.33986 ± 0.00185542 (W 0.0057636) | 2.68441 ± 0.00449601 (W 0.00464181) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052998 ± 0.0002895 (W 0.000239644) | 0.741767 ± 0.0102313 (W 0.00890043) | 0.222273 ± 0.00297696 (W 0.00110379) | 🔵 colmat 14.00× faster than `faer` | 🔵 colmat 4.19× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.140385 ± 0.000829259 (W 0.0109339) | 0.163325 ± 0.0113261 (W 0.0179751) | 0.248502 ± 0.000335107 (W 0.0033317) | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.91 of the difference) | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052708 ± 0.000363658 (W 7.54009e-05) | 0.075697 ± 0.000529147 (W 0.000517175) | 0.121166 ± 0.000870019 (W 0.000841576) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051198 ± 0.000140678 (W 0.00102626) | 0.095577 ± 0.00061922 (W 0.00523891) | 0.138856 ± 0.000326037 (W 0.00166699) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00189 ± 2e-05 (W 3.09871e-05) | 0.00328 ± 1.73205e-05 (W 3.15785e-05) | 0.00977 ± 0.000475009 (W 0.00150122) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 5.17× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00435 ± 8.66025e-05 (W 4.52349e-05) | 0.01058 ± 9.66454e-05 (W 0.00013004) | 0.0107 ± 0.000231805 (W 0.000870208) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011419 ± 3.00056e-05 (W 4.52913e-05) | 0.014919 ± 1.78979e-05 (W 9.96659e-05) | 0.028549 ± 0.000177858 (W 0.000252056) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02593 ± 3.05014e-05 (W 7.0214e-05) | 0.063588 ± 0.00952646 (W 0.0035914) | 0.063388 ± 0.000416053 (W 0.000563445) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.079157 ± 0.000429395 (W 0.000101204) | 0.116257 ± 0.000857792 (W 0.00240899) | 0.198014 ± 0.00072856 (W 0.00116557) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.188804 ± 0.00103697 (W 0.000865488) | 0.218313 ± 0.00306112 (W 0.00402513) | 0.469925 ± 0.00679812 (W 0.00181095) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.6294 ± 0.00164518 (W 0.00393136) | 0.63163 ± 0.000670224 (W 0.00309392) | 1.49439 ± 0.0037356 (W 0.00811799) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.498 ± 0.000658294 (W 0.00295477) | 1.49635 ± 0.000447132 (W 0.00329842) | 3.49087 ± 0.0136105 (W 0.0186561) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03709 ± 0.00632312 (W 0.0080857) | 5.01154 ± 0.00606432 (W 0.0108564) | 11.839 ± 0.0298262 (W 0.0122272) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.216793 ± 0.00429012 (W 0.00102612) | 0.288261 ± 0.000184481 (W 0.00126501) | 0.543993 ± 0.00390951 (W 0.00190594) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.31956 ± 0.00249975 (W 0.0280471) | 0.288311 ± 0.0191624 (W 0.00118573) | 0.706718 ± 0.000833361 (W 0.00275726) | · | 🔵 colmat 2.21× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.191024 ± 0.0010416 (W 0.000752865) | 0.218373 ± 0.00878372 (W 0.0160374) | 0.483715 ± 0.000556267 (W 0.00165119) | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 2.53× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196974 ± 0.000854537 (W 0.000808736) | 0.200533 ± 0.000491732 (W 0.00105607) | 0.537703 ± 0.0134807 (W 0.00621716) | · | 🔵 colmat 2.73× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001809 ± 2.0664e-05 (W 2.87611e-05) | 0.00325 ± 1.1547e-05 (W 3.4641e-05) | 0.010029 ± 0.000409463 (W 0.000418844) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 5.54× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00448 ± 4.93288e-05 (W 2.41702e-05) | 0.010449 ± 0.000100201 (W 0.000146004) | 0.010619 ± 6.4291e-05 (W 0.000134664) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011479 ± 4.17971e-05 (W 5.45555e-05) | 0.014999 ± 3.55949e-05 (W 0.000108565) | 0.028809 ± 0.000141067 (W 0.000332911) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024929 ± 6.4291e-05 (W 5.48197e-05) | 0.067607 ± 0.00466121 (W 0.00537925) | 0.063568 ± 0.000482321 (W 0.000548151) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.079928 ± 0.000118196 (W 0.000165255) | 0.113406 ± 0.00151825 (W 0.00424506) | 0.199444 ± 0.00168868 (W 0.00143153) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.196864 ± 0.00187184 (W 0.000794911) | 0.220053 ± 0.00314962 (W 0.00226276) | 0.487065 ± 0.00116195 (W 0.00212369) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.6303 ± 0.000498237 (W 0.00253502) | 0.63103 ± 0.000759561 (W 0.0030967) | 1.49521 ± 0.00421208 (W 0.00574867) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49571 ± 0.00159615 (W 0.00405113) | 1.495 ± 0.00225515 (W 0.00342022) | 3.58948 ± 0.00320252 (W 0.0112945) | · | 🔵 colmat 2.40× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.02986 ± 0.00810132 (W 0.00426156) | 5.03151 ± 0.0133299 (W 0.0108814) | 11.8584 ± 0.0176083 (W 0.019489) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188654 ± 0.000886134 (W 0.001068) | 1.59164 ± 0.0060002 (W 0.0110518) | 6.53134 ± 0.129979 (W 0.0100387) | 🔵 colmat 8.44× faster than `faer` | 🔵 colmat 34.62× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.31682 ± 0.0235175 (W 0.00287288) | 0.32334 ± 0.000523068 (W 0.00723038) | 0.701488 ± 0.00189806 (W 0.00491873) | · | 🔵 colmat 2.21× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.196283 ± 0.000799162 (W 0.000921753) | 0.200543 ± 0.000351791 (W 0.00105392) | 0.564773 ± 0.00126422 (W 0.00424632) | · | 🔵 colmat 2.88× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.190354 ± 0.000832126 (W 0.00092915) | 0.217433 ± 0.0155933 (W 0.0143635) | 0.479935 ± 0.0003895 (W 0.00121783) | · | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 5.7735e-06 (W 3.64692e-05) | 0.00237 ± 8.32666e-05 (W 0.000117175) | 0.00255 ± 6.80686e-05 (W 8.23966e-05) | 🔵 colmat 3.89× faster than `faer` | 🔵 colmat 4.18× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00195 ± 4.6188e-05 (W 2.48998e-05) | 0.00301 ± 8.14453e-05 (W 0.000151275) | 0.00365 ± 0.000116762 (W 0.000101574) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00423 ± 5.85947e-05 (W 6.07388e-05) | 0.00498 ± 8.88819e-05 (W 0.000139022) | 0.00706 ± 5.85947e-05 (W 0.000130093) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.004789 ± 8.2282e-05 (W 3.71106e-05) | 0.042939 ± 0.00564277 (W 0.00570369) | 0.01056 ± 9.50438e-05 (W 0.000111683) | 🔵 colmat 8.97× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011879 ± 4.16333e-05 (W 5.0033e-05) | 0.088067 ± 0.0410023 (W 0.0385332) | 0.02844 ± 7.47685e-05 (W 0.000218105) | 🔵 colmat 7.41× faster than `faer` (marginal: spread 0.93 of the difference) | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026289 ± 0.000181017 (W 4.92575e-05) | 0.094597 ± 0.0104718 (W 0.0523059) | 0.062198 ± 0.000274651 (W 0.000401927) | 🔵 colmat 3.60× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.080527 ± 0.000146857 (W 5.25956e-05) | 0.274112 ± 0.0100437 (W 0.0266) | 0.195163 ± 0.000930052 (W 0.00197048) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.198394 ± 0.000411591 (W 0.00104294) | 0.391437 ± 0.00750713 (W 0.0596308) | 0.463255 ± 0.000769231 (W 0.00260771) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 0.687018 ± 0.00323928 (W 0.00281125) | 0.807164 ± 0.00416432 (W 0.00422192) | 1.48295 ± 0.0025651 (W 0.00309464) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036389 ± 0.000281621 (W 0.000171226) | 0.179704 ± 0.000655057 (W 0.000719679) | 0.082328 ± 0.000195594 (W 0.000962504) | 🔵 colmat 4.94× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.026659 ± 0.00021362 (W 0.000275009) | 0.060408 ± 0.00421699 (W 0.00317945) | 0.076038 ± 0.000631812 (W 0.000311327) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.025319 ± 0.000113725 (W 5.44977e-05) | 0.048439 ± 0.00054111 (W 0.000977269) | 0.080487 ± 0.000760022 (W 0.000766222) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.028169 ± 0.000761774 (W 8.16529e-05) | 0.039349 ± 0.000344287 (W 0.000370736) | 0.095317 ± 0.00152568 (W 0.000826698) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.38× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1.1547e-05 (W 3.64692e-05) | 0.00214 ± 2.13776e-05 (W 0.000118094) | 0.0027 ± 0.000196723 (W 9.91171e-05) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 4.29× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00188 ± 1.1547e-05 (W 4.15933e-05) | 0.00302 ± 1e-05 (W 0.0002106) | 0.00356 ± 4.04145e-05 (W 8.83018e-05) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.002929 ± 5.82266e-05 (W 3.05483e-05) | 0.00498 ± 5.7735e-07 (W 0.000193435) | 0.00693 ± 2.64575e-05 (W 7.30356e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0044 ± 3.51188e-05 (W 4.92971e-05) | 0.045149 ± 0.000634671 (W 0.00371529) | 0.010689 ± 6e-05 (W 0.000105401) | 🔵 colmat 10.26× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.0119 ± 4.58258e-05 (W 4.40602e-05) | 0.157966 ± 0.000394166 (W 0.0340988) | 0.028849 ± 0.000276695 (W 0.000264802) | 🔵 colmat 13.27× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027389 ± 0.000151327 (W 6.22093e-05) | 0.160485 ± 0.067409 (W 0.0633759) | 0.062298 ± 0.00010583 (W 0.000256367) | · | 🔵 colmat 2.27× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.081937 ± 0.000265462 (W 0.000213727) | 0.277732 ± 0.0606275 (W 0.0591986) | 0.196074 ± 0.00127884 (W 0.00132137) | 🔵 colmat 3.39× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.194404 ± 0.000266521 (W 0.0020126) | 0.383788 ± 0.0142449 (W 0.0519964) | 0.465535 ± 0.000586609 (W 0.000974218) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.688748 ± 0.000461772 (W 0.00340385) | 0.806605 ± 0.00425665 (W 0.002631) | 1.48687 ± 0.00290959 (W 0.00416614) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.046019 ± 9.25761e-05 (W 7.55731e-05) | 0.387097 ± 0.00441314 (W 0.00873937) | 0.256932 ± 0.00491042 (W 0.000766309) | 🔵 colmat 8.41× faster than `faer` | 🔵 colmat 5.58× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.031669 ± 0.00076592 (W 0.000162111) | 0.047879 ± 0.000757032 (W 0.000659817) | 0.162495 ± 0.000800271 (W 0.00197866) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 5.13× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.027749 ± 0.000104083 (W 8.48893e-05) | 0.039369 ± 0.000247857 (W 0.000799036) | 0.097426 ± 0.000690507 (W 0.000963966) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.025219 ± 6.50641e-05 (W 8.29409e-05) | 0.048308 ± 0.000391523 (W 0.000955375) | 0.079558 ± 0.000429302 (W 0.000316295) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00182 ± 1.73205e-05 (W 2.50998e-05) | 0.002949 ± 6.03352e-05 (W 0.000145685) | 0.00301 ± 3.05505e-05 (W 0.0001015) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00447 ± 1.52753e-05 (W 5.04202e-05) | 0.00759 ± 5.50757e-05 (W 0.000130035) | 0.00643 ± 4.39356e-05 (W 8.56107e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006149 ± 7.55006e-05 (W 3.96384e-05) | 0.01468 ± 0.000104403 (W 0.00015405) | 0.01532 ± 4.07063e-05 (W 0.000659685) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01298 ± 0.000225456 (W 3.95133e-05) | 0.074508 ± 0.0128266 (W 0.0130349) | 0.032419 ± 0.000168028 (W 0.000395619) | 🔵 colmat 5.74× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040309 ± 3.21455e-05 (W 8.06802e-05) | 0.139866 ± 0.00215752 (W 0.00287493) | 0.100397 ± 0.000279643 (W 0.00134939) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.096807 ± 0.000197315 (W 0.000125579) | 0.180334 ± 0.0082013 (W 0.0141395) | 0.229593 ± 0.000339559 (W 0.00117973) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.309801 ± 0.00034961 (W 0.00110353) | 0.376768 ± 0.00237971 (W 0.00359746) | 0.745627 ± 0.00143265 (W 0.00506017) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.762696 ± 0.00283552 (W 0.00185775) | 0.787365 ± 0.000255799 (W 0.00568878) | 1.75025 ± 0.00456595 (W 0.00343898) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.50981 ± 0.00628941 (W 0.00924065) | 2.50771 ± 0.00429263 (W 0.00509089) | 5.81552 ± 0.00619618 (W 0.0284381) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102377 ± 9.60902e-05 (W 0.000810514) | 0.284611 ± 0.00100724 (W 0.00126202) | 0.269282 ± 0.00046929 (W 0.00170723) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.160965 ± 0.0191413 (W 0.00232325) | 0.173504 ± 0.00116925 (W 0.00140872) | 0.367168 ± 0.0121264 (W 0.012929) | · | 🔵 colmat 2.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.099357 ± 0.000283078 (W 0.000268291) | 0.133436 ± 0.00195728 (W 0.00685898) | 0.253202 ± 0.000730365 (W 0.00105863) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096217 ± 0.000932899 (W 0.000124177) | 0.109817 ± 0.000397857 (W 0.000407176) | 0.31325 ± 0.00484423 (W 0.00127072) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00154 ± 4.58258e-05 (W 2.54951e-05) | 0.00306 ± 2.88675e-05 (W 0.000115339) | 0.00308 ± 8.5049e-05 (W 6.96147e-05) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003419 ± 1.67432e-05 (W 3.39882e-05) | 0.00766 ± 8.75043e-05 (W 0.000132062) | 0.00617 ± 9.57096e-05 (W 8.33799e-05) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00638 ± 3.49333e-05 (W 2.42734e-05) | 0.01469 ± 8.0829e-05 (W 0.000141976) | 0.015249 ± 0.000174729 (W 0.00014087) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013719 ± 9.17987e-05 (W 5.76654e-05) | 0.075538 ± 0.00119842 (W 0.0126977) | 0.032309 ± 0.00020108 (W 0.000410024) | 🔵 colmat 5.51× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040378 ± 0.000109119 (W 6.86892e-05) | 0.134956 ± 0.00565912 (W 0.0200921) | 0.098707 ± 0.000678698 (W 0.000938841) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.094647 ± 0.000845951 (W 0.000251555) | 0.163005 ± 0.00474065 (W 0.0111975) | 0.230303 ± 0.000761665 (W 0.00175912) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31283 ± 0.00313689 (W 0.00110875) | 0.380668 ± 0.00132861 (W 0.00496579) | 0.746077 ± 0.00163802 (W 0.00624325) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.762975 ± 0.00128253 (W 0.00168094) | 0.787625 ± 0.00476405 (W 0.00569796) | 1.80736 ± 0.00328836 (W 0.00703268) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.5122 ± 0.00528464 (W 0.0107186) | 2.50734 ± 0.00221079 (W 0.00850603) | 5.82845 ± 0.0081992 (W 0.0146475) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109846 ± 9.97848e-05 (W 0.000191811) | 0.785165 ± 0.010643 (W 0.0112219) | 0.499314 ± 0.000678717 (W 0.00180348) | 🔵 colmat 7.15× faster than `faer` | 🔵 colmat 4.55× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.140206 ± 0.000703375 (W 0.00345813) | 0.165925 ± 0.00999382 (W 0.00182733) | 0.359928 ± 0.0153347 (W 0.0161053) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.70 of the difference) | 🔵 colmat 2.57× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.096677 ± 0.000600111 (W 0.00030581) | 0.109276 ± 0.000247124 (W 0.000275302) | 0.31263 ± 0.00892169 (W 0.00310857) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099617 ± 0.00101868 (W 0.000609201) | 0.139366 ± 0.00374214 (W 0.00422559) | 0.253372 ± 0.000224796 (W 0.00121417) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `b03651e2f9b310bfa3c4a0ea453de544ad9d5ce18c7f91307d22650c80f7e781`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-mkl-8t --job-id 10948 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T013932Z-p281.6-after-colmat-kernels-mkl-8t/`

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
  - 8T: min 2000000 kHz, mean 2940605.752 kHz, median 2967353.0 kHz; max 52.25 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1177 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (62 sample(s) across 7 cell(s); recorded; run kept).**
</details>

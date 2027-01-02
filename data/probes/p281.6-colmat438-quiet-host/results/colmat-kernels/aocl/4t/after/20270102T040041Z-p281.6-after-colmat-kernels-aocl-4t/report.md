# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T04:06:52.535260Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.09%, worst 45.48% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 45 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.64%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00121 ± 3.21455e-05 (W 2.70185e-05) | 0.00216 ± 1.1547e-05 (W 0.000122597) | 0.00088 ± 5.7735e-06 (W 3.20936e-05) | 🔵 colmat 1.79× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00258 ± 3.52184e-05 (W 6.8958e-05) | 0.01141 ± 0.000144684 (W 0.000588486) | 0.00334 ± 9.29157e-05 (W 0.00011527) | 🔵 colmat 4.42× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00611 ± 4.50925e-05 (W 0.00010601) | 0.038718 ± 0.000396788 (W 0.00667222) | 0.00672 ± 5e-05 (W 8.0822e-05) | 🔵 colmat 6.34× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013969 ± 4.08697e-05 (W 6.32795e-05) | 0.046888 ± 0.00430558 (W 0.010575) | 0.013399 ± 3.05505e-05 (W 6.38067e-05) | 🔵 colmat 3.36× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041939 ± 8.544e-05 (W 7.88308e-05) | 0.078698 ± 0.00078227 (W 0.00248869) | 0.039829 ± 0.0001367 (W 0.000101948) | 🔵 colmat 1.88× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.098767 ± 0.000429108 (W 0.000104067) | 0.129836 ± 0.0105687 (W 0.0133371) | 0.093517 ± 0.00337196 (W 0.000273861) | 🔵 colmat 1.31× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32145 ± 0.000985495 (W 0.00148776) | 0.32714 ± 0.000371896 (W 0.0043684) | 0.31585 ± 0.0100635 (W 0.00100197) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.785775 ± 0.00186623 (W 0.00157932) | 0.783355 ± 0.0018784 (W 0.0027231) | 0.96073 ± 0.00779276 (W 0.00495581) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.60003 ± 0.00568648 (W 0.00863959) | 2.60164 ± 0.00681603 (W 0.00442551) | 2.7492 ± 0.155737 (W 0.00878141) | · | · | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133825 ± 6.60328e-05 (W 0.000544762) | 0.187334 ± 0.000110151 (W 0.000734916) | 0.111777 ± 6.5041e-05 (W 0.000763939) | 🔵 colmat 1.40× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.162565 ± 0.0105384 (W 0.0102255) | 0.210533 ± 0.000486406 (W 0.00479054) | 0.185544 ± 0.00956115 (W 0.00155407) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.097597 ± 0.00117407 (W 0.00035812) | 0.122576 ± 0.00160767 (W 0.00195296) | 0.099187 ± 0.000844808 (W 0.000390922) | 🔵 colmat 1.26× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.106547 ± 0.000360634 (W 0.00048922) | 0.119507 ± 0.00100814 (W 0.00115383) | 0.116246 ± 0.00409623 (W 0.000607683) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001239 ± 1.70392e-05 (W 1.92354e-05) | 0.00213 ± 0.00014526 (W 0.000125897) | 0.0009 ± 1.52753e-05 (W 3.97643e-05) | 🔵 colmat 1.72× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00255 ± 2.51661e-05 (W 3.28512e-05) | 0.011119 ± 0.000185014 (W 0.000654206) | 0.003369 ± 9.50438e-06 (W 0.000115888) | 🔵 colmat 4.36× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00608 ± 6.08276e-06 (W 3.96131e-05) | 0.038039 ± 0.000820508 (W 0.00867641) | 0.00676 ± 4.58258e-05 (W 7.8613e-05) | 🔵 colmat 6.26× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01398 ± 1.53948e-05 (W 8.22089e-05) | 0.037859 ± 0.00866458 (W 0.0101813) | 0.01349 ± 3.4356e-05 (W 0.000130462) | 🔵 colmat 2.71× faster than `faer` (marginal: spread 0.72 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041929 ± 6.02522e-05 (W 7.39006e-05) | 0.077537 ± 0.00203031 (W 0.00283347) | 0.039859 ± 0.000183576 (W 9.05721e-05) | 🔵 colmat 1.85× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.098317 ± 0.000570468 (W 0.000259519) | 0.127076 ± 0.0137123 (W 0.0131472) | 0.094257 ± 0.000216564 (W 0.000740169) | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.95 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32234 ± 0.000130692 (W 0.00128225) | 0.327279 ± 0.00060078 (W 0.0022721) | 0.31537 ± 0.0191973 (W 0.00130849) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.783165 ± 0.000845086 (W 0.00423356) | 0.782325 ± 0.00230266 (W 0.00272235) | 1.51521 ± 0.00562345 (W 0.00738929) | · | 🔵 colmat 1.93× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.61064 ± 0.00297836 (W 0.00657666) | 2.60658 ± 0.00517448 (W 0.00572926) | 2.65214 ± 0.0207539 (W 0.00427838) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096067 ± 0.000226053 (W 0.000371618) | 0.410767 ± 0.000757188 (W 0.00972065) | 0.100477 ± 0.000601723 (W 0.00103149) | 🔵 colmat 4.28× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.144336 ± 0.0136416 (W 0.0078713) | 0.184994 ± 0.000147309 (W 0.00118792) | 0.185024 ± 0.000823063 (W 0.00369191) | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 1.28× faster than `lapack-aocl` (marginal: spread 0.65 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.106077 ± 0.000372089 (W 0.00095954) | 0.119716 ± 0.000412384 (W 0.00103168) | 0.130685 ± 0.00213744 (W 0.000777425) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097297 ± 0.00346688 (W 0.000371578) | 0.121146 ± 0.000906109 (W 0.00103202) | 0.098387 ± 0.000869655 (W 0.00102615) | 🔵 colmat 1.25× faster than `faer` | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00178 ± 9.29157e-05 (W 4.47214e-05) | 0.00326 ± 5.7735e-06 (W 4.20714e-05) | 0.00262 ± 0.000104083 (W 7.25203e-05) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00709 ± 4.45758e-05 (W 3.76723e-05) | 0.019919 ± 0.000688864 (W 0.00136568) | 0.007659 ± 7.10422e-05 (W 5.23947e-05) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020759 ± 5.61278e-05 (W 4.36612e-05) | 0.041988 ± 0.000353129 (W 0.00243006) | 0.021319 ± 7.25282e-05 (W 5.76559e-05) | 🔵 colmat 2.02× faster than `faer` | · |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046938 ± 0.000101573 (W 8.53247e-05) | 0.064198 ± 0.00257504 (W 0.00264494) | 0.047699 ± 9.41293e-05 (W 0.00015873) | 🔵 colmat 1.37× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.156735 ± 0.000712905 (W 0.000669679) | 0.159305 ± 0.000622174 (W 0.00155681) | 0.159915 ± 0.0013164 (W 0.00113312) | · | · |  |
| `gemm/256x256x256/b1` | 0.375318 ± 0.00480244 (W 0.00148854) | 0.382808 ± 0.0006532 (W 0.00261806) | 0.437336 ± 0.00147056 (W 0.0013835) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23511 ± 0.002855 (W 0.00269073) | 1.23333 ± 0.00157793 (W 0.00453291) | 1.28232 ± 0.0117835 (W 0.0059091) | · | · |  |
| `gemm/512x512x512/b1` | 2.91648 ± 0.00223433 (W 0.00390901) | 2.91497 ± 0.00892 (W 0.00456271) | 3.43596 ± 0.0122784 (W 0.00856214) | · | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.95085 ± 0.00760071 (W 0.00815517) | 9.95689 ± 0.0260063 (W 0.00460168) | 12.9786 ± 0.0514487 (W 0.00867881) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.395947 ± 0.00433865 (W 0.00149736) | 0.561942 ± 0.00357218 (W 0.00143134) | 0.394588 ± 0.0103817 (W 0.00179292) | 🔵 colmat 1.42× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.408507 ± 0.00062 (W 0.00239458) | 0.488215 ± 0.00206269 (W 0.00246582) | 0.370158 ± 0.00377873 (W 0.00207147) | 🔵 colmat 1.20× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.376118 ± 0.00140353 (W 0.00135202) | 0.408977 ± 0.00431892 (W 0.00361022) | 0.378748 ± 0.000550573 (W 0.00125986) | 🔵 colmat 1.09× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.382238 ± 0.00217259 (W 0.00188784) | 0.398137 ± 0.00274137 (W 0.00124742) | 0.414117 ± 0.00055 (W 0.00148922) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00173 ± 2.3094e-05 (W 2.70185e-05) | 0.00327 ± 1.52753e-05 (W 3.35887e-05) | 0.00259 ± 3.51188e-05 (W 5.43139e-05) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.007129 ± 4.7085e-05 (W 3.27902e-05) | 0.019459 ± 0.00100223 (W 0.00241515) | 0.00786 ± 6.08276e-05 (W 7.73647e-05) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020739 ± 3.751e-05 (W 4.10768e-05) | 0.040838 ± 0.00399965 (W 0.00257559) | 0.021569 ± 7.95634e-05 (W 7.90841e-05) | 🔵 colmat 1.97× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047059 ± 0.000210792 (W 3.29894e-05) | 0.065868 ± 0.000928134 (W 0.00255074) | 0.050269 ± 0.000169913 (W 0.000117347) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.156805 ± 0.000887149 (W 0.00169236) | 0.158715 ± 0.000430968 (W 0.00204669) | 0.166265 ± 0.000219789 (W 0.00109825) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.370688 ± 0.00214502 (W 0.00191083) | 0.381588 ± 0.000706838 (W 0.00149904) | 0.493424 ± 0.0061948 (W 0.00176988) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23419 ± 0.00203245 (W 0.00160508) | 1.23543 ± 0.000196977 (W 0.00300327) | 1.3449 ± 0.0128346 (W 0.00370063) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.91958 ± 0.00295685 (W 0.00376372) | 2.91821 ± 0.00404129 (W 0.00301636) | 3.92188 ± 0.0445936 (W 0.00995032) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.96001 ± 0.00643455 (W 0.00811445) | 9.96185 ± 0.0184186 (W 0.0104689) | 12.9854 ± 0.103601 (W 0.0136821) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345629 ± 0.000276225 (W 0.0015356) | 0.987309 ± 0.0032813 (W 0.00687949) | 0.391658 ± 0.000690628 (W 0.00103609) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.414787 ± 0.00314132 (W 0.00274519) | 0.463995 ± 0.0011408 (W 0.00359301) | 0.412367 ± 0.00170063 (W 0.00246165) | 🔵 colmat 1.12× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.384748 ± 0.000710094 (W 0.000785325) | 0.396957 ± 0.00131001 (W 0.00107317) | 0.474085 ± 0.00232123 (W 0.00142677) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376558 ± 0.00200082 (W 0.00105886) | 0.411127 ± 0.00124431 (W 0.00673401) | 0.395577 ± 0.000768926 (W 0.000831017) | 🔵 colmat 1.09× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1.1547e-05 (W 3.11448e-05) | 0.00179 ± 4.3589e-05 (W 7.30068e-05) | 0.00188 ± 4e-05 (W 0.000106911) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00192 ± 9.84886e-05 (W 0.000175271) | 0.00592 ± 0.000254231 (W 0.000513006) | 0.00313 ± 3.99625e-05 (W 0.000102558) | 🔵 colmat 3.08× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0035 ± 0.0001095 (W 4.205e-05) | 0.019459 ± 0.000278802 (W 0.000657484) | 0.00487 ± 7.37111e-05 (W 7.36885e-05) | 🔵 colmat 5.56× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00675 ± 6.245e-05 (W 5.0777e-05) | 0.044908 ± 0.00466213 (W 0.0043224) | 0.00761 ± 0.000110151 (W 0.000121174) | 🔵 colmat 6.65× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02114 ± 8.06866e-05 (W 3.54147e-05) | 0.115517 ± 0.0258426 (W 0.019137) | 0.027039 ± 0.000135031 (W 0.000156939) | 🔵 colmat 5.46× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050878 ± 0.00017003 (W 0.000154659) | 0.112506 ± 0.00850817 (W 0.0133885) | 0.047348 ± 0.000106209 (W 0.000109024) | 🔵 colmat 2.21× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158594 ± 0.000345775 (W 0.00125728) | 0.230253 ± 0.000319739 (W 0.00592603) | 0.152445 ± 0.00041328 (W 0.00129552) | 🔵 colmat 1.45× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.371958 ± 0.00218708 (W 0.00129517) | 0.451096 ± 0.00301828 (W 0.0245423) | 0.467795 ± 0.0451241 (W 0.00199585) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.29374 ± 0.00815628 (W 0.00616228) | 1.29194 ± 0.000785086 (W 0.00247107) | 1.34236 ± 0.00898981 (W 0.00244533) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064188 ± 0.000564269 (W 0.000136125) | 0.178754 ± 0.000285144 (W 0.000886965) | 0.049008 ± 0.000198789 (W 0.000282125) | 🔵 colmat 2.78× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.049848 ± 0.000283608 (W 0.000144153) | 0.085657 ± 0.000943098 (W 0.00115679) | 0.049929 ± 0.000127738 (W 0.000124218) | 🔵 colmat 1.72× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.046919 ± 0.000920962 (W 0.000144787) | 0.060308 ± 0.000133167 (W 0.000903218) | 0.047748 ± 0.000219789 (W 0.00172519) | 🔵 colmat 1.29× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.055198 ± 0.000761591 (W 0.000331708) | 0.065648 ± 0.000457639 (W 0.00191167) | 0.057948 ± 0.000339559 (W 0.000225677) | 🔵 colmat 1.19× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1.1547e-05 (W 3.64692e-05) | 0.00174 ± 3.51188e-05 (W 0.000146526) | 0.00186 ± 6.245e-05 (W 6.54217e-05) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 2.95× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00188 ± 7.9689e-05 (W 5.22494e-05) | 0.00595 ± 0.000368647 (W 0.000592439) | 0.00314 ± 1.58219e-05 (W 7.33485e-05) | 🔵 colmat 3.16× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00353 ± 3.09892e-05 (W 2.64045e-05) | 0.01942 ± 0.000647851 (W 0.000574966) | 0.00491 ± 4.93288e-05 (W 8.32058e-05) | 🔵 colmat 5.50× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00688 ± 4.52806e-05 (W 4.83859e-05) | 0.044438 ± 0.000860085 (W 0.00550522) | 0.00778 ± 2.51661e-05 (W 9.34355e-05) | 🔵 colmat 6.46× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021139 ± 0.000127071 (W 4.7279e-05) | 0.114077 ± 0.0241483 (W 0.0247681) | 0.027599 ± 2.64575e-05 (W 0.000127789) | 🔵 colmat 5.40× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050928 ± 0.000250599 (W 0.000141994) | 0.125516 ± 0.00168004 (W 0.0193903) | 0.048478 ± 5.08626e-05 (W 9.70531e-05) | 🔵 colmat 2.46× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.158125 ± 0.00037581 (W 0.000329742) | 0.230202 ± 0.00179872 (W 0.00436482) | 0.155535 ± 0.000334515 (W 0.000951357) | 🔵 colmat 1.46× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.374248 ± 0.00293839 (W 0.00191504) | 0.424186 ± 0.0224581 (W 0.0247744) | 0.488914 ± 0.0566376 (W 0.00136796) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.85 of the difference) | 🔵 colmat 1.31× faster than `lapack-aocl` (marginal: spread 0.90 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.29901 ± 0.00649529 (W 0.00458403) | 1.29524 ± 0.00718839 (W 0.00502841) | 1.34566 ± 0.00968926 (W 0.00380019) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085217 ± 0.000512933 (W 0.000188383) | 0.242352 ± 0.00508882 (W 0.00409889) | 0.126636 ± 0.000773111 (W 0.000982634) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.057708 ± 0.000960156 (W 0.000257585) | 0.067748 ± 0.000258908 (W 0.000414608) | 0.063368 ± 0.00157383 (W 0.00248475) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.054448 ± 0.00129004 (W 0.00022753) | 0.065998 ± 0.000890683 (W 0.00105572) | 0.059938 ± 0.000923531 (W 0.000417253) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.046888 ± 6.28517e-05 (W 8.35536e-05) | 0.061648 ± 0.00019 (W 0.0013018) | 0.047939 ± 0.000101195 (W 7.79436e-05) | 🔵 colmat 1.31× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00177 ± 5.7735e-06 (W 4.3589e-05) | 0.00273 ± 8.3865e-05 (W 0.000154914) | 0.00224 ± 6.55744e-05 (W 8.68907e-05) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00397 ± 3.60555e-05 (W 3.65404e-05) | 0.013579 ± 0.000558245 (W 0.000454408) | 0.00467 ± 4e-05 (W 0.000110995) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01089 ± 9.06661e-05 (W 5.52829e-05) | 0.042938 ± 0.000495436 (W 0.00110186) | 0.011439 ± 1.47309e-05 (W 5.06192e-05) | 🔵 colmat 3.94× faster than `faer` | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02497 ± 2.85832e-05 (W 7.10634e-05) | 0.049809 ± 0.00208979 (W 0.00645803) | 0.024689 ± 0.000107858 (W 5.15383e-05) | 🔵 colmat 1.99× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078027 ± 7.68136e-05 (W 0.000160995) | 0.110157 ± 0.00138398 (W 0.0025078) | 0.077147 ± 8.10987e-05 (W 0.000225669) | 🔵 colmat 1.41× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.183664 ± 0.000800895 (W 0.000623314) | 0.213204 ± 0.00101032 (W 0.00214045) | 0.183565 ± 0.00219723 (W 0.00127426) | 🔵 colmat 1.16× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.613811 ± 0.00148779 (W 0.00219095) | 0.617431 ± 0.00124936 (W 0.00219845) | 0.609681 ± 0.000695744 (W 0.00123116) | · | · |  |
| `gemm/512x512x512/b1` | 1.47763 ± 0.00130509 (W 0.00344164) | 1.47658 ± 0.000527257 (W 0.0047486) | 2.04876 ± 0.00573358 (W 0.00860095) | · | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.95172 ± 0.00208259 (W 0.00678486) | 4.94584 ± 0.00557504 (W 0.00516331) | 5.08258 ± 0.0306447 (W 0.0102197) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209153 ± 0.000500233 (W 0.000931787) | 0.283781 ± 0.000331512 (W 0.00142922) | 0.207483 ± 0.000864729 (W 0.00102279) | 🔵 colmat 1.36× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.208214 ± 0.00146108 (W 0.001483) | 0.262462 ± 0.00119559 (W 0.00804686) | 0.193544 ± 0.00140265 (W 0.00169729) | 🔵 colmat 1.26× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.193944 ± 0.0013782 (W 0.00084327) | 0.217453 ± 0.00150111 (W 0.0032085) | 0.184155 ± 0.00146186 (W 0.000971056) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193034 ± 0.000926517 (W 0.00108015) | 0.203383 ± 0.000986781 (W 0.00154686) | 0.224463 ± 0.00220508 (W 0.00111909) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00139 ± 1.52753e-05 (W 1.78885e-05) | 0.00271 ± 0.000114529 (W 0.000105566) | 0.00222 ± 4.50925e-05 (W 9.69082e-05) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00397 ± 1.1547e-05 (W 4.60565e-05) | 0.013749 ± 0.000512475 (W 0.000820272) | 0.00472 ± 5.23482e-05 (W 0.000125364) | 🔵 colmat 3.46× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010859 ± 8.32887e-05 (W 2.81656e-05) | 0.043129 ± 0.000264614 (W 0.00808115) | 0.01135 ± 3.51188e-05 (W 0.000112922) | 🔵 colmat 3.97× faster than `faer` | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02491 ± 6.97161e-05 (W 5.14714e-05) | 0.051829 ± 0.00602444 (W 0.00732918) | 0.025319 ± 4.93288e-05 (W 6.76018e-05) | 🔵 colmat 2.08× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077578 ± 0.000325039 (W 0.000119408) | 0.108526 ± 0.0010507 (W 0.00326025) | 0.077628 ± 8.5773e-05 (W 0.0001627) | 🔵 colmat 1.40× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.183674 ± 0.000201329 (W 0.001503) | 0.210833 ± 0.00345976 (W 0.00650798) | 0.185044 ± 0.00847457 (W 0.000977495) | 🔵 colmat 1.15× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.616011 ± 0.00213378 (W 0.00277566) | 0.61731 ± 0.00128611 (W 0.00212109) | 0.61141 ± 0.000250081 (W 0.00135585) | · | · |  |
| `gemm/512x512x512/b1` | 1.47962 ± 0.0026124 (W 0.00379285) | 1.4784 ± 0.00416343 (W 0.00383905) | 3.60791 ± 0.0261107 (W 0.0101668) | · | 🔵 colmat 2.44× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.95639 ± 0.0115045 (W 0.0105383) | 4.9453 ± 0.00187921 (W 0.0108801) | 5.08054 ± 0.0531611 (W 0.00401563) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202223 ± 0.00025056 (W 0.00156715) | 0.523713 ± 0.00112615 (W 0.00483285) | 0.173264 ± 0.000407525 (W 0.00120209) | 🔵 colmat 2.59× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.206703 ± 0.000719966 (W 0.00193895) | 0.232353 ± 0.00211322 (W 0.0019099) | 0.218033 ± 0.000626126 (W 0.00126114) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.192744 ± 0.00224438 (W 0.00102893) | 0.205094 ± 0.00126322 (W 0.00158336) | 0.236972 ± 0.00194733 (W 0.00178033) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194774 ± 0.000546168 (W 0.000766658) | 0.217223 ± 0.00117687 (W 0.00247194) | 0.184914 ± 0.00313959 (W 0.000180472) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |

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
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-aocl-4t --job-id 10955 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T040041Z-p281.6-after-colmat-kernels-aocl-4t/`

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
  - 4T: min 2000000 kHz, mean 2941892.002 kHz, median 2966644.0 kHz; max 48 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1174 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (49 sample(s) across 8 cell(s); recorded; run kept).**
</details>

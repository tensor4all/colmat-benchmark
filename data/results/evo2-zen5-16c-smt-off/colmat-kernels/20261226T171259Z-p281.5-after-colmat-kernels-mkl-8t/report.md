# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T17:19:07.652369Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.06%, worst 100.27% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 43 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.76%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00125 ± 2.51661e-05 (W 1.93442e-05) | 0.00231 ± 0.000121244 (W 0.000115412) | 0.00337 ± 0.000108167 (W 8.85731e-05) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00264 ± 5.03322e-05 (W 3.67423e-05) | 0.00475 ± 6.245e-05 (W 0.000168313) | 0.00647 ± 8.67583e-05 (W 0.000119567) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00384 ± 2.3094e-05 (W 3.03315e-05) | 0.00942 ± 0.00018374 (W 0.000150905) | 0.0096 ± 9.65764e-05 (W 6.37966e-05) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00781 ± 5.7735e-06 (W 5.76038e-05) | 0.068468 ± 0.016811 (W 0.0157079) | 0.020509 ± 0.000119304 (W 6.39476e-05) | 🔵 colmat 8.77× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021659 ± 0.000110151 (W 4.36486e-05) | 0.121306 ± 0.00450441 (W 0.0260382) | 0.049269 ± 0.000117205 (W 8.42514e-05) | 🔵 colmat 5.60× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.052739 ± 0.0001968 (W 0.000123078) | 0.158834 ± 0.0162254 (W 0.0363405) | 0.121656 ± 0.000298161 (W 0.000871481) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.162785 ± 0.000880977 (W 0.00115779) | 0.243212 ± 0.00403141 (W 0.00509043) | 0.344559 ± 0.000687192 (W 0.00112707) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.416846 ± 0.00195224 (W 0.00229341) | 0.468365 ± 0.00407803 (W 0.0100143) | 1.23302 ± 0.0045367 (W 0.00255655) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.34612 ± 0.00318261 (W 0.00571003) | 1.34444 ± 0.00188893 (W 0.00511351) | 2.67235 ± 0.002732 (W 0.0238917) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068248 ± 0.000374477 (W 0.000549297) | 0.188144 ± 0.000361156 (W 0.00118925) | 0.155625 ± 0.000810185 (W 0.00105533) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.138035 ± 0.0152118 (W 0.0259767) | 0.147816 ± 0.000699805 (W 0.00269859) | 0.245012 ± 0.000801519 (W 0.0212784) | · | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.051239 ± 0.000237551 (W 0.000201401) | 0.094787 ± 0.00211235 (W 0.00509482) | 0.138116 ± 0.000339235 (W 0.00113533) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052848 ± 0.000265016 (W 0.00015873) | 0.075678 ± 0.000288023 (W 0.000458134) | 0.120316 ± 0.000828151 (W 0.00106307) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00127 ± 3.21455e-05 (W 1.58114e-05) | 0.00242 ± 6.1101e-05 (W 0.000174871) | 0.00333 ± 6.08276e-05 (W 7.7693e-05) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00286 ± 1.73205e-05 (W 1.87083e-05) | 0.00464 ± 0.000162583 (W 0.000129024) | 0.00642 ± 1.53948e-05 (W 8.74483e-05) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00375 ± 5e-05 (W 4.86826e-05) | 0.009469 ± 8.07279e-05 (W 0.000203158) | 0.00951 ± 1.1547e-05 (W 6.8075e-05) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.008359 ± 8.28674e-05 (W 6.1018e-05) | 0.066718 ± 0.0150881 (W 0.0166933) | 0.02066 ± 0.000143447 (W 0.000130231) | 🔵 colmat 7.98× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023059 ± 8.02081e-05 (W 4.32932e-05) | 0.120567 ± 4.59021e-05 (W 0.0214441) | 0.049719 ± 0.000140001 (W 0.000120923) | 🔵 colmat 5.23× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051749 ± 0.000335455 (W 0.000140614) | 0.155805 ± 0.00388801 (W 0.0375762) | 0.122076 ± 0.000798993 (W 0.00108849) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.167705 ± 0.000894215 (W 0.0010505) | 0.245103 ± 0.00335559 (W 0.00526844) | 0.346029 ± 0.000780308 (W 0.00098348) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.417886 ± 0.00204534 (W 0.00475641) | 0.470095 ± 0.00437352 (W 0.0122356) | 1.25934 ± 0.01494 (W 0.00269675) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.01× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.34242 ± 0.00023639 (W 0.00534707) | 1.34471 ± 0.00153028 (W 0.00537551) | 2.69009 ± 0.00489207 (W 0.00407226) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052869 ± 0.000183004 (W 0.000229391) | 0.743117 ± 0.00734393 (W 0.012133) | 0.223693 ± 0.000930537 (W 0.000920518) | 🔵 colmat 14.06× faster than `faer` | 🔵 colmat 4.23× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.130296 ± 0.00559602 (W 0.00210394) | 0.166145 ± 0.013746 (W 0.0117123) | 0.247782 ± 0.000302875 (W 0.00269395) | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 1.90× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.053088 ± 0.000340196 (W 0.000138041) | 0.075368 ± 7.45676e-05 (W 0.00064911) | 0.120626 ± 0.00178022 (W 0.000831432) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051308 ± 0.00025064 (W 0.000147862) | 0.095827 ± 0.0012155 (W 0.0062162) | 0.137825 ± 0.000681924 (W 0.000730571) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0019 ± 7.23418e-05 (W 2.23607e-05) | 0.00325 ± 1.52753e-05 (W 3.58915e-05) | 0.00973 ± 0.000650922 (W 0.00035051) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 5.12× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00426 ± 4.3589e-05 (W 2.52032e-05) | 0.010429 ± 5.61278e-05 (W 9.31891e-05) | 0.010479 ± 0.00013631 (W 0.000115508) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01146 ± 3.4641e-05 (W 5.7169e-05) | 0.01497 ± 6.86319e-05 (W 0.000189851) | 0.028519 ± 0.00022745 (W 0.000223343) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025889 ± 6.02771e-05 (W 4.30116e-05) | 0.069248 ± 0.00441745 (W 0.00689292) | 0.063458 ± 7e-05 (W 0.000551117) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.079198 ± 0.00029023 (W 0.000100366) | 0.115186 ± 0.000980459 (W 0.00487182) | 0.199414 ± 0.000128415 (W 0.00236881) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.188304 ± 0.00120683 (W 0.00122826) | 0.218333 ± 0.00302067 (W 0.00530302) | 0.469495 ± 0.00089131 (W 0.00198079) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.63096 ± 0.000863389 (W 0.0022308) | 0.6324 ± 0.00174747 (W 0.00261949) | 1.49085 ± 0.00529626 (W 0.00495871) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49762 ± 0.00387343 (W 0.00476457) | 1.49707 ± 0.002874 (W 0.00545137) | 3.46818 ± 0.00289021 (W 0.0106156) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03232 ± 0.00121791 (W 0.00530739) | 5.03197 ± 0.00803867 (W 0.00336379) | 11.9039 ± 0.0399575 (W 0.0142146) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.220183 ± 0.00290728 (W 0.00101321) | 0.28882 ± 0.00182613 (W 0.00131036) | 0.536323 ± 0.00289832 (W 0.00139197) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.31456 ± 0.000979405 (W 0.0171172) | 0.2893 ± 0.0019875 (W 0.0126114) | 0.705408 ± 0.00197162 (W 0.00238884) | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.189444 ± 6e-05 (W 0.000254343) | 0.240722 ± 0.00750954 (W 0.0137826) | 0.484665 ± 0.00106322 (W 0.00198654) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195904 ± 0.00173177 (W 0.00133671) | 0.201173 ± 0.000735192 (W 0.00111659) | 0.537672 ± 0.0205487 (W 0.00399708) | · | 🔵 colmat 2.74× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00186 ± 5.7735e-06 (W 4.1833e-05) | 0.00326 ± 3.05505e-05 (W 3.1132e-05) | 0.00896 ± 0.0006002 (W 0.000452395) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 4.82× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00446 ± 7e-05 (W 3.19374e-05) | 0.01048 ± 5.05008e-05 (W 0.000133725) | 0.01068 ± 2.64575e-05 (W 8.81209e-05) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01148 ± 8.88819e-05 (W 5.77521e-05) | 0.015 ± 0.000137961 (W 0.000147883) | 0.028519 ± 0.000295353 (W 0.000210879) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024949 ± 0.00012 (W 6.3524e-05) | 0.068647 ± 0.00240717 (W 0.00967665) | 0.063238 ± 0.000730384 (W 0.000552521) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.080597 ± 0.000168028 (W 0.000115565) | 0.116316 ± 0.00130288 (W 0.00344404) | 0.199693 ± 0.00170227 (W 0.00229792) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.197763 ± 0.00130559 (W 0.00125842) | 0.218413 ± 0.00317185 (W 0.00280081) | 0.486534 ± 0.00260587 (W 0.00226877) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.633 ± 0.00113005 (W 0.0031591) | 0.63331 ± 0.00244363 (W 0.00542191) | 1.49525 ± 0.00131134 (W 0.00662194) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.50037 ± 0.00328825 (W 0.00534934) | 1.50147 ± 0.000644724 (W 0.00337897) | 3.57517 ± 0.010503 (W 0.0133441) | · | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03358 ± 0.00311571 (W 0.00978243) | 5.02072 ± 0.000758528 (W 0.00971888) | 11.8358 ± 0.016157 (W 0.0160487) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.188284 ± 0.000556507 (W 0.00126664) | 1.59928 ± 0.00461296 (W 0.00887037) | 6.64207 ± 0.0562087 (W 0.00673594) | 🔵 colmat 8.49× faster than `faer` | 🔵 colmat 35.28× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.32204 ± 0.00144853 (W 0.00360316) | 0.323679 ± 0.000842087 (W 0.00210692) | 0.701087 ± 0.00311946 (W 0.00373606) | · | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.195934 ± 0.000670602 (W 0.000445905) | 0.201064 ± 0.000717103 (W 0.00123434) | 0.570322 ± 0.00115378 (W 0.00576716) | · | 🔵 colmat 2.91× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.191194 ± 0.000560072 (W 0.0012211) | 0.234542 ± 0.0113819 (W 0.0144272) | 0.481245 ± 0.00157684 (W 0.00147599) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1.52753e-05 (W 3.49285e-05) | 0.00209 ± 0.000135769 (W 0.00012) | 0.00251 ± 5.68624e-05 (W 0.000116371) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 3.92× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0019 ± 8.75233e-05 (W 2.23652e-05) | 0.00296 ± 5.56776e-05 (W 6.56445e-05) | 0.00376 ± 7.57188e-05 (W 0.000133229) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00422 ± 2.51661e-05 (W 4.54995e-05) | 0.00501 ± 0.000130424 (W 0.00013131) | 0.00689 ± 6.9282e-05 (W 0.000101347) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00479 ± 7.50355e-05 (W 2.64235e-05) | 0.045819 ± 0.000546717 (W 0.00431508) | 0.010419 ± 4.14769e-05 (W 0.000101574) | 🔵 colmat 9.57× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011829 ± 4.39356e-05 (W 3.67464e-05) | 0.158605 ± 0.00114771 (W 0.0329703) | 0.028619 ± 0.000106927 (W 0.000265464) | 🔵 colmat 13.41× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026179 ± 8.66045e-05 (W 7.30219e-05) | 0.110117 ± 0.0277515 (W 0.0608859) | 0.062038 ± 0.000215716 (W 0.000305174) | 🔵 colmat 4.21× faster than `faer` (marginal: spread 0.73 of the difference) | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.080357 ± 4.38216e-05 (W 0.000105723) | 0.270611 ± 0.0298079 (W 0.039334) | 0.195194 ± 0.00138737 (W 0.00157969) | 🔵 colmat 3.37× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.198394 ± 0.000582469 (W 0.000975161) | 0.388787 ± 0.0611427 (W 0.0654453) | 0.461885 ± 0.00109391 (W 0.00229032) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.691438 ± 0.00115509 (W 0.00366493) | 0.801784 ± 0.0075533 (W 0.00764375) | 1.48308 ± 0.00213575 (W 0.00363952) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036828 ± 0.000136591 (W 0.000237834) | 0.179104 ± 0.000390948 (W 0.00117055) | 0.081967 ± 0.000344428 (W 0.000328212) | 🔵 colmat 4.86× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.027029 ± 0.000896581 (W 0.000185391) | 0.054778 ± 0.00417406 (W 0.00238608) | 0.075997 ± 0.000602296 (W 0.000578491) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.025329 ± 3.51188e-05 (W 0.00011446) | 0.048369 ± 0.000367741 (W 0.00135422) | 0.079738 ± 3.60555e-05 (W 0.000366025) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027859 ± 0.000379329 (W 7.59487e-05) | 0.038388 ± 0.000529289 (W 0.000425845) | 0.096447 ± 0.00228091 (W 0.000829681) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 3.46× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1e-05 (W 3.84864e-05) | 0.00217 ± 0.000110604 (W 0.000143312) | 0.00259 ± 0.000145717 (W 0.000114149) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 4.11× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00187 ± 6.08276e-05 (W 3.11448e-05) | 0.00303 ± 0.000102144 (W 8.57321e-05) | 0.00368 ± 6.95725e-05 (W 0.000111041) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00298 ± 1e-05 (W 3.46872e-05) | 0.00501 ± 3.21455e-05 (W 0.000168918) | 0.006969 ± 6.05833e-05 (W 8.41023e-05) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0044 ± 7.95634e-05 (W 3.9714e-05) | 0.045679 ± 0.000251197 (W 0.00859862) | 0.010469 ± 0.000110259 (W 0.000100555) | 🔵 colmat 10.38× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01182 ± 5.22526e-05 (W 4.03398e-05) | 0.158465 ± 0.000901628 (W 0.032509) | 0.028999 ± 0.000216564 (W 0.00045152) | 🔵 colmat 13.41× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027339 ± 4e-05 (W 5.21536e-05) | 0.127676 ± 0.0667898 (W 0.0615088) | 0.062378 ± 0.00019 (W 0.000381012) | · | 🔵 colmat 2.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.082308 ± 0.000240069 (W 0.000116122) | 0.29487 ± 0.0227897 (W 0.0565499) | 0.198664 ± 0.000477783 (W 0.00133509) | 🔵 colmat 3.58× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.195904 ± 0.00158715 (W 0.00087131) | 0.389807 ± 0.00625252 (W 0.0574066) | 0.465395 ± 0.0038152 (W 0.00209447) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 0.690487 ± 0.00299837 (W 0.00372293) | 0.809184 ± 0.00280872 (W 0.00636034) | 1.48589 ± 0.00221222 (W 0.00402695) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045789 ± 0.000178214 (W 5.44913e-05) | 0.382888 ± 0.00307041 (W 0.010905) | 0.257821 ± 0.00548077 (W 0.00150657) | 🔵 colmat 8.36× faster than `faer` | 🔵 colmat 5.63× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.030769 ± 0.000479914 (W 0.000192925) | 0.047638 ± 0.000412323 (W 0.000600487) | 0.162404 ± 0.00190321 (W 0.00315991) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 5.28× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.028139 ± 0.000238607 (W 7.02581e-05) | 0.038879 ± 0.000317286 (W 0.000345674) | 0.095097 ± 0.00224328 (W 0.000993695) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 3.38× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.025379 ± 0.000153731 (W 8.43516e-05) | 0.048278 ± 0.000502554 (W 0.00117021) | 0.080208 ± 0.000209452 (W 0.000261725) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00185 ± 5.50757e-05 (W 1.58114e-05) | 0.00303 ± 0.000115326 (W 0.000118448) | 0.00313 ± 7.50555e-05 (W 6.91375e-05) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00447 ± 5.68624e-05 (W 4.34994e-05) | 0.00764 ± 7.81025e-05 (W 0.00015813) | 0.00622 ± 0.000123005 (W 0.000122091) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00619 ± 2.70247e-05 (W 2.32422e-05) | 0.014639 ± 1e-05 (W 0.000145922) | 0.015329 ± 3.59212e-05 (W 0.000168485) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01311 ± 0.000283937 (W 4.92971e-05) | 0.075077 ± 0.00071012 (W 0.0164092) | 0.032379 ± 0.000174738 (W 0.000278065) | 🔵 colmat 5.73× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040349 ± 8.75043e-05 (W 5.8019e-05) | 0.139505 ± 0.0033917 (W 0.0190412) | 0.100006 ± 0.000733778 (W 0.00107087) | 🔵 colmat 3.46× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.097197 ± 0.000531131 (W 0.0001075) | 0.182855 ± 0.013381 (W 0.0214409) | 0.228613 ± 0.000497199 (W 0.00120101) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.30966 ± 0.000617981 (W 0.000853851) | 0.378438 ± 0.00104096 (W 0.0017873) | 0.744407 ± 0.00246378 (W 0.00357651) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.761735 ± 0.000708075 (W 0.00243423) | 0.786505 ± 0.0045248 (W 0.00666949) | 1.74951 ± 0.00712486 (W 0.00657441) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.5082 ± 0.00286907 (W 0.00605643) | 2.50988 ± 0.00211283 (W 0.00757472) | 5.82708 ± 0.00352787 (W 0.00920053) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102647 ± 0.000641145 (W 0.000516175) | 0.284251 ± 0.000822334 (W 0.000998999) | 0.269222 ± 0.000487853 (W 0.00105049) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.162185 ± 0.000286764 (W 0.00257343) | 0.175804 ± 0.000196723 (W 0.00118493) | 0.367869 ± 0.0121496 (W 0.0131172) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.099566 ± 0.000301082 (W 8.03119e-05) | 0.143355 ± 0.00583074 (W 0.00404294) | 0.253642 ± 0.000915005 (W 0.00166971) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096167 ± 0.000717565 (W 0.000132966) | 0.109586 ± 0.000376431 (W 0.00059911) | 0.308751 ± 0.0170403 (W 0.00242803) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00152 ± 3.51188e-05 (W 1.92354e-05) | 0.00296 ± 3.25115e-05 (W 0.000177904) | 0.00303 ± 4.16333e-05 (W 7.54983e-05) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00343 ± 3.78594e-05 (W 3.07116e-05) | 0.007589 ± 6.5041e-05 (W 9.83682e-05) | 0.0061 ± 0.000179268 (W 7.38999e-05) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00639 ± 4.04145e-05 (W 2.61954e-05) | 0.014609 ± 8.07486e-05 (W 0.000109308) | 0.01539 ± 2.60832e-05 (W 0.000200685) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01369 ± 7.5368e-05 (W 6.81931e-05) | 0.075397 ± 0.00153435 (W 0.0130854) | 0.032459 ± 0.000263122 (W 0.000326619) | 🔵 colmat 5.51× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040288 ± 0.000132742 (W 5.31244e-05) | 0.140956 ± 0.00808703 (W 0.0175441) | 0.099617 ± 0.000382143 (W 0.000956332) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.093567 ± 0.000390384 (W 0.000278758) | 0.158005 ± 0.00863473 (W 0.0215994) | 0.229723 ± 0.000736723 (W 0.00176793) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31546 ± 0.00343815 (W 0.00102801) | 0.379928 ± 0.00102235 (W 0.00319556) | 0.747416 ± 0.00271172 (W 0.00416465) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.762436 ± 0.00241857 (W 0.00282034) | 0.782315 ± 0.00260097 (W 0.00682114) | 1.80432 ± 0.00482938 (W 0.00357438) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.50999 ± 0.00331943 (W 0.00888191) | 2.50621 ± 0.00579883 (W 0.00875746) | 5.82231 ± 0.00842859 (W 0.019542) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109856 ± 0.000160376 (W 0.000259064) | 0.797144 ± 0.00754827 (W 0.00665393) | 0.500134 ± 0.000907937 (W 0.00213567) | 🔵 colmat 7.26× faster than `faer` | 🔵 colmat 4.55× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.142046 ± 0.000941164 (W 0.000944173) | 0.167554 ± 0.000295224 (W 0.00230225) | 0.360528 ± 0.0150916 (W 0.0155336) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096447 ± 0.000345302 (W 0.000145362) | 0.109857 ± 0.000319829 (W 0.000274093) | 0.31334 ± 0.0153384 (W 0.00133135) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098097 ± 0.000769641 (W 0.000119038) | 0.141075 ± 0.00420576 (W 0.00413986) | 0.253832 ± 0.000448487 (W 0.00215197) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` | `!` between-start range over 5% |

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
- measured binary SHA-256: `c63250478af66254768098ed1f59e7db8d89e7876a9c7165d5c71c902d72def7`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-mkl-8t --job-id 4611 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T171259Z-p281.5-after-colmat-kernels-mkl-8t/`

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
  - 8T: min 2000000 kHz, mean 2941384.516 kHz, median 2967234.0 kHz; max 52.875 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1179 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (61 sample(s) across 8 cell(s); recorded; run kept).**
</details>

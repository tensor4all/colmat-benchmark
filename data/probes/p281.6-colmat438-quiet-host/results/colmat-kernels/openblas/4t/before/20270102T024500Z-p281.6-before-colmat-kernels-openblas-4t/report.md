# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T02:51:24.420398Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.89%, worst 59.38% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 37 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.59%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00092 ± 3.60555e-05 (W 6.10737e-05) | 0.002209 ± 4.96689e-05 (W 8.37854e-05) | 0.00079 ± 5.7735e-06 (W 2.44949e-05) | 🔵 colmat 2.40× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00242 ± 0.000141846 (W 0.000121778) | 0.01091 ± 0.000119654 (W 0.000621094) | 0.00572 ± 1.67432e-05 (W 3.51027e-05) | 🔵 colmat 4.51× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00598 ± 2.64575e-05 (W 6.34523e-05) | 0.038219 ± 0.000263661 (W 0.00703936) | 0.019469 ± 0.000181934 (W 5.17803e-05) | 🔵 colmat 6.39× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013709 ± 1.78979e-05 (W 7.38058e-05) | 0.051809 ± 0.00408355 (W 0.00862673) | 0.02089 ± 0.000136137 (W 0.000545576) | 🔵 colmat 3.78× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041698 ± 0.0002004 (W 0.000101638) | 0.076778 ± 0.000576628 (W 0.00225548) | 0.058839 ± 0.000174586 (W 0.000375127) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.097517 ± 0.000355078 (W 0.00017869) | 0.113777 ± 0.00959147 (W 0.0122336) | 0.132626 ± 0.000281603 (W 0.00116133) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32024 ± 0.000111355 (W 0.00160487) | 0.32722 ± 0.00267287 (W 0.00377043) | 0.408447 ± 0.000809032 (W 0.00349284) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.783315 ± 0.00124364 (W 0.00227414) | 0.784125 ± 0.00182466 (W 0.00316552) | 0.935891 ± 0.00157172 (W 0.00337386) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.59793 ± 0.00736784 (W 0.00850419) | 2.6013 ± 0.00245477 (W 0.00690131) | 3.05235 ± 0.0173581 (W 0.00674671) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133905 ± 0.00104379 (W 0.000401603) | 0.186895 ± 0.000308108 (W 0.00101478) | 0.205714 ± 0.00297726 (W 0.00116314) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.145255 ± 0.0105797 (W 0.00822386) | 0.210044 ± 9.96511e-05 (W 0.0147456) | 0.207304 ± 0.00191209 (W 0.00153181) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.097587 ± 0.00166325 (W 0.000225765) | 0.120126 ± 0.00134316 (W 0.0004361) | 0.140386 ± 0.000520481 (W 0.000895757) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.107317 ± 0.000572547 (W 0.000438079) | 0.119236 ± 0.00103645 (W 0.00139787) | 0.144946 ± 0.00040501 (W 0.000797025) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00088 ± 0.000164418 (W 1.51658e-05) | 0.00204 ± 0.000120139 (W 0.000105688) | 0.00078 ± 5.7735e-06 (W 2.94958e-05) | 🔵 colmat 2.32× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00239 ± 3.78594e-05 (W 4.14753e-05) | 0.01124 ± 0.000327465 (W 0.000765654) | 0.00573 ± 1.47309e-05 (W 2.97187e-05) | 🔵 colmat 4.70× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00582 ± 3.84318e-05 (W 4.59369e-05) | 0.037748 ± 0.00829639 (W 0.00793861) | 0.01944 ± 0.000234948 (W 3.9866e-05) | 🔵 colmat 6.49× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013759 ± 2.88675e-05 (W 5.35752e-05) | 0.034719 ± 0.00768121 (W 0.0108449) | 0.021059 ± 0.000210191 (W 0.00060718) | 🔵 colmat 2.52× faster than `faer` (marginal: spread 0.71 of the difference) | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041709 ± 0.000127123 (W 5.63232e-05) | 0.077088 ± 0.00157994 (W 0.00193511) | 0.058728 ± 0.00147927 (W 0.000918693) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.097447 ± 0.000545619 (W 0.00012972) | 0.128536 ± 0.00578398 (W 0.0139613) | 0.133176 ± 0.000417273 (W 0.000623129) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31871 ± 0.000854927 (W 0.00153309) | 0.32578 ± 0.00287842 (W 0.00346761) | 0.408207 ± 0.00278119 (W 0.00227422) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.781085 ± 0.00184308 (W 0.00228406) | 0.784525 ± 0.00131705 (W 0.00267949) | 0.938021 ± 0.00229033 (W 0.00348189) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.59973 ± 0.00446121 (W 0.00755525) | 2.60133 ± 0.00278963 (W 0.00812734) | 3.04678 ± 0.0207085 (W 0.00473671) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095677 ± 0.000274651 (W 0.0001499) | 0.405437 ± 0.00183747 (W 0.00282108) | 0.170464 ± 0.000640968 (W 0.000643417) | 🔵 colmat 4.24× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.144785 ± 0.0109209 (W 0.00819585) | 0.184474 ± 0.000440151 (W 0.00160346) | 0.273412 ± 0.00080343 (W 0.00134576) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.106677 ± 0.000534079 (W 0.000116912) | 0.119076 ± 8.544e-05 (W 0.00103998) | 0.144746 ± 0.000383511 (W 0.000673862) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097457 ± 0.000384751 (W 0.000264951) | 0.121466 ± 0.000700526 (W 0.00165208) | 0.140236 ± 0.00114413 (W 0.000424905) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00152 ± 2.3094e-05 (W 6.14817e-05) | 0.0033 ± 9.50438e-06 (W 3.11801e-05) | 0.0045 ± 1.52753e-05 (W 1.30384e-05) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00697 ± 2.95014e-05 (W 3.23914e-05) | 0.019649 ± 0.00201313 (W 0.00187581) | 0.01109 ± 0.000115846 (W 0.000113085) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020599 ± 9.58662e-05 (W 4.38543e-05) | 0.041929 ± 0.00190536 (W 0.00254252) | 0.031479 ± 0.000166233 (W 0.000461866) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046849 ± 0.000111267 (W 0.000106969) | 0.065438 ± 0.00179703 (W 0.00356404) | 0.068598 ± 0.000266646 (W 0.000928695) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.155795 ± 0.000185203 (W 0.000284658) | 0.159585 ± 0.000219393 (W 0.000601914) | 0.209023 ± 0.000191398 (W 0.000887402) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.378338 ± 0.00184348 (W 0.0015416) | 0.382817 ± 0.000827404 (W 0.00167845) | 0.494144 ± 0.000710962 (W 0.000924804) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23242 ± 0.0013988 (W 0.0020777) | 1.2349 ± 0.000833583 (W 0.00303297) | 1.60373 ± 0.0106789 (W 0.00273531) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.91897 ± 0.00472346 (W 0.00165897) | 2.92069 ± 0.0056 (W 0.0031583) | 3.7801 ± 0.0202035 (W 0.00335613) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.96035 ± 0.0326756 (W 0.0096732) | 9.98834 ± 0.0169642 (W 0.00908435) | 12.6176 ± 0.0506552 (W 0.00911609) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.392218 ± 0.00470577 (W 0.00178079) | 0.557392 ± 0.0035046 (W 0.00160914) | 0.655839 ± 0.00272496 (W 0.00275949) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.408437 ± 0.00473361 (W 0.00263814) | 0.491314 ± 0.000943292 (W 0.00627358) | 0.714068 ± 0.000824239 (W 0.00149596) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.375158 ± 0.00109602 (W 0.00140086) | 0.412847 ± 0.000543078 (W 0.00518014) | 0.499004 ± 0.000614565 (W 0.00122595) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.382968 ± 0.00766676 (W 0.00111217) | 0.396688 ± 0.000611825 (W 0.00178169) | 0.555482 ± 0.00159191 (W 0.00182803) | · | 🔵 colmat 1.45× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00155 ± 6e-05 (W 6.30079e-05) | 0.0033 ± 1.1547e-05 (W 3.28055e-05) | 0.00451 ± 2e-05 (W 2.07654e-05) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00693 ± 2.3094e-05 (W 7.87096e-05) | 0.01954 ± 0.00140323 (W 0.00165195) | 0.0109 ± 0.000226805 (W 0.00030001) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020499 ± 6.245e-05 (W 3.97152e-05) | 0.041988 ± 0.00254867 (W 0.0033503) | 0.031379 ± 0.000183576 (W 0.00032416) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047069 ± 4.99032e-05 (W 7.02232e-05) | 0.063638 ± 0.00157424 (W 0.00178429) | 0.068707 ± 0.000312698 (W 0.000910519) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.155405 ± 0.000406325 (W 0.000253338) | 0.160495 ± 0.00022942 (W 0.000450855) | 0.208203 ± 0.00114675 (W 0.00121318) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.379378 ± 0.00544987 (W 0.00129637) | 0.383738 ± 0.00193822 (W 0.00136698) | 0.494124 ± 0.00143691 (W 0.0018222) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23545 ± 0.000845951 (W 0.00795676) | 1.23418 ± 0.0016484 (W 0.00273317) | 1.60151 ± 0.00175745 (W 0.00316942) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.91817 ± 0.00256009 (W 0.00795569) | 2.91623 ± 0.000443314 (W 0.00232855) | 3.78034 ± 0.0107819 (W 0.00464006) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.97965 ± 0.0195931 (W 0.0131568) | 10.0241 ± 0.0238483 (W 0.0155438) | 12.6282 ± 0.0122461 (W 0.013662) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345389 ± 0.00113618 (W 0.00116584) | 0.982039 ± 0.00121503 (W 0.00340198) | 0.545322 ± 0.00233879 (W 0.00190631) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.408077 ± 0.00182 (W 0.00333619) | 0.470655 ± 0.000584836 (W 0.0042604) | 0.824034 ± 0.00155988 (W 0.0032018) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.381638 ± 0.000328075 (W 0.00142931) | 0.397257 ± 0.00142848 (W 0.0016399) | 0.552923 ± 0.00132013 (W 0.0016474) | · | 🔵 colmat 1.45× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376178 ± 0.000744634 (W 0.0012746) | 0.412497 ± 0.00220354 (W 0.00451481) | 0.499304 ± 0.00116013 (W 0.00238545) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.52753e-05 (W 3.91152e-05) | 0.00174 ± 7.54983e-05 (W 9.47101e-05) | 0.00043 ± 5.7735e-06 (W 2.30217e-05) | 🔵 colmat 2.81× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00177 ± 2.08167e-05 (W 7.43788e-05) | 0.00611 ± 0.000632376 (W 0.000385492) | 0.00286 ± 0 (W 3.57771e-05) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00377 ± 0.000199851 (W 0.000179388) | 0.01921 ± 0.000497953 (W 0.000412682) | 0.00958 ± 1.52753e-05 (W 4.37641e-05) | 🔵 colmat 5.10× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00659 ± 4e-05 (W 6.55225e-05) | 0.044648 ± 0.000622061 (W 0.00404445) | 0.010679 ± 0.000188486 (W 0.000493782) | 🔵 colmat 6.78× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020839 ± 4.50925e-05 (W 3.98033e-05) | 0.114376 ± 0.0241032 (W 0.0238914) | 0.028619 ± 0.000197569 (W 0.000335664) | 🔵 colmat 5.49× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050538 ± 7.63763e-05 (W 0.000205166) | 0.121926 ± 0.00611962 (W 0.0163921) | 0.062898 ± 0.000462277 (W 0.00113682) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.157185 ± 0.000503422 (W 0.000250799) | 0.224983 ± 0.000858739 (W 0.007586) | 0.184814 ± 0.00127884 (W 0.00202268) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.371618 ± 0.00135465 (W 0.00145506) | 0.448336 ± 0.00701194 (W 0.011902) | 0.422816 ± 0.0035524 (W 0.0074937) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.2979 ± 0.00419035 (W 0.00546732) | 1.29099 ± 0.00566339 (W 0.0039583) | 1.31191 ± 0.00902943 (W 0.0107081) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063598 ± 0.0003005 (W 0.000298379) | 0.177535 ± 0.000582091 (W 0.000356138) | 0.106957 ± 0.00107686 (W 0.000517825) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.049118 ± 0.000264456 (W 0.000111451) | 0.084647 ± 0.000603517 (W 0.000996067) | 0.075118 ± 0.000334635 (W 0.00038325) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.046708 ± 0.00012141 (W 6.03598e-05) | 0.060438 ± 0.000410406 (W 0.00089096) | 0.061998 ± 0.00056748 (W 0.000276912) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052099 ± 0.00117902 (W 0.000201527) | 0.065578 ± 0.000413078 (W 0.00173047) | 0.082808 ± 0.000229129 (W 0.000890096) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 2.08167e-05 (W 3.04959e-05) | 0.00169 ± 1.73205e-05 (W 8.47349e-05) | 0.00045 ± 0 (W 1.92354e-05) | 🔵 colmat 2.73× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0018 ± 4.50925e-05 (W 6.1887e-05) | 0.00602 ± 0.000381051 (W 0.000352737) | 0.00287 ± 2.64575e-05 (W 2.20726e-05) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00342 ± 5.63057e-05 (W 0.000128725) | 0.019479 ± 0.000162891 (W 0.000592854) | 0.00956 ± 1.1547e-05 (W 2.19591e-05) | 🔵 colmat 5.70× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00659 ± 5.68624e-05 (W 5.09902e-05) | 0.043929 ± 0.00359134 (W 0.00446608) | 0.010779 ± 0.000220061 (W 0.000240616) | 🔵 colmat 6.67× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020839 ± 6.56531e-05 (W 4.79406e-05) | 0.073638 ± 0.0246602 (W 0.0199597) | 0.028779 ± 0.000470319 (W 0.000422493) | 🔵 colmat 3.53× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050538 ± 0.000161339 (W 0.000230166) | 0.109867 ± 0.0132654 (W 0.0222019) | 0.062058 ± 0.000430155 (W 0.000515684) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.157835 ± 0.000493288 (W 0.00029626) | 0.227683 ± 0.00291741 (W 0.00517552) | 0.187314 ± 0.00118728 (W 0.00118356) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.371628 ± 0.00163147 (W 0.00125894) | 0.435206 ± 0.00650136 (W 0.0188292) | 0.422706 ± 0.00505685 (W 0.00395469) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.29342 ± 0.00327226 (W 0.00452856) | 1.2922 ± 0.00239045 (W 0.00734114) | 1.31929 ± 0.00511289 (W 0.00497058) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084537 ± 0.000294444 (W 0.000356702) | 0.241832 ± 0.00189014 (W 0.00276375) | 0.086767 ± 0.000213854 (W 0.000194847) | 🔵 colmat 2.86× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.056178 ± 0.000221133 (W 0.000153614) | 0.067738 ± 9.86577e-05 (W 0.000688934) | 0.090727 ± 0.00300121 (W 0.000795406) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052048 ± 0.000173877 (W 0.000111599) | 0.065198 ± 0.000656074 (W 0.00161001) | 0.082888 ± 0.000778098 (W 0.00109197) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.046768 ± 0.00113354 (W 8.23966e-05) | 0.061258 ± 0.00017088 (W 0.000887536) | 0.061868 ± 0.00040104 (W 0.000177904) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00116 ± 8e-05 (W 7.79102e-05) | 0.00284 ± 5.1316e-05 (W 9.31665e-05) | 0.00224 ± 1e-05 (W 2.54951e-05) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00384 ± 6.08276e-05 (W 6.45771e-05) | 0.013449 ± 0.000429182 (W 0.000868581) | 0.00498 ± 7.02377e-05 (W 6.68745e-05) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01059 ± 6.80686e-05 (W 5.0451e-05) | 0.043069 ± 0.000279727 (W 0.000949348) | 0.015059 ± 0.00012446 (W 0.000171529) | 🔵 colmat 4.07× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02473 ± 1e-05 (W 4.93184e-05) | 0.052388 ± 0.00358038 (W 0.00970134) | 0.031119 ± 0.000411015 (W 0.000516401) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077548 ± 0.000359597 (W 0.000163286) | 0.109936 ± 0.00129463 (W 0.00226831) | 0.088808 ± 0.00106595 (W 0.00144747) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.183774 ± 0.00121397 (W 0.000691209) | 0.212074 ± 0.00163493 (W 0.00140105) | 0.209523 ± 0.000670994 (W 0.00204968) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.61633 ± 0.000618496 (W 0.00217183) | 0.61782 ± 0.00135836 (W 0.00254094) | 0.660789 ± 0.00176435 (W 0.00117141) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47715 ± 0.000153353 (W 0.00261233) | 1.47924 ± 0.00190591 (W 0.00419912) | 1.72442 ± 0.0164523 (W 0.0047209) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.95744 ± 0.0155024 (W 0.00629827) | 4.95004 ± 0.00274041 (W 0.007517) | 5.22832 ± 0.00729583 (W 0.00424928) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.208903 ± 0.00025977 (W 0.00149481) | 0.282451 ± 0.000432936 (W 0.00103452) | 0.266422 ± 0.00384585 (W 0.00143695) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.207004 ± 0.000898571 (W 0.00175369) | 0.261381 ± 0.000965997 (W 0.00873645) | 0.334089 ± 0.00119499 (W 0.00906705) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.194504 ± 0.00182748 (W 0.000804852) | 0.215733 ± 0.00096758 (W 0.00232416) | 0.224433 ± 0.000679647 (W 0.00107746) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195833 ± 0.000660437 (W 0.000918622) | 0.204423 ± 0.00107177 (W 0.000894513) | 0.242483 ± 0.000711766 (W 0.00146735) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 6.08276e-05 (W 4.96991e-05) | 0.00268 ± 8.66025e-05 (W 0.000133627) | 0.00228 ± 5.7735e-06 (W 2.47427e-05) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00383 ± 3.78594e-05 (W 0.000112783) | 0.013489 ± 4.95681e-05 (W 0.000621096) | 0.004909 ± 2.52389e-05 (W 5.47193e-05) | 🔵 colmat 3.52× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010619 ± 3.56417e-05 (W 4.79302e-05) | 0.043178 ± 0.000178979 (W 0.000924706) | 0.014649 ± 0.000162583 (W 0.000116577) | 🔵 colmat 4.07× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024789 ± 7.40968e-05 (W 7.16743e-05) | 0.054488 ± 0.00264859 (W 0.00814148) | 0.031499 ± 0.000657749 (W 0.000573995) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.077468 ± 3.60555e-05 (W 7.4554e-05) | 0.109037 ± 0.00154508 (W 0.0022971) | 0.089157 ± 0.000770541 (W 0.00104635) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.182694 ± 0.000433167 (W 0.000994872) | 0.211253 ± 0.00074952 (W 0.00646266) | 0.208013 ± 0.00124712 (W 0.00107) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.615461 ± 0.000399508 (W 0.00108212) | 0.617391 ± 0.000277002 (W 0.00176445) | 0.662879 ± 0.000530283 (W 0.00299073) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47936 ± 0.00334835 (W 0.00438315) | 1.47864 ± 0.00203098 (W 0.00220521) | 1.61818 ± 0.00325319 (W 0.00255871) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.94962 ± 0.0022413 (W 0.00971324) | 4.94453 ± 0.00509791 (W 0.0047033) | 5.21985 ± 0.0145495 (W 0.00786779) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202543 ± 0.000837636 (W 0.00101632) | 0.513643 ± 0.00123839 (W 0.00246173) | 0.245172 ± 0.00146875 (W 0.00144326) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.205153 ± 0.00072032 (W 0.0018119) | 0.234773 ± 0.000688673 (W 0.00309311) | 0.338549 ± 0.00056072 (W 0.0271842) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.194534 ± 0.00121371 (W 0.00128737) | 0.203523 ± 0.00110428 (W 0.000949862) | 0.241003 ± 0.00905928 (W 0.00135693) | · | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193454 ± 0.000862342 (W 0.000952061) | 0.216733 ± 0.00142325 (W 0.0019541) | 0.224713 ± 0.000326987 (W 0.000981563) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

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
- measured binary SHA-256: `ec1416d50b41316013f26631e8a968b3168640222d4c97c61238dd23517d9e26`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-openblas-4t --job-id 10951 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T024500Z-p281.6-before-colmat-kernels-openblas-4t/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2937276.648 kHz, median 2967841.0 kHz; max 45.75 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1215 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (56 sample(s) across 8 cell(s); recorded; run kept).**
</details>

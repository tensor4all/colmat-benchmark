# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T17:25:25.788235Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.92%, worst 2383.48% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 70 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.72%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00101 ± 2.51661e-05 (W 4.15933e-05) | 0.00528 ± 0.00028 (W 0.000391852) | 0.005459 ± 9.50631e-05 (W 0.000298711) | 🔵 colmat 5.23× faster than `faer` | 🔵 colmat 5.40× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00343 ± 0.00012546 (W 9.37401e-05) | 0.00726 ± 0.000427122 (W 0.000698931) | 0.00814 ± 0.00033546 (W 0.000224034) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00413 ± 0.000115326 (W 0.000105214) | 0.01097 ± 0.000111894 (W 0.000747973) | 0.009349 ± 0.000411056 (W 0.000227078) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00676 ± 3.05505e-05 (W 7.70467e-05) | 0.01518 ± 0.000260283 (W 0.000835546) | 0.018059 ± 0.000113931 (W 0.000334111) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.014929 ± 0.000359458 (W 0.000387721) | 0.02133 ± 0.000251728 (W 0.000461592) | 0.032309 ± 2.88675e-05 (W 0.00107824) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030219 ± 0.000115326 (W 8.5154e-05) | 0.342849 ± 0.00240439 (W 0.00515137) | 0.070978 ± 0.000685736 (W 0.00107055) | 🔵 colmat 11.35× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.088417 ± 0.000234379 (W 0.000363907) | 0.486695 ± 0.00126751 (W 0.00419199) | 0.189284 ± 0.0010366 (W 0.00130284) | 🔵 colmat 5.50× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.482795 ± 0.00455822 (W 0.00527243) | 0.791615 ± 0.0301267 (W 0.0267385) | 0.537483 ± 0.00306237 (W 0.00171402) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.18162 ± 0.00899353 (W 0.00557583) | 1.94269 ± 0.000646091 (W 0.112641) | 1.35514 ± 0.0652893 (W 0.00259325) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` (marginal: spread 0.65 of the difference) | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037249 ± 8e-05 (W 0.000909198) | 0.213073 ± 0.00520477 (W 0.00359356) | 0.126946 ± 0.000181475 (W 0.00181013) | 🔵 colmat 5.72× faster than `faer` | 🔵 colmat 3.41× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.071138 ± 0.00911291 (W 0.0353417) | 0.149295 ± 0.00259156 (W 0.00376827) | 0.129356 ± 0.00629351 (W 0.0011689) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.037999 ± 0.000340196 (W 0.00328211) | 0.159565 ± 0.000718818 (W 0.0145722) | 0.093877 ± 0.000587095 (W 0.000345442) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.035079 ± 0.00025632 (W 0.000243762) | 0.048578 ± 0.000922242 (W 0.00179278) | 0.086408 ± 4.14769e-05 (W 0.00125782) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00104 ± 0.000130767 (W 0.000103586) | 0.00505 ± 0.000253628 (W 0.0004695) | 0.00576 ± 0.000304357 (W 9.39691e-05) | 🔵 colmat 4.86× faster than `faer` | 🔵 colmat 5.54× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00336 ± 4.52806e-05 (W 0.000111221) | 0.0062 ± 0.000235026 (W 0.000306974) | 0.00784 ± 0.000289367 (W 0.000177088) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00434 ± 0.000106209 (W 7.31437e-05) | 0.011469 ± 0.000166694 (W 0.000434895) | 0.009039 ± 0.000544629 (W 0.000555776) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00651 ± 0.000174738 (W 0.000118698) | 0.015139 ± 0.000355514 (W 0.00049256) | 0.017909 ± 0.000152753 (W 0.000368138) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01435 ± 1.21244e-05 (W 0.000200378) | 0.021559 ± 0.000323605 (W 0.000395005) | 0.032589 ± 0.00032 (W 0.000100415) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030449 ± 0.000210079 (W 0.000246637) | 0.346509 ± 0.001555 (W 0.00562687) | 0.072288 ± 0.000538733 (W 0.00108997) | 🔵 colmat 11.38× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.086157 ± 0.000314802 (W 0.000283672) | 0.491704 ± 0.00192609 (W 0.00343567) | 0.190394 ± 0.000549303 (W 0.00120447) | 🔵 colmat 5.71× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.487155 ± 0.00177798 (W 0.00433707) | 0.792325 ± 0.0106138 (W 0.0341876) | 0.525873 ± 0.00236539 (W 0.00183313) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.18822 ± 0.0104485 (W 0.00942517) | 1.91925 ± 0.0116749 (W 0.019015) | 1.36194 ± 0.212645 (W 0.00415339) | 🔵 colmat 1.62× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02712 ± 7.54343e-05 (W 0.000303823) | 0.080148 ± 0.00112696 (W 0.00268306) | 0.128716 ± 0.000159124 (W 0.000910951) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 4.75× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.076657 ± 0.000165581 (W 0.00185685) | 0.194094 ± 0.00201108 (W 0.00967884) | 0.124086 ± 0.00405943 (W 0.00160582) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.034859 ± 0.000215019 (W 0.000440375) | 0.048618 ± 0.00168093 (W 0.000632971) | 0.087007 ± 0.000303699 (W 0.00102301) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037679 ± 0.000530896 (W 0.00290072) | 0.159295 ± 0.015715 (W 0.00426637) | 0.094467 ± 0.000397157 (W 0.00048818) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.003 ± 4.56107e-05 (W 4.10512e-05) | 0.00328 ± 5.7735e-06 (W 3.27109e-05) | 0.01216 ± 0.00023205 (W 0.000746529) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 4.05× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004539 ± 9.50631e-05 (W 9.09736e-05) | 0.01215 ± 0.000730603 (W 0.000297688) | 0.01248 ± 0.000665658 (W 0.000500286) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00841 ± 9.09414e-05 (W 0.000196011) | 0.01769 ± 0.000681826 (W 0.000830195) | 0.022369 ± 0.000541664 (W 0.000330507) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016089 ± 3.49333e-05 (W 0.000142444) | 0.021939 ± 0.000189201 (W 0.000237403) | 0.044729 ± 0.000381183 (W 0.00060093) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044279 ± 0.000210571 (W 0.000216301) | 0.058169 ± 0.000235521 (W 0.00148898) | 0.120876 ± 0.000697591 (W 0.000837168) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.098807 ± 0.00191479 (W 0.000411748) | 0.400867 ± 0.0007806 (W 0.00857548) | 0.282911 ± 0.00416906 (W 0.00188888) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.568442 ± 0.00217638 (W 0.00254344) | 0.928361 ± 0.0132426 (W 0.00503941) | 0.867792 ± 0.00421283 (W 0.0042189) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.09259 ± 0.00362476 (W 0.00642574) | 1.28519 ± 0.0412986 (W 0.119661) | 1.98438 ± 0.00389682 (W 0.0104677) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 1.82× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.20696 ± 0.00857846 (W 0.0745168) | 3.1701 ± 0.0166469 (W 0.0612871) | 6.65987 ± 0.124679 (W 0.113963) | · | 🔵 colmat 2.08× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.110096 ± 0.00217529 (W 0.000240386) | 0.31598 ± 0.00226239 (W 0.0044025) | 0.473255 ± 0.0028987 (W 0.00111134) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 4.30× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.137775 ± 0.001207 (W 0.0017555) | 0.268952 ± 0.00247261 (W 0.00341429) | 0.426716 ± 0.00411767 (W 0.00473377) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.097617 ± 0.000290918 (W 0.00088762) | 0.259922 ± 0.000442418 (W 0.0153431) | 0.366328 ± 0.00115354 (W 0.00130888) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 3.75× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099737 ± 0.00073475 (W 0.00032429) | 0.117726 ± 0.000483356 (W 0.00230519) | 0.455016 ± 0.00339397 (W 0.00625162) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 4.56× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00312 ± 6.50641e-05 (W 8.28444e-05) | 0.00328 ± 5.7735e-06 (W 2.77489e-05) | 0.01228 ± 0.168812 (W 0.000981974) | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.81 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00461 ± 0.000109668 (W 6.82949e-05) | 0.013209 ± 0.0997145 (W 0.000587964) | 0.01257 ± 0.000286235 (W 0.000552503) | · | 🔵 colmat 2.73× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00842 ± 0.00014 (W 6.32874e-05) | 0.017209 ± 0.000531724 (W 0.000504126) | 0.022019 ± 0.000190071 (W 0.000477791) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01593 ± 8.32666e-05 (W 0.00014796) | 0.022279 ± 0.000342063 (W 0.000267206) | 0.044669 ± 0.000317832 (W 0.000465984) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042948 ± 0.000144639 (W 0.00028769) | 0.058068 ± 0.000505065 (W 0.000840611) | 0.121246 ± 0.210909 (W 0.00173106) | 🔵 colmat 1.35× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.098967 ± 0.000314696 (W 0.000288453) | 0.400027 ± 0.00346357 (W 0.0169932) | 0.295051 ± 0.00108586 (W 0.000968988) | 🔵 colmat 4.04× faster than `faer` | 🔵 colmat 2.98× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.570142 ± 0.00202873 (W 0.00319815) | 0.932881 ± 0.00266544 (W 0.0492051) | 0.874013 ± 0.0956393 (W 0.00434818) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 1.08921 ± 0.00411744 (W 0.00526243) | 1.33733 ± 0.116719 (W 0.119275) | 2.06371 ± 0.032733 (W 0.00742052) | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 1.89× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.12324 ± 0.0248277 (W 0.0587251) | 3.16527 ± 0.0306959 (W 0.050757) | 6.61967 ± 0.0159502 (W 0.0948962) | · | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.100346 ± 0.000440137 (W 0.000372503) | 1.93531 ± 0.106869 (W 0.149647) | 1.8589 ± 0.22679 (W 0.22016) | 🔵 colmat 19.29× faster than `faer` | 🔵 colmat 18.52× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.151955 ± 0.0018574 (W 0.00256623) | 0.33798 ± 0.004918 (W 0.00796029) | 0.512754 ± 0.00152579 (W 0.00496419) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.099807 ± 0.000636019 (W 0.000986745) | 0.116267 ± 0.00028053 (W 0.00145356) | 0.456106 ± 0.00554507 (W 0.0133463) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 4.57× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098007 ± 0.000478783 (W 0.0002249) | 0.256962 ± 0.00282624 (W 0.00506202) | 0.366988 ± 0.000280268 (W 0.00153068) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 3.74× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 2e-05 (W 3.36155e-05) | 0.00487 ± 7.51465e-05 (W 0.00027585) | 0.005 ± 0.000208471 (W 0.000243321) | 🔵 colmat 7.85× faster than `faer` | 🔵 colmat 8.06× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0033 ± 9.64365e-05 (W 0.000121191) | 0.00529 ± 0.000343123 (W 0.000462098) | 0.00588 ± 0.000218251 (W 0.000255486) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003979 ± 5.9808e-05 (W 8.00512e-05) | 0.00716 ± 8.05005e-05 (W 0.00064455) | 0.007729 ± 0.000349867 (W 0.000255275) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00461 ± 0.000156174 (W 0.000116766) | 0.01035 ± 0.000281461 (W 0.000357742) | 0.01198 ± 0.000195014 (W 0.000293152) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.008559 ± 4.53909e-05 (W 0.000158361) | 0.020519 ± 0.000338069 (W 0.000889175) | 0.025989 ± 0.000424421 (W 0.000700286) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 3.04× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01745 ± 6.16468e-05 (W 0.000208279) | 0.394757 ± 0.0014898 (W 0.00552302) | 0.050889 ± 0.000974485 (W 0.000579373) | 🔵 colmat 22.62× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044958 ± 0.000150001 (W 0.000210407) | 0.64609 ± 0.00391497 (W 0.00583832) | 0.131406 ± 0.00264693 (W 0.00213794) | 🔵 colmat 14.37× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.104816 ± 0.00032089 (W 0.000478347) | 0.764006 ± 0.0159824 (W 0.0956453) | 0.29851 ± 0.000842591 (W 0.0024278) | 🔵 colmat 7.29× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 0.676179 ± 0.00140468 (W 0.00561798) | 1.15214 ± 0.0019104 (W 0.00542503) | 0.909461 ± 0.00226907 (W 0.00685824) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031319 ± 0.000117898 (W 0.000228254) | 0.200654 ± 0.00181272 (W 0.00262111) | 0.080138 ± 0.00147111 (W 0.00104467) | 🔵 colmat 6.41× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.052978 ± 0.024941 (W 0.00112843) | 0.080848 ± 0.00160935 (W 0.003711) | 0.095107 ± 0.00678039 (W 0.00516073) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.018439 ± 0.000520279 (W 0.000475058) | 0.081608 ± 0.000997614 (W 0.00168325) | 0.073337 ± 0.00160043 (W 0.000808329) | 🔵 colmat 4.43× faster than `faer` | 🔵 colmat 3.98× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.022919 ± 0.000222209 (W 0.000605058) | 0.026959 ± 0.000893999 (W 0.00084227) | 0.096157 ± 0.00229876 (W 0.00149443) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 4.20× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 5.7735e-06 (W 2.77489e-05) | 0.00518 ± 0.00020664 (W 0.000561471) | 0.00496 ± 0.000446132 (W 0.000338703) | 🔵 colmat 8.35× faster than `faer` | 🔵 colmat 8.00× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00328 ± 4.50925e-05 (W 9.45156e-05) | 0.00522 ± 0.000152753 (W 0.00028502) | 0.00609 ± 0.000343497 (W 0.000194024) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00384 ± 8.5049e-05 (W 3.28055e-05) | 0.00717 ± 0.000644916 (W 0.000513652) | 0.007689 ± 0.000104644 (W 0.000129778) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00472 ± 0.00012434 (W 0.000181902) | 0.01053 ± 6.05007e-05 (W 0.000592929) | 0.011739 ± 0.000135769 (W 0.000244856) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00858 ± 7.05006e-05 (W 0.000142082) | 0.019819 ± 0.000627721 (W 0.000669908) | 0.025639 ± 0.000162583 (W 0.00041201) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 2.99× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01638 ± 0.000116863 (W 0.000304301) | 0.391668 ± 0.00616128 (W 0.00928433) | 0.050598 ± 0.000289194 (W 0.000522906) | 🔵 colmat 23.91× faster than `faer` | 🔵 colmat 3.09× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044639 ± 8.32666e-05 (W 0.000271198) | 0.645169 ± 0.00139036 (W 0.00482964) | 0.131105 ± 0.00177527 (W 0.000900524) | 🔵 colmat 14.45× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.105336 ± 0.000361456 (W 0.000534759) | 0.766746 ± 0.0174708 (W 0.13607) | 0.300631 ± 0.00319644 (W 0.00222818) | 🔵 colmat 7.28× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 0.672259 ± 0.00230694 (W 0.00428056) | 1.15285 ± 0.00595536 (W 0.00765995) | 0.910791 ± 0.064021 (W 0.120918) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.026189 ± 0.000141774 (W 0.000139392) | 0.502504 ± 0.0125311 (W 0.0183809) | 0.175214 ± 0.0019244 (W 0.000948207) | 🔵 colmat 19.19× faster than `faer` | 🔵 colmat 6.69× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.052209 ± 0.00213119 (W 0.000907498) | 0.072237 ± 0.00274702 (W 0.00419799) | 0.154855 ± 0.00752088 (W 0.0100419) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.022829 ± 0.000269506 (W 0.000413673) | 0.028809 ± 0.00174053 (W 0.00118) | 0.096967 ± 0.00448604 (W 0.00135027) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 4.25× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.018479 ± 0.000375686 (W 0.000501778) | 0.082397 ± 0.000396834 (W 0.00165281) | 0.074717 ± 0.00209376 (W 0.00252403) | 🔵 colmat 4.46× faster than `faer` | 🔵 colmat 4.04× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00296 ± 0.000100135 (W 8.21584e-05) | 0.005269 ± 0.00049392 (W 0.000577625) | 0.00579 ± 0.000159155 (W 0.000170755) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00394 ± 9.60902e-05 (W 0.000115357) | 0.009439 ± 5.50757e-06 (W 0.00048902) | 0.008349 ± 1.53948e-05 (W 0.000355121) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00551 ± 7.2111e-05 (W 8.16701e-05) | 0.016909 ± 0.000925538 (W 0.000929213) | 0.01509 ± 0.00014121 (W 0.000475423) | 🔵 colmat 3.07× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.009959 ± 0.000130679 (W 7.33846e-05) | 0.02135 ± 0.000575292 (W 0.000413424) | 0.027579 ± 0.000680392 (W 0.00102801) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023819 ± 8.05419e-05 (W 0.000229083) | 0.030809 ± 0.000336502 (W 0.000344862) | 0.062648 ± 0.00057 (W 0.000580947) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051998 ± 0.000170471 (W 0.000220126) | 0.355998 ± 0.000874029 (W 0.00772434) | 0.147956 ± 0.000714127 (W 0.00134392) | 🔵 colmat 6.85× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.161074 ± 0.000659118 (W 0.00213672) | 0.552362 ± 0.000430039 (W 0.0219865) | 0.436267 ± 0.000625308 (W 0.00395099) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.668049 ± 0.0044655 (W 0.00415565) | 0.972229 ± 0.00206849 (W 0.0254075) | 1.00329 ± 0.00260913 (W 0.00256723) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.85747 ± 0.00496857 (W 0.00472528) | 2.51612 ± 0.00344583 (W 0.0105807) | 3.33455 ± 0.139661 (W 0.0093315) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064058 ± 0.000235018 (W 0.000424641) | 0.3055 ± 0.000525198 (W 0.00324659) | 0.231833 ± 0.00177193 (W 0.00204207) | 🔵 colmat 4.77× faster than `faer` | 🔵 colmat 3.62× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.072468 ± 0.000161658 (W 0.00212503) | 0.155685 ± 0.00263649 (W 0.00322727) | 0.188584 ± 0.00631313 (W 0.00385178) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052468 ± 0.000239952 (W 0.000181659) | 0.177015 ± 0.00225257 (W 0.0139976) | 0.185984 ± 0.00149804 (W 0.000833642) | 🔵 colmat 3.37× faster than `faer` | 🔵 colmat 3.54× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051918 ± 0.000265141 (W 0.000146127) | 0.063968 ± 0.00199623 (W 0.00228934) | 0.232982 ± 0.00690261 (W 0.001589) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 4.49× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00267 ± 5.7735e-06 (W 9.47629e-05) | 0.00508 ± 0.000174738 (W 0.000628506) | 0.00583 ± 9.34897e-05 (W 0.000236255) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003849 ± 4.12351e-05 (W 0.000116903) | 0.009509 ± 0.000455277 (W 0.00045656) | 0.00811 ± 0.0001861 (W 0.00036063) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00537 ± 8.14453e-05 (W 5.17687e-05) | 0.0166 ± 3.21455e-05 (W 0.000400632) | 0.01503 ± 0.000345626 (W 0.000290813) | 🔵 colmat 3.09× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00954 ± 0.000198142 (W 0.000139879) | 0.021409 ± 0.000114762 (W 0.000586188) | 0.026919 ± 5.68624e-05 (W 0.000339775) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023229 ± 0.000105987 (W 0.000138636) | 0.031009 ± 0.000557494 (W 0.00123528) | 0.062828 ± 0.000623859 (W 0.000949036) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052148 ± 0.000350761 (W 0.00114023) | 0.350609 ± 0.00209495 (W 0.00370061) | 0.147395 ± 0.000267358 (W 0.000985605) | 🔵 colmat 6.72× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.158215 ± 0.000507445 (W 0.00125151) | 0.554082 ± 0.00225994 (W 0.00393365) | 0.434297 ± 0.00106329 (W 0.00336853) | 🔵 colmat 3.50× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.669038 ± 0.00170055 (W 0.00347832) | 0.971689 ± 0.00451789 (W 0.0200219) | 1.0339 ± 0.0013499 (W 0.00184483) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.85665 ± 0.00174215 (W 0.00648952) | 2.51603 ± 0.013062 (W 0.0408686) | 3.33582 ± 0.0151469 (W 0.0110132) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.058718 ± 0.000530126 (W 0.000518989) | 0.92754 ± 0.0209415 (W 0.0367832) | 0.343939 ± 0.00160553 (W 0.00166583) | 🔵 colmat 15.80× faster than `faer` | 🔵 colmat 5.86× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.072828 ± 0.000240069 (W 0.00101613) | 0.191164 ± 0.00523233 (W 0.0103848) | 0.268241 ± 0.0151484 (W 0.00459693) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 3.68× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.051949 ± 0.000152644 (W 0.000340918) | 0.062928 ± 0.00154068 (W 0.00269006) | 0.237153 ± 0.007017 (W 0.00238996) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 4.57× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052509 ± 5.31068e-05 (W 0.000243323) | 0.177425 ± 0.00255624 (W 0.0129581) | 0.185204 ± 0.000372201 (W 0.00104654) | 🔵 colmat 3.38× faster than `faer` | 🔵 colmat 3.53× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `1166c6dced27fa15db123f562fd23525e73c5839f7b584e224ad1c79b0ad18f7`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-mkl-16t --job-id 4613 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T171917Z-p281.5-before-colmat-kernels-mkl-16t/`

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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2956613.253 kHz, median 2971323.5 kHz; max 55.875 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1154 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (30 sample(s) across 7 cell(s); recorded; run kept).**
</details>

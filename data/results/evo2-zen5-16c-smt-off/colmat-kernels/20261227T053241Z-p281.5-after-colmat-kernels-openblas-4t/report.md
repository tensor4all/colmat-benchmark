# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T05:39:03.958026Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.82%, worst 43.61% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 32 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00121 ± 2.3094e-05 (W 1.87083e-05) | 0.00206 ± 0.000115902 (W 0.000997331) | 0.00077 ± 0 (W 2.68328e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.57× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00258 ± 1.52753e-05 (W 3.80789e-05) | 0.01129 ± 0.000549939 (W 0.00129624) | 0.00574 ± 2.25167e-05 (W 3.22211e-05) | 🔵 colmat 4.38× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006259 ± 4.0129e-05 (W 5.25661e-05) | 0.037739 ± 0.00047571 (W 0.00867543) | 0.01944 ± 0.000130155 (W 4.04759e-05) | 🔵 colmat 6.03× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01446 ± 0.000100201 (W 4.0377e-05) | 0.031189 ± 0.00344505 (W 0.0107371) | 0.021119 ± 0.00021362 (W 0.000286884) | 🔵 colmat 2.16× faster than `faer` (marginal: spread 0.64 of the difference) | 🔵 colmat 1.46× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042429 ± 0.000119626 (W 0.00012885) | 0.078768 ± 0.00165696 (W 0.00379305) | 0.058758 ± 0.000260576 (W 0.00109036) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.098677 ± 0.000482753 (W 0.000321745) | 0.126756 ± 0.0051698 (W 0.0102229) | 0.132176 ± 0.000944616 (W 0.00166998) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32102 ± 0.00130664 (W 0.00106914) | 0.32791 ± 0.00172259 (W 0.00238093) | 0.407188 ± 0.000660894 (W 0.00324187) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.786095 ± 0.00322004 (W 0.00216732) | 0.782126 ± 0.0021057 (W 0.0031476) | 0.934721 ± 0.00503533 (W 0.00313233) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.60636 ± 0.00232218 (W 0.00757256) | 2.61097 ± 0.00590031 (W 0.0073464) | 3.04641 ± 0.00957472 (W 0.00964069) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.134316 ± 0.000755447 (W 0.000311172) | 0.186264 ± 0.000608326 (W 0.00105546) | 0.206344 ± 0.00365222 (W 0.000971735) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.149945 ± 0.00970588 (W 0.00924541) | 0.209853 ± 0.000587577 (W 0.00130179) | 0.208584 ± 0.000321932 (W 0.00143321) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100047 ± 0.00178551 (W 0.000251933) | 0.122547 ± 0.00060501 (W 0.00114587) | 0.139525 ± 0.000580359 (W 0.00106813) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.106427 ± 0.000573429 (W 0.000365144) | 0.118797 ± 0.000290466 (W 0.00131536) | 0.145946 ± 0.000612454 (W 0.00111169) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00121 ± 1e-05 (W 1.41421e-05) | 0.00213 ± 1.52753e-05 (W 8.67756e-05) | 0.00079 ± 1.52753e-05 (W 2.70185e-05) | 🔵 colmat 1.76× faster than `faer` | 🔴 colmat 1.53× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00255 ± 4e-05 (W 2.49439e-05) | 0.011239 ± 0.000516769 (W 0.00119175) | 0.00575 ± 1.52753e-05 (W 3.2453e-05) | 🔵 colmat 4.41× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006059 ± 1.21244e-05 (W 4.43982e-05) | 0.038289 ± 0.00910843 (W 0.00673762) | 0.01956 ± 0.000275119 (W 5.0895e-05) | 🔵 colmat 6.32× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.014279 ± 0.000110726 (W 7.34663e-05) | 0.048079 ± 0.0032607 (W 0.00746054) | 0.02112 ± 0.000110151 (W 0.000567245) | 🔵 colmat 3.37× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042259 ± 0.000279786 (W 0.000161143) | 0.078307 ± 0.00213574 (W 0.00369635) | 0.058738 ± 0.000112829 (W 0.000322676) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.098277 ± 0.000155242 (W 0.000235648) | 0.131866 ± 0.0126245 (W 0.0117863) | 0.132486 ± 0.00062554 (W 0.00108575) | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32384 ± 0.00545142 (W 0.00112457) | 0.32786 ± 0.00132508 (W 0.0044122) | 0.405088 ± 0.000745513 (W 0.00378202) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.784395 ± 0.00180556 (W 0.00339328) | 0.784486 ± 0.0015076 (W 0.001854) | 0.936521 ± 0.00147091 (W 0.00380288) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.60288 ± 0.00207081 (W 0.0063472) | 2.60356 ± 0.00591744 (W 0.00653365) | 3.04312 ± 0.00785112 (W 0.011246) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095547 ± 0.000320052 (W 0.000306562) | 0.404077 ± 0.00311714 (W 0.00861204) | 0.170585 ± 0.000402036 (W 0.000506279) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.163965 ± 0.00898451 (W 0.00168219) | 0.183684 ± 0.000903792 (W 0.00180201) | 0.270662 ± 0.000419325 (W 0.020401) | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.82 of the difference) | 🔵 colmat 1.65× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.106677 ± 0.00268891 (W 0.000555794) | 0.117986 ± 0.000222981 (W 0.000965351) | 0.144885 ± 0.000637087 (W 0.000993753) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100257 ± 0.000260256 (W 0.000243249) | 0.122886 ± 0.000498036 (W 0.00137741) | 0.139336 ± 0.000327159 (W 0.000455565) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00174 ± 4.04145e-05 (W 6.67083e-05) | 0.00331 ± 6.35085e-06 (W 4.15933e-05) | 0.00449 ± 9.50438e-06 (W 2.78604e-05) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00715 ± 7.37111e-05 (W 2.64821e-05) | 0.018979 ± 0.000990468 (W 0.00114255) | 0.01088 ± 0.000182237 (W 0.000176177) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020879 ± 2.0502e-05 (W 6.34216e-05) | 0.042509 ± 0.000718976 (W 0.00241999) | 0.031409 ± 0.000102632 (W 0.000307977) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047519 ± 0.000166433 (W 9.39111e-05) | 0.064488 ± 0.000786787 (W 0.00169555) | 0.069098 ± 0.000219584 (W 0.000747848) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.156895 ± 0.000100664 (W 0.00057287) | 0.160735 ± 0.000366924 (W 0.00123386) | 0.208093 ± 0.000341028 (W 0.00116742) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.371638 ± 0.00060602 (W 0.00143279) | 0.382568 ± 0.00171797 (W 0.00129192) | 0.495224 ± 0.000712886 (W 0.00143494) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23841 ± 0.00192991 (W 0.00251581) | 1.23715 ± 0.00286178 (W 0.00113535) | 1.60629 ± 0.00421927 (W 0.00350393) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.92048 ± 0.00389573 (W 0.00365138) | 2.91747 ± 0.00247024 (W 0.00477365) | 3.80297 ± 0.0271028 (W 0.00408367) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.0079 ± 0.052946 (W 0.0156124) | 9.93353 ± 0.0283035 (W 0.00507838) | 12.6223 ± 0.00116755 (W 0.0142118) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.385738 ± 0.003918 (W 0.00177611) | 0.558543 ± 0.00126776 (W 0.00152174) | 0.657879 ± 0.00276919 (W 0.00251992) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.409487 ± 0.00232109 (W 0.00248341) | 0.493845 ± 0.00209401 (W 0.00224277) | 0.713988 ± 0.00189474 (W 0.00310376) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.375199 ± 0.00416142 (W 0.00124434) | 0.411087 ± 0.00493154 (W 0.00403409) | 0.499614 ± 0.000605828 (W 0.00217872) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.386208 ± 0.00189514 (W 0.00138309) | 0.397827 ± 0.000836176 (W 0.00215663) | 0.555063 ± 0.000517333 (W 0.00245199) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00173 ± 2.64575e-05 (W 3.60555e-05) | 0.00332 ± 6.35085e-06 (W 3.56959e-05) | 0.00452 ± 1.18462e-05 (W 3.11448e-05) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00709 ± 1.18462e-05 (W 5.53191e-05) | 0.0203 ± 0.000335798 (W 0.00122289) | 0.01092 ± 0.000205508 (W 0.000198558) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02096 ± 1.70392e-05 (W 3.83314e-05) | 0.040879 ± 0.00287249 (W 0.00327951) | 0.031429 ± 0.000263231 (W 0.000700086) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047659 ± 0.000115326 (W 7.36363e-05) | 0.065998 ± 0.00182388 (W 0.00282068) | 0.068607 ± 0.000243476 (W 0.000650461) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.156305 ± 0.000331713 (W 0.000247528) | 0.160055 ± 0.000800021 (W 0.000751878) | 0.208313 ± 0.000855015 (W 0.000959271) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.372768 ± 0.00657876 (W 0.0011472) | 0.382518 ± 0.000837874 (W 0.00120196) | 0.495415 ± 0.00149238 (W 0.00173085) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23715 ± 0.00302989 (W 0.0012878) | 1.23488 ± 0.00193875 (W 0.00232574) | 1.60392 ± 0.00642945 (W 0.00270689) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.93474 ± 0.00366749 (W 0.00187503) | 2.91109 ± 0.00966806 (W 0.00675406) | 3.77016 ± 0.00744981 (W 0.00574265) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.98153 ± 0.0323252 (W 0.0127255) | 9.97719 ± 0.0310577 (W 0.00668597) | 12.6277 ± 0.0133244 (W 0.0128411) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.34494 ± 0.00105565 (W 0.00151568) | 0.987199 ± 0.00862443 (W 0.00630565) | 0.544663 ± 0.000566657 (W 0.0017721) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.412627 ± 0.00296921 (W 0.00219917) | 0.465826 ± 0.00157352 (W 0.00321032) | 0.824864 ± 0.0016978 (W 0.0073751) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.383818 ± 0.00126007 (W 0.0014074) | 0.399438 ± 0.00234259 (W 0.00220533) | 0.554623 ± 0.000579189 (W 0.00714915) | · | 🔵 colmat 1.45× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.375448 ± 0.000320354 (W 0.000992865) | 0.408067 ± 0.00327364 (W 0.00397542) | 0.499834 ± 0.00119221 (W 0.00189085) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1e-05 (W 3.937e-05) | 0.00177 ± 4.04145e-05 (W 0.000252527) | 0.00045 ± 1.1547e-05 (W 1.92354e-05) | 🔵 colmat 2.77× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00196 ± 7.26659e-05 (W 0.00011916) | 0.00567 ± 7.57188e-05 (W 0.000619573) | 0.00288 ± 1e-05 (W 3.49886e-05) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00343 ± 3.60555e-05 (W 2.54951e-05) | 0.019039 ± 0.000460149 (W 0.000614025) | 0.0096 ± 2.58908e-05 (W 3.65828e-05) | 🔵 colmat 5.55× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00685 ± 4.93288e-05 (W 5.1896e-05) | 0.044558 ± 7.15565e-05 (W 0.00336862) | 0.010759 ± 0.00034075 (W 0.000352996) | 🔵 colmat 6.50× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021339 ± 0.000100167 (W 3.59611e-05) | 0.116456 ± 0.00055235 (W 0.0010225) | 0.028819 ± 0.000119304 (W 0.000591735) | 🔵 colmat 5.46× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051108 ± 0.00013 (W 0.00014528) | 0.127606 ± 0.00888288 (W 0.0176517) | 0.063108 ± 7.81025e-05 (W 0.0011515) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158755 ± 0.000211266 (W 0.000309887) | 0.227713 ± 0.000706612 (W 0.00710803) | 0.186854 ± 0.00043086 (W 0.00192423) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.374419 ± 0.00141864 (W 0.0012802) | 0.415707 ± 0.0196549 (W 0.0221177) | 0.429346 ± 0.00740883 (W 0.0043446) | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.88 of the difference) | 🔵 colmat 1.15× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.30066 ± 0.00275349 (W 0.00334232) | 1.29291 ± 0.0043958 (W 0.00506373) | 1.3164 ± 0.0046882 (W 0.00558139) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064638 ± 0.000162891 (W 0.000138283) | 0.177634 ± 0.000468295 (W 0.000569207) | 0.106497 ± 0.00155426 (W 0.000636121) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.049448 ± 0.000182867 (W 0.000119433) | 0.082218 ± 0.00201889 (W 0.00116496) | 0.074358 ± 0.000397304 (W 0.000462644) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.048529 ± 0.000268515 (W 0.000165482) | 0.060818 ± 0.000731186 (W 0.00080286) | 0.061518 ± 0.000442757 (W 0.0001499) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052479 ± 0.000296547 (W 7.64742e-05) | 0.066008 ± 0.000136504 (W 0.00170372) | 0.081887 ± 0.000982573 (W 0.000792691) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1.52753e-05 (W 3.16228e-05) | 0.00176 ± 7.02377e-05 (W 0.00058815) | 0.00044 ± 1.1547e-05 (W 2.07364e-05) | 🔵 colmat 2.79× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00198 ± 0.000115803 (W 7.9995e-05) | 0.005959 ± 0.000216449 (W 0.000702427) | 0.00288 ± 1e-05 (W 2.35627e-05) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00337 ± 2.64575e-05 (W 8.58487e-05) | 0.01956 ± 0.000474402 (W 0.000577775) | 0.00961 ± 1.1547e-05 (W 2.63306e-05) | 🔵 colmat 5.80× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006739 ± 3.23574e-05 (W 7.40486e-05) | 0.044718 ± 0.00103337 (W 0.0038508) | 0.010709 ± 0.000302655 (W 0.000651286) | 🔵 colmat 6.64× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021249 ± 5.7735e-07 (W 3.79117e-05) | 0.114997 ± 0.000953808 (W 0.024379) | 0.028639 ± 0.000906495 (W 0.000682481) | 🔵 colmat 5.41× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.050969 ± 0.000119081 (W 0.000140336) | 0.129576 ± 0.00653854 (W 0.0111114) | 0.062698 ± 0.000315119 (W 0.000925403) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158235 ± 0.000667757 (W 0.000275594) | 0.228302 ± 0.00187347 (W 0.00474251) | 0.185575 ± 0.000956246 (W 0.00254448) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.373328 ± 0.00306681 (W 0.00127132) | 0.437797 ± 0.00980162 (W 0.0173879) | 0.418246 ± 0.00610945 (W 0.00179338) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.29935 ± 0.00360373 (W 0.00725355) | 1.29578 ± 0.00194623 (W 0.00489286) | 1.32085 ± 0.00123074 (W 0.00687188) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084757 ± 0.000131607 (W 0.000106585) | 0.241442 ± 0.000890157 (W 0.00409124) | 0.086177 ± 0.000247643 (W 0.000166998) | 🔵 colmat 2.85× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.057968 ± 0.000240069 (W 0.000199073) | 0.067178 ± 0.000595175 (W 0.000549982) | 0.091668 ± 0.00290839 (W 0.00165323) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052628 ± 4.72582e-05 (W 9.46044e-05) | 0.064818 ± 0.000648614 (W 0.00162611) | 0.081398 ± 0.000903899 (W 0.00147074) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.048328 ± 5.27289e-05 (W 5.49836e-05) | 0.060269 ± 9.70069e-05 (W 0.000775394) | 0.061618 ± 0.0004996 (W 0.000148728) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001729 ± 3.06649e-05 (W 3.73524e-05) | 0.00278 ± 9.29157e-05 (W 0.000222329) | 0.00226 ± 1.52753e-05 (W 2.19363e-05) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00392 ± 3.05505e-05 (W 5.01996e-05) | 0.0134 ± 0.00048 (W 0.000601539) | 0.00501 ± 9.53939e-05 (W 5.80517e-05) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01084 ± 6.9282e-05 (W 2.75372e-05) | 0.043129 ± 0.000512728 (W 0.000912587) | 0.014769 ± 0.000191398 (W 0.000262738) | 🔵 colmat 3.98× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025379 ± 3.05505e-05 (W 5.34528e-05) | 0.054158 ± 0.000988534 (W 0.0063842) | 0.031529 ± 4.72582e-05 (W 0.000376404) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.078067 ± 7.08543e-05 (W 6.8828e-05) | 0.109047 ± 0.00164172 (W 0.00149261) | 0.089117 ± 0.000501717 (W 0.00117712) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.183874 ± 0.000130908 (W 0.00024681) | 0.210374 ± 0.0013214 (W 0.00704429) | 0.210003 ± 0.000631047 (W 0.00200564) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.616531 ± 0.00152454 (W 0.00100455) | 0.618591 ± 0.000937781 (W 0.00339726) | 0.660589 ± 0.00125734 (W 0.00237978) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47688 ± 0.00116052 (W 0.0033833) | 1.47953 ± 0.00134942 (W 0.00344445) | 1.70382 ± 0.014004 (W 0.00411968) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.95309 ± 0.00476532 (W 0.00606328) | 4.95464 ± 0.00488703 (W 0.00613816) | 5.24257 ± 0.0163874 (W 0.00555649) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209133 ± 0.000605318 (W 0.000902985) | 0.281271 ± 0.001375 (W 0.000980894) | 0.266662 ± 0.00385111 (W 0.00176928) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.207153 ± 0.000142116 (W 0.0012004) | 0.263612 ± 0.000272446 (W 0.00149445) | 0.333539 ± 0.0112602 (W 0.0137891) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.198624 ± 0.000422177 (W 0.000989505) | 0.218493 ± 0.000839593 (W 0.00192853) | 0.224323 ± 0.000457967 (W 0.00105831) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194384 ± 0.00131651 (W 0.00123125) | 0.204623 ± 0.00145255 (W 0.00130343) | 0.241573 ± 0.000555188 (W 0.00205552) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00146 ± 5.7735e-05 (W 4.66905e-05) | 0.00276 ± 0.00010583 (W 0.000121943) | 0.00226 ± 1.1547e-05 (W 2.50998e-05) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00393 ± 3.05505e-05 (W 3.66224e-05) | 0.0133 ± 0.000144742 (W 0.000956798) | 0.00503 ± 5.56776e-05 (W 5.89254e-05) | 🔵 colmat 3.38× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010899 ± 4.64794e-05 (W 4.14162e-05) | 0.043169 ± 0.000534874 (W 0.00837038) | 0.015 ± 0.000143807 (W 0.000161673) | 🔵 colmat 3.96× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025519 ± 7.93725e-05 (W 6.00608e-05) | 0.042369 ± 0.00981186 (W 0.00866794) | 0.031649 ± 0.000133167 (W 0.000468273) | · | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078088 ± 4.6694e-05 (W 8.90067e-05) | 0.110697 ± 0.00312449 (W 0.00125026) | 0.088757 ± 0.000356791 (W 0.00146167) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.184044 ± 0.000360879 (W 0.000282227) | 0.213633 ± 0.00287869 (W 0.00164476) | 0.207213 ± 0.00109958 (W 0.00144994) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.61573 ± 0.000470156 (W 0.00145764) | 0.61877 ± 0.00215652 (W 0.00226512) | 0.660539 ± 0.00248091 (W 0.00131916) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47857 ± 0.00155618 (W 0.00296475) | 1.4765 ± 0.0016163 (W 0.00370563) | 1.62819 ± 0.0055688 (W 0.00405233) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.95784 ± 0.000846778 (W 0.00350988) | 4.94684 ± 0.0110391 (W 0.00537783) | 5.2103 ± 0.014588 (W 0.00313242) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202483 ± 0.000110907 (W 0.00149502) | 0.510704 ± 0.00310091 (W 0.00500224) | 0.244952 ± 0.000429616 (W 0.00109739) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.206504 ± 0.00169233 (W 0.00222124) | 0.235143 ± 0.00148702 (W 0.00122512) | 0.33963 ± 0.000961846 (W 0.027314) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.195144 ± 0.00239174 (W 0.00124572) | 0.203994 ± 0.000511892 (W 0.00120705) | 0.242313 ± 0.000424237 (W 0.000884009) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196974 ± 0.00243956 (W 0.000913373) | 0.217944 ± 0.000446218 (W 0.00207153) | 0.224923 ± 0.000242693 (W 0.00101721) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |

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
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-openblas-4t --job-id 4617 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T053241Z-p281.5-after-colmat-kernels-openblas-4t/`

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
  - 4T: min 2000000 kHz, mean 2937199.192 kHz, median 2968042.5 kHz; max 43 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1214 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (62 sample(s) across 7 cell(s); recorded; run kept).**
</details>

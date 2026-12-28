# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T02:27:36.975388Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.64%, worst 97.13% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 89 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.27%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00099 ± 2.3094e-05 (W 2.70185e-05) | 0.00095 ± 5.7735e-06 (W 3.34664e-05) | 0.003 ± 1.1547e-05 (W 5.06952e-05) | · | 🔵 colmat 3.03× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00638 ± 2.95014e-05 (W 4.41271e-05) | 0.00632 ± 2.3094e-05 (W 6.29857e-05) | 0.016169 ± 2.47049e-05 (W 5.14519e-05) | · | 🔵 colmat 2.53× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019929 ± 3.59212e-05 (W 6.06984e-05) | 0.019939 ± 1.73205e-05 (W 5.65004e-05) | 0.041919 ± 7.55667e-05 (W 3.56833e-05) | · | 🔵 colmat 2.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047969 ± 9.9985e-05 (W 0.00011585) | 0.048019 ± 5.91636e-05 (W 0.000119148) | 0.112847 ± 0.00061743 (W 0.000740908) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.159945 ± 0.000628039 (W 0.000975428) | 0.159765 ± 0.000972471 (W 0.000920744) | 0.32163 ± 0.00113852 (W 0.00106432) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.382899 ± 0.00169868 (W 0.00191773) | 0.379778 ± 0.00201584 (W 0.00168575) | 0.819595 ± 0.0101854 (W 0.00176281) | · | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25989 ± 0.00697768 (W 0.00328214) | 1.26215 ± 0.00894559 (W 0.00435726) | 2.48686 ± 0.00274932 (W 0.0014269) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94293 ± 0.00728793 (W 0.00376967) | 2.94475 ± 0.0104686 (W 0.00389978) | 7.04783 ± 0.0762967 (W 0.0152321) | · | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.1205 ± 0.0359184 (W 0.00714191) | 10.0832 ± 0.0364719 (W 0.00925234) | 20.0078 ± 0.0352431 (W 0.0237793) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.534299 ± 0.00586838 (W 0.00217721) | 0.53383 ± 0.00403137 (W 0.00162784) | 0.934469 ± 0.000944986 (W 0.00114694) | · | 🔵 colmat 1.75× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.49801 ± 0.00315487 (W 0.00349195) | 0.50207 ± 0.00198228 (W 0.00213122) | 1.12034 ± 0.00698286 (W 0.0170268) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.387598 ± 0.00486364 (W 0.00143944) | 0.384872 ± 0.00183426 (W 0.00133806) | 1.00022 ± 0.000992443 (W 0.0114117) | · | 🔵 colmat 2.58× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.411747 ± 0.00075082 (W 0.00172131) | 0.411927 ± 0.00111639 (W 0.00157238) | 0.828462 ± 0.000816861 (W 0.000455076) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 2.88675e-05 (W 2.93292e-05) | 0.00096 ± 1e-05 (W 2.94958e-05) | 0.003 ± 9.50438e-06 (W 5.79241e-05) | · | 🔵 colmat 3.06× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00632 ± 2.82902e-05 (W 4.23226e-05) | 0.00636 ± 3.21455e-05 (W 4.89306e-05) | 0.01614 ± 2.08167e-05 (W 4.44218e-05) | · | 🔵 colmat 2.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019859 ± 5.83124e-05 (W 0.000953721) | 0.019839 ± 0.000112962 (W 2.68756e-05) | 0.041879 ± 6.87047e-05 (W 7.71317e-05) | · | 🔵 colmat 2.11× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047979 ± 0.000289673 (W 9.45267e-05) | 0.047888 ± 0.000251595 (W 0.000127982) | 0.111066 ± 0.000347937 (W 0.000591939) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.160535 ± 0.00107109 (W 0.0013103) | 0.160385 ± 0.000285832 (W 0.00125543) | 0.32075 ± 0.000935165 (W 0.00109521) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.382629 ± 0.00213972 (W 0.00139617) | 0.384119 ± 0.00397853 (W 0.00161055) | 0.800495 ± 0.0124929 (W 0.00139534) | · | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25892 ± 0.00490145 (W 0.00157916) | 1.25563 ± 0.00736315 (W 0.00127957) | 2.48213 ± 0.00456478 (W 0.00169466) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94836 ± 0.0050917 (W 0.00213374) | 2.94962 ± 0.00894547 (W 0.00122001) | 6.96429 ± 0.0492766 (W 0.0111949) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.0767 ± 0.0138683 (W 0.00457538) | 10.0911 ± 0.0299594 (W 0.01113) | 19.9602 ± 0.0985133 (W 0.163032) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.357603 ± 0.000835979 (W 0.00149315) | 0.357163 ± 0.00492611 (W 0.00120003) | 1.5997 ± 0.00722507 (W 0.00212267) | · | 🔵 colmat 4.47× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.502044 ± 0.00255167 (W 0.00274832) | 0.500084 ± 0.00179611 (W 0.00460668) | 1.13178 ± 0.0214573 (W 0.00889855) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.413467 ± 0.00202676 (W 0.00109784) | 0.414302 ± 0.00117553 (W 0.00172129) | 0.829273 ± 0.00199494 (W 0.00119313) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.386467 ± 0.000208423 (W 0.00135699) | 0.387298 ± 0.0129948 (W 0.00127504) | 0.996879 ± 0.00327154 (W 0.000534726) | · | 🔵 colmat 2.58× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00332 ± 9.50438e-06 (W 2.80036e-05) | 0.0033 ± 1.52753e-05 (W 3.34664e-05) | 0.007489 ± 3.98372e-05 (W 9.00011e-05) | · | 🔵 colmat 2.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023449 ± 0.00017493 (W 5.13537e-05) | 0.02345 ± 5.48361e-05 (W 4.14632e-05) | 0.054569 ± 0.00072499 (W 0.000593174) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077718 ± 5.50757e-05 (W 6.95938e-05) | 0.077967 ± 0.000251064 (W 0.000786507) | 0.182155 ± 0.00175244 (W 0.00321769) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186184 ± 0.000984733 (W 0.00115475) | 0.187484 ± 0.00193388 (W 0.00123102) | 0.431237 ± 0.00112454 (W 0.00225513) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.617261 ± 0.00175023 (W 0.0013426) | 0.62013 ± 0.00127398 (W 0.00128981) | 1.42761 ± 0.00719042 (W 0.00936091) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.4694 ± 0.00585733 (W 0.00102224) | 1.4725 ± 0.00234877 (W 0.0019729) | 3.42112 ± 0.0119005 (W 0.0214197) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.87305 ± 0.0120847 (W 0.00181006) | 4.8621 ± 0.0125618 (W 0.00398163) | 11.3467 ± 0.013358 (W 0.0184235) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5513 ± 0.0230407 (W 0.00594491) | 11.5597 ± 0.0147777 (W 0.0109076) | 27.0231 ± 0.0250267 (W 0.0403581) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.8092 ± 0.104126 (W 0.027368) | 39.8602 ± 0.0932938 (W 0.0298089) | 91.3082 ± 0.157589 (W 0.0796344) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.50232 ± 0.012609 (W 0.00239168) | 1.49045 ± 0.007783 (W 0.0044167) | 3.6573 ± 0.055674 (W 0.0111556) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.59846 ± 0.0216723 (W 0.00306391) | 1.60376 ± 0.0360486 (W 0.00284009) | 3.91027 ± 0.00266366 (W 0.0138808) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.49722 ± 0.00773305 (W 0.00128558) | 1.49213 ± 0.00498747 (W 0.00144003) | 3.44488 ± 0.00963482 (W 0.00757586) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51539 ± 0.00232224 (W 0.00257757) | 1.52932 ± 0.00317324 (W 0.00165465) | 3.74421 ± 0.00434338 (W 0.00917016) | · | 🔵 colmat 2.47× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00332 ± 0 (W 2.96648e-05) | 0.00331 ± 5.7735e-06 (W 2.50839e-05) | 0.007529 ± 8.41843e-05 (W 0.000127099) | · | 🔵 colmat 2.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023439 ± 9.07377e-05 (W 3.51184e-05) | 0.023509 ± 9.76746e-05 (W 4.97715e-05) | 0.054898 ± 0.000677252 (W 0.000867288) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077778 ± 0.000138023 (W 8.36678e-05) | 0.078168 ± 0.00034844 (W 0.000870364) | 0.182085 ± 0.00184788 (W 0.00250907) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185194 ± 0.000946907 (W 0.00121597) | 0.186884 ± 0.00136209 (W 0.000928856) | 0.433166 ± 0.00371486 (W 0.00407795) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.614821 ± 0.00247388 (W 0.00133108) | 0.617351 ± 0.00336314 (W 0.00113199) | 1.42776 ± 0.00704417 (W 0.00739848) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.47164 ± 0.0020014 (W 0.00101689) | 1.46839 ± 0.00136101 (W 0.00152799) | 3.39857 ± 0.0114062 (W 0.0125447) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.88745 ± 0.0180263 (W 0.00102298) | 4.89801 ± 0.0290932 (W 0.00196961) | 11.3082 ± 0.0138394 (W 0.0282961) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5309 ± 0.00410725 (W 0.00617786) | 11.548 ± 0.0241498 (W 0.00965896) | 26.7664 ± 0.0623692 (W 0.0219711) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.7535 ± 0.0435426 (W 0.0673322) | 39.8466 ± 0.0851187 (W 0.0279055) | 91.371 ± 0.0921651 (W 0.114855) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35479 ± 0.00250859 (W 0.00143999) | 1.35545 ± 0.00173111 (W 0.00211996) | 3.48581 ± 0.00783742 (W 0.0065773) | · | 🔵 colmat 2.57× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.59886 ± 0.00318519 (W 0.00286676) | 1.5974 ± 0.00215958 (W 0.00659168) | 3.87405 ± 0.00773227 (W 0.0431248) | · | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.51427 ± 0.00406195 (W 0.00119669) | 1.52501 ± 0.00775751 (W 0.00152083) | 3.59546 ± 0.0117657 (W 0.00849615) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48841 ± 0.00743561 (W 0.00098325) | 1.49747 ± 0.00276476 (W 0.00252693) | 3.44877 ± 0.00175445 (W 0.00609388) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.000589 ± 1.70392e-05 (W 2.4499e-05) | 0.00054 ± 1.73205e-05 (W 3.39116e-05) | 0.00114 ± 5.7735e-06 (W 4.30116e-05) | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.70 of the difference) | 🔵 colmat 1.94× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 1.52753e-05 (W 3.42053e-05) | 0.00328 ± 3.05505e-05 (W 2.58844e-05) | 0.00739 ± 3.51188e-05 (W 0.000160758) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00988 ± 6.08276e-06 (W 2.1312e-05) | 0.00985 ± 1.78979e-05 (W 4.26533e-05) | 0.023519 ± 3.05505e-05 (W 0.000302311) | · | 🔵 colmat 2.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024569 ± 5.50757e-05 (W 0.000102598) | 0.024649 ± 5.68624e-05 (W 0.000180295) | 0.055608 ± 0.000596113 (W 0.000949636) | · | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077798 ± 0.000226223 (W 0.000775882) | 0.077948 ± 0.000242323 (W 0.000207314) | 0.184905 ± 0.00187358 (W 0.00218644) | · | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186954 ± 0.00109098 (W 0.00108226) | 0.187725 ± 0.000773996 (W 0.00102834) | 0.432176 ± 0.00152073 (W 0.0052678) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.622261 ± 0.00355113 (W 0.00140698) | 0.62393 ± 0.00422993 (W 0.00177836) | 1.43268 ± 0.00113447 (W 0.00434529) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.46349 ± 0.00116663 (W 0.0020308) | 1.46561 ± 0.00179287 (W 0.00222825) | 3.39076 ± 0.00832689 (W 0.0084837) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03169 ± 0.0153818 (W 0.00138414) | 5.0981 ± 0.0443202 (W 0.00347718) | 11.3179 ± 0.016487 (W 0.0254671) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.229493 ± 0.00437601 (W 0.00104962) | 0.235103 ± 0.00127763 (W 0.00125844) | 0.484424 ± 0.000803381 (W 0.00198893) | · | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.195194 ± 0.00997191 (W 0.00142386) | 0.194744 ± 0.00016553 (W 0.00124153) | 0.441816 ± 0.000535831 (W 0.00183098) | · | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.186014 ± 0.0014638 (W 0.000946101) | 0.199763 ± 0.00132425 (W 0.0015293) | 0.450346 ± 0.000488539 (W 0.00188835) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.207464 ± 0.000707043 (W 0.000921629) | 0.206673 ± 0.00134894 (W 0.00124346) | 0.483265 ± 0.00250885 (W 0.00218675) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 5.7735e-06 (W 2.44949e-05) | 0.00054 ± 2.88675e-05 (W 2.77489e-05) | 0.00116 ± 1.73205e-05 (W 4.27785e-05) | · | 🔵 colmat 2.04× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003059 ± 1.00167e-05 (W 3.20936e-05) | 0.00329 ± 1.95021e-05 (W 3.07441e-05) | 0.007439 ± 2.0664e-05 (W 5.71244e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00985 ± 0 (W 3.57113e-05) | 0.009889 ± 4.04145e-05 (W 2.57934e-05) | 0.023609 ± 0.000271232 (W 0.000466524) | · | 🔵 colmat 2.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024639 ± 0.000130512 (W 0.000159434) | 0.024609 ± 6.08276e-05 (W 0.00016308) | 0.055729 ± 0.000500297 (W 0.000997994) | · | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077518 ± 0.000233232 (W 0.000790585) | 0.077627 ± 0.000256379 (W 0.000123273) | 0.180894 ± 0.00167985 (W 0.00170265) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186765 ± 0.000115182 (W 0.00108142) | 0.187504 ± 0.000250067 (W 0.000834895) | 0.430217 ± 0.00220523 (W 0.00497491) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.624658 ± 0.0034724 (W 0.00179259) | 0.621858 ± 0.00365228 (W 0.00123689) | 1.4308 ± 0.00900472 (W 0.00693493) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.46164 ± 0.00202071 (W 0.00144878) | 1.46813 ± 0.0110337 (W 0.00139834) | 3.37827 ± 0.0104429 (W 0.013533) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03463 ± 0.0268009 (W 0.00439466) | 5.03312 ± 0.0379211 (W 0.00463461) | 11.279 ± 0.0114992 (W 0.0209206) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.337308 ± 0.000568912 (W 0.00129625) | 0.336659 ± 0.00137041 (W 0.00122526) | 0.516123 ± 0.00321193 (W 0.0018986) | · | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.217914 ± 0.00227938 (W 0.0015377) | 0.218442 ± 0.00125109 (W 0.00139395) | 1.01961 ± 0.0266101 (W 0.00433499) | · | 🔵 colmat 4.68× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.205423 ± 0.000695006 (W 0.00128989) | 0.207724 ± 0.000337471 (W 0.00133009) | 0.486315 ± 0.00149067 (W 0.00202929) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.188954 ± 0.00233668 (W 0.0011243) | 0.198394 ± 0.000534883 (W 0.00142475) | 0.449036 ± 0.00110304 (W 0.0019508) | · | 🔵 colmat 2.38× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00166 ± 5.7735e-06 (W 2.94958e-05) | 0.001629 ± 5.50757e-06 (W 3e-05) | 0.00371 ± 6.55744e-05 (W 6.40952e-05) | · | 🔵 colmat 2.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0123 ± 5.03322e-05 (W 3.22847e-05) | 0.012279 ± 4.0501e-05 (W 4.17049e-05) | 0.027569 ± 6.35085e-05 (W 0.000318423) | · | 🔵 colmat 2.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038739 ± 5.50757e-05 (W 4.9982e-05) | 0.038739 ± 7.50555e-05 (W 4.32342e-05) | 0.089647 ± 0.00100808 (W 0.00107808) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091237 ± 7.55006e-05 (W 0.000161147) | 0.090847 ± 0.000216264 (W 0.000855886) | 0.213153 ± 0.000521059 (W 0.00482317) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.306701 ± 0.000301755 (W 0.00100095) | 0.30626 ± 0.00107435 (W 0.000885602) | 0.720648 ± 0.00634145 (W 0.0133441) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.732007 ± 0.000954226 (W 0.00430059) | 0.735505 ± 0.00286415 (W 0.00117717) | 1.69507 ± 0.00847103 (W 0.00683731) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.43246 ± 0.00776906 (W 0.00205679) | 2.43479 ± 0.00455423 (W 0.00282027) | 5.64779 ± 0.006958 (W 0.0210566) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.75182 ± 0.002825 (W 0.00971971) | 5.74494 ± 0.00885559 (W 0.0064414) | 13.4914 ± 0.0286977 (W 0.0214336) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.5905 ± 0.00683447 (W 0.00809385) | 19.5932 ± 0.0480574 (W 0.0237024) | 45.1553 ± 0.0551458 (W 0.0489521) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.761664 ± 0.00523722 (W 0.00176008) | 0.762695 ± 0.00379062 (W 0.00193755) | 1.75347 ± 0.0214266 (W 0.00473508) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.803315 ± 0.00397954 (W 0.0102223) | 0.802063 ± 0.00440899 (W 0.00526885) | 1.94527 ± 0.0491704 (W 0.0380221) | · | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.771086 ± 0.000410208 (W 0.000944362) | 0.771366 ± 0.000792692 (W 0.00140912) | 1.71778 ± 0.00173259 (W 0.00607989) | · | 🔵 colmat 2.23× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.760686 ± 0.00314102 (W 0.00113415) | 0.761446 ± 0.00686967 (W 0.00138182) | 1.78611 ± 0.00568738 (W 0.00732782) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00166 ± 2e-05 (W 1.92354e-05) | 0.0016 ± 1e-05 (W 2.19089e-05) | 0.00374 ± 5.45619e-05 (W 4.66905e-05) | · | 🔵 colmat 2.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012259 ± 3.04467e-05 (W 3.85655e-05) | 0.01226 ± 3.00056e-05 (W 5.81317e-05) | 0.027459 ± 0.000123977 (W 0.000572695) | · | 🔵 colmat 2.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038879 ± 7.50555e-05 (W 5.55446e-05) | 0.038808 ± 8.46778e-05 (W 0.00103003) | 0.091557 ± 5.70117e-05 (W 0.0014489) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091347 ± 0.000453884 (W 6.44205e-05) | 0.091078 ± 0.000240901 (W 6.89289e-05) | 0.212363 ± 0.00247946 (W 0.00238831) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.306334 ± 0.00130697 (W 0.00134878) | 0.30653 ± 0.00134384 (W 0.00139761) | 0.714087 ± 0.00260668 (W 0.00576501) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.734796 ± 0.00220216 (W 0.00110233) | 0.731906 ± 0.0014029 (W 0.00169881) | 1.69723 ± 0.00812504 (W 0.00590931) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.44052 ± 0.00617105 (W 0.00295675) | 2.43944 ± 0.00796426 (W 0.00221918) | 5.65822 ± 0.00723951 (W 0.0175508) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.73969 ± 0.0101864 (W 0.00517379) | 5.74474 ± 0.0114516 (W 0.00987189) | 13.5151 ± 0.037388 (W 0.0297103) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.6099 ± 0.0239157 (W 0.0136348) | 19.5839 ± 0.0198918 (W 0.0149737) | 45.1065 ± 0.0321743 (W 0.0932095) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.798255 ± 0.00129248 (W 0.0021875) | 0.799475 ± 0.00235732 (W 0.00192246) | 1.74226 ± 0.0026238 (W 0.00230681) | · | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.799254 ± 0.00566765 (W 0.00259325) | 0.805615 ± 0.00606685 (W 0.00201081) | 1.89348 ± 0.040452 (W 0.0317219) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.760084 ± 0.00315842 (W 0.00136706) | 0.759934 ± 0.00304879 (W 0.0013768) | 1.78776 ± 0.00651893 (W 0.0105473) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.771276 ± 0.00353127 (W 0.00222359) | 0.771036 ± 0.000997514 (W 0.00214121) | 1.71793 ± 0.00223616 (W 0.00505733) | · | 🔵 colmat 2.23× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00445 ± 6.39296e-05 (W 3.63483e-05) | 0.00527 ± 2.08167e-05 (W 2.40666e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00579 ± 0.000120554 (W 7.3954e-05) | 0.00515 ± 3.751e-05 (W 4.39568e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.015009 ± 0.000109986 (W 7.03584e-05) | 0.02224 ± 0.000136297 (W 6.38929e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.018819 ± 0.000587444 (W 0.000787716) | 0.0172 ± 8.14269e-05 (W 5.85175e-05) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.033389 ± 0.000130128 (W 7.64853e-05) | 0.052148 ± 0.000436425 (W 0.00014749) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.047079 ± 6.64605e-05 (W 0.00155487) | 0.041989 ± 0.00037421 (W 0.00023078) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.059988 ± 0.000166233 (W 0.000130461) | 0.166965 ± 0.000981037 (W 0.00195325) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.072607 ± 0.000651258 (W 0.000313787) | 0.081367 ± 0.000512172 (W 0.00106366) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.284631 ± 0.00129329 (W 0.00106448) | 1.60811 ± 0.00465983 (W 0.0042849) | - | 🔵 colmat 5.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.520484 ± 0.00117001 (W 0.00253293) | 0.623251 ± 0.0095797 (W 0.00260953) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.8291 ± 0.0041219 (W 0.00294477) | 13.5814 ± 0.140633 (W 0.0242997) | - | 🔵 colmat 7.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.69257 ± 0.0223772 (W 0.00353576) | 5.34411 ± 0.0243909 (W 0.00688699) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.181654 ± 0.000772147 (W 0.00139445) | 0.550683 ± 0.00274622 (W 0.00276265) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.188354 ± 0.00549567 (W 0.00128397) | 0.285781 ± 0.00220557 (W 0.00315179) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.59762 ± 0.0287052 (W 0.0141683) | 24.9238 ± 0.0929927 (W 0.0399917) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.84868 ± 0.0953495 (W 0.0210236) | 10.1289 ± 0.00369159 (W 0.0282132) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.0663 ± 0.01127 (W 0.00456432) | 70.1421 ± 1.35631 (W 0.0658014) | - | 🔵 colmat 13.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 8.06673 ± 0.0749755 (W 0.0921635) | 12.6071 ± 0.217604 (W 0.00686388) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.159465 ± 0.000215948 (W 0.000986398) | 2.09716 ± 0.00212106 (W 0.0080706) | - | 🔵 colmat 13.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.246192 ± 0.00246066 (W 0.00131288) | 0.316361 ± 0.00387226 (W 0.0017611) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006659 ± 1.51767e-05 (W 3.35142e-05) | 0.005879 ± 1.53948e-05 (W 4.99219e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0084 ± 6.45523e-05 (W 6.01855e-05) | 0.00726 ± 5.50757e-05 (W 2.94143e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029939 ± 0.000291433 (W 4.80021e-05) | 0.02804 ± 0.00038308 (W 8.80693e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035349 ± 5.68624e-05 (W 0.00011077) | 0.031539 ± 0.000365559 (W 0.000160094) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.083878 ± 0.000166934 (W 0.000157991) | 0.080318 ± 0.000495008 (W 0.000830715) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.099257 ± 0.000384231 (W 0.00146077) | 0.090597 ± 0.000391535 (W 0.000227733) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.210434 ± 0.00131103 (W 0.000923237) | 0.218243 ± 0.00186066 (W 0.00145834) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.202784 ± 0.00236121 (W 0.00115499) | 0.207793 ± 0.00113171 (W 0.00131814) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.33778 ± 0.00383101 (W 0.00187354) | 2.12392 ± 0.010571 (W 0.00565819) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.43647 ± 0.00573599 (W 0.00345166) | 2.00201 ± 0.0110155 (W 0.00552706) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 10.5471 ± 0.027208 (W 0.0146823) | 17.3188 ± 0.0232425 (W 0.0202488) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.8314 ± 0.0297948 (W 0.0333947) | 17.1065 ± 0.64602 (W 0.646144) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.583052 ± 0.0170653 (W 0.00153702) | 0.816555 ± 0.0080846 (W 0.00200778) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.496985 ± 0.00313334 (W 0.00143647) | 0.542843 ± 0.00320386 (W 0.00727375) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 29.7459 ± 0.187121 (W 0.0442798) | 58.675 ± 0.118094 (W 0.04555) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 29.0387 ± 0.464736 (W 0.2446) | 33.8912 ± 0.0694932 (W 0.0347243) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 29.4172 ± 0.0154674 (W 0.0305804) | 30.9877 ± 0.0336744 (W 0.00917632) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 34.1236 ± 0.458301 (W 0.631966) | 47.2775 ± 0.339802 (W 0.127649) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.450376 ± 0.0184314 (W 0.00131321) | 0.516314 ± 0.000501109 (W 0.00146572) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.762276 ± 0.420446 (W 0.00125251) | 0.814444 ± 0.00927799 (W 0.0027815) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00257 ± 1.52753e-05 (W 8.94427e-06) | 0.00268 ± 3.4641e-05 (W 8.94427e-06) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00217 ± 5.7735e-06 (W 3.1305e-05) | 0.00215 ± 9.86577e-05 (W 2.30217e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00852 ± 4.50925e-05 (W 3.24992e-05) | 0.01904 ± 0.000112281 (W 3.34709e-05) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00756 ± 1e-05 (W 4.79291e-05) | 0.010019 ± 5.04017e-05 (W 2.57915e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017949 ± 8.68351e-05 (W 6.91397e-05) | 0.101326 ± 0.0001764 (W 8.04873e-05) | - | 🔵 colmat 5.65× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.016479 ± 0.000136932 (W 7.27207e-05) | 0.020439 ± 0.000880765 (W 6.16539e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.031689 ± 0.000128582 (W 0.000132212) | 0.181615 ± 0.000220273 (W 0.000624459) | - | 🔵 colmat 5.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.033569 ± 0.000217025 (W 0.000211943) | 0.039329 ± 0.00137773 (W 0.0001255) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.162404 ± 0.000218152 (W 0.00097708) | 0.501415 ± 0.000490643 (W 0.0024764) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.169225 ± 0.0018985 (W 0.000878984) | 0.205684 ± 0.00328596 (W 0.00134171) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.00363 ± 0.00211425 (W 0.00121002) | 2.14059 ± 0.00680078 (W 0.00721173) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.05233 ± 0.00639043 (W 0.00153017) | 1.78566 ± 0.0225722 (W 0.00392248) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00051 ± 1e-05 (W 1.34164e-05) | 0.00045 ± 5.7735e-06 (W 1.34164e-05) | 0.00036 ± 5.7735e-06 (W 1.67332e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.42× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00113 ± 1.52753e-05 (W 1.64317e-05) | 0.00104 ± 1.73205e-05 (W 1.58114e-05) | 0.00074 ± 5.7735e-06 (W 1.81659e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.53× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00197 ± 4.45758e-05 (W 4.26872e-05) | 0.00186 ± 1.52753e-05 (W 3.28634e-05) | 0.00123 ± 0 (W 1.67332e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.81 of the difference) | 🔴 colmat 1.60× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00285 ± 2.02567e-05 (W 2.99199e-05) | 0.00273 ± 1e-05 (W 6.57206e-05) | 0.00183 ± 5.7735e-06 (W 2.50998e-05) | · | 🔴 colmat 1.56× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00837 ± 4.56107e-05 (W 0.000181797) | 0.00832 ± 0.000175784 (W 0.000159123) | 0.00523 ± 2.64575e-05 (W 2.44949e-05) | · | 🔴 colmat 1.60× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.030329 ± 0.000133167 (W 0.000161351) | 0.029589 ± 0.000185203 (W 0.000242899) | 0.02152 ± 0.000359097 (W 0.000315135) | · | 🔴 colmat 1.41× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00481 ± 2.88675e-05 (W 3.27109e-05) | 0.00577 ± 3.05505e-05 (W 2.34521e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00668 ± 8.54225e-05 (W 4.77933e-05) | 0.00575 ± 9.53939e-05 (W 0.00014122) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01443 ± 0.000121025 (W 7.89696e-05) | 0.023099 ± 6.71342e-05 (W 6.51483e-05) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02035 ± 9.45163e-05 (W 3.79645e-05) | 0.017999 ± 7.63763e-05 (W 5.24242e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.030039 ± 0.000215019 (W 9.38946e-05) | 0.051978 ± 6.65833e-05 (W 0.000101328) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.048248 ± 0.000150401 (W 0.00162699) | 0.041799 ± 0.000208087 (W 0.0016323) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.054728 ± 0.000301458 (W 0.000102265) | 0.116216 ± 0.000728311 (W 0.003301) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.074098 ± 0.000153948 (W 0.00020048) | 0.080968 ± 0.000680243 (W 0.00145218) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.246242 ± 0.000391957 (W 0.00185807) | 1.16738 ± 0.0074378 (W 0.00568376) | - | 🔵 colmat 4.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.357279 ± 0.000844405 (W 0.00128145) | 0.442326 ± 0.00172614 (W 0.00234836) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.55919 ± 0.00497686 (W 0.00352589) | 9.16083 ± 0.0251087 (W 0.0143325) | - | 🔵 colmat 5.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.96272 ± 0.0220588 (W 0.00422399) | 4.42538 ± 0.0135998 (W 0.00718616) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01266 ± 3.52184e-05 (W 7.54142e-05) | 0.018929 ± 8.94446e-05 (W 8.055e-05) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.045329 ± 8.17333e-05 (W 0.000108237) | 0.085558 ± 0.00012822 (W 0.00113996) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.088347 ± 0.00111073 (W 0.000214735) | 0.183944 ± 0.000472476 (W 0.000171308) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.150645 ± 0.000670099 (W 0.000875222) | 0.33542 ± 0.000429648 (W 0.0015402) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.807174 ± 0.00261733 (W 0.00122902) | 1.70141 ± 0.0139906 (W 0.00505393) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.23243 ± 0.0292334 (W 0.0105805) | 12.3837 ± 0.067626 (W 0.0208831) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.488715 ± 0.00490325 (W 0.00209819) | 1.16306 ± 0.00297766 (W 0.00404415) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 13.0919 ± 0.0447415 (W 0.0685565) | 46.8403 ± 0.155173 (W 0.083113) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 12.5826 ± 0.666115 (W 0.0181681) | 12.3839 ± 0.0387089 (W 0.0211826) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.561503 ± 0.000980668 (W 0.00288506) | 0.574223 ± 0.00339191 (W 0.00499301) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.020509 ± 1.57162e-05 (W 0.000118762) | 0.02663 ± 2.95014e-05 (W 0.000136636) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.013719 ± 0.000220303 (W 0.000113571) | 0.02161 ± 0.000154306 (W 9.48277e-05) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.068687 ± 0.000274227 (W 0.000847067) | 0.110416 ± 0.00029541 (W 0.000140051) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.049048 ± 7.26659e-05 (W 0.000114474) | 0.075348 ± 0.000250267 (W 0.000180669) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.138786 ± 0.00039114 (W 0.00016055) | 0.235902 ± 0.00204975 (W 0.000881166) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.137016 ± 0.00120826 (W 0.00183297) | 0.182345 ± 6.97639e-05 (W 0.00152465) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.255851 ± 0.000557761 (W 0.000880738) | 0.445116 ± 0.00426683 (W 0.00181491) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.284221 ± 0.00120815 (W 0.00134144) | 0.34221 ± 0.00331655 (W 0.00150536) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.39895 ± 0.0145711 (W 0.00338938) | 2.26628 ± 0.0032286 (W 0.00321944) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.555 ± 0.00124292 (W 0.0018618) | 1.6325 ± 0.00669369 (W 0.00346292) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.89381 ± 0.464274 (W 0.0344442) | 17.386 ± 1.39334 (W 0.0199073) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 8.92896 ± 0.137064 (W 0.011205) | 10.7545 ± 0.0194269 (W 0.0105964) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.740835 ± 0.0017825 (W 0.000748832) | 1.38578 ± 0.0048015 (W 0.00308082) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.804145 ± 0.00174839 (W 0.00264874) | 0.934931 ± 0.00289004 (W 0.00293022) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 28.2506 ± 0.136299 (W 0.0528188) | 61.3877 ± 0.70229 (W 0.560596) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 28.2436 ± 0.0362191 (W 0.0236549) | 31.6603 ± 0.115263 (W 0.0494096) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 13.101 ± 0.7407 (W 0.0112876) | 12.9364 ± 0.527723 (W 0.0185217) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 13.3018 ± 0.238739 (W 0.748343) | 16.0981 ± 0.104855 (W 0.0310198) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.584602 ± 0.00198649 (W 0.00390294) | 0.590912 ± 0.000987075 (W 0.00396434) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.368029 ± 0.00191993 (W 0.00126342) | 0.438846 ± 0.00751728 (W 0.00184292) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039129 ± 0.000342977 (W 0.000935143) | 0.093887 ± 0.000220303 (W 0.00067129) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040739 ± 0.000110907 (W 0.000191795) | 0.093827 ± 0.000193443 (W 0.000188759) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.139726 ± 0.000587696 (W 0.000817956) | 0.34346 ± 0.000816021 (W 0.000995056) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.138545 ± 0.00048182 (W 0.000181852) | 0.342909 ± 0.000620379 (W 0.00136216) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.316931 ± 0.00103106 (W 0.0010099) | 0.783216 ± 0.00102522 (W 0.00105068) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.316451 ± 0.000812742 (W 0.00107512) | 0.784586 ± 0.00244522 (W 0.00119211) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.610562 ± 0.00174364 (W 0.00269574) | 1.77616 ± 0.00676614 (W 0.00309324) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.62352 ± 0.00146192 (W 0.00172153) | 1.7888 ± 0.00417915 (W 0.00197308) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.09667 ± 0.020648 (W 0.00404196) | 8.18262 ± 0.00660422 (W 0.00505397) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.0979 ± 0.0185585 (W 0.00425638) | 8.23128 ± 0.0424396 (W 0.00560631) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 22.1463 ± 0.0443691 (W 0.0775404) | 48.6785 ± 0.217345 (W 0.0796269) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 22.1414 ± 0.0642832 (W 0.0443116) | 48.7909 ± 0.214218 (W 0.110907) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.591219 ± 0.00163411 (W 0.00256822) | 0.891729 ± 0.00129131 (W 0.00457131) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.593341 ± 0.00188259 (W 0.00489345) | 0.894792 ± 0.00260701 (W 0.00410124) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.2281 ± 0.00219506 (W 0.0167916) | 23.5977 ± 0.0722132 (W 0.0316122) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 18.2605 ± 0.0259993 (W 0.0221383) | 23.6735 ± 0.0741457 (W 0.046231) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.1533 ± 0.0238665 (W 0.0112026) | 19.5385 ± 0.0697468 (W 0.0156142) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.1298 ± 0.0332866 (W 0.0130471) | 19.5672 ± 0.0378664 (W 0.0144135) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.534953 ± 0.000651291 (W 0.00228023) | 0.845213 ± 0.000402302 (W 0.00298739) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.535563 ± 0.000986649 (W 0.00120138) | 0.844844 ± 0.00145645 (W 0.00190693) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.094417 ± 0.000660076 (W 0.000402468) | 0.122266 ± 0.000251462 (W 0.000619869) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096137 ± 0.00116962 (W 0.00117748) | 0.122466 ± 0.00065925 (W 0.000314436) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.364009 ± 0.00120898 (W 0.00125482) | 0.602531 ± 0.00220114 (W 0.00129087) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.361969 ± 0.00100156 (W 0.000871164) | 0.604283 ± 0.00232959 (W 0.00138747) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.804455 ± 0.00592249 (W 0.00126166) | 1.40432 ± 0.00139692 (W 0.00194618) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.814315 ± 0.00356586 (W 0.00116469) | 1.46063 ± 0.00154614 (W 0.00419267) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.47395 ± 0.0027086 (W 0.00239803) | 2.33122 ± 0.00198549 (W 0.00217677) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.47985 ± 0.0062371 (W 0.00229553) | 2.33731 ± 0.0049813 (W 0.00197125) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.07786 ± 0.0651115 (W 0.00496765) | 11.0763 ± 0.0369941 (W 0.00590412) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.10143 ± 0.0106503 (W 0.010049) | 11.0834 ± 0.0259952 (W 0.00589938) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 43.5495 ± 0.133537 (W 0.0676953) | 64.2134 ± 0.316324 (W 0.0531853) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 45.1826 ± 0.0908631 (W 0.0438511) | 64.9731 ± 0.71114 (W 0.549885) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.00937 ± 0.00282892 (W 0.00264881) | 1.40328 ± 0.00248974 (W 0.0033983) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.01112 ± 0.00588151 (W 0.0029364) | 1.40844 ± 0.00465423 (W 0.00235591) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 35.5549 ± 0.0504823 (W 0.045056) | 39.7332 ± 0.0549749 (W 0.040356) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 35.6413 ± 0.0799457 (W 0.0329342) | 39.7317 ± 0.0575182 (W 0.0317674) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 31.426 ± 0.386753 (W 0.0482659) | 35.8621 ± 0.0304685 (W 0.0642721) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 31.5399 ± 0.0604919 (W 0.0273487) | 35.9793 ± 0.0456863 (W 0.0485858) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.95036 ± 0.00266559 (W 0.00145152) | 1.36793 ± 0.0056877 (W 0.00453682) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.95524 ± 0.00201262 (W 0.00114757) | 1.3728 ± 0.00211897 (W 0.00230467) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.056448 ± 0.000208087 (W 0.000402759) | 0.075838 ± 0.00030315 (W 0.000827437) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056518 ± 0.000206907 (W 0.00032415) | 0.076217 ± 0.000422529 (W 0.000194649) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.172185 ± 0.000741303 (W 0.00108548) | 0.320281 ± 0.00106627 (W 0.00114053) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.177885 ± 0.000338216 (W 0.00141553) | 0.320211 ± 0.000883754 (W 0.00761002) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.357149 ± 0.00129734 (W 0.00120441) | 0.763106 ± 0.00157281 (W 0.00108211) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.357859 ± 0.00156614 (W 0.000641911) | 0.773826 ± 0.0025968 (W 0.00204124) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.630931 ± 0.005189 (W 0.00205065) | 1.47121 ± 0.0019636 (W 0.0013569) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.636 ± 0.00379344 (W 0.0025494) | 1.47249 ± 0.00179204 (W 0.00215797) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.93576 ± 0.0252135 (W 0.0023963) | 5.99498 ± 0.00480478 (W 0.00421891) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.93362 ± 0.00892218 (W 0.00229782) | 5.99739 ± 0.0249318 (W 0.00560228) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 17.1191 ± 0.0725598 (W 0.021738) | 28.6328 ± 0.14799 (W 0.028966) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 16.8556 ± 0.0959722 (W 0.0160426) | 29.1506 ± 0.102921 (W 0.0543286) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.187504 ± 0.000251595 (W 0.00128808) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.914511 ± 0.00303707 (W 0.000446968) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.02788 ± 0.00970475 (W 0.00379613) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 4.98484 ± 0.00241026 (W 0.00898643) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 24.4866 ± 0.0397509 (W 0.0314576) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 171.009 ± 0.307893 (W 0.126025) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00461 ± 5.7735e-06 (W 3.53553e-05) | 0.00437 ± 1.73205e-05 (W 5.50454e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0046 ± 5.68624e-05 (W 1.91364e-05) | 0.00434 ± 2.64575e-05 (W 1.51658e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.019639 ± 0.000223681 (W 0.000125532) | 0.019099 ± 0.000248429 (W 5.1974e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01981 ± 0.000177371 (W 4.8695e-05) | 0.018949 ± 1.18462e-05 (W 2.67806e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054299 ± 0.000138349 (W 0.000142693) | 0.053699 ± 0.000433406 (W 0.000192513) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.054398 ± 0.000327159 (W 0.000154189) | 0.052819 ± 0.000520016 (W 0.000140137) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.111696 ± 0.000304856 (W 0.000228942) | 0.111147 ± 0.000583932 (W 0.000286297) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.111217 ± 0.000461422 (W 0.000362395) | 0.111217 ± 0.000282902 (W 0.00100422) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.825774 ± 0.00422049 (W 0.00149391) | 0.792045 ± 0.00199833 (W 0.00540701) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.832044 ± 0.00483838 (W 0.00225675) | 0.791556 ± 0.00248192 (W 0.00192357) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 6.26286 ± 0.0264643 (W 0.0085617) | 7.12546 ± 0.00742913 (W 0.00948579) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 6.27733 ± 0.0121503 (W 0.004559) | 7.10246 ± 0.0186221 (W 0.0162956) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.225853 ± 0.00125914 (W 0.00216166) | 0.222673 ± 0.00143054 (W 0.00139035) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.225623 ± 0.00162891 (W 0.00183299) | 0.224873 ± 0.0026978 (W 0.00318892) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.4788 ± 0.0303219 (W 0.0237102) | 13.1937 ± 0.687052 (W 0.121244) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.4884 ± 0.0123825 (W 0.0452105) | 13.35 ± 0.71722 (W 0.171217) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00357 ± 1.52753e-05 (W 4.96709e-05) | 0.00396 ± 2.88675e-05 (W 2e-05) | 0.00711 ± 5.63057e-05 (W 7.04216e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004609 ± 6.97878e-05 (W 3.53553e-05) | 0.00501 ± 7.26659e-05 (W 6.86673e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013109 ± 0.000195577 (W 0.000149898) | 0.014229 ± 0.00019955 (W 0.000108122) | 0.02308 ± 8.09135e-05 (W 0.000102612) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01531 ± 0.000115902 (W 0.000108726) | 0.016639 ± 0.000115544 (W 0.000136588) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.029499 ± 5.03322e-05 (W 0.000932377) | 0.031279 ± 0.000378726 (W 0.00018431) | 0.051298 ± 5.50757e-05 (W 0.00010252) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037899 ± 0.000150444 (W 0.00154535) | 0.040389 ± 2.82902e-05 (W 0.00151845) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056068 ± 0.000263881 (W 0.000233228) | 0.059368 ± 0.000735119 (W 0.000693832) | 0.093357 ± 0.000221209 (W 0.000552024) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.060318 ± 0.000451811 (W 0.000281693) | 0.066728 ± 0.000297377 (W 0.00030762) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.283461 ± 0.00166043 (W 0.00161919) | 0.364129 ± 0.00158207 (W 0.0018226) | 0.507054 ± 0.00184406 (W 0.00155068) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.466455 ± 0.00124002 (W 0.00207573) | 0.526544 ± 0.00203866 (W 0.00222846) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.66904 ± 0.00468952 (W 0.00340819) | 2.55057 ± 0.00506127 (W 0.00581977) | 3.38933 ± 0.0177092 (W 0.00351397) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.4285 ± 0.00401817 (W 0.00634363) | 3.30395 ± 0.00493859 (W 0.00529409) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.123536 ± 0.000673573 (W 0.00095987) | 0.216043 ± 0.00161401 (W 0.00164703) | 0.161965 ± 0.000555068 (W 0.00100342) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129376 ± 0.000295973 (W 0.000909585) | 0.225313 ± 0.00133811 (W 0.00118639) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.48469 ± 0.011353 (W 0.00324757) | 5.81395 ± 0.0127425 (W 0.00863631) | 7.09945 ± 0.00459912 (W 0.00686563) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 4.51575 ± 0.00773363 (W 0.00612032) | 5.9352 ± 0.00227421 (W 0.00981298) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.66235 ± 0.0205692 (W 0.0204808) | 7.24302 ± 0.0163491 (W 0.00924903) | 12.0396 ± 0.0183107 (W 0.0144039) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.77318 ± 0.00451183 (W 0.00308597) | 6.23688 ± 0.0240659 (W 0.0102877) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.181205 ± 0.00126199 (W 0.00140472) | 0.171964 ± 0.000738045 (W 0.00101233) | 0.281592 ± 0.000196054 (W 0.00129726) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.185884 ± 0.0012202 (W 0.00116492) | 0.179624 ± 0.000842322 (W 0.00149268) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00636 ± 5.2915e-05 (W 2.43557e-05) | 0.00598 ± 2.58908e-05 (W 1.92925e-05) | 0.016629 ± 5.57704e-05 (W 4.2782e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00738 ± 5.04017e-05 (W 4.45556e-05) | 0.007139 ± 8.88819e-05 (W 7.92603e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029289 ± 0.000448275 (W 2.83408e-05) | 0.02776 ± 0.000213332 (W 4.14644e-05) | 0.128596 ± 3.4641e-05 (W 0.000617022) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 4.39× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031819 ± 0.000419404 (W 0.00012083) | 0.030729 ± 0.000342983 (W 8.87694e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.082497 ± 0.00052915 (W 5.07376e-05) | 0.080177 ± 0.000282596 (W 0.000156068) | 0.432657 ± 0.00129137 (W 0.0014642) | · | 🔵 colmat 5.24× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.090858 ± 0.000461592 (W 0.000164807) | 0.089488 ± 0.000666514 (W 0.00154811) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.212153 ± 0.00216015 (W 0.000932419) | 0.211223 ± 0.000762714 (W 0.00141161) | 1.03886 ± 0.00100672 (W 0.00165306) | · | 🔵 colmat 4.90× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.191964 ± 0.00389488 (W 0.000982046) | 0.193205 ± 0.0681925 (W 0.00238898) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 1.41002 ± 0.00102103 (W 0.00619812) | 1.9271 ± 0.00414798 (W 0.00415807) | 8.81533 ± 0.0110643 (W 0.0113956) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 6.25× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.37351 ± 0.0220342 (W 0.00353036) | 1.9108 ± 0.0140631 (W 0.00723111) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 11.2105 ± 0.00910745 (W 0.0121191) | 15.5767 ± 0.122231 (W 0.0156677) | 70.6992 ± 0.0528999 (W 0.0727331) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 6.31× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.5325 ± 0.0102502 (W 0.0188257) | 14.937 ± 0.0432899 (W 0.0259415) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.481245 ± 0.00243701 (W 0.00200737) | 0.530183 ± 0.000900578 (W 0.00152707) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.436357 ± 0.00120629 (W 0.00600036) | 0.486755 ± 0.0228533 (W 0.00319823) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 29.845 ± 0.0404675 (W 0.00928843) | 30.8569 ± 0.00973352 (W 0.0572558) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 26.7928 ± 0.0332687 (W 0.0161667) | 27.8538 ± 0.0426585 (W 0.0341736) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 38.2323 ± 0.0777202 (W 0.0907033) | 49.4661 ± 2.15722 (W 0.0643812) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 30.3731 ± 0.50067 (W 0.126814) | 41.4384 ± 0.21313 (W 0.0805736) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.776516 ± 0.0153877 (W 0.00177783) | 0.759326 ± 0.00385697 (W 0.00139984) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.682059 ± 0.0142815 (W 0.00281545) | 0.686129 ± 0.00346179 (W 0.00228209) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0017 ± 9.50438e-06 (W 8.78635e-06) | 0.00168 ± 1e-05 (W 1.69765e-05) | 0.00202 ± 1e-05 (W 4e-05) | · | 🔵 colmat 1.19× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00213 ± 1.52753e-05 (W 2.94958e-05) | 0.00215 ± 2.51661e-05 (W 2.13588e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00612 ± 2.08167e-05 (W 1.14018e-05) | 0.00882 ± 0.000785753 (W 1.52381e-05) | 0.00797 ± 0.000262546 (W 3.63621e-05) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00744 ± 3e-05 (W 5.50654e-05) | 0.01013 ± 0.000727736 (W 3.42972e-05) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01384 ± 8.77895e-05 (W 3.23156e-05) | 0.016159 ± 0.000983336 (W 3.25469e-05) | 0.021899 ± 0.00070812 (W 0.000116074) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.80 of the difference) | 🔵 colmat 1.58× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01612 ± 9.64365e-05 (W 5.08262e-05) | 0.018919 ± 0.000918475 (W 6.03432e-05) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025679 ± 0.00015885 (W 5.07967e-05) | 0.031549 ± 0.000306431 (W 7.76531e-05) | 0.057299 ± 0.000655006 (W 0.000142289) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.029969 ± 0.000155349 (W 6.79706e-05) | 0.035799 ± 0.000360879 (W 9.87421e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.131935 ± 9.43416e-05 (W 0.000943391) | 0.150806 ± 0.0020006 (W 0.00118927) | 0.280732 ± 0.00191108 (W 0.00166502) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.147105 ± 0.000948736 (W 0.000921891) | 0.160345 ± 0.00377587 (W 0.000918533) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.885402 ± 0.00494302 (W 0.00191568) | 0.969201 ± 0.00248687 (W 0.00124321) | 2.33179 ± 0.0288812 (W 0.010976) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.944401 ± 0.00999016 (W 0.00120729) | 0.97543 ± 0.00739526 (W 0.00117581) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00056 ± 1.1547e-05 (W 1.30384e-05) | 0.00053 ± 1.52753e-05 (W 1.64317e-05) | 0.00034 ± 5.7735e-06 (W 1.58114e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 1.00 of the difference) | 🔴 colmat 1.65× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00153 ± 1.52753e-05 (W 1.78885e-05) | 0.001439 ± 5.50757e-06 (W 1.92354e-05) | 0.00069 ± 0 (W 1.41421e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 2.22× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00227 ± 1.52753e-05 (W 2.70185e-05) | 0.00217 ± 2.51661e-05 (W 2.71698e-05) | 0.00115 ± 1.1547e-05 (W 1.51658e-05) | · | 🔴 colmat 1.97× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0031 ± 3.21455e-05 (W 3.04959e-05) | 0.00298 ± 1e-05 (W 1.8061e-05) | 0.00173 ± 1e-05 (W 1.30384e-05) | · | 🔴 colmat 1.79× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00979 ± 1.67432e-05 (W 4.14632e-05) | 0.00893 ± 0.000317596 (W 8.46947e-05) | 0.00504 ± 0.000110151 (W 2.03027e-05) | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.66 of the difference) | 🔴 colmat 1.94× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.033349 ± 0.000439811 (W 0.00029278) | 0.031619 ± 0.000999266 (W 0.000141527) | 0.021489 ± 0.000504083 (W 0.000187953) | · | 🔴 colmat 1.55× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00427 ± 2.64575e-05 (W 4.14753e-05) | 0.00435 ± 5.7735e-06 (W 2.08854e-05) | 0.0072 ± 3.78594e-05 (W 6.86236e-05) | · | 🔵 colmat 1.69× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00535 ± 4.58258e-05 (W 6.03175e-05) | 0.005289 ± 2.0664e-05 (W 1.81659e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.013779 ± 0.000103923 (W 7.0045e-05) | 0.014399 ± 1.73205e-05 (W 4.31312e-05) | 0.022849 ± 0.000330556 (W 0.000116104) | · | 🔵 colmat 1.66× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.016399 ± 1.58219e-05 (W 5.39379e-05) | 0.01697 ± 4.89932e-05 (W 6.47248e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.03009 ± 1.47309e-05 (W 7.22496e-05) | 0.031499 ± 8.18535e-05 (W 7.63544e-05) | 0.050369 ± 0.000454342 (W 0.000162001) | · | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.039609 ± 8.93141e-05 (W 0.00164937) | 0.040339 ± 0.000118154 (W 0.00159104) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.054838 ± 0.000141892 (W 0.00090469) | 0.056978 ± 0.00039059 (W 0.000728875) | 0.092277 ± 0.000162543 (W 0.000125419) | · | 🔵 colmat 1.68× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.059019 ± 0.000225382 (W 0.000122976) | 0.065068 ± 0.00016563 (W 0.000197454) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.268661 ± 0.00106203 (W 0.00117962) | 0.31848 ± 0.00155577 (W 0.00165292) | 0.509474 ± 0.000815414 (W 0.00153158) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.301761 ± 0.00124075 (W 0.00128085) | 0.348469 ± 0.000951347 (W 0.00143885) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.59075 ± 0.00220379 (W 0.0030105) | 2.40479 ± 0.00230219 (W 0.00478534) | 3.40516 ± 0.0184342 (W 0.00274361) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.71874 ± 0.00208232 (W 0.0024976) | 2.39184 ± 0.00165898 (W 0.00866214) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005749 ± 1.53948e-05 (W 3.64033e-05) | 0.01204 ± 3.05014e-05 (W 0.000114325) | 0.007209 ± 4.33628e-05 (W 7.81294e-05) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020759 ± 0.000107503 (W 7.66759e-05) | 0.048839 ± 9.66454e-05 (W 0.000276887) | 0.035439 ± 0.000192589 (W 4.5926e-05) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.052188 ± 0.000325935 (W 9.80066e-05) | 0.102627 ± 0.000228692 (W 0.000254498) | 0.111227 ± 0.000437368 (W 0.000413408) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107786 ± 0.000508557 (W 0.000109317) | 0.169185 ± 0.00110998 (W 0.00132271) | 0.216683 ± 0.000866081 (W 0.00131504) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.64847 ± 0.00200114 (W 0.00149165) | 0.693008 ± 0.000591836 (W 0.00162582) | 1.26243 ± 0.00274497 (W 0.0013222) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 3.51989 ± 0.00168621 (W 0.00960712) | 3.67651 ± 0.0408987 (W 0.0024939) | 9.51315 ± 0.0599458 (W 0.0167089) | · | 🔵 colmat 2.70× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.34839 ± 0.00180213 (W 0.00109069) | 0.436226 ± 0.0030298 (W 0.00189171) | 0.491064 ± 0.00555693 (W 0.00145689) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 10.4459 ± 0.0452849 (W 0.00509796) | 11.1402 ± 0.0168689 (W 0.00677539) | 18.6204 ± 0.17862 (W 0.0166242) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 10.0693 ± 0.057834 (W 0.0116869) | 9.89183 ± 0.0362854 (W 0.0185687) | 34.5634 ± 0.644405 (W 0.274899) | · | 🔵 colmat 3.43× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.286801 ± 0.0040804 (W 0.00163966) | 0.275511 ± 0.00172502 (W 0.00157603) | 0.789285 ± 0.00593194 (W 0.00207577) | · | 🔵 colmat 2.75× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01125 ± 5.34821e-05 (W 4.18007e-05) | 0.019579 ± 4.56107e-05 (W 0.000129481) | 0.01425 ± 0.000137914 (W 8.83363e-05) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01264 ± 0.000132917 (W 3.86937e-05) | 0.02128 ± 4.03361e-05 (W 7.18283e-05) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.041898 ± 7.44782e-05 (W 0.000739627) | 0.070868 ± 0.00109573 (W 0.000137041) | 0.089957 ± 0.000360971 (W 0.000883935) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.044889 ± 0.00016792 (W 0.000110459) | 0.073707 ± 0.00164703 (W 0.000146688) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.106257 ± 0.00072111 (W 0.000127304) | 0.155456 ± 0.000273862 (W 0.000711583) | 0.244012 ± 9.31504e-05 (W 0.000770084) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.129196 ± 0.000485421 (W 0.00171996) | 0.177135 ± 0.00129584 (W 0.0016201) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.213383 ± 0.00654277 (W 0.000608705) | 0.272452 ± 0.00525878 (W 0.00116304) | 0.576782 ± 0.00110852 (W 0.00317612) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.270202 ± 3e-05 (W 0.00110778) | 0.32393 ± 0.00305864 (W 0.00177827) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.20497 ± 0.00487059 (W 0.0015461) | 1.24914 ± 0.00399452 (W 0.00163779) | 3.48528 ± 0.0225481 (W 0.00752946) | · | 🔵 colmat 2.89× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.49191 ± 0.00351774 (W 0.00224531) | 1.53152 ± 0.0050355 (W 0.00483611) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.74591 ± 0.0391323 (W 0.00424402) | 7.71683 ± 0.159139 (W 0.00722346) | 25.1227 ± 0.0287317 (W 0.0288168) | · | 🔵 colmat 3.24× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 8.63095 ± 0.0893557 (W 0.00861863) | 8.72155 ± 0.00705462 (W 0.00896235) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.588672 ± 0.00687152 (W 0.00150668) | 0.672627 ± 0.00462383 (W 0.00102975) | 1.19026 ± 0.00410708 (W 0.00218229) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.745777 ± 0.0044437 (W 0.00364595) | 0.874283 ± 0.00100979 (W 0.00203901) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 24.8404 ± 0.0707472 (W 0.0153546) | 24.0843 ± 0.0597269 (W 0.0161893) | 48.9662 ± 0.207109 (W 0.0446105) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 26.903 ± 0.0370172 (W 0.0441672) | 27.4104 ± 0.0202604 (W 0.0257952) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.6262 ± 0.0159517 (W 0.00603493) | 10.448 ± 0.0819047 (W 0.00658628) | 36.7066 ± 0.537904 (W 0.581348) | · | 🔵 colmat 3.45× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.5711 ± 0.25124 (W 0.0238553) | 10.5502 ± 0.0256302 (W 0.0164162) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.30764 ± 0.00237348 (W 0.00135193) | 0.292771 ± 0.00166064 (W 0.00163052) | 0.817075 ± 0.00244625 (W 0.00239976) | · | 🔵 colmat 2.66× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.31009 ± 0.00087256 (W 0.00132066) | 0.302591 ± 0.000591673 (W 0.00134965) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039189 ± 0.000203814 (W 0.000702149) | 0.095057 ± 0.000245425 (W 0.00011947) | 0.037558 ± 0.000360777 (W 0.000822556) | 🔵 colmat 2.43× faster than `faer` | · |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040529 ± 0.000602854 (W 8.78077e-05) | 0.095157 ± 0.000125831 (W 0.000828889) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.141925 ± 0.000370361 (W 0.000802501) | 0.356549 ± 0.00035 (W 0.00113501) | 0.160235 ± 0.000317857 (W 0.000872832) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.140955 ± 0.000449467 (W 0.00105693) | 0.35586 ± 0.000663664 (W 0.00110913) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.32182 ± 0.000683747 (W 0.0010747) | 0.786825 ± 0.000946531 (W 0.000910505) | 0.379769 ± 0.00185808 (W 0.000935644) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.32337 ± 0.00156577 (W 0.00135347) | 0.789536 ± 0.0022399 (W 0.00134444) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.597142 ± 0.000233046 (W 0.00101043) | 1.72262 ± 0.00586567 (W 0.0014575) | 0.726286 ± 0.00162759 (W 0.0012247) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.608211 ± 0.000310698 (W 0.00140634) | 1.73619 ± 0.00810304 (W 0.00286021) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.00487 ± 0.0224828 (W 0.00267332) | 8.08998 ± 0.0361559 (W 0.0065902) | 4.40933 ± 0.0476653 (W 0.0149348) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.01454 ± 0.00314582 (W 0.00265889) | 8.08821 ± 0.00830062 (W 0.017301) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 18.9349 ± 0.0583696 (W 0.0135141) | 45.254 ± 0.216894 (W 0.0351618) | 37.6074 ± 0.772355 (W 0.0726266) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 18.9483 ± 0.0235813 (W 0.022357) | 45.2633 ± 0.208393 (W 0.0434442) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.534093 ± 0.000899527 (W 0.00199075) | 0.836134 ± 0.00185423 (W 0.00172591) | 0.781125 ± 0.00225384 (W 0.00262515) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.533662 ± 0.00199746 (W 0.0014959) | 0.837574 ± 0.00167482 (W 0.00188127) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.1202 ± 0.0171683 (W 0.00827919) | 19.5791 ± 0.0169103 (W 0.0247594) | 26.0962 ± 0.122888 (W 0.0302167) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.0766 ± 0.0351344 (W 0.0107946) | 19.5455 ± 0.0182308 (W 0.00802348) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.1544 ± 0.0516415 (W 0.015512) | 23.6948 ± 0.0303571 (W 0.0444281) | 104.272 ± 0.203335 (W 0.231781) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 5.74× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 18.1474 ± 0.061259 (W 0.0329412) | 23.6432 ± 0.0274638 (W 0.0222331) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.585952 ± 0.000544426 (W 0.00365017) | 0.886493 ± 0.00166736 (W 0.00344415) | 1.65437 ± 0.0241248 (W 0.00298757) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.587512 ± 0.00188765 (W 0.0024471) | 0.883712 ± 0.00106549 (W 0.0045499) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095857 ± 0.00192516 (W 0.000901044) | 0.123676 ± 0.000219933 (W 0.000949498) | 0.110267 ± 0.000404953 (W 0.00013642) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096797 ± 0.000527722 (W 0.000228917) | 0.123976 ± 0.000440719 (W 0.000196545) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.368288 ± 0.00110223 (W 0.000907458) | 0.629172 ± 0.000965324 (W 0.0016814) | 0.454256 ± 0.000657404 (W 0.00140697) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.369248 ± 0.00218439 (W 0.00114802) | 0.63285 ± 0.00313596 (W 0.00117137) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.807495 ± 0.00415598 (W 0.00153801) | 1.39913 ± 0.00608596 (W 0.00133507) | 1.04558 ± 0.000865561 (W 0.000962385) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.812004 ± 0.0045273 (W 0.00123579) | 1.46362 ± 0.00332823 (W 0.00187033) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.45582 ± 0.00189037 (W 0.00149811) | 2.3335 ± 0.0069676 (W 0.00077342) | 2.15148 ± 0.00239955 (W 0.00391535) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.45843 ± 0.00462081 (W 0.00247169) | 2.33204 ± 0.00159297 (W 0.00193363) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.99553 ± 0.019377 (W 0.00434522) | 10.9939 ± 0.0122778 (W 0.00910229) | 11.708 ± 0.034231 (W 0.0188113) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 7.01359 ± 0.00404029 (W 0.00882631) | 11.0113 ± 0.0546396 (W 0.0142768) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 41.5102 ± 0.203186 (W 0.0518593) | 62.292 ± 0.349607 (W 0.137117) | 88.9179 ± 0.752258 (W 0.345799) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 41.9793 ± 0.0813683 (W 0.0281745) | 62.961 ± 0.391527 (W 0.0815739) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.95822 ± 0.00137454 (W 0.00235927) | 1.36913 ± 0.00268284 (W 0.00213703) | 1.8161 ± 0.00300105 (W 0.00348772) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.96205 ± 0.00305258 (W 0.00206116) | 1.38072 ± 0.00594703 (W 0.00188497) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 31.5271 ± 0.0993051 (W 0.045617) | 35.8912 ± 0.0576678 (W 0.0257993) | 72.2421 ± 0.137253 (W 0.0696041) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 31.5164 ± 0.067785 (W 0.0276216) | 35.8973 ± 0.026316 (W 0.0605434) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 35.5767 ± 0.0204093 (W 0.0346645) | 39.741 ± 0.0446799 (W 0.0503143) | 144.221 ± 0.62767 (W 0.146603) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 4.05× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 35.7336 ± 0.0229248 (W 0.0432979) | 39.7908 ± 0.0629956 (W 0.0306179) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.009 ± 0.00107798 (W 0.00223808) | 1.41069 ± 0.00345462 (W 0.00177154) | 2.62228 ± 0.0163354 (W 0.00372851) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.01539 ± 0.00754698 (W 0.00318693) | 1.41706 ± 0.00143351 (W 0.00303516) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.055929 ± 0.000250081 (W 0.000161602) | 0.075318 ± 0.000386954 (W 0.000141673) | 0.063508 ± 9.53939e-05 (W 9.44987e-05) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.056559 ± 0.000308475 (W 0.000348232) | 0.075877 ± 0.000404228 (W 0.000820465) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.171744 ± 0.0004795 (W 0.000742382) | 0.32077 ± 0.000339112 (W 0.000905018) | 0.254803 ± 0.000285062 (W 0.000824057) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.177804 ± 0.000889877 (W 0.00187815) | 0.3207 ± 0.000662095 (W 0.00174437) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.357008 ± 0.00149392 (W 0.00163121) | 0.763778 ± 0.00438725 (W 0.00117715) | 0.583614 ± 0.00188856 (W 0.00123171) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.358839 ± 0.000912816 (W 0.00151673) | 0.773239 ± 0.00316422 (W 0.00191082) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.625891 ± 0.00348034 (W 0.00235975) | 1.4709 ± 0.00315854 (W 0.00223758) | 1.20654 ± 0.00239654 (W 0.00329279) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.62822 ± 0.00460462 (W 0.00142104) | 1.4706 ± 0.00145391 (W 0.00284922) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.89466 ± 0.019291 (W 0.00211433) | 5.94026 ± 0.0175557 (W 0.00967048) | 6.53206 ± 0.0280869 (W 0.00900673) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.958 ± 0.0448359 (W 0.00680395) | 5.94886 ± 0.00530413 (W 0.00919948) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 16.9008 ± 0.243061 (W 0.0109902) | 27.7691 ± 0.065609 (W 0.0120029) | 39.4247 ± 0.346557 (W 0.028351) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 16.9693 ± 0.199702 (W 0.0193375) | 27.7479 ± 0.0236019 (W 0.0129397) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.202294 ± 0.000265249 (W 0.000933803) | - | 0.206514 ± 0.000345814 (W 0.000821706) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.904754 ± 0.00151008 (W 0.0014318) | - | 1.20653 ± 0.00263889 (W 0.00106977) | - | 🔵 colmat 1.33× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 2.88116 ± 0.0152652 (W 0.00650137) | - | 3.61953 ± 0.0335396 (W 0.00365248) | - | 🔵 colmat 1.26× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 4.82452 ± 0.0088354 (W 0.00316008) | - | 6.73931 ± 0.0167492 (W 0.00716552) | - | 🔵 colmat 1.40× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 23.9054 ± 0.0493673 (W 0.0384341) | - | 31.5827 ± 0.0365922 (W 0.0372091) | - | 🔵 colmat 1.32× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 174 ± 0.28855 (W 0.0811313) | - | 357.832 ± 1.10445 (W 0.691518) | - | 🔵 colmat 2.06× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004509 ± 8.41249e-05 (W 5.13147e-05) | 0.00439 ± 3.05505e-05 (W 5.94138e-05) | 0.01126 ± 3.15753e-05 (W 5.57342e-05) | · | 🔵 colmat 2.50× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00555 ± 4.04145e-05 (W 1.91128e-05) | 0.00443 ± 5.03322e-05 (W 1.67332e-05) | 0.007859 ± 5.27289e-05 (W 1.9084e-05) | 🔴 colmat 1.25× slower than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.019399 ± 0.000163851 (W 7.27963e-05) | 0.019309 ± 2.47049e-05 (W 6.83374e-05) | 0.059158 ± 0.000325147 (W 0.000809635) | · | 🔵 colmat 3.05× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.019549 ± 5.54106e-05 (W 3.78985e-05) | 0.01889 ± 4.87545e-05 (W 4.2957e-05) | 0.054278 ± 0.000262673 (W 0.000122201) | · | 🔵 colmat 2.78× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054988 ± 0.000169815 (W 7.93555e-05) | 0.054099 ± 7.68136e-05 (W 0.000150014) | 0.145335 ± 7.47685e-05 (W 0.000831366) | · | 🔵 colmat 2.64× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.056019 ± 0.000106663 (W 0.000136049) | 0.054088 ± 0.000110726 (W 0.000148588) | 0.134166 ± 0.000135769 (W 0.000753469) | · | 🔵 colmat 2.40× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.110426 ± 0.00117818 (W 0.000248665) | 0.111497 ± 0.000300162 (W 0.000386393) | 0.428557 ± 0.00254315 (W 0.00408666) | · | 🔵 colmat 3.88× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.111177 ± 0.001593 (W 0.00024003) | 0.111956 ± 0.000746291 (W 0.000983757) | 0.357718 ± 0.000650146 (W 0.00406721) | · | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.820615 ± 0.0198696 (W 0.00280217) | 0.814225 ± 0.0199933 (W 0.00189069) | 2.64929 ± 0.00529153 (W 0.00724604) | · | 🔵 colmat 3.23× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.823094 ± 0.0149073 (W 0.000876081) | 0.815095 ± 0.018686 (W 0.00341085) | 2.20698 ± 0.00391705 (W 0.00925169) | · | 🔵 colmat 2.68× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.94535 ± 0.0133713 (W 0.00550296) | 6.82105 ± 0.0216457 (W 0.0111283) | 20.4219 ± 0.030388 (W 0.0205053) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.43× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.95454 ± 0.0126067 (W 0.00544019) | 6.82106 ± 0.0227354 (W 0.00690744) | 15.6407 ± 0.0601284 (W 0.0226944) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.238663 ± 0.00120017 (W 0.00116826) | 0.238832 ± 0.00076327 (W 0.0014564) | 0.567652 ± 0.015564 (W 0.00192676) | · | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.238112 ± 0.00190341 (W 0.00231389) | 0.240473 ± 0.000564388 (W 0.000931328) | 0.702729 ± 0.00143064 (W 0.00308776) | · | 🔵 colmat 2.95× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 12.8534 ± 0.352627 (W 0.0276145) | 12.8198 ± 0.114886 (W 0.0153159) | 27.8963 ± 0.0698804 (W 0.0478588) | · | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 12.8254 ± 0.395979 (W 0.0143631) | 12.8103 ± 0.116422 (W 0.0120216) | 30.012 ± 0.274191 (W 0.0141469) | · | 🔵 colmat 2.34× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00916 ± 6.80686e-05 (W 5.46919e-05) | 0.00693 ± 0.00010055 (W 3.6417e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01074 ± 4.99032e-05 (W 6.36734e-05) | 0.00756 ± 8.03762e-05 (W 3.9309e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.033059 ± 0.000180278 (W 0.000123612) | 0.031509 ± 0.000130767 (W 0.000625883) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038689 ± 0.000371124 (W 0.000153702) | 0.030819 ± 0.000141539 (W 0.000144845) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.076608 ± 0.000330697 (W 0.000113412) | 0.076518 ± 3.21455e-05 (W 0.000111482) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.125066 ± 0.00133719 (W 0.00127161) | 0.106297 ± 0.000279136 (W 0.000933885) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.143795 ± 5.74485e-05 (W 0.00123306) | 0.360279 ± 0.00167878 (W 0.00336108) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.245993 ± 0.00077 (W 0.00222739) | 0.241262 ± 0.00102554 (W 0.0020358) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.841894 ± 0.00514862 (W 0.00239253) | 3.29504 ± 0.0243403 (W 0.010391) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.26728 ± 0.00101812 (W 0.00281123) | 1.54176 ± 0.0136933 (W 0.0033198) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.37884 ± 0.00764361 (W 0.00384371) | 17.2482 ± 0.0377084 (W 0.0346889) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 7.02224 ± 0.0124494 (W 0.0076719) | 8.8848 ± 0.031739 (W 0.0110749) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.451956 ± 0.00412435 (W 0.00164968) | 0.934901 ± 0.00615091 (W 0.0105003) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.475885 ± 0.000396274 (W 0.00155336) | 0.535124 ± 0.00416727 (W 0.00241869) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 17.8873 ± 0.101427 (W 0.0209861) | 50.7957 ± 0.180616 (W 0.104556) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 19.92 ± 0.0561225 (W 0.0432505) | 26.0009 ± 0.0170342 (W 0.0510807) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.2682 ± 0.0207236 (W 0.0111432) | 82.072 ± 0.0495037 (W 0.103614) | - | 🔵 colmat 5.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 21.0073 ± 0.0268495 (W 0.0340585) | 22.1726 ± 0.187139 (W 0.0259571) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.451296 ± 0.0015499 (W 0.00147114) | 2.41147 ± 0.00585473 (W 0.00599291) | - | 🔵 colmat 5.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.529494 ± 0.0044807 (W 0.00456425) | 0.565812 ± 0.000740342 (W 0.00118492) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0101 ± 3.05505e-05 (W 3.39735e-05) | 0.009149 ± 7.89958e-05 (W 2.4964e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01306 ± 3.99625e-05 (W 6.638e-05) | 0.01044 ± 5.51392e-05 (W 3.98033e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.057288 ± 5.7735e-05 (W 0.000166473) | 0.056058 ± 0.000337244 (W 0.000142061) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.066838 ± 0.000463609 (W 0.00013069) | 0.060648 ± 0.000400042 (W 0.000337926) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.175854 ± 0.00111665 (W 0.00074834) | 0.174625 ± 0.000564474 (W 0.000979429) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.188745 ± 0.000519189 (W 0.00149622) | 0.206544 ± 0.000415853 (W 0.00161719) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.406608 ± 0.00181438 (W 0.00198035) | 0.542303 ± 0.0080753 (W 0.00247747) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.412017 ± 0.00236432 (W 0.00193818) | 0.582542 ± 0.00161742 (W 0.0033843) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.9998 ± 0.0239739 (W 0.00346678) | 4.39354 ± 0.0252355 (W 0.0073691) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.24624 ± 0.017259 (W 0.00540672) | 4.74993 ± 0.0766549 (W 0.0266853) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 23.1468 ± 0.0588968 (W 0.216952) | 30.1786 ± 0.0536956 (W 0.0284541) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 23.8402 ± 0.0309368 (W 0.0328339) | 30.7059 ± 0.401607 (W 0.308818) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.2425 ± 0.00176554 (W 0.00169524) | 1.85352 ± 0.00285544 (W 0.0120919) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.14585 ± 0.00359581 (W 0.00109067) | 1.20041 ± 0.018243 (W 0.00206302) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 69.6923 ± 0.0993413 (W 0.216352) | 115.168 ± 1.09639 (W 0.0790103) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 67.1551 ± 0.177642 (W 0.0557287) | 78.1485 ± 0.02699 (W 0.0393739) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 66.8387 ± 0.148695 (W 0.105682) | 66.9696 ± 0.275908 (W 0.167587) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 78.2938 ± 4.08869 (W 0.25839) | 94.7418 ± 0.903396 (W 0.0663424) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 1.01133 ± 0.010355 (W 0.0014638) | 1.07489 ± 0.00245082 (W 0.000934013) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.3762 ± 0.031268 (W 0.00140615) | 1.63531 ± 0.0369886 (W 0.00891242) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00428 ± 0.000731847 (W 5.47723e-06) | 0.00604 ± 1.1547e-05 (W 9.06642e-06) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00376 ± 0 (W 3.47879e-05) | 0.0035 ± 2.51661e-05 (W 3.28634e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018579 ± 8.32666e-05 (W 7.1206e-05) | 0.046608 ± 0.000168009 (W 9.42566e-05) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018069 ± 0.000140607 (W 6.35948e-05) | 0.02024 ± 4.7085e-05 (W 4.73212e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.045558 ± 0.000130155 (W 0.000188876) | 0.267622 ± 0.000409463 (W 0.0010553) | - | 🔵 colmat 5.87× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044988 ± 0.000181907 (W 9.08752e-05) | 0.047589 ± 9.89966e-05 (W 8.98126e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.090507 ± 0.000232659 (W 0.000173659) | 0.488275 ± 0.000120968 (W 0.00305432) | - | 🔵 colmat 5.39× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.092827 ± 9.07377e-05 (W 0.00066598) | 0.100647 ± 0.000594755 (W 0.000739338) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.519864 ± 0.00270141 (W 0.00180647) | 1.32914 ± 0.00325489 (W 0.00285312) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.513285 ± 0.00213154 (W 0.00141257) | 0.622771 ± 0.0443539 (W 0.00221998) | - | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 3.06894 ± 0.000344588 (W 0.00148136) | 4.71396 ± 0.0080343 (W 0.0122618) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 3.28704 ± 0.00536477 (W 0.00577839) | 3.77762 ± 0.0122205 (W 0.00278401) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00084 ± 1e-05 (W 1.48324e-05) | 0.00072 ± 5.7735e-06 (W 2.50998e-05) | 0.00065 ± 0 (W 1.51658e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.29× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00201 ± 2.64575e-05 (W 0.000115239) | 0.00176 ± 3e-05 (W 3.19875e-05) | 0.00166 ± 1.73205e-05 (W 2.09093e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00358 ± 6.35085e-06 (W 1.95755e-05) | 0.00319 ± 6.08276e-05 (W 2.28035e-05) | 0.00313 ± 5.7735e-06 (W 1.64317e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0053 ± 2.08167e-05 (W 4.24264e-05) | 0.00481 ± 4.04145e-05 (W 3.15468e-05) | 0.00506 ± 1.52753e-05 (W 1.85257e-05) | 🔴 colmat 1.10× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01625 ± 0.000217371 (W 9.19745e-05) | 0.01546 ± 0.000188945 (W 9.70634e-05) | 0.017389 ± 0.000147604 (W 9.49331e-05) | · | 🔵 colmat 1.07× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.060809 ± 0.000496901 (W 0.000365267) | 0.057749 ± 0.000590568 (W 0.000474412) | 0.064708 ± 8.62168e-05 (W 0.000175157) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009409 ± 4.50592e-05 (W 0.000825357) | 0.00766 ± 0.000122882 (W 5.15286e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01194 ± 0.000109409 (W 6.0368e-05) | 0.008639 ± 4.33628e-05 (W 4.23226e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032269 ± 0.000332616 (W 5.68331e-05) | 0.033009 ± 3.51188e-05 (W 8.98332e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.039889 ± 2.5697e-05 (W 8.29711e-05) | 0.032479 ± 0.000138684 (W 5.94138e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.074107 ± 0.000230131 (W 0.000264385) | 0.079057 ± 0.0008253 (W 0.000357367) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.091917 ± 0.000633167 (W 0.000730991) | 0.108477 ± 0.0015044 (W 0.0024656) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.138855 ± 0.000136273 (W 0.000927257) | 0.249172 ± 0.000707272 (W 0.000934449) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.175645 ± 0.000817333 (W 0.00105119) | 0.243882 ± 0.0016204 (W 0.0022378) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.824844 ± 0.00180988 (W 0.00238747) | 2.5059 ± 0.00915466 (W 0.00733323) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.95652 ± 0.000775771 (W 0.00139515) | 1.1568 ± 0.0918967 (W 0.0041702) | - | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 5.30416 ± 0.0193591 (W 0.00520272) | 13.0804 ± 0.0191091 (W 0.011523) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 6.12531 ± 0.14057 (W 0.0183702) | 7.29746 ± 0.0160123 (W 0.0172571) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.023389 ± 0.000185086 (W 0.000170755) | 0.030349 ± 8.5049e-05 (W 0.000164104) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.086387 ± 0.000335142 (W 0.00028925) | 0.144016 ± 0.000688699 (W 0.000913411) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.186625 ± 0.000894956 (W 0.00120916) | 0.309031 ± 0.000930616 (W 0.00114105) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.34009 ± 0.000654554 (W 0.00143577) | 0.597062 ± 0.00183205 (W 0.00275077) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 2.15148 ± 0.00658841 (W 0.00310428) | 3.65408 ± 0.133067 (W 0.00891597) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 12.351 ± 0.118427 (W 0.0206057) | 19.1528 ± 0.0456494 (W 0.0159084) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.11583 ± 0.0107673 (W 0.0026004) | 2.23724 ± 0.100326 (W 0.00602606) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 39.4436 ± 0.226558 (W 0.112151) | 97.1147 ± 1.07686 (W 1.25838) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 37.2324 ± 0.104866 (W 0.0493937) | 38.0426 ± 0.175908 (W 0.061645) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 1.22076 ± 0.00271723 (W 0.00296228) | 1.26536 ± 0.0197909 (W 0.00333271) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.044039 ± 5.2915e-05 (W 0.0010472) | 0.051878 ± 0.000235727 (W 0.000251122) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02454 ± 0.000206027 (W 0.000104792) | 0.045169 ± 0.000198008 (W 0.000228824) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.158685 ± 0.000453119 (W 0.00100073) | 0.227403 ± 0.000114136 (W 0.00132451) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.144985 ± 0.00049686 (W 0.00191607) | 0.192904 ± 0.000451387 (W 0.00216289) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.34378 ± 0.00107671 (W 0.00135382) | 0.481977 ± 0.000705876 (W 0.00150208) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.383019 ± 0.00240896 (W 0.00246858) | 0.450056 ± 0.00231618 (W 0.00226596) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.674689 ± 0.00477651 (W 0.0012514) | 0.95127 ± 0.00288316 (W 0.0013477) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.810265 ± 0.00628795 (W 0.0013532) | 0.880503 ± 0.00164577 (W 0.00183816) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.41709 ± 0.0175881 (W 0.00653713) | 5.63849 ± 0.00900326 (W 0.00761448) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 4.79655 ± 0.0160042 (W 0.00411398) | 5.30083 ± 0.145758 (W 0.00320668) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 27.4843 ± 0.0544042 (W 0.0544786) | 34.5186 ± 0.0709878 (W 0.043685) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 28.2713 ± 0.0305295 (W 0.0220873) | 30.4695 ± 0.0471551 (W 0.0192662) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.96678 ± 0.0202053 (W 0.00732699) | 2.89421 ± 0.017866 (W 0.00758997) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 2.2046 ± 0.0115927 (W 0.00339061) | 2.43286 ± 0.00906038 (W 0.00255608) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 99.5268 ± 0.827994 (W 0.891336) | 156.742 ± 0.91043 (W 0.945051) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 94.3009 ± 0.14965 (W 0.035557) | 101.907 ± 0.327129 (W 0.168827) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 39.4415 ± 0.0455131 (W 0.0273852) | 40.4349 ± 0.152704 (W 0.0376274) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 40.2748 ± 0.139045 (W 0.0684171) | 42.6545 ± 0.166995 (W 0.0444919) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.28479 ± 0.0202336 (W 0.00338065) | 1.32581 ± 0.00662528 (W 0.00335688) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 1.14542 ± 0.0021479 (W 0.00122103) | 1.20838 ± 0.00294724 (W 0.00252548) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049289 ± 4.10731e-05 (W 8.91757e-05) | 0.107516 ± 0.000319093 (W 0.000859864) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049119 ± 0.000183785 (W 4.49144e-05) | 0.107576 ± 0.000284869 (W 0.000749198) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.199583 ± 0.000240639 (W 0.000922686) | 0.432436 ± 0.000374477 (W 0.00140409) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.200284 ± 0.000844506 (W 0.00112327) | 0.432976 ± 0.00102514 (W 0.00124916) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.503214 ± 0.000594755 (W 0.00482919) | 1.01461 ± 0.00126225 (W 0.000530111) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.504064 ± 0.000295353 (W 0.00145277) | 1.01451 ± 0.00247508 (W 0.00131833) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.03805 ± 0.000905141 (W 0.00124411) | 2.34878 ± 0.00423204 (W 0.00382392) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.03995 ± 0.000260576 (W 0.00168971) | 2.34668 ± 0.00255451 (W 0.00586693) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.4385 ± 0.0408283 (W 0.0168174) | 13.3866 ± 0.22429 (W 0.0171651) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 6.37812 ± 0.0422597 (W 0.018799) | 13.4236 ± 0.192446 (W 0.0162357) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 40.5761 ± 0.069007 (W 0.0294556) | 77.7802 ± 1.0563 (W 0.0663176) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 40.709 ± 0.406847 (W 0.689866) | 77.7112 ± 0.563702 (W 0.0490046) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.25533 ± 0.0232528 (W 0.00138167) | 1.63622 ± 0.0135214 (W 0.00239588) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.25146 ± 0.0137172 (W 0.0031911) | 1.64064 ± 0.00898054 (W 0.00336077) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 48.5785 ± 0.0526499 (W 0.0334443) | 57.3629 ± 2.69663 (W 0.0907619) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 48.7089 ± 0.0918219 (W 0.147003) | 57.2323 ± 2.56454 (W 0.147655) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 40.152 ± 0.0566471 (W 0.0292613) | 48.3081 ± 0.139391 (W 0.0379108) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 40.1595 ± 0.102635 (W 0.0337584) | 48.2192 ± 0.149205 (W 0.0495908) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.1736 ± 0.0130588 (W 0.00235472) | 1.58303 ± 0.0105558 (W 0.00441475) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.18604 ± 0.014473 (W 0.0025652) | 1.57848 ± 0.00849777 (W 0.00318377) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.124376 ± 0.000288271 (W 0.000854985) | 0.155585 ± 0.000210792 (W 0.000893136) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.124686 ± 0.000324705 (W 0.000948578) | 0.157045 ± 0.00629318 (W 0.000887175) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.542493 ± 0.00238699 (W 0.0016205) | 0.771965 ± 0.00283755 (W 0.000913694) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.531893 ± 0.00126633 (W 0.0012054) | 0.775605 ± 0.000583473 (W 0.00119922) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.22577 ± 0.0018529 (W 0.00206989) | 1.93377 ± 0.00460953 (W 0.00253788) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.22926 ± 0.000877537 (W 0.00234465) | 1.93767 ± 0.00711404 (W 0.0023455) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.40493 ± 0.00263358 (W 0.00225907) | 3.44685 ± 0.00609592 (W 0.00367643) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 2.41511 ± 0.0106504 (W 0.00219554) | 3.44405 ± 0.00843117 (W 0.00584423) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 14.1881 ± 0.0733335 (W 0.0248359) | 19.8314 ± 0.294753 (W 0.0187548) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 14.1883 ± 0.184861 (W 0.0161348) | 19.4631 ± 0.188136 (W 0.0170191) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 91.3144 ± 0.916321 (W 0.453499) | 115.991 ± 0.073515 (W 0.128219) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 91.204 ± 0.508064 (W 0.141185) | 116.13 ± 0.0465074 (W 0.0763376) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.41721 ± 0.0210187 (W 0.0108585) | 2.87128 ± 0.00721656 (W 0.00548563) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.42106 ± 0.0216223 (W 0.00291764) | 2.86521 ± 0.00270915 (W 0.00208428) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 108.214 ± 2.75581 (W 0.0881432) | 112.712 ± 0.187284 (W 0.0506053) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 108.438 ± 2.7807 (W 0.0910145) | 113.165 ± 0.0768136 (W 0.107116) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 99.8869 ± 0.362714 (W 0.106692) | 103.972 ± 0.144988 (W 0.0663236) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 99.8083 ± 0.122797 (W 0.0348879) | 104.518 ± 0.232448 (W 0.0685699) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.34976 ± 0.0213583 (W 0.00841747) | 2.81285 ± 0.00197222 (W 0.00243306) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.35756 ± 0.0206006 (W 0.00282816) | 2.82397 ± 0.0149325 (W 0.00405817) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.065918 ± 0.000204287 (W 0.000794808) | 0.094097 ± 0.000175784 (W 0.000208953) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.066308 ± 1.73205e-05 (W 0.000249399) | 0.094047 ± 8.77515e-05 (W 0.000137732) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.253052 ± 0.000505206 (W 0.00101702) | 0.410327 ± 0.00177088 (W 0.00103056) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.254062 ± 0.000527857 (W 0.000755215) | 0.425116 ± 0.000741134 (W 0.00147041) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.565142 ± 0.000419682 (W 0.00125293) | 0.99305 ± 0.00126239 (W 0.00157659) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.567502 ± 0.00135515 (W 0.00141769) | 0.994588 ± 0.00128426 (W 0.000512144) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.11075 ± 0.00308014 (W 0.00144307) | 1.98525 ± 0.00120659 (W 0.00153513) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.1156 ± 0.00425956 (W 0.0011213) | 1.98525 ± 0.00518977 (W 0.00110935) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 6.61496 ± 0.0279563 (W 0.0133565) | 9.78669 ± 0.0237504 (W 0.010033) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 6.61605 ± 0.0224167 (W 0.00537443) | 9.80815 ± 0.00436589 (W 0.0147413) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 44.0819 ± 0.233924 (W 0.0400269) | 56.5292 ± 0.0927517 (W 0.0543281) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 44.0879 ± 0.0264676 (W 0.0676448) | 56.6118 ± 0.317591 (W 0.0475459) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.407858 ± 0.0020122 (W 0.0017902) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.21429 ± 0.00358099 (W 0.0101374) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.51914 ± 0.00822614 (W 0.00461183) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.0347 ± 0.0160546 (W 0.0142781) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 56.4303 ± 0.188447 (W 0.0780392) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 273.78 ± 1.52125 (W 0.366448) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.01282 ± 0.000137961 (W 5.68885e-05) | 0.01359 ± 4.98029e-05 (W 5.05104e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.012749 ± 5.5109e-05 (W 5.36498e-05) | 0.01355 ± 8.50314e-05 (W 2.77002e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.065788 ± 0.000170978 (W 7.95613e-05) | 0.069948 ± 0.000174738 (W 0.00014572) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.065978 ± 3.49333e-05 (W 0.000111445) | 0.069138 ± 6.245e-05 (W 0.000151721) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.187054 ± 0.000600797 (W 0.000392803) | 0.195173 ± 0.000446173 (W 0.000803069) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.187684 ± 0.00016773 (W 0.000185472) | 0.195024 ± 0.000489524 (W 0.00113266) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.434096 ± 0.0027891 (W 0.000486283) | 0.424297 ± 0.00155725 (W 0.00146792) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.430197 ± 0.00373682 (W 0.000468915) | 0.424497 ± 0.000859826 (W 0.00153921) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.91484 ± 0.00302709 (W 0.00168508) | 2.91123 ± 0.00380343 (W 0.00269387) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.91192 ± 0.000546717 (W 0.00264069) | 2.9097 ± 0.00729815 (W 0.00283526) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.8983 ± 0.662335 (W 0.0229713) | 20.7452 ± 0.0241653 (W 0.0222381) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.9349 ± 0.649333 (W 0.0272647) | 20.7499 ± 0.000568168 (W 0.0134152) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.774256 ± 0.000752512 (W 0.00128664) | 0.777705 ± 0.00248941 (W 0.00054497) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.773527 ± 0.000456641 (W 0.000837159) | 0.780336 ± 0.0123152 (W 0.0071991) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 49.3594 ± 0.0295153 (W 0.0232606) | 48.978 ± 0.101217 (W 0.0678204) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 49.4473 ± 0.0608721 (W 0.0329255) | 48.987 ± 0.0999042 (W 0.0299981) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00817 ± 5.7735e-06 (W 5.30311e-05) | 0.00647 ± 0.000105987 (W 1.68582e-05) | 0.01067 ± 5.03322e-05 (W 5.35472e-05) | 🔴 colmat 1.26× slower than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00954 ± 2.02567e-05 (W 5.34621e-05) | 0.0076 ± 8.14453e-05 (W 5.71857e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030109 ± 0.000140475 (W 0.000124499) | 0.026289 ± 0.000257358 (W 0.000484) | 0.052759 ± 8.63153e-05 (W 0.000145966) | 🔴 colmat 1.15× slower than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034009 ± 0.000150997 (W 0.000140819) | 0.029529 ± 0.000151767 (W 7.92465e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.071898 ± 0.000212838 (W 0.000205609) | 0.066258 ± 5.50757e-05 (W 8.63667e-05) | 0.134166 ± 0.000455741 (W 0.000991932) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.114707 ± 0.00053347 (W 0.00118439) | 0.104597 ± 0.000405582 (W 0.000913006) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.140056 ± 0.000274651 (W 0.00118674) | 0.138306 ± 0.00399373 (W 0.000329803) | 0.284031 ± 0.000787147 (W 0.00161523) | · | 🔵 colmat 2.03× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.229943 ± 0.0005058 (W 0.00191531) | 0.220393 ± 0.00170482 (W 0.00217652) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.809946 ± 0.00114584 (W 0.00111509) | 0.899312 ± 0.00221276 (W 0.00331875) | 1.99615 ± 0.00496387 (W 0.00415584) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `lu/n256/b1 [api-inclusive]` | 1.19539 ± 0.00534941 (W 0.00223889) | 1.28066 ± 0.00158414 (W 0.00700046) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.17548 ± 0.00894774 (W 0.00182565) | 5.50801 ± 0.0351115 (W 0.0105081) | 12.6872 ± 0.00871898 (W 0.0146884) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 6.72419 ± 0.0132039 (W 0.0138108) | 7.08525 ± 0.0314575 (W 0.0200679) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.385968 ± 0.00345198 (W 0.00162669) | 0.432176 ± 0.00167709 (W 0.00159275) | 0.604251 ± 0.000733848 (W 0.00157795) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.402088 ± 0.00052634 (W 0.00131291) | 0.455196 ± 0.000736546 (W 0.00260967) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 15.4418 ± 0.00647037 (W 0.0212476) | 16.2234 ± 0.0108656 (W 0.0456778) | 31.0964 ± 0.022208 (W 0.0350762) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 15.7515 ± 0.0124605 (W 0.0172963) | 16.5964 ± 0.0139535 (W 0.0323885) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.7589 ± 0.00959613 (W 0.0112253) | 17.9222 ± 0.0169603 (W 0.0182043) | 46.4961 ± 0.0963507 (W 0.0727462) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 17.2366 ± 0.0310543 (W 0.021573) | 17.0247 ± 0.0484826 (W 0.0194672) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.450266 ± 0.000807961 (W 0.00141646) | 0.442366 ± 0.00127688 (W 0.00125027) | 1.33698 ± 0.00181966 (W 0.00249327) | · | 🔵 colmat 2.97× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.465416 ± 0.00241951 (W 0.00126647) | 0.460826 ± 0.000990269 (W 0.00135854) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01037 ± 5.25389e-05 (W 4.3558e-05) | 0.009259 ± 0.000157259 (W 5.42153e-05) | 0.01471 ± 0.000105057 (W 3.74206e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01173 ± 1.47309e-05 (W 9.47908e-05) | 0.01064 ± 0.000110907 (W 9.47539e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.058508 ± 0.000460095 (W 0.00017697) | 0.055448 ± 8.2282e-05 (W 0.000118921) | 0.099227 ± 0.000293655 (W 0.000695199) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.063048 ± 0.000641171 (W 0.000214872) | 0.059038 ± 0.000193477 (W 0.000286007) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.177924 ± 0.000210587 (W 0.000781684) | 0.174335 ± 8.69502e-05 (W 0.000249847) | 0.313311 ± 0.00100321 (W 0.000899912) | · | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.216724 ± 0.000785642 (W 0.00102393) | 0.204974 ± 0.0010605 (W 0.00145152) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.411168 ± 0.000312714 (W 0.00151076) | 0.509234 ± 0.00428636 (W 0.00246056) | 0.812284 ± 0.00355684 (W 0.00419034) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.470175 ± 0.00185011 (W 0.00246692) | 0.558792 ± 0.00398302 (W 0.0044876) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 3.03668 ± 0.0209878 (W 0.00244256) | 4.03785 ± 0.0391406 (W 0.00769512) | 6.62355 ± 0.0427707 (W 0.00738368) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.21111 ± 0.0479835 (W 0.00909216) | 4.2353 ± 0.015483 (W 0.00656968) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 24.3555 ± 0.110127 (W 0.0252419) | 28.5184 ± 0.111647 (W 0.0251446) | 49.4111 ± 0.0416181 (W 0.0280833) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 23.5992 ± 0.0244849 (W 0.0237278) | 28.1461 ± 0.107422 (W 0.0331367) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.07286 ± 0.00422967 (W 0.00151369) | 1.1252 ± 0.0105015 (W 0.0023176) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.0729 ± 0.00329157 (W 0.00123113) | 1.12082 ± 0.00524065 (W 0.00164387) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 67.9902 ± 0.112216 (W 0.129222) | 68.3262 ± 0.19381 (W 0.166379) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 63.7903 ± 0.128543 (W 0.0403579) | 64.66 ± 0.0523638 (W 0.0378554) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 83.0158 ± 0.363995 (W 0.170419) | 99.2885 ± 0.606691 (W 0.144665) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 73.9264 ± 0.71568 (W 0.165967) | 90.2697 ± 0.797118 (W 0.0895024) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.36787 ± 0.00805788 (W 0.00104379) | 1.60761 ± 0.0198574 (W 0.00943335) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.27279 ± 0.350934 (W 0.00244953) | 1.48545 ± 0.015077 (W 0.0101603) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00304 ± 2.51661e-05 (W 1.14018e-05) | 0.00295 ± 4.95681e-05 (W 1.87083e-05) | 0.00469 ± 3.21455e-05 (W 3.60555e-05) | · | 🔵 colmat 1.54× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00381 ± 4.04145e-05 (W 3.56371e-05) | 0.00347 ± 2.08167e-05 (W 2.09093e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01517 ± 9.07377e-05 (W 3.12138e-05) | 0.01844 ± 0.000168226 (W 4.33278e-05) | 0.027399 ± 0.000141067 (W 0.000115863) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017679 ± 0.000206786 (W 8.12422e-05) | 0.02004 ± 4.7648e-05 (W 8.28149e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038859 ± 3.21455e-05 (W 3.21745e-05) | 0.043878 ± 0.000114136 (W 6.59037e-05) | 0.079067 ± 0.000438357 (W 8.2379e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.044349 ± 7.02377e-05 (W 9.31574e-05) | 0.046969 ± 5.63057e-05 (W 0.000108325) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.076968 ± 0.000104403 (W 6.76993e-05) | 0.089337 ± 9.07377e-05 (W 0.000134098) | 0.261132 ± 0.00169167 (W 0.00246138) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.085858 ± 7.75263e-05 (W 0.000245677) | 0.092697 ± 3.05505e-05 (W 0.00117872) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.455355 ± 0.00260426 (W 0.00169329) | 0.512684 ± 0.00058 (W 0.00237119) | 1.11565 ± 0.0237317 (W 0.00439545) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.481675 ± 0.00164968 (W 0.00156665) | 0.525464 ± 0.000304357 (W 0.00153233) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.84059 ± 0.00486573 (W 0.00188927) | 2.99937 ± 0.00174554 (W 0.00106102) | 7.25708 ± 0.038768 (W 0.0151732) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 3.03891 ± 0.0254278 (W 0.0512896) | 3.05937 ± 0.00316482 (W 0.00123207) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00101 ± 1e-05 (W 1.41421e-05) | 0.00093 ± 1.1547e-05 (W 1e-05) | 0.00064 ± 0 (W 2.38747e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.58× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00218 ± 2.36714e-05 (W 2.07894e-05) | 0.00201 ± 5.7735e-06 (W 3.07441e-05) | 0.00166 ± 0 (W 2.60768e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00387 ± 6.08276e-06 (W 3.12282e-05) | 0.00361 ± 1.1547e-05 (W 0.000316547) | 0.00314 ± 9.50438e-06 (W 1.64317e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.23× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00594 ± 6.08276e-05 (W 5.6473e-05) | 0.005709 ± 2.51064e-05 (W 2.12179e-05) | 0.0051 ± 5.7735e-06 (W 1.66193e-05) | · | 🔴 colmat 1.16× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.017709 ± 0.000122202 (W 4.62418e-05) | 0.01747 ± 0.000234578 (W 6.66206e-05) | 0.01774 ± 3.76431e-05 (W 5.16265e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.062348 ± 6.08276e-05 (W 0.00033918) | 0.063458 ± 0.000515881 (W 0.00100174) | 0.066568 ± 0.000156312 (W 0.000172424) | · | 🔵 colmat 1.07× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00906 ± 9.64365e-05 (W 6.41272e-05) | 0.007069 ± 4.59384e-05 (W 3.37224e-05) | 0.01062 ± 1.57162e-05 (W 7.38187e-05) | 🔴 colmat 1.28× slower than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0107 ± 9.55528e-05 (W 5.58408e-05) | 0.0085 ± 2.88675e-05 (W 5.47467e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032669 ± 0.000486929 (W 9.50263e-05) | 0.028109 ± 6.55515e-05 (W 4.07333e-05) | 0.051399 ± 0.000120168 (W 0.000164336) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.035629 ± 0.000130512 (W 0.000762556) | 0.031139 ± 4.04145e-05 (W 6.09934e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.074948 ± 0.000692033 (W 0.000182071) | 0.067948 ± 0.000213277 (W 0.000109262) | 0.129487 ± 0.000354218 (W 0.000845458) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.117907 ± 0.00199732 (W 0.00182269) | 0.105716 ± 0.000977127 (W 0.00173711) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.149456 ± 0.00275246 (W 0.00103769) | 0.134466 ± 0.00384567 (W 0.000797366) | 0.275481 ± 0.000936958 (W 0.00116363) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.236922 ± 0.00107903 (W 0.00240581) | 0.217293 ± 0.000776595 (W 0.00269464) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.833464 ± 0.00197957 (W 0.00163949) | 0.813256 ± 0.00511705 (W 0.00170345) | 1.68082 ± 0.00201196 (W 0.00216027) | · | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.877723 ± 0.000688329 (W 0.00169227) | 0.873733 ± 0.00898428 (W 0.0101482) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.23745 ± 0.00255504 (W 0.00370266) | 5.24702 ± 0.0365879 (W 0.0142656) | 11.2001 ± 0.01238 (W 0.0170981) | · | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 5.52849 ± 0.00962337 (W 0.0339727) | 5.47096 ± 0.0556552 (W 0.0293128) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0099 ± 2.08167e-05 (W 2.99048e-05) | 0.02261 ± 9.43416e-05 (W 0.000217851) | 0.016829 ± 9.02053e-05 (W 4.83766e-05) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.051628 ± 0.000133418 (W 7.96323e-05) | 0.096177 ± 0.000460533 (W 0.000330484) | 0.099897 ± 0.00106086 (W 0.000724106) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.150846 ± 0.00180635 (W 0.000863738) | 0.219383 ± 0.000433474 (W 0.0011504) | 0.311501 ± 0.0017732 (W 0.00123618) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.33503 ± 0.00921077 (W 0.000892073) | 0.393838 ± 0.001338 (W 0.00134582) | 0.597141 ± 0.00232144 (W 0.00213294) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 1.96311 ± 0.00226112 (W 0.00125689) | 2.03702 ± 0.0132656 (W 0.000869954) | 3.73371 ± 0.0171966 (W 0.00660279) | · | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 11.2132 ± 0.0307777 (W 0.00480135) | 11.5525 ± 0.0116872 (W 0.0184461) | 25.8459 ± 0.0193224 (W 0.0254319) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.914922 ± 0.00367994 (W 0.00186604) | 1.09647 ± 0.00740425 (W 0.00190037) | 1.4755 ± 0.00264904 (W 0.00372507) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 32.9413 ± 0.0243167 (W 0.0214801) | 35.0293 ± 0.128989 (W 0.0251457) | 64.9747 ± 0.0999228 (W 0.0554854) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 34.9164 ± 0.137682 (W 0.0302355) | 35.4942 ± 0.0534697 (W 0.062608) | 96.1048 ± 0.0986523 (W 0.200235) | · | 🔵 colmat 2.75× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.996209 ± 0.00110546 (W 0.00369614) | 1.01521 ± 0.000415116 (W 0.00158439) | 2.20828 ± 0.00629358 (W 0.00165157) | · | 🔵 colmat 2.22× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02139 ± 6.64605e-05 (W 4.63929e-05) | 0.043339 ± 4e-05 (W 0.000687949) | 0.034869 ± 9.50438e-05 (W 7.48331e-05) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023249 ± 8.35484e-05 (W 8.14512e-05) | 0.045229 ± 0.000121355 (W 0.000237024) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.122237 ± 0.00135716 (W 0.000679764) | 0.172994 ± 0.000564163 (W 0.0010672) | 0.281142 ± 0.000784759 (W 0.000847604) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.138936 ± 0.000879517 (W 0.00212666) | 0.191844 ± 0.000636475 (W 0.00120185) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.303561 ± 0.0051136 (W 0.00058809) | 0.383147 ± 0.00234412 (W 0.00108159) | 0.765068 ± 0.0012396 (W 0.00120287) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.376958 ± 0.0023284 (W 0.00235916) | 0.445896 ± 0.00160289 (W 0.00210594) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.66006 ± 0.00238431 (W 0.00128097) | 0.737867 ± 0.00216217 (W 0.00119126) | 1.68267 ± 0.000185203 (W 0.00398806) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.787726 ± 0.00314185 (W 0.00171481) | 0.858174 ± 0.00280601 (W 0.00239179) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.13793 ± 0.0187348 (W 0.00357266) | 4.2404 ± 0.0352624 (W 0.00465151) | 10.8879 ± 0.0268421 (W 0.0126762) | · | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 4.70772 ± 0.00466513 (W 0.00748084) | 4.83451 ± 0.0215956 (W 0.00859931) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 25.9194 ± 0.0450532 (W 0.0169141) | 26.354 ± 0.0215179 (W 0.0325192) | 67.8334 ± 0.0511561 (W 0.0324106) | · | 🔵 colmat 2.62× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 27.985 ± 0.070935 (W 0.0338552) | 28.6073 ± 0.00561178 (W 0.0202836) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.77388 ± 0.00671739 (W 0.00294428) | 1.93166 ± 0.0114893 (W 0.00185462) | 3.70544 ± 0.00513346 (W 0.00911816) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 2.12523 ± 0.0243245 (W 0.0101748) | 2.33492 ± 0.00530709 (W 0.00227653) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 85.4584 ± 0.021304 (W 0.0543248) | 84.334 ± 0.102582 (W 0.0676112) | 183.939 ± 0.163509 (W 0.240186) | · | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 91.5573 ± 0.374896 (W 0.152214) | 92.5372 ± 0.10059 (W 0.164375) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 37.0602 ± 0.160984 (W 0.0314083) | 37.7926 ± 0.143345 (W 0.0336147) | 104.078 ± 0.263736 (W 0.118189) | · | 🔵 colmat 2.81× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 37.1017 ± 0.135434 (W 0.00989894) | 37.7155 ± 0.0490475 (W 0.0396886) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.05624 ± 0.001568 (W 0.00116367) | 1.07939 ± 0.00678028 (W 0.00105218) | 2.40521 ± 0.011795 (W 0.00197599) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 1.07434 ± 0.00289254 (W 0.00183412) | 1.09646 ± 0.00643475 (W 0.00130874) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049719 ± 5.45008e-05 (W 0.000831728) | 0.106037 ± 0.000155671 (W 0.00124955) | 0.063428 ± 0.000196299 (W 6.05805e-05) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.049758 ± 0.000181403 (W 6.74337e-05) | 0.106067 ± 5.50757e-05 (W 0.000177573) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.197823 ± 0.000365267 (W 0.000734255) | 0.415707 ± 0.00124649 (W 0.00132189) | 0.3065 ± 0.00111503 (W 0.00123768) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.198874 ± 0.000906438 (W 0.00125531) | 0.416246 ± 0.00194263 (W 0.00142516) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.502914 ± 0.0024255 (W 0.0011894) | 0.996699 ± 0.00045721 (W 0.00052074) | 0.860642 ± 0.00256869 (W 0.00108641) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.502683 ± 0.00149109 (W 0.00180461) | 0.997028 ± 0.000472282 (W 0.000915938) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.01972 ± 0.00342162 (W 0.00113464) | 2.32603 ± 0.00422468 (W 0.00469466) | 1.76122 ± 0.00471852 (W 0.00170786) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.02212 ± 0.000540713 (W 0.00164729) | 2.328 ± 0.00395765 (W 0.00214955) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.86453 ± 0.0338985 (W 0.00939991) | 12.863 ± 0.058664 (W 0.0123373) | 13.5084 ± 0.100169 (W 0.0564903) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 5.85582 ± 0.0102959 (W 0.0077751) | 12.8757 ± 0.0294628 (W 0.0211961) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 38.6255 ± 0.112858 (W 0.0311242) | 74.8008 ± 0.278782 (W 0.0676946) | 104.719 ± 0.208291 (W 0.100384) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 38.7816 ± 0.117561 (W 0.0618488) | 74.6446 ± 0.0722655 (W 0.0430055) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.18059 ± 0.0157336 (W 0.00198537) | 1.58458 ± 0.00902288 (W 0.00124233) | 2.41722 ± 0.00500778 (W 0.00652017) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.18848 ± 0.0117494 (W 0.00177874) | 1.58595 ± 0.00934977 (W 0.00258906) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 40.0718 ± 0.0202522 (W 0.0310215) | 48.51 ± 0.12909 (W 0.0395361) | 86.983 ± 0.354449 (W 0.0518415) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 40.0655 ± 0.0612012 (W 0.025811) | 48.1859 ± 0.219677 (W 0.0259705) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 48.5852 ± 0.0856198 (W 0.0540702) | 57.2749 ± 2.49898 (W 0.0613674) | 130.651 ± 3.37736 (W 0.348021) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 48.6375 ± 0.0461925 (W 0.0303554) | 57.1455 ± 0.0528572 (W 0.0415318) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.25768 ± 0.00888877 (W 0.00118849) | 1.63964 ± 0.00436224 (W 0.00238279) | 3.54739 ± 0.0786747 (W 0.00472908) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.25939 ± 0.0112153 (W 0.00113259) | 1.64277 ± 0.00503904 (W 0.00251636) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.123096 ± 0.000687192 (W 0.00093653) | 0.154545 ± 0.00740877 (W 0.000780814) | 0.163665 ± 0.000417971 (W 0.000925608) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.123146 ± 0.000534634 (W 0.000796574) | 0.154585 ± 0.000383014 (W 0.000972899) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.529523 ± 0.00481728 (W 0.00150824) | 0.791945 ± 0.00328002 (W 0.00103946) | 0.859742 ± 0.00229396 (W 0.00140436) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.529103 ± 0.00446871 (W 0.00168588) | 0.793885 ± 0.00108937 (W 0.00118442) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.22153 ± 0.00328942 (W 0.0016446) | 1.9088 ± 0.00469951 (W 0.00231767) | 2.22274 ± 0.00556013 (W 0.00285556) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 1.22477 ± 0.00499174 (W 0.0011747) | 1.90907 ± 0.00666886 (W 0.0135484) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.3835 ± 0.00769812 (W 0.00195428) | 3.42053 ± 0.00671241 (W 0.00572816) | 4.59357 ± 0.00113924 (W 0.0032841) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 2.39702 ± 0.0138374 (W 0.00325631) | 3.42888 ± 0.00233569 (W 0.00581893) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 13.693 ± 0.00693058 (W 0.0179353) | 19.1994 ± 0.0844542 (W 0.0279339) | 31.2008 ± 0.471272 (W 0.118227) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 13.7557 ± 0.087237 (W 0.023202) | 19.2656 ± 0.0780475 (W 0.0247561) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 88.912 ± 0.0721274 (W 0.0511821) | 114.211 ± 0.136501 (W 0.0990526) | 212.84 ± 0.205005 (W 0.289624) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 88.9008 ± 0.26126 (W 0.225235) | 114.09 ± 0.099092 (W 0.112566) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.32156 ± 0.0137043 (W 0.00217368) | 2.79607 ± 0.00522893 (W 0.00459513) | 5.64801 ± 0.0134157 (W 0.00736669) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.32834 ± 0.0139488 (W 0.00244581) | 2.8295 ± 0.0143784 (W 0.00776425) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 99.5169 ± 0.151701 (W 0.0840002) | 103.754 ± 0.0106761 (W 0.0477671) | 232.614 ± 0.387069 (W 0.293966) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 99.6986 ± 0.381374 (W 0.172018) | 104.076 ± 0.184151 (W 0.039357) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 108.627 ± 0.307926 (W 0.121234) | 113.113 ± 0.27018 (W 0.0698644) | 359.571 ± 2.35185 (W 0.692306) | · | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 108.28 ± 0.193495 (W 0.11169) | 113.456 ± 0.338507 (W 0.0861011) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.43616 ± 0.0100555 (W 0.00226094) | 2.87975 ± 0.00480432 (W 0.00148278) | 7.89098 ± 0.0603066 (W 0.00767694) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 3.24× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.44132 ± 0.00307422 (W 0.00166561) | 2.91386 ± 0.0135209 (W 0.00238244) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.066158 ± 0.000461122 (W 0.000913329) | 0.093987 ± 0.000157162 (W 0.000839595) | 0.094157 ± 0.000313741 (W 0.000731313) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.066428 ± 0.000505008 (W 0.000123774) | 0.094298 ± 0.000152644 (W 0.000241413) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.253372 ± 0.000860174 (W 0.000872509) | 0.409587 ± 0.000350386 (W 0.00100404) | 0.514595 ± 0.000527798 (W 0.00150134) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.254482 ± 0.000743707 (W 0.000730602) | 0.424476 ± 0.00098593 (W 0.00158239) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.564902 ± 0.00247111 (W 0.00141011) | 0.993768 ± 0.0016181 (W 0.000405676) | 1.28917 ± 0.000543385 (W 0.00157011) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.567191 ± 0.000766923 (W 0.00122967) | 0.99203 ± 0.00339496 (W 0.000598932) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.10556 ± 0.00114503 (W 0.000697083) | 1.98112 ± 0.000332491 (W 0.0109919) | 2.80279 ± 0.00532581 (W 0.00386138) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 1.10807 ± 0.000601191 (W 0.000825632) | 1.98167 ± 0.00490543 (W 0.000987735) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 6.59474 ± 0.0344157 (W 0.00503173) | 9.71402 ± 0.0142624 (W 0.00538889) | 16.7906 ± 0.0371798 (W 0.012427) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 6.55789 ± 0.0209495 (W 0.00770033) | 9.74134 ± 0.00234834 (W 0.00921971) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 43.8687 ± 0.0506075 (W 0.0350104) | 55.6632 ± 0.153345 (W 0.0266721) | 105.045 ± 0.0577682 (W 0.0803946) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 44.0604 ± 0.140158 (W 0.106959) | 55.5703 ± 0.0296452 (W 0.0245302) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.408308 ± 0.00127271 (W 0.0024376) | - | 0.649659 ± 0.00187969 (W 0.000948048) | - | 🔵 colmat 1.59× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.20094 ± 0.00147931 (W 0.00178568) | - | 3.75317 ± 0.00913216 (W 0.00256365) | - | 🔵 colmat 1.71× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.64771 ± 0.00219398 (W 0.00363135) | - | 9.60277 ± 0.0107922 (W 0.00908497) | - | 🔵 colmat 1.70× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.0818 ± 0.0182337 (W 0.00529896) | - | 19.2771 ± 0.0142917 (W 0.0142938) | - | 🔵 colmat 1.91× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 55.7283 ± 0.0977117 (W 0.102513) | - | 94.434 ± 0.197004 (W 0.0373672) | - | 🔵 colmat 1.69× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 270.071 ± 0.527578 (W 1.37674) | - | 618.938 ± 0.821851 (W 0.481163) | - | 🔵 colmat 2.29× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.01264 ± 5.07642e-05 (W 6.82078e-05) | 0.013589 ± 2.12211e-05 (W 6.32708e-05) | 0.031749 ± 0.000115902 (W 5.94138e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.01112 ± 0.000580259 (W 2.58515e-05) | 0.01351 ± 1.95021e-05 (W 4.6886e-05) | 0.02138 ± 0.000154662 (W 1.54693e-05) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.064808 ± 0.000300056 (W 0.000879528) | 0.069527 ± 0.000191068 (W 7.15542e-05) | 0.170164 ± 0.00108966 (W 0.00106251) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.065148 ± 0.000205508 (W 0.000158808) | 0.068838 ± 0.000342394 (W 8.48363e-05) | 0.180774 ± 0.000244296 (W 0.000868324) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.184014 ± 0.000247857 (W 0.000884048) | 0.193384 ± 0.000705006 (W 0.00134035) | 0.468615 ± 0.000491359 (W 0.00152126) | · | 🔵 colmat 2.55× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.184235 ± 0.000461974 (W 0.00129114) | 0.193554 ± 0.000765219 (W 0.00130697) | 0.453806 ± 0.000155671 (W 0.00113875) | · | 🔵 colmat 2.46× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.425547 ± 0.00183198 (W 0.00155159) | 0.415387 ± 0.0011185 (W 0.000848133) | 1.21055 ± 0.00742295 (W 0.00374678) | · | 🔵 colmat 2.84× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.425747 ± 0.00240882 (W 0.0013186) | 0.419617 ± 0.0012967 (W 0.000810636) | 1.08332 ± 0.00258822 (W 0.00323665) | · | 🔵 colmat 2.54× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.88678 ± 0.0039405 (W 0.00647846) | 2.88999 ± 0.00288795 (W 0.00181944) | 8.9115 ± 0.0198429 (W 0.0335823) | · | 🔵 colmat 3.09× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.88353 ± 0.00451214 (W 0.00166819) | 2.88989 ± 0.00661201 (W 0.00113157) | 7.12703 ± 0.00895996 (W 0.0156943) | · | 🔵 colmat 2.47× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.4007 ± 0.0454123 (W 0.0440724) | 20.4013 ± 0.0342386 (W 0.014704) | 55.7279 ± 0.038467 (W 0.0469385) | · | 🔵 colmat 2.73× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.4477 ± 0.0395976 (W 0.0182875) | 20.4376 ± 0.0501269 (W 0.0135788) | 42.3554 ± 0.0707406 (W 0.0500491) | · | 🔵 colmat 2.07× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.824724 ± 0.0126599 (W 0.00117924) | 0.818725 ± 0.00108503 (W 0.00142624) | 1.93354 ± 0.00259733 (W 0.00435197) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.820535 ± 0.0132697 (W 0.00109258) | 0.816925 ± 0.00198963 (W 0.000674052) | 2.26712 ± 0.000604605 (W 0.00471671) | · | 🔵 colmat 2.76× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 48.7973 ± 0.0091284 (W 0.052649) | 48.892 ± 0.035342 (W 0.0676093) | 112.723 ± 0.423668 (W 0.106604) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 48.8631 ± 0.0289031 (W 0.0834029) | 48.8709 ± 0.0838445 (W 0.0522323) | 119.606 ± 0.273737 (W 0.0967361) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00419 ± 2.88675e-05 (W 2.74627e-05) | 0.00513 ± 3.56417e-05 (W 2.4499e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00556 ± 5.55608e-05 (W 7.37916e-05) | 0.00484 ± 3.45977e-05 (W 4.98417e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.012989 ± 8.90524e-05 (W 6.9601e-05) | 0.02183 ± 2.85832e-05 (W 8.92816e-05) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.0174 ± 0.000231294 (W 0.000167151) | 0.014489 ± 0.000198948 (W 0.000109883) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027419 ± 0.000113578 (W 8.16701e-05) | 0.050288 ± 0.0004362 (W 0.000261561) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036788 ± 0.000235479 (W 0.000296361) | 0.030839 ± 9.71253e-05 (W 0.000194679) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.046209 ± 0.000226775 (W 0.000136222) | 0.095917 ± 0.00100201 (W 0.00128384) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.062698 ± 0.000655769 (W 0.00057543) | 0.056429 ± 7.22519e-05 (W 0.000257319) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.192674 ± 0.000845593 (W 0.000887705) | 0.952461 ± 0.00532194 (W 0.00671568) | - | 🔵 colmat 4.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.343579 ± 0.00146 (W 0.00154946) | 0.360188 ± 0.00149913 (W 0.00203372) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.98223 ± 0.00221479 (W 0.000882317) | 7.00388 ± 0.00314007 (W 0.00979077) | - | 🔵 colmat 7.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.71548 ± 0.00370501 (W 0.00299903) | 2.3296 ± 0.018563 (W 0.00759134) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.188284 ± 0.00323054 (W 0.00105328) | 0.506425 ± 0.0045179 (W 0.00125632) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.157935 ± 0.000208167 (W 0.000924267) | 0.191594 ± 0.00273909 (W 0.00539021) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.76868 ± 0.0186514 (W 0.00451294) | 17.0526 ± 0.0356853 (W 0.0191211) | - | 🔵 colmat 4.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.0263 ± 0.0602486 (W 0.0246058) | 5.81818 ± 0.0279393 (W 0.00849678) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.95533 ± 0.00789535 (W 0.00212079) | 42.8091 ± 1.11361 (W 0.0568496) | - | 🔵 colmat 14.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.90987 ± 0.109975 (W 0.0796045) | 8.94253 ± 0.167531 (W 0.00971081) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.107466 ± 0.000501947 (W 0.000749047) | 2.07238 ± 0.00115621 (W 0.0142378) | - | 🔵 colmat 19.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.230053 ± 0.0016608 (W 0.00126045) | 0.288461 ± 0.00166986 (W 0.000794487) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0069 ± 6.37992e-05 (W 2.26318e-05) | 0.00558 ± 5.07642e-05 (W 2.88305e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00853 ± 0.000160936 (W 3.955e-05) | 0.00696 ± 6.1101e-05 (W 4.19309e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025709 ± 0.000162973 (W 5.11292e-05) | 0.02382 ± 0.000425829 (W 4.27575e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030559 ± 0.000289194 (W 0.000178382) | 0.026159 ± 9.30609e-05 (W 5.63578e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.061178 ± 7.54983e-05 (W 3.91152e-05) | 0.057438 ± 0.000384231 (W 7.61853e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.069838 ± 0.000517912 (W 0.000785252) | 0.062278 ± 0.000782134 (W 0.000335037) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.125616 ± 0.000365103 (W 0.000814621) | 0.124546 ± 0.0010051 (W 0.000805912) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.149286 ± 0.000640274 (W 0.000585175) | 0.134616 ± 0.000994128 (W 0.00100163) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.888112 ± 0.00746586 (W 0.00114144) | 0.90484 ± 0.0137915 (W 0.0147538) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.878773 ± 0.00279202 (W 0.00433163) | 0.92034 ± 0.0044073 (W 0.00663724) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.51613 ± 0.0394041 (W 0.00932681) | 8.96542 ± 0.0683579 (W 0.013255) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.56924 ± 0.0360398 (W 0.0175476) | 8.45125 ± 0.212467 (W 0.0236345) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.411807 ± 0.000961925 (W 0.0010544) | 0.613861 ± 0.280279 (W 0.00209726) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.319781 ± 0.00153917 (W 0.00753667) | 0.34064 ± 0.0034522 (W 0.00496302) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 16.5962 ± 0.197766 (W 0.182339) | 31.1485 ± 0.225989 (W 0.111239) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.8195 ± 0.0594759 (W 0.178411) | 17.6209 ± 0.0363942 (W 0.0195354) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 14.8536 ± 0.0441381 (W 0.0131721) | 16.2293 ± 0.00317931 (W 0.0134122) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.1183 ± 0.28895 (W 0.555253) | 27.9004 ± 0.816781 (W 0.0578165) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.240223 ± 0.00191439 (W 0.000898089) | 0.305151 ± 0.0109402 (W 0.00199757) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.612601 ± 0.00795262 (W 0.00171455) | 0.702818 ± 0.0112727 (W 0.00253047) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00219 ± 0.000106927 (W 1.17132e-05) | 0.00261 ± 3.55012e-05 (W 1.22556e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00177 ± 2.3094e-05 (W 3.90026e-05) | 0.001709 ± 0.000109911 (W 2.91548e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00926 ± 2.51661e-05 (W 2.64064e-05) | 0.019209 ± 4.00042e-05 (W 1.56621e-05) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00676 ± 5.7735e-06 (W 2.91582e-05) | 0.00677 ± 2e-05 (W 3.55696e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01691 ± 4.59021e-05 (W 3.26696e-05) | 0.099497 ± 0.000175214 (W 7.37442e-05) | - | 🔵 colmat 5.88× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01334 ± 9.25761e-05 (W 7.16115e-05) | 0.01316 ± 8.10987e-05 (W 2.7898e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029229 ± 0.000181751 (W 8.45577e-05) | 0.176584 ± 1.95021e-05 (W 0.00113161) | - | 🔵 colmat 6.04× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.02381 ± 5.51392e-05 (W 3.0138e-05) | 0.02392 ± 6.22923e-05 (W 6.05739e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.116457 ± 0.000661539 (W 0.000180741) | 0.410519 ± 0.000211114 (W 0.00152093) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.123316 ± 0.00117007 (W 0.00211004) | 0.127437 ± 0.00157489 (W 0.000713138) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.689772 ± 0.00301719 (W 0.00489344) | 1.22932 ± 0.00220402 (W 0.0039479) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.63004 ± 0.00109879 (W 0.00139826) | 0.76805 ± 0.0123222 (W 0.00138224) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00051 ± 1e-05 (W 1.30384e-05) | 0.00046 ± 1e-05 (W 1.09545e-05) | 0.00031 ± 0 (W 1.73205e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.65× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00108 ± 2e-05 (W 1.51658e-05) | 0.00099 ± 1.1547e-05 (W 1.14018e-05) | 0.0006 ± 0 (W 1.51658e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.80× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00182 ± 2.64575e-05 (W 2.28035e-05) | 0.00167 ± 1.52753e-05 (W 1.78885e-05) | 0.00093 ± 0 (W 2.60768e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.96× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00247 ± 5.7735e-06 (W 1.58114e-05) | 0.00227 ± 2e-05 (W 2.60806e-05) | 0.00132 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00605 ± 2.51661e-05 (W 2.09332e-05) | 0.005669 ± 2.09841e-05 (W 3.9802e-05) | 0.00339 ± 1e-05 (W 2.50998e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.78× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.018429 ± 0.000199817 (W 6.87699e-05) | 0.017579 ± 9.07028e-05 (W 0.000106298) | 0.01043 ± 4.89932e-05 (W 3.96648e-05) | · | 🔴 colmat 1.77× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00476 ± 4.56107e-05 (W 2.39625e-05) | 0.00561 ± 0.000100167 (W 2.63666e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00659 ± 3.60555e-05 (W 8.19768e-05) | 0.00541 ± 4.6188e-05 (W 2.75899e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012839 ± 0.000207926 (W 4.65005e-05) | 0.022379 ± 6.61085e-05 (W 4.35695e-05) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0185 ± 0.000154824 (W 7.27619e-05) | 0.015339 ± 6.55769e-05 (W 0.00588304) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02504 ± 7.01926e-05 (W 6.37119e-05) | 0.050399 ± 0.000330061 (W 7.44198e-05) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.036569 ± 0.000125831 (W 0.000871586) | 0.030789 ± 0.000130767 (W 7.70065e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040899 ± 0.000180583 (W 0.000151942) | 0.093498 ± 0.000679373 (W 0.000954919) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.064278 ± 0.000158547 (W 0.000287809) | 0.057338 ± 0.000266965 (W 0.000136822) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.169795 ± 0.000799579 (W 0.00122023) | 0.512574 ± 0.013039 (W 0.00803596) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.264642 ± 0.00112878 (W 0.00137022) | 0.287793 ± 0.00142809 (W 0.00171851) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.861834 ± 0.000912066 (W 0.0013019) | 5.17301 ± 0.0139145 (W 0.010929) | - | 🔵 colmat 6.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.34304 ± 0.00220689 (W 0.00603871) | 2.10516 ± 0.17085 (W 0.00458505) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01199 ± 3.78594e-05 (W 0.00013502) | 0.016549 ± 4.72582e-05 (W 6.70992e-05) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.041729 ± 0.000453961 (W 0.000269741) | 0.079987 ± 0.000291222 (W 9.81443e-05) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.076137 ± 0.000283784 (W 0.000811842) | 0.167185 ± 0.000431787 (W 0.000857211) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.122526 ± 0.000326129 (W 0.00116606) | 0.289751 ± 0.00106107 (W 0.00122911) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.655402 ± 0.00292012 (W 0.00130483) | 1.0959 ± 0.00261812 (W 0.00261318) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.8934 ± 0.0101349 (W 0.00715209) | 6.66304 ± 0.0447853 (W 0.00877478) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.433487 ± 0.00369561 (W 0.00164724) | 0.98089 ± 0.000564476 (W 0.00194132) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 10.1403 ± 0.00134205 (W 0.0246399) | 31.3764 ± 0.0137729 (W 0.0846121) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 8.90284 ± 0.455747 (W 0.0147813) | 9.24566 ± 0.237652 (W 0.0236762) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.510594 ± 0.000895411 (W 0.00355765) | 0.518544 ± 0.00200474 (W 0.00265726) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01865 ± 0.000198008 (W 7.16959e-05) | 0.022679 ± 0.000104978 (W 5.73001e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01368 ± 0.000166533 (W 0.00022077) | 0.01935 ± 0.000100351 (W 5.76654e-05) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.061998 ± 0.000361138 (W 0.00057328) | 0.102917 ± 0.000197315 (W 0.000152244) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.045239 ± 0.000136346 (W 0.000284052) | 0.069718 ± 0.000198184 (W 0.00116078) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.125336 ± 0.000187172 (W 0.000344842) | 0.216773 ± 0.000633038 (W 0.00114819) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.109816 ± 0.000242199 (W 0.000301747) | 0.159715 ± 0.00029 (W 0.000543065) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.225643 ± 0.000231733 (W 0.000993192) | 0.388479 ± 0.00333731 (W 0.00167039) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.223413 ± 0.00108005 (W 0.0018648) | 0.296622 ± 0.000192382 (W 0.00105865) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.00109 ± 0.00427495 (W 0.00169929) | 1.44313 ± 0.00472161 (W 0.00328826) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.0463 ± 0.00621861 (W 0.00138116) | 1.12035 ± 0.0019552 (W 0.00264456) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 5.45386 ± 0.0143011 (W 0.00446823) | 9.21244 ± 0.0524734 (W 0.0115491) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.40832 ± 0.00325141 (W 0.00691813) | 6.39358 ± 0.234741 (W 0.00688551) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.590242 ± 0.000539834 (W 0.00236812) | 1.11163 ± 0.00272111 (W 0.00147063) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.573952 ± 0.000380421 (W 0.00202981) | 0.64441 ± 0.000608523 (W 0.00194333) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 20.0333 ± 0.105333 (W 0.0532467) | 38.4432 ± 0.0843443 (W 0.0751994) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 19.369 ± 0.143485 (W 0.0191598) | 18.5876 ± 0.610029 (W 0.0169957) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 9.93003 ± 0.075809 (W 0.0160223) | 9.07102 ± 0.258027 (W 0.00994273) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.75937 ± 0.0486578 (W 0.305735) | 15.6789 ± 1.30097 (W 0.0245013) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.528164 ± 0.00365673 (W 0.00445602) | 0.531723 ± 0.0010776 (W 0.00324299) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.373688 ± 0.00123555 (W 0.00208818) | 0.390338 ± 0.00295595 (W 0.00173636) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032329 ± 0.000711501 (W 6.35468e-05) | 0.073138 ± 0.000167432 (W 8.13462e-05) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032109 ± 0.000211266 (W 0.000168523) | 0.073408 ± 0.000126623 (W 0.000155287) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115156 ± 0.000490571 (W 0.000802217) | 0.265612 ± 0.00112067 (W 0.000776383) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.114347 ± 0.000548878 (W 0.00137509) | 0.266162 ± 0.001475 (W 0.00129574) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.247133 ± 0.000847028 (W 0.000869596) | 0.598092 ± 0.0077262 (W 0.00117936) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.247722 ± 0.000539528 (W 0.00133595) | 0.586973 ± 0.00111493 (W 0.0012242) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.442506 ± 0.000145018 (W 0.00120916) | 1.13094 ± 0.0129214 (W 0.00190663) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.443126 ± 0.00113931 (W 0.00148095) | 1.13035 ± 0.000838111 (W 0.00117277) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.99273 ± 0.00595694 (W 0.00466102) | 5.16727 ± 0.0183793 (W 0.00763117) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.99309 ± 0.0067522 (W 0.00665712) | 5.19486 ± 0.0279753 (W 0.00328578) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.2575 ± 0.0852557 (W 0.0164611) | 26.855 ± 0.231331 (W 0.0311352) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 10.8857 ± 0.232305 (W 0.0113173) | 27.0268 ± 0.0971056 (W 0.0211687) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.476745 ± 0.0018175 (W 0.00184859) | 0.706798 ± 0.0028417 (W 0.00302716) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.476985 ± 0.000984795 (W 0.00163972) | 0.707259 ± 0.00173211 (W 0.00245981) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.5223 ± 0.028086 (W 0.0110299) | 15.1793 ± 0.0209294 (W 0.0218703) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.5114 ± 0.0099463 (W 0.0191595) | 15.2215 ± 0.0276925 (W 0.00678986) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.4571 ± 0.0249035 (W 0.0100736) | 13.1258 ± 0.0574477 (W 0.0135887) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.3829 ± 0.0443459 (W 0.00366087) | 13.1519 ± 0.0499584 (W 0.0210956) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.442936 ± 0.000825086 (W 0.00145499) | 0.680329 ± 0.00164065 (W 0.00115715) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.443016 ± 0.00198171 (W 0.0015001) | 0.679229 ± 0.00110735 (W 0.00173265) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.081808 ± 0.000249433 (W 0.000876161) | 0.090837 ± 0.00100917 (W 0.000882259) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082288 ± 0.000318957 (W 0.00042641) | 0.091627 ± 0.00106789 (W 0.000257661) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.284981 ± 0.00508981 (W 0.00119141) | 0.367489 ± 0.00714183 (W 0.00121017) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.292971 ± 0.00145442 (W 0.00246362) | 0.356669 ± 0.00943155 (W 0.00117213) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.602772 ± 0.00273887 (W 0.000903994) | 1.028 ± 0.000809494 (W 0.000344079) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.601601 ± 0.000926231 (W 0.000828082) | 1.04788 ± 0.00109131 (W 0.00163804) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.07324 ± 0.000990884 (W 0.00139378) | 1.48404 ± 0.00415491 (W 0.00158282) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.07677 ± 0.00422831 (W 0.00153526) | 1.48677 ± 0.0039967 (W 0.00256518) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.25983 ± 0.00641194 (W 0.00984231) | 6.86448 ± 0.017853 (W 0.00821055) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.27866 ± 0.033443 (W 0.00770729) | 6.90603 ± 0.00785917 (W 0.00850432) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.4356 ± 0.100202 (W 0.0153841) | 37.0839 ± 0.348878 (W 0.022659) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 23.5114 ± 0.0897195 (W 0.0310479) | 37.2309 ± 0.157802 (W 0.0179901) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.775866 ± 0.00136107 (W 0.00160219) | 0.933351 ± 0.0127885 (W 0.0010047) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.778765 ± 0.00733168 (W 0.0041436) | 1.02742 ± 0.00181006 (W 0.00530196) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 23.4647 ± 0.062223 (W 0.0152979) | 23.6572 ± 0.133871 (W 0.016896) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 23.5666 ± 0.0753277 (W 0.0296862) | 23.7968 ± 0.119788 (W 0.028758) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 21.4753 ± 0.0294915 (W 0.0216104) | 22.0238 ± 0.230312 (W 0.0385371) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 21.7113 ± 0.131461 (W 0.0609068) | 22.0651 ± 0.210455 (W 0.0181707) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.742447 ± 0.00247812 (W 0.00145071) | 0.918381 ± 0.0022169 (W 0.00103066) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.743197 ± 0.00353028 (W 0.00146067) | 1.01343 ± 0.0012119 (W 0.00972624) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046789 ± 0.000201636 (W 9.35003e-05) | 0.057998 ± 0.000116762 (W 0.000102202) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047198 ± 0.000146401 (W 0.000107677) | 0.058559 ± 0.000205938 (W 0.000115751) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.141206 ± 0.000557276 (W 0.000778097) | 0.214884 ± 0.000423033 (W 0.00099159) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.141616 ± 0.000829584 (W 0.000900838) | 0.215514 ± 0.000472374 (W 0.00153756) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.304941 ± 0.00118171 (W 0.00134428) | 0.500656 ± 0.00163818 (W 0.000742004) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31567 ± 0.00165303 (W 0.00219531) | 0.502315 ± 0.000620578 (W 0.000907149) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.514494 ± 0.00153004 (W 0.00127159) | 0.999199 ± 0.00173183 (W 0.00237674) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.517294 ± 0.00126745 (W 0.00181491) | 1.00049 ± 0.00299802 (W 0.00266906) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.04873 ± 0.00792662 (W 0.001898) | 3.65274 ± 0.00997979 (W 0.00331843) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.0489 ± 0.00991889 (W 0.00283186) | 3.6504 ± 0.00693178 (W 0.00269738) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 10.265 ± 0.124354 (W 0.00720053) | 16.3984 ± 0.121735 (W 0.0137769) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 10.2638 ± 0.0797515 (W 0.0116033) | 16.4854 ± 0.0392343 (W 0.024196) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00407 ± 4.16333e-05 (W 4.71296e-05) | 0.00384 ± 5.50757e-05 (W 2.60768e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00409 ± 2.08167e-05 (W 2.19089e-05) | 0.00384 ± 1e-05 (W 2.60768e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.014799 ± 9.60746e-05 (W 8.92205e-05) | 0.01448 ± 4.7648e-05 (W 5.85662e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.014789 ± 0.000234159 (W 9.06217e-05) | 0.014429 ± 5.85947e-05 (W 5.88158e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.040399 ± 0.000164521 (W 8.54471e-05) | 0.038398 ± 0.000303744 (W 0.000107857) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.040578 ± 9.20887e-05 (W 0.000675336) | 0.038209 ± 0.00028688 (W 4.77619e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072798 ± 0.000341731 (W 0.000151721) | 0.071698 ± 0.000372872 (W 0.000937913) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.073257 ± 0.000188221 (W 9.52171e-05) | 0.070688 ± 0.000202237 (W 0.000146299) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.437476 ± 0.00674841 (W 0.00164585) | 0.438787 ± 0.00158667 (W 0.00115363) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.442756 ± 0.00467322 (W 0.00137038) | 0.437736 ± 0.00268865 (W 0.00155318) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.18116 ± 0.0126586 (W 0.00339354) | 3.08984 ± 0.0680208 (W 0.00477209) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.18073 ± 0.00871028 (W 0.0295807) | 3.08945 ± 0.0122828 (W 0.0136649) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.107877 ± 0.00105271 (W 0.00029533) | 0.108507 ± 0.000759803 (W 0.00151964) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.107357 ± 8.95005e-05 (W 0.00024243) | 0.108217 ± 0.00089211 (W 0.000320125) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.28223 ± 0.135405 (W 0.00608257) | 6.36114 ± 0.0791785 (W 0.00430129) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.27435 ± 0.0944352 (W 0.00537936) | 6.36604 ± 0.0831147 (W 0.00718336) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00328 ± 4.58258e-05 (W 2.58844e-05) | 0.00362 ± 5.25389e-05 (W 2.70185e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00417 ± 6.9282e-05 (W 5.27655e-05) | 0.00449 ± 4.16333e-05 (W 5.63667e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01129 ± 8.3865e-05 (W 0.000158737) | 0.01215 ± 6.62596e-05 (W 4.78571e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01287 ± 0.000104739 (W 0.000137856) | 0.013989 ± 3.72872e-05 (W 7.57384e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023909 ± 0.000112694 (W 0.000138352) | 0.025919 ± 9.84886e-05 (W 0.000137547) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026299 ± 0.000365103 (W 0.000198071) | 0.028859 ± 0.000213776 (W 0.000102956) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.043868 ± 0.000974777 (W 0.000233804) | 0.046599 ± 0.000469979 (W 0.000115508) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.048009 ± 0.000630635 (W 0.00029797) | 0.051998 ± 0.000315072 (W 0.000185381) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.193904 ± 0.000410094 (W 0.00122089) | 0.206243 ± 0.00116065 (W 0.00110085) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.278411 ± 0.000907827 (W 0.00160541) | 0.29244 ± 0.00106586 (W 0.00138283) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.04536 ± 0.00520102 (W 0.0012469) | 1.26709 ± 0.00499679 (W 0.00284192) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.4259 ± 0.00402905 (W 0.00317278) | 1.67468 ± 0.00294528 (W 0.00614049) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.084757 ± 0.00205749 (W 0.000681777) | 0.147556 ± 0.00140024 (W 0.0013785) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.089107 ± 0.00264535 (W 0.00111603) | 0.151245 ± 0.00118655 (W 0.0011685) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.58332 ± 0.00812009 (W 0.00250694) | 3.51115 ± 0.0667796 (W 0.0105461) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.63147 ± 0.00937834 (W 0.00689863) | 3.57672 ± 0.0694054 (W 0.00629527) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 3.69584 ± 0.00502294 (W 0.0031233) | 3.50448 ± 0.00346501 (W 0.00333787) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.67553 ± 0.00359664 (W 0.00508353) | 3.50405 ± 0.00635572 (W 0.00546191) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.155085 ± 0.000563126 (W 0.000915904) | 0.147466 ± 0.00168696 (W 0.000839157) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.158715 ± 0.000695054 (W 0.00132107) | 0.151345 ± 9.50438e-05 (W 0.000898681) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00647 ± 6.7159e-05 (W 3.01364e-05) | 0.00559 ± 0.000123452 (W 2.95669e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007329 ± 0.000111312 (W 5.25947e-05) | 0.0065 ± 0.000112398 (W 6.14752e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.024209 ± 0.000410951 (W 0.000154636) | 0.023379 ± 0.000501631 (W 3.7514e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025769 ± 0.00033205 (W 0.000172395) | 0.025289 ± 0.000370405 (W 0.000165527) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.057748 ± 0.000686464 (W 0.00083935) | 0.057598 ± 0.000507674 (W 0.000960364) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.060708 ± 0.000132035 (W 0.00126927) | 0.061358 ± 0.000168028 (W 0.000426638) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.129116 ± 0.00104582 (W 0.000872787) | 0.123686 ± 0.00107791 (W 0.000496417) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.131186 ± 0.000672632 (W 0.00127196) | 0.128467 ± 0.00127693 (W 0.00111286) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.839984 ± 0.105163 (W 0.000748146) | 0.838232 ± 0.00206637 (W 0.00372491) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.810823 ± 0.00805988 (W 0.00161834) | 0.847952 ± 0.00487899 (W 0.00297908) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.50148 ± 0.0832174 (W 0.00499815) | 7.91389 ± 0.0897835 (W 0.00887439) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.33155 ± 0.0483631 (W 0.0412686) | 7.71051 ± 0.030443 (W 0.0074143) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.268512 ± 0.000304779 (W 0.0029793) | 0.3218 ± 0.019553 (W 0.00201031) | - | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.250162 ± 0.000705557 (W 0.00120912) | 0.302141 ± 0.000452364 (W 0.00586342) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 15.2666 ± 0.0131594 (W 0.0177909) | 16.254 ± 0.041856 (W 0.0156688) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.4374 ± 0.0231397 (W 0.012664) | 14.4295 ± 0.0152186 (W 0.0340154) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 20.4128 ± 0.0596428 (W 0.0250744) | 23.9827 ± 0.139958 (W 0.0643255) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 17.6502 ± 0.117332 (W 0.0876412) | 22.0134 ± 0.359301 (W 0.108344) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.597552 ± 0.00541432 (W 0.00449255) | 0.547013 ± 0.012042 (W 0.00163896) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.555433 ± 0.00794119 (W 0.00195547) | 0.536163 ± 0.0148439 (W 0.00306786) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00112 ± 0.00011547 (W 1.11445e-05) | 0.00129 ± 1e-05 (W 1.14018e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00173 ± 1e-05 (W 4.12311e-05) | 0.00168 ± 2.3094e-05 (W 2.16795e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.005689 ± 0.000698305 (W 1.66793e-05) | 0.00567 ± 1.52753e-05 (W 2.62145e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.006689 ± 2.62742e-05 (W 3.16575e-05) | 0.00657 ± 0.000202073 (W 4.98116e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01108 ± 4.98029e-05 (W 3.38423e-05) | 0.01058 ± 3.78594e-05 (W 2.62545e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01309 ± 6.50641e-05 (W 7.42987e-05) | 0.01261 ± 1.18462e-05 (W 0.000388621) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.019769 ± 4.72582e-05 (W 5.95248e-05) | 0.0197 ± 9.13072e-05 (W 3.79645e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.02322 ± 9.15442e-05 (W 5.74474e-05) | 0.023069 ± 1.18462e-05 (W 7.00164e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.088327 ± 0.00211773 (W 0.000173003) | 0.089027 ± 0.000225019 (W 0.000123484) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.100896 ± 0.00260301 (W 0.000776481) | 0.101027 ± 0.000279702 (W 0.00018211) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.477845 ± 0.00085829 (W 0.00110475) | 0.482767 ± 0.00168505 (W 0.00123036) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.523924 ± 0.0027335 (W 0.00168991) | 0.530675 ± 0.00151424 (W 0.00173036) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 5.7735e-06 (W 1.30384e-05) | 0.00051 ± 1.52753e-05 (W 1.94936e-05) | 0.0003 ± 5.7735e-06 (W 2.54951e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.90× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00127 ± 5.7735e-06 (W 1.92354e-05) | 0.00118 ± 2.08167e-05 (W 2.44377e-05) | 0.00057 ± 1e-05 (W 2.28035e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 2.23× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00202 ± 5.7735e-06 (W 2.73861e-05) | 0.00188 ± 2.88675e-05 (W 2.15221e-05) | 0.00089 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 2.27× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0034 ± 2.64575e-05 (W 3.11448e-05) | 0.003159 ± 4.17971e-05 (W 4.65854e-05) | 0.00124 ± 0 (W 1.30384e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 2.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00683 ± 3.78594e-05 (W 2.35627e-05) | 0.006509 ± 6.61589e-05 (W 4.78038e-05) | 0.00322 ± 1e-05 (W 1.67332e-05) | · | 🔴 colmat 2.12× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.021189 ± 0.000104403 (W 7.4781e-05) | 0.020429 ± 4.89932e-05 (W 6.18894e-05) | 0.00995 ± 0.000136932 (W 3.40779e-05) | · | 🔴 colmat 2.13× slower than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00405 ± 1.0504e-05 (W 2.55969e-05) | 0.00404 ± 1e-05 (W 2.28736e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00508 ± 1.0504e-05 (W 3.4135e-05) | 0.00489 ± 4.16333e-05 (W 4.20737e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01201 ± 0.000148436 (W 4.29104e-05) | 0.01243 ± 5.83981e-05 (W 3.7554e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0139 ± 6.39296e-05 (W 0.000188892) | 0.01426 ± 4.56107e-05 (W 6.99593e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024049 ± 0.00017088 (W 0.000195623) | 0.02588 ± 3.05014e-05 (W 4.6521e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.026639 ± 0.000235443 (W 0.0001111) | 0.02871 ± 9.00019e-05 (W 7.58288e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041789 ± 0.000605591 (W 0.000341383) | 0.045659 ± 0.000102144 (W 0.000119148) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.047179 ± 0.000730502 (W 0.00119624) | 0.050569 ± 0.000313741 (W 0.000110943) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.187435 ± 0.000236425 (W 0.00111967) | 0.198045 ± 0.000216842 (W 0.000906407) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.193474 ± 0.00143615 (W 0.00132333) | 0.215643 ± 0.000159594 (W 0.00131367) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.99076 ± 0.00236168 (W 0.000780635) | 1.21048 ± 0.00330174 (W 0.00216758) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.05642 ± 0.0109553 (W 0.00168894) | 1.30323 ± 0.00316231 (W 0.00216077) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00574 ± 1.52753e-05 (W 3.98271e-05) | 0.011199 ± 5.54106e-05 (W 7.22994e-05) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01882 ± 0.000113931 (W 0.000146182) | 0.045729 ± 8.32666e-05 (W 9.71664e-05) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042059 ± 0.00043 (W 0.000233183) | 0.097357 ± 0.000130767 (W 0.000164469) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.078867 ± 0.000205808 (W 0.00106309) | 0.160815 ± 0.000856407 (W 0.00100533) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.486097 ± 0.00040576 (W 0.00152766) | 0.544733 ± 0.00396566 (W 0.00160113) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.20407 ± 0.0079294 (W 0.00343024) | 2.4087 ± 0.00695714 (W 0.00288002) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.266862 ± 0.000835783 (W 0.00101842) | 0.370829 ± 0.00016447 (W 0.000923496) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.46484 ± 0.0310365 (W 0.00651431) | 7.6933 ± 0.0309173 (W 0.00538889) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 6.9899 ± 0.0198906 (W 0.0156398) | 6.86826 ± 0.0177098 (W 0.0142201) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.235933 ± 0.00119879 (W 0.00114491) | 0.226693 ± 0.000485695 (W 0.00103544) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011059 ± 0.000104403 (W 6.84273e-05) | 0.017209 ± 6.30106e-05 (W 2.67638e-05) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01231 ± 6.08276e-05 (W 0.000116689) | 0.018829 ± 3.01164e-05 (W 0.000157017) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.037609 ± 0.000327872 (W 0.000113996) | 0.064308 ± 0.000172143 (W 0.000118828) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.040818 ± 0.000449467 (W 0.00025471) | 0.067418 ± 5.50757e-05 (W 0.000228845) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.095537 ± 0.000325147 (W 0.000369527) | 0.149255 ± 0.000471261 (W 0.000288327) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.100447 ± 0.000133167 (W 0.000309079) | 0.154885 ± 0.000526023 (W 0.00107614) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.184255 ± 0.00104641 (W 0.00127757) | 0.266502 ± 0.00116465 (W 0.000730825) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.205334 ± 0.00101204 (W 0.00181572) | 0.289071 ± 0.00160758 (W 0.00165661) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.855584 ± 0.000261764 (W 0.00147084) | 0.912132 ± 0.00277314 (W 0.00260919) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.98404 ± 0.00213051 (W 0.00184419) | 1.05538 ± 0.00431076 (W 0.00221465) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.63211 ± 0.0342996 (W 0.0108487) | 4.82367 ± 0.0174191 (W 0.00535154) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.11315 ± 0.0105285 (W 0.0105049) | 5.36974 ± 0.00766963 (W 0.0206937) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.430566 ± 0.00135212 (W 0.00179379) | 0.501795 ± 0.000812958 (W 0.00142356) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.507155 ± 0.00168751 (W 0.00121593) | 0.601391 ± 0.000593043 (W 0.00204551) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.3581 ± 0.0388183 (W 0.018544) | 14.5949 ± 0.0972448 (W 0.0131763) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 18.2828 ± 0.167671 (W 0.0298247) | 16.2833 ± 0.0346246 (W 0.00489513) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.39134 ± 0.0177841 (W 0.0150897) | 7.2953 ± 0.0302947 (W 0.00561196) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 7.48043 ± 0.0506532 (W 0.0185897) | 7.34622 ± 0.0157325 (W 0.0189132) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.250432 ± 0.00327707 (W 0.0011089) | 0.241453 ± 0.000353034 (W 0.00119191) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.30495 ± 0.000400221 (W 0.0018078) | 0.249372 ± 0.00129068 (W 0.00112026) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032759 ± 0.000328836 (W 7.59552e-05) | 0.072828 ± 0.000155027 (W 7.26925e-05) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032869 ± 0.000255799 (W 0.000118195) | 0.072818 ± 0.000184752 (W 0.000125041) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.116067 ± 0.000673523 (W 0.000834759) | 0.265312 ± 0.000865583 (W 0.0006563) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116776 ± 0.000765213 (W 0.000296874) | 0.264702 ± 0.000450037 (W 0.000800111) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.250813 ± 0.000351919 (W 0.00092004) | 0.587822 ± 0.00148741 (W 0.00144587) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.251493 ± 0.000623712 (W 0.00108263) | 0.575492 ± 0.000982349 (W 0.00131693) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.437557 ± 0.00127996 (W 0.00125611) | 1.10607 ± 0.000457384 (W 0.000841457) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.438697 ± 0.00239654 (W 0.00154961) | 1.10406 ± 0.000277369 (W 0.00138648) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.91376 ± 0.00370427 (W 0.0030089) | 5.04753 ± 0.00493169 (W 0.00493246) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.91532 ± 0.0018361 (W 0.00236213) | 5.09157 ± 0.00440792 (W 0.00620268) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 10.3361 ± 0.0507977 (W 0.00711417) | 26.2567 ± 0.0939431 (W 0.0328852) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 10.3593 ± 0.0227675 (W 0.0109604) | 26.3453 ± 0.123096 (W 0.0331987) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.445066 ± 0.000280535 (W 0.00119763) | 0.680839 ± 0.00242079 (W 0.00171951) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.445416 ± 0.000352175 (W 0.00136877) | 0.679458 ± 0.00144655 (W 0.00142121) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.3351 ± 0.0188993 (W 0.00987545) | 13.0592 ± 0.0252529 (W 0.00499628) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.3836 ± 0.0238786 (W 0.00887034) | 13.1276 ± 0.00766396 (W 0.0165284) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.4095 ± 0.02416 (W 0.0140402) | 15.2095 ± 0.0073627 (W 0.00998448) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.3916 ± 0.0153769 (W 0.0215686) | 15.2517 ± 0.0194461 (W 0.0352567) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.476905 ± 0.00109877 (W 0.00164904) | 0.708868 ± 0.00708582 (W 0.00192416) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.473666 ± 0.00181761 (W 0.00192604) | 0.708619 ± 0.00747612 (W 0.0036176) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085768 ± 0.00142001 (W 0.00040055) | 0.098377 ± 0.00103365 (W 0.000773325) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.085697 ± 0.000249867 (W 0.0010182) | 0.097177 ± 0.000180278 (W 0.000141527) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.283882 ± 0.00170476 (W 0.00115051) | 0.359058 ± 0.0127432 (W 0.00135096) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.290041 ± 0.00135967 (W 0.00189012) | 0.356389 ± 0.00815083 (W 0.00135326) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.600211 ± 0.000383251 (W 0.00139505) | 1.02661 ± 0.000454196 (W 0.000785835) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.608252 ± 0.00275677 (W 0.00138705) | 1.0456 ± 0.00139498 (W 0.0016775) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.07249 ± 0.00411055 (W 0.00158596) | 1.49622 ± 0.0167935 (W 0.00195211) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.07223 ± 0.00898444 (W 0.00163044) | 1.49583 ± 0.00355137 (W 0.00180038) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.20545 ± 0.00670616 (W 0.00472492) | 6.88755 ± 0.01612 (W 0.00559833) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.21386 ± 0.00533225 (W 0.00437988) | 6.91445 ± 0.0198569 (W 0.00753347) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 22.565 ± 0.0197996 (W 0.0162889) | 36.2142 ± 0.0911513 (W 0.0221009) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 22.669 ± 0.0668062 (W 0.0111257) | 36.384 ± 0.297933 (W 0.034913) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.748437 ± 0.0011727 (W 0.00118798) | 0.931712 ± 0.00199467 (W 0.000988418) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.751316 ± 0.00423465 (W 0.00114065) | 1.02655 ± 0.00266777 (W 0.00588606) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.5243 ± 0.0224587 (W 0.0134387) | 21.9209 ± 0.151743 (W 0.0148926) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.4586 ± 0.125093 (W 0.00914882) | 21.9726 ± 0.174663 (W 0.0270017) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 24.3288 ± 0.570252 (W 0.0409018) | 23.6796 ± 0.638515 (W 0.0200546) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 23.5522 ± 0.0342182 (W 0.0820508) | 23.7346 ± 0.618926 (W 0.0194844) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.771237 ± 0.00208978 (W 0.00359946) | 0.926421 ± 0.000973259 (W 0.00097605) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.773286 ± 0.00259043 (W 0.00308337) | 1.02405 ± 0.000762811 (W 0.00227804) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046579 ± 0.000404376 (W 0.000141793) | 0.058089 ± 0.000200176 (W 0.000159625) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047298 ± 0.00014167 (W 0.000235778) | 0.058798 ± 0.000302379 (W 0.000164241) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.141746 ± 0.00130767 (W 0.00101727) | 0.215273 ± 0.000676703 (W 0.000961192) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.141106 ± 0.00033553 (W 0.000943963) | 0.215664 ± 0.000533242 (W 0.00126908) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.30577 ± 0.00144746 (W 0.00131487) | 0.500725 ± 0.000575631 (W 0.0015946) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.315171 ± 0.00163802 (W 0.00157133) | 0.500546 ± 0.000984109 (W 0.00121895) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.515094 ± 0.00141481 (W 0.00249502) | 0.998619 ± 0.000281621 (W 0.00122914) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.515994 ± 0.000903929 (W 0.00167254) | 0.999559 ± 0.00110066 (W 0.00135819) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.02698 ± 0.00486115 (W 0.00799856) | 3.63365 ± 0.00663606 (W 0.0041693) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.03495 ± 0.00841954 (W 0.00235473) | 3.63741 ± 0.00211264 (W 0.00401949) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 10.0405 ± 0.0254203 (W 0.0102884) | 16.1841 ± 0.0553225 (W 0.0109466) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 10.2373 ± 0.0738892 (W 0.00934576) | 16.2186 ± 0.0755198 (W 0.0186724) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00442 ± 3.60555e-05 (W 5.52105e-05) | 0.0043 ± 2e-05 (W 4.06202e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00566 ± 0.000253246 (W 0.00011149) | 0.00429 ± 1.1547e-05 (W 2.16795e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.015979 ± 7.508e-05 (W 0.000102505) | 0.01572 ± 4.33628e-05 (W 8.68407e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.015859 ± 0.000232071 (W 3.07457e-05) | 0.01566 ± 7.55447e-05 (W 3.09564e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.044619 ± 0.000759737 (W 8.36319e-05) | 0.043249 ± 0.000134946 (W 8.66447e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.045058 ± 0.00018799 (W 0.000107277) | 0.043618 ± 9.06661e-05 (W 0.000102188) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.076188 ± 0.000537448 (W 0.000124997) | 0.076847 ± 0.000120403 (W 0.00116268) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.076758 ± 0.000280238 (W 0.000188802) | 0.076148 ± 0.000292632 (W 8.65344e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.454006 ± 0.000224796 (W 0.000558817) | 0.460645 ± 0.00278455 (W 0.000760134) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.454476 ± 0.00326903 (W 0.000823183) | 0.460045 ± 0.00560951 (W 0.00159876) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.33522 ± 0.00706549 (W 0.00140704) | 3.25112 ± 0.0108127 (W 0.00489456) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.34774 ± 0.0106608 (W 0.00288278) | 3.25011 ± 0.0077645 (W 0.00869964) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.123076 ± 0.000809032 (W 0.000936891) | 0.124476 ± 0.000920072 (W 0.000970661) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.123036 ± 0.000526245 (W 0.00140729) | 0.123096 ± 0.000249466 (W 0.000232091) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.40604 ± 0.101534 (W 0.00401236) | 6.38971 ± 0.0050816 (W 0.00946078) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.41111 ± 0.10159 (W 0.00256052) | 6.38584 ± 0.0139416 (W 0.00352569) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006939 ± 3.23574e-05 (W 6.38451e-05) | 0.00667 ± 4.62637e-05 (W 3.045e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008429 ± 2.09841e-05 (W 4.64564e-05) | 0.00627 ± 2.88675e-05 (W 8.29892e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.023899 ± 7.02377e-05 (W 0.000183074) | 0.027779 ± 0.000193521 (W 6.21305e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02948 ± 0.000124808 (W 0.00124724) | 0.022509 ± 0.000146936 (W 0.000224076) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.053118 ± 0.000611016 (W 0.000919815) | 0.068218 ± 0.000145029 (W 0.000617357) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.070787 ± 0.00046507 (W 0.00129729) | 0.055068 ± 0.000154791 (W 0.000166791) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.096377 ± 0.000262742 (W 0.000544656) | 0.189154 ± 0.000438444 (W 0.00132082) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.118607 ± 0.000500687 (W 0.000617907) | 0.109006 ± 0.000255128 (W 0.00136495) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.482366 ± 0.00235467 (W 0.00162981) | 1.74186 ± 0.00525444 (W 0.00478452) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.765486 ± 0.00228139 (W 0.00149817) | 0.765107 ± 0.0100751 (W 0.00312869) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.97866 ± 0.00696949 (W 0.00123758) | 14.3721 ± 0.0975626 (W 0.0557359) | - | 🔵 colmat 4.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.12475 ± 0.0102616 (W 0.00359451) | 5.97108 ± 0.0197333 (W 0.00818792) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.361159 ± 0.000431146 (W 0.00142882) | 0.610401 ± 0.0003646 (W 0.00260202) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.34976 ± 0.000963011 (W 0.00202138) | 0.338949 ± 0.00136173 (W 0.0035172) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 10.0289 ± 0.0448607 (W 0.00468277) | 26.4804 ± 0.0507968 (W 0.0568571) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.49 ± 0.112949 (W 0.0174968) | 12.9763 ± 0.0425392 (W 0.0244068) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.24911 ± 0.00523084 (W 0.0068013) | 76.6206 ± 0.548195 (W 0.103549) | - | 🔵 colmat 8.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 12.6194 ± 0.0361205 (W 0.0340291) | 16.1872 ± 0.433601 (W 0.0245408) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.289931 ± 0.00112509 (W 0.00111641) | 2.35753 ± 0.0138014 (W 0.00501438) | - | 🔵 colmat 8.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.393768 ± 0.00103682 (W 0.00126438) | 0.432086 ± 0.00553362 (W 0.00179363) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00819 ± 0.000491037 (W 2.29826e-05) | 0.00707 ± 7.0946e-05 (W 3.66906e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01084 ± 0.000120583 (W 0.000113993) | 0.0082 ± 8.05005e-05 (W 5.06281e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037109 ± 5.68624e-05 (W 5.55806e-05) | 0.034829 ± 0.000145258 (W 7.49667e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045448 ± 7.02163e-05 (W 0.00096737) | 0.038089 ± 0.000109697 (W 0.000151652) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.104577 ± 0.000747877 (W 4.91935e-05) | 0.100348 ± 0.000384539 (W 0.000127593) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.126707 ± 0.000633191 (W 0.00137773) | 0.109697 ± 6.1101e-05 (W 0.0024258) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.234603 ± 0.00106476 (W 0.00103626) | 0.237642 ± 0.00056356 (W 0.00160146) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.254982 ± 0.000135277 (W 0.00183279) | 0.253542 ± 0.000673083 (W 0.000873042) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.68225 ± 0.00493135 (W 0.00231637) | 2.28739 ± 0.00371904 (W 0.0078445) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.77772 ± 0.00124284 (W 0.00305978) | 2.32506 ± 0.00601211 (W 0.0074699) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.8449 ± 0.0414892 (W 0.0158076) | 18.517 ± 0.512689 (W 0.0186296) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 13.2638 ± 0.152682 (W 0.03452) | 20.5463 ± 0.0414887 (W 0.0592906) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.735387 ± 0.00585397 (W 0.00151795) | 0.897002 ± 0.0063758 (W 0.00192324) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.6532 ± 0.00358824 (W 0.00128065) | 0.664969 ± 0.00204307 (W 0.00369293) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 35.9118 ± 0.037892 (W 0.0791158) | 61.6928 ± 0.27202 (W 0.124359) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 34.6221 ± 0.57162 (W 0.127561) | 39.8432 ± 0.0132414 (W 0.0398155) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 33.1399 ± 0.0284123 (W 0.0323195) | 34.8204 ± 0.0731203 (W 0.0200349) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 40.6664 ± 0.459819 (W 0.765986) | 54.1495 ± 0.328224 (W 0.0701923) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.510424 ± 0.00166182 (W 0.000937716) | 0.573882 ± 0.00117798 (W 0.00195227) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.875843 ± 0.378778 (W 0.00109642) | 0.95224 ± 0.0040098 (W 0.00329506) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00851 ± 1e-05 (W 3.96131e-05) | 0.00602 ± 6.08276e-06 (W 8.3666e-06) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0081 ± 4.3589e-05 (W 4.94186e-05) | 0.00808 ± 1.58219e-05 (W 4.15716e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047028 ± 3.00056e-05 (W 0.000132232) | 0.046248 ± 9.16515e-05 (W 3.80434e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044718 ± 8.01686e-05 (W 0.000729243) | 0.044638 ± 8.31084e-05 (W 0.000169332) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070828 ± 5.03322e-05 (W 0.000180361) | 0.293771 ± 0.000300389 (W 0.00105459) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067178 ± 0.000198578 (W 0.000123774) | 0.067718 ± 3.78594e-05 (W 0.000182291) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.127306 ± 0.00023516 (W 0.000963317) | 0.527864 ± 0.0012234 (W 0.000888272) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.125296 ± 0.000180278 (W 0.000726381) | 0.126486 ± 0.000210713 (W 0.00101392) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.477425 ± 0.000398873 (W 0.00180597) | 1.24859 ± 0.000997582 (W 0.00123318) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.448496 ± 0.000767416 (W 0.00127941) | 0.469505 ± 0.000627397 (W 0.00225692) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.22515 ± 0.0088685 (W 0.00295638) | 3.82936 ± 0.00513965 (W 0.00404025) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 2.13543 ± 0.00924698 (W 0.0033933) | 2.82227 ± 0.00690698 (W 0.00636501) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00074 ± 1.52753e-05 (W 1.41421e-05) | 0.00063 ± 5.7735e-06 (W 1.78885e-05) | 0.00068 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0017 ± 1.52753e-05 (W 1.87083e-05) | 0.00147 ± 1.52753e-05 (W 1.67332e-05) | 0.00151 ± 1e-05 (W 1.73205e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00293 ± 5.19615e-06 (W 2.30695e-05) | 0.0026 ± 2.04206e-05 (W 3.28634e-05) | 0.00256 ± 0 (W 2.16795e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00412 ± 1.73205e-05 (W 2.50839e-05) | 0.00367 ± 1e-05 (W 2.50998e-05) | 0.00382 ± 2.25167e-05 (W 3.00533e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.08× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01104 ± 0.000100167 (W 8.02951e-05) | 0.00997 ± 2.3094e-05 (W 6.28037e-05) | 0.0112 ± 1.0504e-05 (W 3.79236e-05) | 🔴 colmat 1.11× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035789 ± 0.000360416 (W 0.000161648) | 0.033739 ± 0.000291033 (W 0.000323836) | 0.037459 ± 0.000108167 (W 0.000139672) | 🔴 colmat 1.06× slower than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00758 ± 4.6188e-05 (W 8.33379e-05) | 0.00723 ± 5.50757e-05 (W 5.21076e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00951 ± 4.72582e-05 (W 6.08794e-05) | 0.00717 ± 1e-05 (W 3.1305e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.023459 ± 0.000135769 (W 8.73802e-05) | 0.028899 ± 0.000121655 (W 6.14003e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030589 ± 0.000140119 (W 6.45755e-05) | 0.023899 ± 4.78226e-05 (W 5.80103e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.051529 ± 9.31504e-05 (W 7.93492e-05) | 0.069138 ± 0.000412836 (W 0.000122846) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.071218 ± 0.000557127 (W 0.000652117) | 0.056728 ± 0.000100664 (W 0.00179974) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.092107 ± 0.000430968 (W 0.000896773) | 0.141196 ± 0.00234376 (W 0.00205795) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.118416 ± 0.000310859 (W 0.000418677) | 0.109316 ± 0.00108456 (W 0.00149353) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.456136 ± 0.000836122 (W 0.00136917) | 1.30258 ± 0.00320357 (W 0.00654972) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.591432 ± 0.000494112 (W 0.00154461) | 0.585922 ± 0.000753432 (W 0.00254736) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.84082 ± 0.0109469 (W 0.00192401) | 9.97257 ± 0.0292519 (W 0.0149931) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.36952 ± 0.0242159 (W 0.00325034) | 5.11021 ± 0.0225044 (W 0.00925261) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01982 ± 0.000332907 (W 5.96682e-05) | 0.023489 ± 7.47685e-05 (W 8.65748e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.063968 ± 0.000170392 (W 0.000612887) | 0.114886 ± 5.19615e-05 (W 0.000983471) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.130256 ± 0.000333816 (W 0.000730835) | 0.253263 ± 0.000567662 (W 0.00125891) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.228413 ± 0.000595343 (W 0.000950595) | 0.455616 ± 0.00020108 (W 0.00143411) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.29305 ± 0.00594258 (W 0.00113907) | 2.04092 ± 0.00610862 (W 0.0044318) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.93811 ± 0.0297685 (W 0.00376436) | 15.5481 ± 0.0593432 (W 0.0105836) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.758817 ± 0.00596054 (W 0.00131512) | 1.94104 ± 0.00173437 (W 0.000678499) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 22.5979 ± 0.0700892 (W 0.0144141) | 51.6811 ± 0.0463595 (W 0.0397223) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 21.623 ± 0.554079 (W 0.0152808) | 21.8268 ± 0.0483226 (W 0.0489265) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.831924 ± 0.00372016 (W 0.00397319) | 0.815974 ± 0.00146984 (W 0.00304578) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034249 ± 7.02377e-05 (W 8.29458e-05) | 0.037089 ± 1e-05 (W 0.000134425) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02438 ± 5.11892e-05 (W 4.80957e-05) | 0.032979 ± 7e-05 (W 8.43801e-05) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.110996 ± 0.000564801 (W 0.000123338) | 0.167744 ± 0.000291885 (W 0.000150407) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.094337 ± 0.00102708 (W 6.02495e-05) | 0.119516 ± 0.000390683 (W 0.00103715) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.240333 ± 0.00133362 (W 0.000729506) | 0.37 ± 0.00100745 (W 0.00110967) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.252532 ± 0.00473174 (W 0.00152804) | 0.294022 ± 0.000842882 (W 0.0017778) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.461556 ± 0.00228026 (W 0.00126998) | 0.695228 ± 0.00125913 (W 0.000953649) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.525944 ± 0.00143535 (W 0.00206119) | 0.580151 ± 0.000242838 (W 0.00124817) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.44397 ± 0.00547676 (W 0.00215392) | 3.20709 ± 0.0174717 (W 0.00230411) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.64484 ± 0.00490811 (W 0.00367134) | 2.74507 ± 0.0180283 (W 0.00331914) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 15.7082 ± 0.164165 (W 0.0181662) | 24.0445 ± 0.127661 (W 0.023756) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 15.3998 ± 0.0397728 (W 0.00963967) | 18.9971 ± 0.86345 (W 0.0159938) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.22946 ± 0.00575462 (W 0.00282384) | 2.37486 ± 0.00237844 (W 0.00217563) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.31397 ± 0.00637021 (W 0.00235262) | 1.47003 ± 0.0013244 (W 0.00192227) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 54.9561 ± 0.358337 (W 0.039634) | 84.1698 ± 4.53215 (W 0.177523) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 51.4823 ± 0.0922437 (W 0.0441505) | 53.3448 ± 0.131315 (W 0.0353023) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 22.6113 ± 0.506787 (W 0.0214887) | 23.8602 ± 0.519422 (W 0.0140174) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 23.8212 ± 0.0673276 (W 0.181687) | 27.1319 ± 0.00921287 (W 0.0533402) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.870373 ± 0.00348617 (W 0.00293709) | 0.857444 ± 0.00417041 (W 0.00227928) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.733617 ± 0.00293367 (W 0.00115612) | 0.819125 ± 0.0249078 (W 0.00534109) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038769 ± 0.00020751 (W 7.25893e-05) | 0.078497 ± 0.000225965 (W 9.53897e-05) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039259 ± 8.99463e-05 (W 0.000100846) | 0.078418 ± 0.000132035 (W 0.000106599) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.146936 ± 0.000681689 (W 0.000888481) | 0.29952 ± 0.00111629 (W 0.000731438) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.146126 ± 0.000551392 (W 0.000965613) | 0.302171 ± 0.00043715 (W 0.00137435) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.350209 ± 0.001215 (W 0.00126782) | 0.680129 ± 0.00116032 (W 0.0013732) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.349809 ± 0.0023545 (W 0.00155971) | 0.680949 ± 0.00150178 (W 0.00134571) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.688248 ± 0.00250857 (W 0.00358139) | 1.38672 ± 0.00135808 (W 0.00253882) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.687769 ± 0.000433128 (W 0.00344109) | 1.39312 ± 0.0208779 (W 0.00260613) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.46855 ± 0.0112939 (W 0.012366) | 7.33253 ± 0.0297652 (W 0.0054996) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.46513 ± 0.00400176 (W 0.00862081) | 7.35985 ± 0.0112486 (W 0.00964359) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 24.5995 ± 0.0990357 (W 0.063043) | 48.8178 ± 0.0584391 (W 0.105109) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 24.6048 ± 0.0422899 (W 0.0307665) | 48.6554 ± 0.475033 (W 0.0504025) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.845204 ± 0.00432203 (W 0.00427735) | 1.15812 ± 0.00184649 (W 0.00337706) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.845643 ± 0.00251432 (W 0.00382711) | 1.15894 ± 0.00108206 (W 0.00518842) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.6586 ± 0.0452222 (W 0.0374229) | 32.335 ± 0.174555 (W 0.0289874) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 27.6128 ± 0.037724 (W 0.0191954) | 32.3064 ± 0.14583 (W 0.025588) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 23.6154 ± 0.0260919 (W 0.022115) | 28.3914 ± 0.0176952 (W 0.0292423) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 23.6373 ± 0.00927733 (W 0.0176697) | 28.4266 ± 0.065397 (W 0.0270468) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.797826 ± 0.000671379 (W 0.00153382) | 1.10372 ± 0.0015851 (W 0.00122502) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.796995 ± 0.00165508 (W 0.00199116) | 1.10341 ± 0.00157223 (W 0.00108166) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100317 ± 0.000522526 (W 0.000849518) | 0.113337 ± 0.000920996 (W 0.000146223) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100287 ± 0.000200716 (W 0.000193298) | 0.113097 ± 0.000630899 (W 0.000150782) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.367029 ± 0.00111714 (W 0.00081204) | 0.433277 ± 0.000575367 (W 0.00111744) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.366419 ± 0.000947787 (W 0.00137577) | 0.448598 ± 0.00237389 (W 0.0021027) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.840806 ± 0.00313145 (W 0.0017403) | 1.28153 ± 0.00209384 (W 0.00130291) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.841206 ± 0.00323358 (W 0.00231693) | 1.29116 ± 0.00287464 (W 0.00102521) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.59999 ± 0.0445634 (W 0.00585612) | 2.0891 ± 0.02854 (W 0.00252733) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.60498 ± 0.0033143 (W 0.00974859) | 2.04805 ± 0.00492614 (W 0.00124775) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.67659 ± 0.0188808 (W 0.0245779) | 10.8933 ± 0.0145002 (W 0.0203812) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.721 ± 0.0234698 (W 0.0212878) | 10.9208 ± 0.0272462 (W 0.0181927) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 49.2352 ± 0.303852 (W 0.656485) | 68.9877 ± 0.198518 (W 0.0583838) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 50.7331 ± 0.0367176 (W 0.116173) | 70.4131 ± 0.0989047 (W 0.0972334) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.49144 ± 0.00221802 (W 0.00589944) | 1.71704 ± 0.00908728 (W 0.00425419) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.50065 ± 0.00355979 (W 0.00285728) | 1.72499 ± 0.00372299 (W 0.00176516) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 58.9118 ± 1.24337 (W 0.0532405) | 60.3958 ± 0.0576216 (W 0.0361906) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 59.0192 ± 0.0462229 (W 0.0737883) | 60.5594 ± 0.0426229 (W 0.0385203) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 55.2683 ± 0.0177315 (W 0.0376221) | 56.7538 ± 0.0682652 (W 0.0769762) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 55.3874 ± 0.0149108 (W 0.0481672) | 56.8508 ± 0.0377236 (W 0.0485126) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.45783 ± 0.00159258 (W 0.00276209) | 1.70686 ± 0.00189286 (W 0.0038933) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.4643 ± 0.00403436 (W 0.00197845) | 1.70435 ± 0.0142885 (W 0.00534119) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.056458 ± 0.00152745 (W 8.09086e-05) | 0.068708 ± 0.000157162 (W 8.78635e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056508 ± 0.00140877 (W 0.000856452) | 0.068998 ± 0.000155349 (W 0.00011606) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.189544 ± 0.000234592 (W 0.000891043) | 0.263412 ± 0.000255408 (W 0.000773231) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.190014 ± 0.00019 (W 0.000693392) | 0.263082 ± 0.000455785 (W 0.00103007) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.418137 ± 0.000640599 (W 0.0011321) | 0.623422 ± 0.00026027 (W 0.00103145) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.419957 ± 0.000158368 (W 0.000912604) | 0.639512 ± 0.000780308 (W 0.00210849) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.782516 ± 0.00115394 (W 0.00146579) | 1.28974 ± 0.00150667 (W 0.0018732) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.784706 ± 0.00086153 (W 0.00126047) | 1.2889 ± 0.00207542 (W 0.00777151) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 3.9259 ± 0.00385212 (W 0.00159319) | 5.77538 ± 0.00213469 (W 0.00280671) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 3.92946 ± 0.00914954 (W 0.00235133) | 5.77402 ± 0.0105992 (W 0.00247931) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 24.3181 ± 0.0497664 (W 0.0181073) | 31.9284 ± 0.17444 (W 0.143794) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 24.2232 ± 0.00203933 (W 0.01553) | 32.2278 ± 0.0797795 (W 0.0469946) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00885 ± 2.64575e-05 (W 7.03079e-05) | 0.00909 ± 2.51661e-05 (W 5.24519e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00881 ± 5.13842e-05 (W 6.2284e-05) | 0.00903 ± 5.7735e-06 (W 4.03733e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040309 ± 0.000179519 (W 0.000120333) | 0.042189 ± 0.000429224 (W 0.000110589) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040389 ± 0.000209523 (W 6.83374e-05) | 0.041918 ± 0.00012434 (W 7.27681e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.112066 ± 0.00064689 (W 0.000886874) | 0.115726 ± 0.000310054 (W 0.000699551) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.112067 ± 0.000239952 (W 0.000149667) | 0.115267 ± 0.0002311 (W 0.000294286) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.228743 ± 0.000205264 (W 0.000918142) | 0.236813 ± 0.000550996 (W 0.00119652) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.228892 ± 0.00113735 (W 0.00171727) | 0.236992 ± 0.000217716 (W 0.00130577) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.55181 ± 0.00391755 (W 0.00138529) | 1.52009 ± 0.00291851 (W 0.0010945) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.55035 ± 0.00246538 (W 0.00101086) | 1.51639 ± 0.0023253 (W 0.0018157) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.9372 ± 0.0140464 (W 0.00318822) | 10.9167 ± 0.0303618 (W 0.0075937) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.94 ± 0.0115479 (W 0.00569306) | 10.9158 ± 0.0155519 (W 0.0174601) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.406717 ± 0.000403051 (W 0.00117621) | 0.407127 ± 0.00125379 (W 0.000992977) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.409797 ± 0.00229551 (W 0.00160193) | 0.407647 ± 0.004636 (W 0.00125081) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 24.01 ± 0.0170116 (W 0.0283355) | 23.5514 ± 0.0238588 (W 0.0162654) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 23.9947 ± 0.0394975 (W 0.0260549) | 23.5334 ± 0.024279 (W 0.012878) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00598 ± 5.1316e-05 (W 4.43531e-05) | 0.00523 ± 3e-05 (W 1.48728e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00705 ± 9.50438e-06 (W 6.06317e-05) | 0.00615 ± 1.73205e-05 (W 6.1059e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02182 ± 4.0129e-05 (W 0.000210272) | 0.019049 ± 0.000176163 (W 6.97159e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02428 ± 0.000181274 (W 0.000245002) | 0.02161 ± 0.000198142 (W 0.000135119) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.048898 ± 0.000373096 (W 0.00016963) | 0.044838 ± 0.000217279 (W 0.000146244) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.057739 ± 0.000368362 (W 0.00157099) | 0.053769 ± 0.000268794 (W 0.00149754) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.094867 ± 0.000443058 (W 0.000899072) | 0.086848 ± 0.000479851 (W 0.000252551) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.100507 ± 6.80686e-05 (W 0.00120163) | 0.093607 ± 0.000633222 (W 0.000422409) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.496244 ± 0.00132613 (W 0.00115233) | 0.472626 ± 0.00118455 (W 0.00134173) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.683299 ± 0.00129384 (W 0.00168446) | 0.66281 ± 0.00163651 (W 0.00161538) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.00436 ± 0.00484331 (W 0.00213533) | 3.24737 ± 0.0132292 (W 0.00468883) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.79053 ± 0.00916388 (W 0.0108051) | 3.94266 ± 0.0212518 (W 0.00514695) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.259801 ± 0.00156892 (W 0.00140406) | 0.267952 ± 0.00792678 (W 0.00201929) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.269892 ± 0.000852043 (W 0.0018009) | 0.278462 ± 0.000368796 (W 0.00145663) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.55943 ± 0.0280104 (W 0.0116056) | 8.70213 ± 0.0245796 (W 0.0111097) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.67141 ± 0.0259858 (W 0.00440629) | 8.77883 ± 0.0214722 (W 0.0134908) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.84122 ± 0.0116118 (W 0.00693559) | 9.23942 ± 0.00345422 (W 0.00937202) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 9.98637 ± 0.0110478 (W 0.0138882) | 9.23865 ± 0.00839095 (W 0.0110134) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.310561 ± 0.00197657 (W 0.00151265) | 0.293481 ± 0.000400238 (W 0.00170168) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.315201 ± 0.00105268 (W 0.00137477) | 0.303731 ± 0.000145878 (W 0.00113564) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0084 ± 9.50438e-05 (W 2.78801e-05) | 0.00705 ± 2.51661e-05 (W 3.32295e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00941 ± 0.000100167 (W 9.04113e-05) | 0.00806 ± 9.02053e-05 (W 4.55104e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037919 ± 0.000104403 (W 7.56968e-05) | 0.034689 ± 0.000102144 (W 2.58844e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040269 ± 0.000123423 (W 9.01399e-05) | 0.037079 ± 0.000205508 (W 0.000171959) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.106297 ± 0.000690604 (W 0.000168241) | 0.099767 ± 0.000273008 (W 7.66812e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.115487 ± 0.000414741 (W 0.00164056) | 0.109036 ± 0.000264651 (W 0.00138859) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.236042 ± 0.0114578 (W 0.000865358) | 0.236193 ± 0.000452759 (W 0.000886763) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.233813 ± 0.000192873 (W 0.000888577) | 0.237803 ± 0.00139432 (W 0.00129868) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.57174 ± 0.0130874 (W 0.00433823) | 2.09245 ± 0.0105541 (W 0.0309209) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.71018 ± 0.0104252 (W 0.00426818) | 2.22356 ± 0.00815872 (W 0.0050355) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.7351 ± 0.026616 (W 0.0128943) | 16.9548 ± 0.0559738 (W 0.042575) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 12.9012 ± 0.0554625 (W 0.0138325) | 17.2065 ± 0.0613979 (W 0.0116361) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.574333 ± 0.00305933 (W 0.00166459) | 0.609421 ± 0.00172161 (W 0.00177459) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.576833 ± 0.00123048 (W 0.001984) | 0.612701 ± 0.000804135 (W 0.00195969) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 34.1779 ± 0.0490059 (W 0.0271693) | 35.1256 ± 0.0306999 (W 0.0244475) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 32.7173 ± 0.0175606 (W 0.0393014) | 33.5795 ± 0.00818358 (W 0.0181933) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 42.0763 ± 0.153434 (W 0.0644013) | 52.8093 ± 0.0330663 (W 0.0800933) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 37.0245 ± 0.109427 (W 0.191216) | 47.8095 ± 0.183657 (W 0.0312526) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.837004 ± 0.00407775 (W 0.00133571) | 0.821474 ± 0.00294945 (W 0.00166049) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.814685 ± 0.282848 (W 0.00141961) | 0.808065 ± 0.00497605 (W 0.00230649) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.007679 ± 2.00083e-05 (W 3.25914e-05) | 0.00762 ± 3.751e-05 (W 2.89862e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00809 ± 3.05505e-05 (W 3.9753e-05) | 0.00803 ± 1.52753e-05 (W 4.86826e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043578 ± 1.70392e-05 (W 0.000113896) | 0.043428 ± 6.00028e-05 (W 0.000124636) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044678 ± 8.10987e-05 (W 8.1867e-05) | 0.044528 ± 7.60285e-05 (W 0.000111411) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064688 ± 6.1101e-05 (W 0.00015411) | 0.064828 ± 4.16333e-05 (W 9.41807e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067128 ± 0.00020232 (W 0.000152807) | 0.067978 ± 0.000135769 (W 0.000210071) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.116936 ± 0.000130104 (W 0.000914626) | 0.119116 ± 0.000111505 (W 0.000203097) | - | · | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121717 ± 0.000231453 (W 0.000887669) | 0.122897 ± 0.000335202 (W 0.000591961) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.400637 ± 0.000313752 (W 0.00150767) | 0.413528 ± 0.000648468 (W 0.001277) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.419057 ± 0.000467155 (W 0.00145615) | 0.429277 ± 0.00104539 (W 0.00180592) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.87282 ± 0.00494876 (W 0.00142748) | 1.93868 ± 0.0057371 (W 0.000824589) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.94272 ± 0.00344176 (W 0.0010747) | 1.99911 ± 0.00305925 (W 0.00167271) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0008 ± 1e-05 (W 1.24579e-05) | 0.00076 ± 1.73205e-05 (W 3.39116e-05) | 0.00064 ± 0 (W 2.50998e-05) | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.85 of the difference) | 🔴 colmat 1.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00201 ± 1.52753e-05 (W 1.97028e-05) | 0.00198 ± 0 (W 2.51237e-05) | 0.00141 ± 5.7735e-06 (W 2.24767e-05) | · | 🔴 colmat 1.43× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00301 ± 2.08167e-05 (W 3.70135e-05) | 0.0029 ± 1e-05 (W 3.30333e-05) | 0.00242 ± 5.7735e-07 (W 1.35351e-05) | · | 🔴 colmat 1.24× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0042 ± 3.51188e-05 (W 2.48636e-05) | 0.00406 ± 2.08167e-05 (W 3.43511e-05) | 0.003669 ± 5.50757e-06 (W 8.3666e-06) | · | 🔴 colmat 1.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01179 ± 0.0001552 (W 0.0011379) | 0.011529 ± 5.87963e-05 (W 2.58708e-05) | 0.01095 ± 6.08276e-06 (W 1.9578e-05) | · | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.038219 ± 0.000340343 (W 0.000197231) | 0.037319 ± 0.000240069 (W 0.000203593) | 0.037489 ± 7.54983e-05 (W 8.41617e-05) | · | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00673 ± 2.6839e-05 (W 1.61307e-05) | 0.00589 ± 3.21455e-05 (W 7.40081e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00799 ± 5.1316e-05 (W 4.55763e-05) | 0.006859 ± 4.17971e-05 (W 2.86217e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022549 ± 0.000125831 (W 0.00011893) | 0.020349 ± 0.000171222 (W 3.45717e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025439 ± 0.000204206 (W 6.98011e-05) | 0.023099 ± 0.000135967 (W 7.55659e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.050048 ± 7.76745e-05 (W 5.81145e-05) | 0.046589 ± 9.70069e-05 (W 5.55725e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.060169 ± 7.81025e-05 (W 9.60739e-05) | 0.055298 ± 0.000160728 (W 0.00197851) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.093617 ± 8.0829e-05 (W 0.000648668) | 0.086277 ± 0.000398037 (W 0.000661446) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.098587 ± 0.000581062 (W 0.000111445) | 0.093777 ± 0.000412747 (W 0.000604641) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.477485 ± 0.00156751 (W 0.00155328) | 0.462136 ± 0.00153754 (W 0.00159524) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.511695 ± 0.000564163 (W 0.00163153) | 0.491975 ± 0.000862612 (W 0.0014756) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.9176 ± 0.00365578 (W 0.00982834) | 2.98997 ± 0.00635684 (W 0.0111488) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.03838 ± 0.0286166 (W 0.00361301) | 3.07871 ± 0.00731789 (W 0.00394873) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00932 ± 4.12351e-05 (W 3.22831e-05) | 0.017419 ± 7.35323e-05 (W 8.40137e-05) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040519 ± 0.000814107 (W 6.61529e-05) | 0.069318 ± 0.00180153 (W 0.000147547) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.105386 ± 0.00303117 (W 6.8412e-05) | 0.155825 ± 0.000500537 (W 0.00124884) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.211424 ± 0.00400028 (W 0.00132516) | 0.276762 ± 0.000282985 (W 0.00103163) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.11943 ± 0.00196657 (W 0.00118517) | 1.20497 ± 0.00527214 (W 0.00155468) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.19286 ± 0.0149183 (W 0.00545756) | 6.53369 ± 0.0331974 (W 0.00664915) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.593842 ± 0.0020907 (W 0.00191824) | 0.773986 ± 0.00138007 (W 0.00124227) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 19.4224 ± 0.0569128 (W 0.0118663) | 21.0769 ± 0.152732 (W 0.0104757) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 19.7843 ± 0.0321181 (W 0.0108103) | 19.9681 ± 0.0441645 (W 0.0233561) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.609341 ± 0.00187566 (W 0.00145169) | 0.615061 ± 0.00239552 (W 0.00164602) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021359 ± 0.00021931 (W 3.61289e-05) | 0.031209 ± 9.84886e-05 (W 8.08084e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.023009 ± 0.000512478 (W 5.90695e-05) | 0.032769 ± 0.000175594 (W 0.000143108) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.085617 ± 0.00192714 (W 9.29102e-05) | 0.114197 ± 0.000216449 (W 0.000136434) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.089107 ± 0.00023029 (W 7.83601e-05) | 0.117547 ± 4.03361e-05 (W 0.00105194) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.217503 ± 0.00734676 (W 0.000899867) | 0.269402 ± 0.00212141 (W 0.00106874) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.243832 ± 0.00469364 (W 0.00193413) | 0.291471 ± 0.000434995 (W 0.00289206) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.446986 ± 0.00676984 (W 0.0011901) | 0.511244 ± 0.00106369 (W 0.00162812) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.507895 ± 0.010989 (W 0.00166187) | 0.562392 ± 0.00115249 (W 0.00156934) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.25999 ± 0.00513235 (W 0.0010768) | 2.36065 ± 0.0284597 (W 0.00208837) | - | · | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.56799 ± 0.00604404 (W 0.00127689) | 2.65508 ± 0.00687854 (W 0.00197867) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 14.1111 ± 0.0431793 (W 0.0110816) | 14.4544 ± 0.0201503 (W 0.00991994) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 15.0649 ± 0.0313584 (W 0.0164289) | 15.5471 ± 0.0345741 (W 0.0165339) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.05259 ± 0.00306931 (W 0.00159181) | 1.19928 ± 0.00256254 (W 0.00126382) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.23331 ± 0.00271087 (W 0.00189762) | 1.41949 ± 0.00414267 (W 0.00183714) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 47.4995 ± 0.0807431 (W 0.025906) | 45.5867 ± 0.0456626 (W 0.0316188) | - | · | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 49.7499 ± 0.0647138 (W 0.0291067) | 48.9805 ± 0.0845683 (W 0.02597) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 20.9676 ± 0.0536483 (W 0.00662024) | 21.1487 ± 0.0891696 (W 0.0101565) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 21.0675 ± 0.0291583 (W 0.0173603) | 21.3195 ± 0.0528087 (W 0.0256129) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.65232 ± 0.00234568 (W 0.00178119) | 0.65337 ± 0.00690693 (W 0.00142619) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.655739 ± 0.00211348 (W 0.00149351) | 0.66488 ± 0.00187134 (W 0.00159015) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039489 ± 5.89661e-05 (W 7.54135e-05) | 0.077958 ± 0.00010583 (W 6.46939e-05) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039958 ± 4.57202e-05 (W 4.62623e-05) | 0.078328 ± 0.000118462 (W 8.36558e-05) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.146406 ± 0.000562424 (W 0.000699066) | 0.294511 ± 0.000677975 (W 0.00112884) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.146406 ± 0.000375899 (W 0.00123173) | 0.298071 ± 0.00050256 (W 0.00134149) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.35161 ± 0.000993962 (W 0.00174114) | 0.679639 ± 0.00150809 (W 0.00130056) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.351859 ± 0.000814733 (W 0.00146261) | 0.680101 ± 0.000471297 (W 0.00130697) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.671679 ± 0.0033989 (W 0.00303262) | 1.36827 ± 0.00134076 (W 0.00188359) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.677658 ± 0.00415725 (W 0.00583041) | 1.37333 ± 0.000152644 (W 0.00159488) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.39834 ± 0.0440687 (W 0.0102583) | 7.26046 ± 0.0273923 (W 0.0207052) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.37157 ± 0.0148373 (W 0.011197) | 7.27473 ± 0.0254089 (W 0.00477341) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 21.3075 ± 0.0455121 (W 0.0182105) | 45.7054 ± 0.0969737 (W 0.0206966) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 21.3154 ± 0.0445079 (W 0.0179155) | 45.3977 ± 0.0789382 (W 0.0348319) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.800235 ± 0.000415512 (W 0.00156129) | 1.10246 ± 0.00119545 (W 0.00182416) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.798685 ± 0.00105974 (W 0.00198735) | 1.10381 ± 0.00151507 (W 0.0012983) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 23.5623 ± 0.0873293 (W 0.0121794) | 28.3769 ± 0.0448525 (W 0.0258721) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 23.5723 ± 0.0399778 (W 0.0109597) | 28.3925 ± 0.0343324 (W 0.0252786) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.6002 ± 0.0369467 (W 0.0247143) | 32.3833 ± 0.0299312 (W 0.0238218) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.6085 ± 0.0160207 (W 0.0258459) | 32.4642 ± 0.0850343 (W 0.042533) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.845994 ± 0.00192798 (W 0.00405134) | 1.15248 ± 0.00375447 (W 0.00389254) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.846944 ± 0.00224181 (W 0.00690849) | 1.15803 ± 0.00395169 (W 0.00406425) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.098787 ± 0.000935788 (W 0.00112576) | 0.114796 ± 0.00041491 (W 0.000138597) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.099447 ± 5.56776e-05 (W 0.00107032) | 0.114506 ± 0.000200866 (W 0.000980992) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.366699 ± 0.00111538 (W 0.00101146) | 0.443567 ± 0.00343181 (W 0.00124161) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.366929 ± 0.000285553 (W 0.0012724) | 0.458046 ± 0.00511801 (W 0.00487983) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.837276 ± 0.00493241 (W 0.00125353) | 1.29343 ± 0.00344669 (W 0.000855799) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.843086 ± 0.000970743 (W 0.00172125) | 1.30357 ± 0.0019984 (W 0.00186167) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.57766 ± 0.0130684 (W 0.00740437) | 2.04468 ± 0.00249369 (W 0.00501415) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.57703 ± 0.00582262 (W 0.00375451) | 2.04527 ± 0.00183893 (W 0.00114704) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.60897 ± 0.0264212 (W 0.01879) | 10.808 ± 0.021311 (W 0.0170111) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.60299 ± 0.0247565 (W 0.0321384) | 10.8362 ± 0.0201646 (W 0.0109725) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 47.0889 ± 0.171606 (W 0.186589) | 67.0365 ± 0.0799724 (W 0.0288236) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 47.4112 ± 0.118299 (W 0.0765693) | 67.1392 ± 0.0709701 (W 0.0659077) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.44755 ± 0.00293955 (W 0.00113379) | 1.68713 ± 0.0100126 (W 0.00221653) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.45122 ± 0.00183118 (W 0.00158959) | 1.69209 ± 0.0262638 (W 0.00312967) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 54.9165 ± 0.0948123 (W 0.0644612) | 56.4995 ± 0.0630978 (W 0.0455343) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 54.9794 ± 0.12889 (W 0.0410426) | 56.5751 ± 0.0314367 (W 0.0578283) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 59.2107 ± 0.0621273 (W 0.97539) | 60.5859 ± 0.0569262 (W 0.0414797) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 59.3501 ± 0.0944078 (W 0.0494864) | 60.8084 ± 0.149907 (W 0.0719493) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.51615 ± 0.00450608 (W 0.00556475) | 1.73492 ± 0.000992636 (W 0.00161218) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.51779 ± 0.00458247 (W 0.00292025) | 1.74185 ± 0.0012923 (W 0.00236514) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.055968 ± 0.000164621 (W 8.60419e-05) | 0.068778 ± 0.000173494 (W 0.000158209) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056599 ± 0.000302788 (W 0.00122655) | 0.069118 ± 9.53939e-05 (W 0.000917019) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.189435 ± 0.000370036 (W 0.000770078) | 0.263202 ± 0.00075162 (W 0.000906437) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.189855 ± 0.000544873 (W 0.00120799) | 0.263222 ± 0.000854537 (W 0.00134217) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.418949 ± 0.00049214 (W 0.00127671) | 0.622931 ± 0.00141951 (W 0.00126892) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.420378 ± 0.000398184 (W 0.00105881) | 0.639201 ± 0.00118012 (W 0.000964374) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.781106 ± 0.000445009 (W 0.00124541) | 1.28842 ± 0.00186408 (W 0.00138779) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.781716 ± 0.00100828 (W 0.00156062) | 1.28868 ± 0.00152987 (W 0.00160731) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 3.88704 ± 0.0147401 (W 0.00179851) | 5.73832 ± 0.00939393 (W 0.0030825) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 3.91395 ± 0.00168732 (W 0.00285245) | 5.74327 ± 0.0401653 (W 0.0124611) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 24.0624 ± 0.130671 (W 0.0140471) | 31.0131 ± 0.116423 (W 0.022423) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 24.066 ± 0.17784 (W 0.0220842) | 30.9615 ± 0.0592231 (W 0.0167523) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00899 ± 5.56776e-05 (W 8.51898e-05) | 0.00925 ± 7.63763e-05 (W 3.76829e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.01193 ± 5.9808e-05 (W 1.43283e-05) | 0.0092 ± 6.95725e-05 (W 4.09878e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040189 ± 0.000122882 (W 0.000123774) | 0.042238 ± 0.000260551 (W 0.00282431) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040399 ± 9.45357e-05 (W 5.71069e-05) | 0.041889 ± 0.000435351 (W 8.4447e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.114216 ± 7.22519e-05 (W 0.000756298) | 0.118326 ± 0.000164652 (W 0.000687844) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.115067 ± 0.000198671 (W 0.000777692) | 0.118046 ± 0.000243859 (W 0.000771362) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.229183 ± 0.00105162 (W 0.001123) | 0.237282 ± 0.00248249 (W 0.000961832) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.228632 ± 0.000860349 (W 0.00114859) | 0.237563 ± 0.00069409 (W 0.00177904) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.56079 ± 0.00573056 (W 0.00217365) | 1.52331 ± 0.0026236 (W 0.00099984) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.56498 ± 0.00584799 (W 0.00213452) | 1.52875 ± 0.00276189 (W 0.000548525) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.8696 ± 0.0183452 (W 0.0087674) | 10.8846 ± 0.0155011 (W 0.0138055) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.8714 ± 0.0252048 (W 0.00741632) | 10.8669 ± 0.02075 (W 0.00987584) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.427887 ± 0.00161401 (W 0.00225551) | 0.430757 ± 0.00131969 (W 0.00142686) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.429806 ± 0.00093858 (W 0.00183164) | 0.431047 ± 0.000380044 (W 0.00160504) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 24.1671 ± 0.0563187 (W 0.0214486) | 24.1042 ± 0.176806 (W 0.0271187) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 24.2056 ± 0.0785905 (W 0.0263737) | 24.1232 ± 0.159005 (W 0.0187564) | - | · | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/extern/upstream-faer --label evo2-small-mkl-j8569 --reps 5 --aa 3 --prime-ms 250 --threads 1 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T012229Z-evo2-small-mkl-j8569/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 1T: min 2955433 kHz, mean 2973713.674 kHz, median 2974293.0 kHz; max 39 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 16012 sample(s))
</details>

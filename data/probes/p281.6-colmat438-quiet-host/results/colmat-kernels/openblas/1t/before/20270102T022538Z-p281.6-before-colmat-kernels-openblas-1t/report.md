# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T02:32:23.668394Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.59%, worst 9.85% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 6 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.26%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 1e-05 (W 2.34521e-05) | 0.00093 ± 1e-05 (W 3.49285e-05) | 0.00078 ± 1.1547e-05 (W 2.86356e-05) | · | 🔴 colmat 1.23× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00619 ± 2e-05 (W 3.71645e-05) | 0.00619 ± 3.60555e-05 (W 3.28512e-05) | 0.00581 ± 5.7735e-05 (W 1.80887e-05) | · | 🔴 colmat 1.07× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019869 ± 2.64575e-05 (W 2.14523e-05) | 0.01987 ± 6.05007e-05 (W 5.54455e-05) | 0.019299 ± 7.54983e-05 (W 3.13895e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047988 ± 0.000279429 (W 9.95856e-05) | 0.047619 ± 0.000175605 (W 0.000167867) | 0.059899 ± 0.000124741 (W 5.59464e-05) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.159645 ± 0.000577437 (W 0.000932132) | 0.159325 ± 0.000510327 (W 0.000890814) | 0.193084 ± 0.000164621 (W 0.00117991) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.378728 ± 0.00207805 (W 0.00136406) | 0.379218 ± 0.0020216 (W 0.00129118) | 0.451556 ± 0.00113583 (W 0.0011793) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25711 ± 0.00649188 (W 0.00131591) | 1.25355 ± 0.000130767 (W 0.00118333) | 1.48676 ± 0.00761071 (W 0.00192147) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.93952 ± 0.0047415 (W 0.0017579) | 2.94257 ± 0.00792845 (W 0.00192364) | 3.48966 ± 0.00700985 (W 0.00168895) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.0949 ± 0.0144138 (W 0.006063) | 10.1023 ± 0.0316711 (W 0.00673538) | 11.6558 ± 0.0704784 (W 0.0174317) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.533573 ± 0.00326492 (W 0.00207092) | 0.535744 ± 0.000862848 (W 0.00379778) | 0.62475 ± 0.0102841 (W 0.00125538) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.498844 ± 0.0139679 (W 0.0041122) | 0.500814 ± 0.0205964 (W 0.0189739) | 0.772376 ± 0.000625068 (W 0.0209779) | · | 🔵 colmat 1.55× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.383717 ± 0.00121441 (W 0.00118133) | 0.386088 ± 0.00550901 (W 0.00145091) | 0.512184 ± 0.00431125 (W 0.00156653) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.413897 ± 0.00168832 (W 0.000872915) | 0.414107 ± 0.00818166 (W 0.00141978) | 0.515514 ± 0.00018155 (W 0.00128069) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 0 (W 2.48998e-05) | 0.00093 ± 1.1547e-05 (W 3.08221e-05) | 0.00079 ± 1e-05 (W 2.86356e-05) | · | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00623 ± 2.47049e-05 (W 4.74995e-05) | 0.006249 ± 1.12694e-05 (W 5.15286e-05) | 0.00574 ± 5.7735e-06 (W 2.80571e-05) | · | 🔴 colmat 1.09× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01985 ± 5.34821e-05 (W 4.35569e-05) | 0.020149 ± 0.000158219 (W 7.16959e-05) | 0.019269 ± 3.60555e-05 (W 4.12711e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047708 ± 0.0001552 (W 5.80973e-05) | 0.047878 ± 6.9282e-05 (W 8.08103e-05) | 0.059938 ± 7.97308e-05 (W 4.98026e-05) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.159665 ± 0.00019 (W 0.00105762) | 0.159225 ± 0.00056003 (W 0.000890983) | 0.192954 ± 0.000164621 (W 0.000982003) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.379928 ± 0.00468213 (W 0.0011491) | 0.379698 ± 0.00196403 (W 0.00122616) | 0.451535 ± 0.000469607 (W 0.00124005) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25288 ± 0.00569104 (W 0.000613942) | 1.2486 ± 0.00216925 (W 0.00104876) | 1.48111 ± 0.0129789 (W 0.0014889) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.93447 ± 0.0104691 (W 0.00200618) | 2.95345 ± 0.00752349 (W 0.00911454) | 3.48996 ± 0.0132515 (W 0.00143581) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.0667 ± 0.0108441 (W 0.00323014) | 10.1542 ± 0.0116543 (W 0.00807123) | 11.595 ± 0.0152563 (W 0.0106041) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.355769 ± 0.00518677 (W 0.00137803) | 0.346079 ± 0.00483047 (W 0.00175452) | 0.6281 ± 0.00290302 (W 0.00287205) | · | 🔵 colmat 1.77× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.501134 ± 0.00564207 (W 0.00293716) | 0.510674 ± 0.00652075 (W 0.00507923) | 0.708548 ± 0.0187979 (W 0.00430763) | · | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.410517 ± 0.000360139 (W 0.00137871) | 0.412397 ± 0.000674191 (W 0.0013982) | 0.514384 ± 0.000731656 (W 0.00126457) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385628 ± 0.0019865 (W 0.0012838) | 0.384328 ± 0.00147652 (W 0.00137189) | 0.511563 ± 0.0136785 (W 0.00186235) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00326 ± 1.52753e-05 (W 2.94958e-05) | 0.00324 ± 5.7735e-06 (W 3.42082e-05) | 0.00449 ± 2.08167e-05 (W 3.34664e-05) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023379 ± 0.000115327 (W 4.15355e-05) | 0.023249 ± 2.3388e-05 (W 5.11009e-05) | 0.032279 ± 5e-05 (W 0.000126214) | · | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077498 ± 0.000107643 (W 6.72257e-05) | 0.077427 ± 0.000103684 (W 0.000679114) | 0.101356 ± 0.000109911 (W 0.000179266) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186124 ± 0.00191003 (W 0.000971272) | 0.186475 ± 0.000872273 (W 0.00106303) | 0.240993 ± 0.000857885 (W 0.00111629) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.617861 ± 0.00663136 (W 0.00106517) | 0.61366 ± 0.000570272 (W 0.00146208) | 0.782145 ± 0.00178834 (W 0.00118997) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.46752 ± 0.00238152 (W 0.00147164) | 1.46758 ± 0.00315301 (W 0.00135434) | 1.86719 ± 0.0135872 (W 0.00293014) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.86287 ± 0.0168303 (W 0.00845765) | 4.85179 ± 0.00651396 (W 0.00095162) | 6.17619 ± 0.00582327 (W 0.00479153) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5056 ± 0.0197045 (W 0.00258161) | 11.527 ± 0.0128658 (W 0.0107378) | 14.52 ± 0.0506439 (W 0.0081276) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.6196 ± 0.0335164 (W 0.0233515) | 39.6831 ± 0.00767787 (W 0.0409039) | 49.1538 ± 0.0976344 (W 0.0196267) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.48746 ± 0.00722472 (W 0.00218945) | 1.49573 ± 0.00524799 (W 0.00267164) | 2.5654 ± 0.00549175 (W 0.00895293) | · | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.59765 ± 0.00331032 (W 0.00209449) | 1.59863 ± 0.00157248 (W 0.00397694) | 2.3064 ± 0.00350596 (W 0.0113521) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.48318 ± 0.00379815 (W 0.00162632) | 1.4883 ± 0.0052729 (W 0.00200246) | 1.94453 ± 0.00106461 (W 0.00126047) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51209 ± 0.0216249 (W 0.00213148) | 1.51864 ± 0.0248399 (W 0.00195237) | 2.10173 ± 0.0300702 (W 0.00223299) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00327 ± 2.64575e-05 (W 2.58689e-05) | 0.00325 ± 5.7735e-06 (W 3.1132e-05) | 0.00449 ± 2.3094e-05 (W 2.72617e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023299 ± 4.56107e-05 (W 4.10755e-05) | 0.023349 ± 6.69104e-05 (W 3.54429e-05) | 0.032249 ± 0.00010504 (W 0.000112561) | · | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077398 ± 0.000114136 (W 0.000122887) | 0.077537 ± 6.05007e-05 (W 8.62514e-05) | 0.100857 ± 0.000363905 (W 0.000394363) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.187444 ± 0.000831445 (W 0.00108124) | 0.185544 ± 0.0006278 (W 0.000772224) | 0.241462 ± 0.000641421 (W 0.00138471) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.613231 ± 0.00188991 (W 0.00120776) | 0.615971 ± 0.00464803 (W 0.00125973) | 0.782255 ± 0.00406274 (W 0.0012001) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.4698 ± 0.00206331 (W 0.00142415) | 1.47043 ± 0.007638 (W 0.0013661) | 1.8647 ± 0.0036065 (W 0.00373422) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.85346 ± 0.0108249 (W 0.00109565) | 4.87282 ± 0.0131558 (W 0.00941913) | 6.189 ± 0.0120307 (W 0.00450648) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5087 ± 0.0110405 (W 0.00612082) | 11.5282 ± 0.0100278 (W 0.0161526) | 14.5792 ± 0.0581072 (W 0.00866676) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.6075 ± 0.0662553 (W 0.025219) | 39.6467 ± 0.0329555 (W 0.0288323) | 49.0657 ± 0.0969176 (W 0.0321632) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35071 ± 0.000697591 (W 0.00197236) | 1.35141 ± 0.000332315 (W 0.00163611) | 2.0184 ± 0.00718979 (W 0.00182023) | · | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.59961 ± 0.0161603 (W 0.00260651) | 1.60518 ± 0.00821235 (W 0.00274902) | 2.32344 ± 0.00186049 (W 0.0100247) | · | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.51236 ± 0.00353202 (W 0.0017594) | 1.51429 ± 0.00846435 (W 0.00203513) | 2.10593 ± 0.00523607 (W 0.00222278) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48852 ± 0.006535 (W 0.00135097) | 1.48816 ± 0.00701155 (W 0.00356555) | 1.94349 ± 0.00288791 (W 0.00199738) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 1e-05 (W 2.86356e-05) | 0.00054 ± 5.7735e-06 (W 3.28634e-05) | 0.00045 ± 5.7735e-06 (W 2.07364e-05) | · | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00302 ± 1.09697e-05 (W 2.29826e-05) | 0.00303 ± 1.1547e-05 (W 3.72451e-05) | 0.00287 ± 1.52753e-05 (W 2.48998e-05) | · | 🔴 colmat 1.05× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009769 ± 1.48436e-05 (W 2.51058e-05) | 0.00977 ± 1.70392e-05 (W 3.43991e-05) | 0.009539 ± 1.51767e-05 (W 3.07132e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024189 ± 4.3589e-05 (W 0.000163748) | 0.024319 ± 0.00014 (W 0.000150802) | 0.026789 ± 0.000364706 (W 0.000189244) | · | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077528 ± 0.000170978 (W 0.000104738) | 0.077317 ± 7.55447e-05 (W 0.000113575) | 0.085247 ± 0.000617846 (W 0.000181935) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.185505 ± 0.000481975 (W 0.00112068) | 0.185864 ± 0.00111847 (W 0.00100736) | 0.197244 ± 0.00132624 (W 0.000911276) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.6209 ± 0.00146857 (W 0.00140493) | 0.63183 ± 0.00978369 (W 0.00124854) | 0.655839 ± 0.00132691 (W 0.00142598) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.46117 ± 0.000912707 (W 0.00131635) | 1.45894 ± 0.00287954 (W 0.00305059) | 1.5401 ± 0.0119325 (W 0.0030501) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 5.04138 ± 0.0566953 (W 0.00422602) | 5.00903 ± 0.0386884 (W 0.00738562) | 5.08652 ± 0.0273175 (W 0.00214649) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.229583 ± 0.00675193 (W 0.0010997) | 0.228593 ± 0.00446189 (W 0.00112543) | 0.297671 ± 0.000861278 (W 0.000597339) | · | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.192834 ± 0.00127962 (W 0.000951141) | 0.195213 ± 0.000249781 (W 0.00197037) | 0.261581 ± 0.00648456 (W 0.000914158) | · | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.184754 ± 0.00043 (W 0.00104655) | 0.185745 ± 0.000433406 (W 0.00116744) | 0.220973 ± 0.00521351 (W 0.00123004) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.206603 ± 0.000450041 (W 0.00115349) | 0.207303 ± 0.0010287 (W 0.00112023) | 0.293141 ± 0.0140643 (W 0.00194242) | · | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 1.1547e-05 (W 2.69481e-05) | 0.00053 ± 4.3589e-05 (W 3.53553e-05) | 0.00046 ± 5.7735e-06 (W 1.67332e-05) | · | 🔴 colmat 1.20× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00303 ± 5.7735e-06 (W 3.00033e-05) | 0.00302 ± 1e-05 (W 3.43511e-05) | 0.00287 ± 1.1547e-05 (W 2.70185e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00976 ± 6.08276e-06 (W 2.35648e-05) | 0.009779 ± 1.76163e-05 (W 3.1356e-05) | 0.009559 ± 3.4356e-05 (W 3.44703e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024329 ± 0.000113006 (W 0.000173197) | 0.02454 ± 0.000160459 (W 0.000158815) | 0.026739 ± 0.000147886 (W 9.65412e-05) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077457 ± 0.000109668 (W 6.501e-05) | 0.077567 ± 7e-05 (W 0.000121083) | 0.084318 ± 0.00112581 (W 9.62512e-05) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.185604 ± 0.000237136 (W 0.00113355) | 0.185974 ± 0.000269147 (W 0.000803243) | 0.198753 ± 0.00106628 (W 0.00124377) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.624341 ± 0.00839097 (W 0.00167057) | 0.61873 ± 0.00285506 (W 0.00172137) | 0.652239 ± 0.00225955 (W 0.000882256) | · | · |  |
| `gemm/512x512x512/b1` | 1.46166 ± 0.00208474 (W 0.00166552) | 1.46176 ± 0.00326492 (W 0.00200834) | 1.5326 ± 0.00927929 (W 0.0053373) | · | · |  |
| `gemm/768x768x768/b1` | 5.05935 ± 0.0263204 (W 0.00510824) | 4.96915 ± 0.0582555 (W 0.00715821) | 5.05278 ± 0.0136899 (W 0.00285436) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.335699 ± 0.00101717 (W 0.00106025) | 0.33585 ± 0.00082203 (W 0.00126938) | 0.278111 ± 0.000979418 (W 0.00185392) | · | 🔴 colmat 1.21× slower than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.217043 ± 0.00126309 (W 0.00153412) | 0.217223 ± 0.00200671 (W 0.00107306) | 0.434116 ± 0.00847049 (W 0.00337531) | · | 🔵 colmat 2.00× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.206103 ± 0.00169885 (W 0.000854738) | 0.206484 ± 0.000851058 (W 0.00110049) | 0.31679 ± 0.0176572 (W 0.00121569) | · | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.190174 ± 0.00328567 (W 0.000873688) | 0.185554 ± 0.000409878 (W 0.00124488) | 0.220853 ± 0.000215019 (W 0.00110766) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00162 ± 1.1547e-05 (W 2.91548e-05) | 0.00159 ± 1.52753e-05 (W 3.20936e-05) | 0.0022 ± 5.50757e-05 (W 3.03315e-05) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01212 ± 2e-05 (W 3.43118e-05) | 0.01211 ± 1e-05 (W 4.86652e-05) | 0.014669 ± 5.0797e-05 (W 3.61566e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038619 ± 4e-05 (W 0.000188088) | 0.038569 ± 0.000110604 (W 0.000669464) | 0.044478 ± 9.97848e-05 (W 0.000110839) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091017 ± 0.000392471 (W 0.000657371) | 0.090867 ± 3.05505e-05 (W 0.000102127) | 0.102757 ± 0.000182867 (W 0.000428986) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.30568 ± 0.00107955 (W 0.00100466) | 0.304 ± 0.00103262 (W 0.000918468) | 0.332929 ± 0.000332311 (W 0.00122523) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.731777 ± 0.000585007 (W 0.00129913) | 0.730187 ± 0.00353412 (W 0.00114997) | 0.782026 ± 0.00154075 (W 0.00121122) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43118 ± 0.00393153 (W 0.00182259) | 2.42333 ± 0.00532068 (W 0.00162007) | 2.55888 ± 0.0281575 (W 0.00253313) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 5.72569 ± 0.0164456 (W 0.0132898) | 5.72488 ± 0.00201654 (W 0.00190662) | 6.01872 ± 0.0174805 (W 0.00203847) | · | · |  |
| `gemm/768x768x768/b1` | 19.5514 ± 0.0314077 (W 0.0178612) | 19.5429 ± 0.0150518 (W 0.0111587) | 19.917 ± 0.196529 (W 0.00720484) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.763105 ± 0.0023077 (W 0.00128363) | 0.761646 ± 0.000739932 (W 0.00206226) | 0.911881 ± 0.0133484 (W 0.00279474) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.800875 ± 0.00982096 (W 0.00121891) | 0.798645 ± 0.0180196 (W 0.00647377) | 1.1059 ± 0.000452806 (W 0.00327126) | · | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.769365 ± 0.00200311 (W 0.00119127) | 0.772646 ± 0.00582827 (W 0.00176342) | 0.894192 ± 0.000848705 (W 0.00112429) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.755527 ± 0.000880977 (W 0.00201367) | 0.764796 ± 0.00198109 (W 0.00158889) | 1.02211 ± 0.00224126 (W 0.0017363) | · | 🔵 colmat 1.35× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00161 ± 5.7735e-06 (W 2.84113e-05) | 0.0016 ± 5.7735e-06 (W 2.50839e-05) | 0.00221 ± 0 (W 3.96232e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01212 ± 2.3094e-05 (W 4.30616e-05) | 0.012179 ± 9.02238e-05 (W 5.14228e-05) | 0.01465 ± 1.47309e-05 (W 6.80169e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038628 ± 3.64737e-05 (W 3.26986e-05) | 0.038619 ± 7.81025e-05 (W 3.48755e-05) | 0.044318 ± 7.02163e-05 (W 5.18392e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091017 ± 8.3865e-05 (W 9.44458e-05) | 0.090747 ± 0.000155629 (W 0.000147547) | 0.102867 ± 7.68136e-05 (W 0.000980045) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.30679 ± 0.00120355 (W 0.000881426) | 0.304771 ± 0.0003383 (W 0.0010395) | 0.330969 ± 0.00073388 (W 0.0010587) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.731567 ± 0.00502162 (W 0.0010538) | 0.728307 ± 0.00122317 (W 0.00112855) | 0.783476 ± 0.000556606 (W 0.00152247) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.42997 ± 0.00557326 (W 0.00178752) | 2.4286 ± 0.00380523 (W 0.00125786) | 2.5533 ± 0.00700388 (W 0.00142545) | · | · |  |
| `gemm/512x512x512/b1` | 5.73253 ± 0.0138699 (W 0.00823925) | 5.72206 ± 0.00124962 (W 0.00510729) | 6.08575 ± 0.00786104 (W 0.00204483) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 19.561 ± 0.0105803 (W 0.0251534) | 19.5325 ± 0.0196812 (W 0.0103644) | 19.9344 ± 0.109713 (W 0.0208891) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.797085 ± 0.00372066 (W 0.00180179) | 0.796005 ± 0.000460145 (W 0.00127506) | 0.932111 ± 0.00491836 (W 0.00179775) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.803335 ± 0.000659394 (W 0.00157229) | 0.798754 ± 0.00799832 (W 0.00132523) | 1.16361 ± 0.00403189 (W 0.013288) | · | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.755806 ± 0.00594489 (W 0.00195418) | 0.757996 ± 0.00285563 (W 0.0018734) | 1.01813 ± 0.00348105 (W 0.00196551) | · | 🔵 colmat 1.35× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.769086 ± 0.000477588 (W 0.00105695) | 0.769695 ± 0.0011429 (W 0.000919947) | 0.894502 ± 0.000667857 (W 0.000691028) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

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
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-openblas-1t --job-id 10950 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T022538Z-p281.6-before-colmat-kernels-openblas-1t/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2952727 kHz, mean 2978996.807 kHz, median 2978736.5 kHz; max 43.5 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1324 sample(s))
</details>

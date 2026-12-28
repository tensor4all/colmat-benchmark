# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T16:44:14.559839Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.55%, worst 8.59% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 3 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.31%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 5.7735e-06 (W 2.88097e-05) | 0.00095 ± 1e-05 (W 3.03315e-05) | 0.00299 ± 3.21455e-05 (W 3.79236e-05) | · | 🔵 colmat 3.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00622 ± 1e-05 (W 2.48032e-05) | 0.00623 ± 1.58219e-05 (W 3.37372e-05) | 0.01608 ± 8.1304e-05 (W 5.54644e-05) | · | 🔵 colmat 2.59× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01972 ± 6.97878e-05 (W 4.85211e-05) | 0.019859 ± 4.09512e-05 (W 0.00100772) | 0.041839 ± 7.93725e-05 (W 4.64995e-05) | · | 🔵 colmat 2.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047739 ± 0.000147412 (W 9.2851e-05) | 0.047659 ± 7.86787e-05 (W 7.7803e-05) | 0.110646 ± 0.000270075 (W 0.000652821) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.160684 ± 0.000815292 (W 0.00122278) | 0.160095 ± 0.00028589 (W 0.00090367) | 0.31988 ± 0.000540771 (W 0.00129277) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.377408 ± 0.00277332 (W 0.00114102) | 0.378568 ± 0.000412868 (W 0.00157858) | 0.798004 ± 0.00516234 (W 0.00105141) | · | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25274 ± 0.00256576 (W 0.00165606) | 1.25644 ± 0.00347717 (W 0.00190672) | 2.4747 ± 0.0048945 (W 0.00131689) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94795 ± 0.00352936 (W 0.00164433) | 2.94028 ± 0.00709154 (W 0.00260608) | 6.70099 ± 0.125408 (W 0.00725468) | · | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.1015 ± 0.0187953 (W 0.0117245) | 10.0471 ± 0.0352671 (W 0.00628392) | 19.8842 ± 0.199184 (W 0.177829) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.530963 ± 0.00493692 (W 0.00141174) | 0.529083 ± 0.00246978 (W 0.00121459) | 0.896341 ± 0.0053342 (W 0.00108927) | · | 🔵 colmat 1.69× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.495314 ± 0.000403968 (W 0.00238547) | 0.501594 ± 0.00123017 (W 0.0025582) | 1.12606 ± 0.000992863 (W 0.0533904) | · | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.384498 ± 0.000827063 (W 0.00134021) | 0.386307 ± 0.00268271 (W 0.00164198) | 1.01094 ± 0.00216537 (W 0.0010799) | · | 🔵 colmat 2.63× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.416017 ± 0.00208198 (W 0.00143175) | 0.414547 ± 0.00165048 (W 0.00120396) | 0.838944 ± 0.00068525 (W 0.00153528) | · | 🔵 colmat 2.02× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 5.7735e-06 (W 2.82843e-05) | 0.00095 ± 3.78594e-05 (W 3.34664e-05) | 0.003 ± 2e-05 (W 4.3589e-05) | · | 🔵 colmat 3.06× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00625 ± 5.1316e-05 (W 5.19057e-05) | 0.006269 ± 5.7735e-07 (W 0.000124033) | 0.016009 ± 1.12694e-05 (W 3.98284e-05) | · | 🔵 colmat 2.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019829 ± 7.508e-05 (W 3.82792e-05) | 0.019849 ± 9.30609e-05 (W 3.06806e-05) | 0.041799 ± 9.29157e-05 (W 5.92891e-05) | · | 🔵 colmat 2.11× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047539 ± 0.000203814 (W 8.94276e-05) | 0.047809 ± 0.000269401 (W 0.000787953) | 0.110487 ± 8.01686e-05 (W 0.000854584) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.159765 ± 0.000706069 (W 0.00104244) | 0.159625 ± 0.000428991 (W 0.000528731) | 0.32082 ± 0.000226893 (W 0.00102053) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.381829 ± 0.00234341 (W 0.00149498) | 0.377339 ± 0.000802357 (W 0.00193913) | 0.802064 ± 0.00244722 (W 0.00100123) | · | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25637 ± 0.00454634 (W 0.00137422) | 1.25471 ± 0.00200429 (W 0.0103436) | 2.47489 ± 0.00268578 (W 0.00575275) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94631 ± 0.00985841 (W 0.00133575) | 2.93626 ± 0.0070232 (W 0.00220384) | 6.95302 ± 0.176319 (W 0.0101091) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.063 ± 0.00987503 (W 0.00559752) | 10.0895 ± 0.0439302 (W 0.0141708) | 19.9477 ± 0.0118859 (W 0.0517259) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.354779 ± 0.00364393 (W 0.001484) | 0.355559 ± 0.00301208 (W 0.00124548) | 1.58466 ± 0.00282368 (W 0.00148318) | · | 🔵 colmat 4.47× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.512034 ± 0.00206524 (W 0.00313571) | 0.501634 ± 0.00152582 (W 0.0142641) | 1.11003 ± 0.0259423 (W 0.0152013) | · | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.414926 ± 0.000298547 (W 0.00136885) | 0.411277 ± 0.00406013 (W 0.00134399) | 0.839053 ± 0.000389757 (W 0.00106374) | · | 🔵 colmat 2.02× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.383028 ± 0.000297153 (W 0.00114766) | 0.387418 ± 0.00697455 (W 0.00149625) | 1.01028 ± 0.00262308 (W 0.000855129) | · | 🔵 colmat 2.64× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00329 ± 0 (W 3.93472e-05) | 0.00328 ± 3.00056e-05 (W 4.21213e-05) | 0.007579 ± 6.78994e-05 (W 0.000105044) | · | 🔵 colmat 2.30× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023479 ± 0.000120625 (W 4.14886e-05) | 0.023459 ± 7.44782e-05 (W 5.2899e-05) | 0.055038 ± 7.84241e-05 (W 0.000651766) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077698 ± 0.000355106 (W 6.87408e-05) | 0.077598 ± 0.000159939 (W 8.28028e-05) | 0.183024 ± 0.000501199 (W 0.00263914) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.187294 ± 0.000460036 (W 0.00101562) | 0.187224 ± 0.0018695 (W 0.000965511) | 0.434167 ± 0.00585437 (W 0.00423086) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.61561 ± 0.000669359 (W 0.00140796) | 0.613511 ± 0.00225648 (W 0.00147922) | 1.42733 ± 0.00286746 (W 0.0113012) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.46688 ± 0.00237782 (W 0.00169288) | 1.46856 ± 0.00885316 (W 0.00851261) | 3.372 ± 0.00625636 (W 0.0128809) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.86497 ± 0.0275213 (W 0.00222726) | 4.85357 ± 0.00144658 (W 0.00225294) | 11.2801 ± 0.0106435 (W 0.0135905) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5179 ± 0.0305717 (W 0.00894694) | 11.5432 ± 0.00996682 (W 0.0118078) | 26.6963 ± 0.031038 (W 0.0276533) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.6923 ± 0.106325 (W 0.0361026) | 39.7444 ± 0.0394636 (W 0.0294741) | 91.1717 ± 0.030683 (W 0.103295) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.47982 ± 0.0149247 (W 0.00364081) | 1.48329 ± 0.00350236 (W 0.00277267) | 3.64651 ± 0.00908215 (W 0.0102859) | · | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.60098 ± 0.0230075 (W 0.00315739) | 1.60137 ± 0.00192823 (W 0.00290916) | 3.90678 ± 0.00265374 (W 0.0226131) | · | 🔵 colmat 2.44× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.48495 ± 0.00737792 (W 0.00179301) | 1.49711 ± 0.00964899 (W 0.00158374) | 3.4359 ± 0.00614254 (W 0.0072965) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51784 ± 0.00120713 (W 0.00195776) | 1.5197 ± 0.00466906 (W 0.0012712) | 3.57451 ± 0.00105228 (W 0.00507846) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.003289 ± 1.51767e-05 (W 3.39882e-05) | 0.00328 ± 5.7735e-06 (W 4.08656e-05) | 0.00753 ± 3.21455e-05 (W 0.000103234) | · | 🔵 colmat 2.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.02336 ± 7.20902e-05 (W 5.04401e-05) | 0.023509 ± 5.68624e-05 (W 3.96648e-05) | 0.055918 ± 0.00103233 (W 0.00116481) | · | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077538 ± 0.000146857 (W 0.000751037) | 0.077537 ± 0.000288358 (W 5.61186e-05) | 0.182964 ± 0.00219362 (W 0.00343119) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.184794 ± 0.00141394 (W 0.00130019) | 0.187194 ± 0.000860078 (W 0.00112481) | 0.433977 ± 0.00175347 (W 0.00296387) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.616801 ± 0.00154267 (W 0.00174457) | 0.61468 ± 0.00101298 (W 0.00132191) | 1.43127 ± 0.00763128 (W 0.0125193) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.46678 ± 0.00195336 (W 0.00173843) | 1.47002 ± 0.00310726 (W 0.00114517) | 3.42997 ± 0.00229854 (W 0.0165828) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.85283 ± 0.00906603 (W 0.00231938) | 4.85928 ± 0.0214522 (W 0.00151561) | 11.3226 ± 0.0153081 (W 0.0163362) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5191 ± 0.0100815 (W 0.00360824) | 11.5405 ± 0.0103313 (W 0.00773543) | 27.0566 ± 0.0329418 (W 0.0521731) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.7037 ± 0.0268075 (W 0.0490383) | 39.6433 ± 0.0251636 (W 0.0350999) | 91.2032 ± 0.105336 (W 0.0651586) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35547 ± 0.00432116 (W 0.00231412) | 1.35762 ± 0.00213744 (W 0.00269615) | 3.49251 ± 0.00376323 (W 0.0111067) | · | 🔵 colmat 2.58× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.59535 ± 0.0014937 (W 0.00589499) | 1.59089 ± 0.00423486 (W 0.00405843) | 3.86273 ± 0.0037666 (W 0.0136227) | · | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.5168 ± 0.00489863 (W 0.00138015) | 1.52041 ± 0.00848232 (W 0.00158795) | 3.78306 ± 0.0127197 (W 0.0127577) | · | 🔵 colmat 2.49× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.49408 ± 0.00705441 (W 0.00133607) | 1.48685 ± 0.00506124 (W 0.00162412) | 3.42502 ± 0.00359291 (W 0.00963054) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 0 (W 2.70185e-05) | 0.00053 ± 5.7735e-06 (W 3.64692e-05) | 0.00116 ± 1.52753e-05 (W 4.65833e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.07× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 1e-05 (W 3.58915e-05) | 0.00306 ± 1.1547e-05 (W 3.11448e-05) | 0.00748 ± 7.93725e-05 (W 0.000108744) | · | 🔵 colmat 2.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00981 ± 5.19615e-06 (W 3.20656e-05) | 0.00982 ± 9.53939e-05 (W 2.80036e-05) | 0.02397 ± 0.000490286 (W 0.000316345) | · | 🔵 colmat 2.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024289 ± 0.000115529 (W 0.000101893) | 0.024329 ± 9.41293e-05 (W 0.000105177) | 0.055429 ± 6.39296e-05 (W 5.69228e-05) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077458 ± 0.00024867 (W 0.000226202) | 0.077537 ± 0.000516946 (W 0.000656793) | 0.181055 ± 0.00215507 (W 0.004224) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186314 ± 0.000269506 (W 0.00118975) | 0.186144 ± 0.000123423 (W 0.00122889) | 0.429776 ± 0.0037122 (W 0.00379035) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.61962 ± 0.00276762 (W 0.00142049) | 0.62299 ± 0.00510215 (W 0.0018017) | 1.42885 ± 0.00584433 (W 0.00639818) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.46148 ± 0.0023533 (W 0.00283055) | 1.45891 ± 0.00306602 (W 0.00139142) | 3.36554 ± 0.00859232 (W 0.0182977) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.96227 ± 0.0469955 (W 0.00970995) | 5.02631 ± 0.0430055 (W 0.00244088) | 11.2341 ± 0.010632 (W 0.0125992) | · | 🔵 colmat 2.26× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.234283 ± 0.00445477 (W 0.00118281) | 0.235992 ± 0.00212539 (W 0.00152927) | 0.481845 ± 0.00410342 (W 0.00149055) | · | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.193514 ± 0.000312143 (W 0.001307) | 0.195813 ± 0.00130329 (W 0.00149417) | 0.442686 ± 0.00145015 (W 0.00266915) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.183995 ± 0.000414041 (W 0.000956624) | 0.185224 ± 0.000593953 (W 0.00168208) | 0.454146 ± 0.000616117 (W 0.00266446) | · | 🔵 colmat 2.47× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.205264 ± 0.000545124 (W 0.0011271) | 0.206724 ± 0.00996631 (W 0.00135869) | 0.535803 ± 0.000261534 (W 0.00217174) | · | 🔵 colmat 2.61× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 1.1547e-05 (W 2.72433e-05) | 0.00053 ± 1.52753e-05 (W 3.89872e-05) | 0.00116 ± 1.73205e-05 (W 3.84708e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.97 of the difference) | 🔵 colmat 2.04× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00307 ± 1.73205e-05 (W 3.16575e-05) | 0.00305 ± 3.82143e-05 (W 3.26986e-05) | 0.007439 ± 2.66521e-05 (W 0.000116354) | · | 🔵 colmat 2.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00989 ± 9.39521e-05 (W 2.34137e-05) | 0.00983 ± 0.000104213 (W 1.85796e-05) | 0.023958 ± 0.000425508 (W 0.000213565) | · | 🔵 colmat 2.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024529 ± 8.14453e-05 (W 0.000734605) | 0.024339 ± 8.10987e-05 (W 0.000227946) | 0.055068 ± 0.000621426 (W 0.000960649) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077648 ± 0.000245256 (W 0.000100709) | 0.077707 ± 0.000335197 (W 0.000175229) | 0.181074 ± 0.0021102 (W 0.00144704) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186184 ± 0.000675966 (W 0.00104479) | 0.186234 ± 0.000282135 (W 0.00122162) | 0.430986 ± 0.0010963 (W 0.00252421) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.6189 ± 0.00928411 (W 0.00171873) | 0.616861 ± 0.00797411 (W 0.00147894) | 1.42904 ± 0.00526236 (W 0.00674719) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.4603 ± 0.000723809 (W 0.00184157) | 1.46225 ± 0.00330128 (W 0.00163748) | 3.37369 ± 0.00508056 (W 0.00545891) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.01707 ± 0.0219286 (W 0.00198813) | 4.98197 ± 0.0260707 (W 0.00216447) | 11.261 ± 0.0130393 (W 0.0138105) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.334729 ± 0.000111879 (W 0.0015713) | 0.335589 ± 0.000214166 (W 0.00290283) | 0.509233 ± 0.0131104 (W 0.00259798) | · | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.216453 ± 0.00374962 (W 0.00165644) | 0.217653 ± 0.00108886 (W 0.000414314) | 1.05121 ± 0.00280094 (W 0.00601437) | · | 🔵 colmat 4.86× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.207174 ± 0.000680493 (W 0.00142409) | 0.206173 ± 0.000661226 (W 0.000995781) | 0.537323 ± 0.00294442 (W 0.00157637) | · | 🔵 colmat 2.59× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.189774 ± 0.00324019 (W 0.00104947) | 0.184244 ± 0.000729662 (W 0.00115476) | 0.454875 ± 0.00213269 (W 0.00254689) | · | 🔵 colmat 2.40× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00164 ± 1e-05 (W 2.50998e-05) | 0.00162 ± 1e-05 (W 3.53553e-05) | 0.0037 ± 5.7735e-06 (W 5.50926e-05) | · | 🔵 colmat 2.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012219 ± 2.0664e-05 (W 2.54224e-05) | 0.012169 ± 2.00083e-05 (W 5.37336e-05) | 0.027338 ± 0.000279887 (W 0.000805885) | · | 🔵 colmat 2.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038699 ± 0.000128741 (W 4.02765e-05) | 0.038639 ± 9.50438e-06 (W 4.84768e-05) | 0.089638 ± 0.000191134 (W 0.00124226) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091107 ± 0.00017673 (W 0.000810422) | 0.090977 ± 0.000194679 (W 6.89202e-05) | 0.213763 ± 0.000754553 (W 0.00394632) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.305721 ± 0.000290466 (W 0.00101678) | 0.305881 ± 0.00141679 (W 0.00160358) | 0.709738 ± 0.00511953 (W 0.00876423) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.728887 ± 0.00222767 (W 0.00127919) | 0.730417 ± 0.000567215 (W 0.00150684) | 1.68492 ± 0.0152211 (W 0.0114605) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.43267 ± 0.00335229 (W 0.0116698) | 2.43389 ± 0.00427949 (W 0.00169291) | 5.63511 ± 0.0100951 (W 0.0308328) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.74071 ± 0.00788478 (W 0.0210357) | 5.73455 ± 0.00785635 (W 0.00256638) | 13.3282 ± 0.0656106 (W 0.0396513) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.5357 ± 0.0150977 (W 0.00841118) | 19.5614 ± 0.0162415 (W 0.0186244) | 44.9641 ± 0.0352805 (W 0.0651094) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.760976 ± 0.00112545 (W 0.00253234) | 0.762935 ± 0.00120652 (W 0.00192963) | 1.75182 ± 0.00347458 (W 0.00592103) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.807444 ± 0.00285353 (W 0.00146537) | 0.800545 ± 0.0024028 (W 0.00217903) | 1.94881 ± 0.00323007 (W 0.00628303) | · | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.769046 ± 0.000640859 (W 0.00108904) | 0.769055 ± 0.000805897 (W 0.00117945) | 1.72744 ± 0.00127017 (W 0.00894066) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.767736 ± 0.00207933 (W 0.00116055) | 0.757036 ± 0.00262897 (W 0.00150353) | 1.89251 ± 0.00361286 (W 0.00395672) | · | 🔵 colmat 2.47× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00164 ± 5.7735e-06 (W 3.37224e-05) | 0.0016 ± 5.7735e-06 (W 3.71484e-05) | 0.0037 ± 9.50438e-06 (W 5.54635e-05) | · | 🔵 colmat 2.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012339 ± 0.000123843 (W 3.50043e-05) | 0.0122 ± 1e-05 (W 4.86755e-05) | 0.027249 ± 0.000316939 (W 0.000871015) | · | 🔵 colmat 2.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038749 ± 2.64575e-05 (W 3.38851e-05) | 0.038718 ± 6.97878e-05 (W 6.09442e-05) | 0.090837 ± 0.000871528 (W 0.00112404) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091017 ± 0.000283784 (W 8.5557e-05) | 0.090887 ± 9.50438e-05 (W 8.16701e-05) | 0.211474 ± 0.00298273 (W 0.00446577) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.30568 ± 0.000760454 (W 0.00118377) | 0.304581 ± 0.00091657 (W 0.00122018) | 0.715827 ± 0.00479347 (W 0.010329) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.728767 ± 0.000502925 (W 0.00100725) | 0.732707 ± 0.00171027 (W 0.00108099) | 1.68721 ± 0.00611823 (W 0.00433638) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.4333 ± 0.00433765 (W 0.00338451) | 2.43419 ± 0.0021846 (W 0.00422875) | 5.62625 ± 0.0171568 (W 0.0139369) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.73645 ± 0.00747447 (W 0.00185746) | 5.73053 ± 0.0157103 (W 0.00937299) | 13.5356 ± 0.100774 (W 0.0211653) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.5489 ± 0.013798 (W 0.0096153) | 19.5551 ± 0.0194502 (W 0.01438) | 44.9754 ± 0.0405309 (W 0.0535881) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.794705 ± 0.00166318 (W 0.00238955) | 0.797174 ± 0.00116277 (W 0.00189375) | 1.7498 ± 0.00307 (W 0.00765458) | · | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.801844 ± 0.00362765 (W 0.0010162) | 0.801844 ± 0.00298907 (W 0.00166082) | 1.9521 ± 0.00925397 (W 0.0117638) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.762446 ± 0.00564832 (W 0.00137846) | 0.763106 ± 0.00242217 (W 0.00146073) | 1.88779 ± 0.00251796 (W 0.00857778) | · | 🔵 colmat 2.48× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.770436 ± 0.00136085 (W 0.00159197) | 0.768975 ± 0.00109744 (W 0.00129803) | 1.72485 ± 0.00102192 (W 0.00809781) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-mkl-1t --job-id 4607 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T163712Z-p281.5-before-colmat-kernels-mkl-1t/`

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
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2955892 kHz, mean 2978146.985 kHz, median 2978456.0 kHz; max 44 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1395 sample(s))
</details>

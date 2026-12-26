# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-25T23:08:10.780252Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.72%, worst 68.73% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 93 of 1128 engine cells exceed 5% and carry `!`; median within-process relative SD 0.37%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 7.57188e-05 (W 0.000118954) | 0.00223 ± 4.93288e-05 (W 0.000109225) | 0.00352 ± 7.63763e-05 (W 0.000126954) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00252 ± 9.16515e-05 (W 5.09823e-05) | 0.011419 ± 0.000500866 (W 0.000475986) | 0.009549 ± 0.000105357 (W 9.20071e-05) | 🔵 colmat 4.53× faster than `faer` | 🔵 colmat 3.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00592 ± 1.73205e-05 (W 2.61381e-05) | 0.038259 ± 0.000533664 (W 0.00722829) | 0.01451 ± 0.000109668 (W 2.51853e-05) | 🔵 colmat 6.46× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013749 ± 7.49689e-05 (W 7.98455e-05) | 0.041539 ± 0.00702175 (W 0.00536771) | 0.037869 ± 0.000198578 (W 0.00014257) | 🔵 colmat 3.02× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041809 ± 6.60328e-05 (W 0.000131629) | 0.077437 ± 0.00164868 (W 0.00252033) | 0.091657 ± 0.000240901 (W 0.000143631) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.098417 ± 0.000140571 (W 0.000172685) | 0.125577 ± 0.008744 (W 0.0100139) | 0.231922 ± 0.00116578 (W 0.00101909) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32011 ± 0.00186776 (W 0.00126741) | 0.32774 ± 0.00182278 (W 0.00418493) | 0.670758 ± 0.00284721 (W 0.00164603) | · | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.784235 ± 0.0013929 (W 0.00321159) | 0.784675 ± 0.00249113 (W 0.00329955) | 2.22073 ± 0.154409 (W 0.00482608) | · | 🔵 colmat 2.83× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.5976 ± 0.00675843 (W 0.00916857) | 2.59902 ± 0.00359676 (W 0.00710375) | 5.16301 ± 0.0235712 (W 0.0169573) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133795 ± 0.000391038 (W 0.000478086) | 0.186304 ± 0.00051643 (W 0.00113876) | 0.254732 ± 0.000692989 (W 0.00166791) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.148085 ± 0.00175439 (W 0.013724) | 0.207683 ± 0.000635793 (W 0.0186723) | 0.33597 ± 0.000818126 (W 0.00127722) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.096977 ± 0.000500899 (W 0.000206277) | 0.121666 ± 0.000439811 (W 0.001367) | 0.262482 ± 0.000221081 (W 0.00106452) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.107776 ± 0.00147184 (W 0.00111106) | 0.118706 ± 0.000764441 (W 0.00126859) | 0.227703 ± 0.000798799 (W 0.0014759) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00091 ± 9.16515e-05 (W 7.44983e-05) | 0.00222 ± 4.93288e-05 (W 8.70057e-05) | 0.0035 ± 3.78594e-05 (W 5.93296e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 3.85× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00246 ± 8.7178e-05 (W 6.84105e-05) | 0.010479 ± 0.000609289 (W 0.000623581) | 0.00937 ± 0.00014 (W 5.4647e-05) | 🔵 colmat 4.26× faster than `faer` | 🔵 colmat 3.81× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00584 ± 5.2915e-05 (W 4.75521e-05) | 0.038209 ± 0.00130273 (W 0.00713846) | 0.014669 ± 7.02377e-05 (W 0.000129912) | 🔵 colmat 6.54× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013689 ± 5.2915e-05 (W 5.38266e-05) | 0.033729 ± 0.0107401 (W 0.0135728) | 0.036868 ± 0.000202156 (W 0.000270219) | · | 🔵 colmat 2.69× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041728 ± 0.000394728 (W 6.2219e-05) | 0.077898 ± 0.00157991 (W 0.00166557) | 0.091327 ± 0.000555698 (W 6.02495e-05) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.097477 ± 0.000526245 (W 0.000175642) | 0.139526 ± 0.0162999 (W 0.013979) | 0.231683 ± 0.000733996 (W 0.00120065) | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32164 ± 0.000818719 (W 0.00125945) | 0.3279 ± 0.0023783 (W 0.00352613) | 0.671419 ± 0.000465009 (W 0.00238343) | · | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.782835 ± 0.00132648 (W 0.00271316) | 0.783346 ± 0.000566892 (W 0.00171952) | 2.2702 ± 0.0201671 (W 0.00353887) | · | 🔵 colmat 2.90× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.60124 ± 0.00660371 (W 0.00700606) | 2.59619 ± 0.00932352 (W 0.00466126) | 5.1369 ± 0.0140123 (W 0.0105193) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095507 ± 0.000132288 (W 0.000295838) | 0.406338 ± 0.00447887 (W 0.00777172) | 0.401297 ± 0.00108983 (W 0.00156792) | 🔵 colmat 4.25× faster than `faer` | 🔵 colmat 4.20× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.146545 ± 0.0104314 (W 0.00245215) | 0.184074 ± 0.0012995 (W 0.00133926) | 0.339759 ± 0.00106013 (W 0.000828321) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.107406 ± 0.00122462 (W 0.000422966) | 0.119066 ± 0.000420845 (W 0.00112929) | 0.227463 ± 0.00237367 (W 0.00106688) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096887 ± 0.000961267 (W 0.000292438) | 0.121186 ± 0.00126527 (W 0.00131557) | 0.262502 ± 0.000645058 (W 0.00104376) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00148 ± 1.73205e-05 (W 3.40764e-05) | 0.00327 ± 1.52753e-05 (W 3.39116e-05) | 0.00901 ± 5.83981e-05 (W 5.40666e-05) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 6.09× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00694 ± 4.3589e-05 (W 5.81575e-05) | 0.020229 ± 0.00102418 (W 0.00121807) | 0.023729 ± 0.000436681 (W 0.000315157) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02059 ± 9.66454e-05 (W 3.06969e-05) | 0.041379 ± 0.00186301 (W 0.00197533) | 0.065748 ± 0.000970069 (W 0.00109088) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047028 ± 0.000407717 (W 6.02437e-05) | 0.065958 ± 0.000826136 (W 0.00234422) | 0.156895 ± 0.000372424 (W 0.00198292) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.155765 ± 0.000950386 (W 0.000271477) | 0.159645 ± 0.000347707 (W 0.00114288) | 0.500504 ± 0.000744554 (W 0.00589898) | · | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.371068 ± 0.000264456 (W 0.00140699) | 0.383647 ± 0.00135436 (W 0.00163247) | 1.23659 ± 0.00176012 (W 0.00321687) | · | 🔵 colmat 3.33× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23758 ± 0.00318456 (W 0.00187161) | 1.23715 ± 0.00215068 (W 0.00194318) | 3.84367 ± 0.00208423 (W 0.00898963) | · | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.92055 ± 0.00260979 (W 0.00518361) | 2.91406 ± 0.01007 (W 0.00379272) | 9.15432 ± 0.00876922 (W 0.00993241) | · | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.99338 ± 0.0584567 (W 0.0110987) | 10.0034 ± 0.0172537 (W 0.0075793) | 30.7039 ± 0.0199701 (W 0.0273642) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.390967 ± 0.00423152 (W 0.00154172) | 0.559652 ± 0.00151858 (W 0.00158788) | 1.238 ± 0.00401947 (W 0.00575447) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.410287 ± 0.00137746 (W 0.00261771) | 0.489264 ± 0.00140362 (W 0.00159667) | 1.35932 ± 0.00678963 (W 0.00279973) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.377289 ± 0.00200001 (W 0.0014302) | 0.411557 ± 0.00457749 (W 0.00418979) | 1.36582 ± 0.00138789 (W 0.00270805) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 3.62× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.384098 ± 0.00202436 (W 0.00167879) | 0.398697 ± 0.000862427 (W 0.00121331) | 1.2727 ± 0.00306174 (W 0.0057049) | · | 🔵 colmat 3.31× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00151 ± 2.64575e-05 (W 2.88097e-05) | 0.00326 ± 5.7735e-06 (W 2.49038e-05) | 0.008969 ± 6.05007e-05 (W 5.06093e-05) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 5.94× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006829 ± 2.94449e-05 (W 2.30911e-05) | 0.019699 ± 0.0010951 (W 0.00113943) | 0.023869 ± 0.000441392 (W 0.000385102) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 3.50× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020569 ± 2.64575e-05 (W 4.34546e-05) | 0.040778 ± 0.00159001 (W 0.00247382) | 0.065748 ± 0.000716454 (W 0.00138468) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 3.20× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047468 ± 0.000140475 (W 4.83249e-05) | 0.061578 ± 0.000695414 (W 0.00434111) | 0.154326 ± 0.000821243 (W 0.00199737) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.156765 ± 0.000446356 (W 0.000537708) | 0.159535 ± 0.00104644 (W 0.00135767) | 0.497175 ± 0.00156756 (W 0.0014811) | · | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.372648 ± 0.00541414 (W 0.0013323) | 0.383688 ± 0.00099985 (W 0.00142329) | 1.20082 ± 0.0102106 (W 0.00253768) | · | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23917 ± 0.00287491 (W 0.00165703) | 1.23283 ± 0.00259192 (W 0.00281626) | 3.83727 ± 0.00573664 (W 0.0106496) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.92268 ± 0.00321245 (W 0.00320113) | 2.91779 ± 0.00409209 (W 0.00526499) | 9.08454 ± 0.00740603 (W 0.0124301) | · | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.94858 ± 0.0345321 (W 0.00787953) | 9.98029 ± 0.0115209 (W 0.0100473) | 30.6961 ± 0.0197989 (W 0.0266349) | · | 🔵 colmat 3.09× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345669 ± 0.00207162 (W 0.0015764) | 0.984629 ± 0.00360289 (W 0.0033036) | 12.455 ± 0.029697 (W 0.022357) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 36.03× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.409968 ± 0.00183367 (W 0.00175982) | 0.463825 ± 0.000601304 (W 0.00308324) | 1.35584 ± 0.00184416 (W 0.00295625) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.381908 ± 0.00281589 (W 0.00147534) | 0.396977 ± 0.000313508 (W 0.00112029) | 1.22325 ± 0.000555761 (W 0.00386472) | · | 🔵 colmat 3.20× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376778 ± 0.000695601 (W 0.00120247) | 0.410317 ± 0.00120379 (W 0.00563528) | 1.3612 ± 0.00319881 (W 0.0045206) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 3.61× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 5.7735e-06 (W 2.96648e-05) | 0.00175 ± 0 (W 0.000151981) | 0.00236 ± 9.81495e-05 (W 0.000102859) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 3.75× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00185 ± 5.7735e-05 (W 0.000115239) | 0.00552 ± 0.000227156 (W 0.00112693) | 0.00554 ± 0.000138337 (W 8.4322e-05) | 🔵 colmat 2.98× faster than `faer` | 🔵 colmat 2.99× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00333 ± 0.000161967 (W 0.000141047) | 0.019419 ± 0.000396001 (W 0.000534251) | 0.01045 ± 9.84886e-05 (W 0.000137289) | 🔵 colmat 5.83× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006629 ± 2.66521e-05 (W 3.7659e-05) | 0.045229 ± 0.00518562 (W 0.00516901) | 0.024079 ± 0.000390547 (W 0.000354086) | 🔵 colmat 6.82× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020929 ± 3.40637e-05 (W 5.04807e-05) | 0.072147 ± 0.00073906 (W 0.0246693) | 0.066988 ± 0.000858068 (W 0.000944664) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 3.20× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.050789 ± 0.000170098 (W 0.000166944) | 0.113417 ± 0.00769139 (W 0.0187505) | 0.169744 ± 0.000656041 (W 0.00155522) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158225 ± 0.000396274 (W 0.000286845) | 0.231303 ± 0.00282742 (W 0.00485528) | 0.497724 ± 0.00352506 (W 0.00345869) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.372378 ± 0.00720972 (W 0.00176972) | 0.446766 ± 0.0109167 (W 0.0163429) | 1.21762 ± 0.000969371 (W 0.00304637) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.29557 ± 0.00321217 (W 0.0101797) | 1.2964 ± 0.00526757 (W 0.00495331) | 3.83587 ± 0.00596378 (W 0.0101512) | · | 🔵 colmat 2.96× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063558 ± 0.000217792 (W 0.000318229) | 0.177875 ± 0.000821239 (W 0.00074581) | 0.177574 ± 0.000807026 (W 0.0008951) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.049518 ± 0.000196299 (W 0.000213818) | 0.084927 ± 0.000595769 (W 0.000946483) | 0.156086 ± 0.00145173 (W 0.000743365) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.046808 ± 0.000668429 (W 0.000143353) | 0.060818 ± 6.1101e-05 (W 0.000369148) | 0.244812 ± 0.000339112 (W 0.00138276) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 5.23× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.054179 ± 0.000327735 (W 0.000247427) | 0.064948 ± 0.000652865 (W 0.000933874) | 0.172234 ± 0.00107497 (W 0.00112289) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.52753e-05 (W 2.65932e-05) | 0.00174 ± 7e-05 (W 0.000137714) | 0.00232 ± 7.93725e-05 (W 6.65582e-05) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 3.80× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00178 ± 0.000100664 (W 6.67473e-05) | 0.00572 ± 0.00026839 (W 0.000642168) | 0.00553 ± 8.5049e-05 (W 0.000105429) | 🔵 colmat 3.21× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0032 ± 8.0829e-05 (W 3.999e-05) | 0.01929 ± 0.000272287 (W 0.00048646) | 0.01054 ± 0.000106927 (W 0.000123082) | 🔵 colmat 6.03× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00663 ± 3.751e-05 (W 4.85819e-05) | 0.044439 ± 0.00484143 (W 0.00501726) | 0.023579 ± 0.000217141 (W 0.000338372) | 🔵 colmat 6.70× faster than `faer` | 🔵 colmat 3.56× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020909 ± 1.95021e-05 (W 3.43103e-05) | 0.072128 ± 0.0244875 (W 0.0222198) | 0.066328 ± 0.000109697 (W 0.000945113) | 🔵 colmat 3.45× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 3.17× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050408 ± 5.03322e-05 (W 0.000244099) | 0.117177 ± 0.00587656 (W 0.0171542) | 0.171355 ± 0.00247741 (W 0.00195687) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 3.40× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158435 ± 0.00018735 (W 0.000748752) | 0.229473 ± 0.00177782 (W 0.00784196) | 0.496085 ± 0.00344582 (W 0.00374013) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.371609 ± 0.00229128 (W 0.00108057) | 0.430656 ± 0.0196159 (W 0.0208714) | 1.2099 ± 0.0141808 (W 0.00392978) | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 3.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29016 ± 0.00148462 (W 0.00514058) | 1.29268 ± 0.00435789 (W 0.00525948) | 3.83355 ± 0.000906556 (W 0.00708468) | · | 🔵 colmat 2.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084808 ± 0.000446576 (W 0.000102085) | 0.241272 ± 0.00223578 (W 0.0062149) | 0.515673 ± 0.00183485 (W 0.00165611) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 6.08× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.057608 ± 0.00012 (W 0.000300633) | 0.066958 ± 0.000161658 (W 0.000910469) | 0.358548 ± 0.00448667 (W 0.00444153) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 6.22× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.052158 ± 0.000140119 (W 0.000168434) | 0.065958 ± 0.000848076 (W 0.00144817) | 0.178014 ± 0.0043152 (W 0.00149178) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.41× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.046589 ± 0.000121985 (W 6.77813e-05) | 0.061128 ± 0.000185562 (W 0.000879488) | 0.245452 ± 0.00119071 (W 0.00116909) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 5.27× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 1.52753e-05 (W 7.05691e-05) | 0.002809 ± 6.22923e-05 (W 6.72027e-05) | 0.00365 ± 6.15386e-05 (W 0.00012239) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 3.20× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00385 ± 7.23418e-05 (W 7.36206e-05) | 0.013999 ± 0.000409976 (W 0.000605048) | 0.01282 ± 0.000106927 (W 0.000160248) | 🔵 colmat 3.64× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01065 ± 3.21455e-05 (W 5.56983e-05) | 0.044059 ± 0.00011537 (W 0.000888553) | 0.034139 ± 0.000380395 (W 0.000556943) | 🔵 colmat 4.14× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02473 ± 3.15753e-05 (W 2.32444e-05) | 0.048128 ± 0.00856665 (W 0.00693806) | 0.085297 ± 0.000485833 (W 0.00127577) | 🔵 colmat 1.95× faster than `faer` (marginal: spread 0.73 of the difference) | 🔵 colmat 3.45× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077328 ± 8.31084e-05 (W 8.65407e-05) | 0.110247 ± 0.00177648 (W 0.00260681) | 0.253232 ± 0.00297741 (W 0.00305025) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.182804 ± 0.000567051 (W 0.000669385) | 0.211914 ± 0.00592415 (W 0.00637078) | 0.597501 ± 0.00459252 (W 0.0032488) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.616101 ± 0.00122782 (W 0.00201848) | 0.61626 ± 0.000981648 (W 0.00183796) | 1.92273 ± 0.0112438 (W 0.0119094) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.48111 ± 0.00255319 (W 0.00250296) | 1.47796 ± 0.000627686 (W 0.00452633) | 4.75755 ± 0.0252776 (W 0.00786086) | · | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.95244 ± 0.00634211 (W 0.00574628) | 4.94214 ± 0.00474749 (W 0.00670921) | 15.1756 ± 0.00519708 (W 0.0267213) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209213 ± 0.000811283 (W 0.00103334) | 0.282791 ± 0.000466083 (W 0.00108044) | 0.605001 ± 0.00362953 (W 0.00321948) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.210443 ± 0.000518623 (W 0.00169538) | 0.261162 ± 0.000859442 (W 0.00719632) | 0.689878 ± 0.0013927 (W 0.0017715) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.193924 ± 0.00133989 (W 0.00100911) | 0.216634 ± 0.000331376 (W 0.00153349) | 0.682588 ± 0.00187413 (W 0.00223949) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196204 ± 0.000900019 (W 0.000856345) | 0.204484 ± 0.000983936 (W 0.00211954) | 0.611221 ± 0.0144919 (W 0.00552903) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 2.3094e-05 (W 2.62145e-05) | 0.00278 ± 7.54983e-05 (W 0.000112561) | 0.00367 ± 6e-05 (W 0.000141461) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003919 ± 7.07602e-05 (W 7.4674e-05) | 0.01404 ± 0.000275015 (W 0.000436497) | 0.01274 ± 3.5171e-05 (W 0.000155452) | 🔵 colmat 3.58× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0107 ± 4.53909e-05 (W 5.67204e-05) | 0.044018 ± 0.000567765 (W 0.000438971) | 0.033979 ± 0.000289885 (W 0.000366702) | 🔵 colmat 4.11× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024759 ± 0.00012779 (W 6e-05) | 0.054778 ± 0.00705595 (W 0.00671839) | 0.085407 ± 0.000586032 (W 0.00153312) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 3.45× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077438 ± 0.000145946 (W 0.000149924) | 0.108826 ± 0.000383967 (W 0.00208638) | 0.249122 ± 0.0032164 (W 0.00315837) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.183524 ± 0.000273716 (W 0.000974919) | 0.210974 ± 0.000644461 (W 0.00282894) | 0.598011 ± 0.00520898 (W 0.00188266) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.61704 ± 0.00160396 (W 0.00217741) | 0.61718 ± 0.000203422 (W 0.00231947) | 1.92448 ± 0.00354308 (W 0.0106729) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.47995 ± 0.00180635 (W 0.00402109) | 1.47786 ± 0.00132066 (W 0.00255947) | 4.65815 ± 0.00755943 (W 0.0126462) | · | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.94556 ± 0.00233828 (W 0.00763345) | 4.94174 ± 0.00843741 (W 0.00494074) | 15.1608 ± 0.0174741 (W 0.0254615) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202693 ± 0.00039792 (W 0.00149495) | 0.517073 ± 0.00216185 (W 0.00489839) | 0.96732 ± 0.00110072 (W 0.00412668) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 4.77× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.207214 ± 0.000959651 (W 0.000970869) | 0.232863 ± 0.000581315 (W 0.00311153) | 0.675418 ± 0.000624644 (W 0.00136703) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.197814 ± 0.00180665 (W 0.000937747) | 0.203964 ± 0.000731615 (W 0.00113584) | 0.60985 ± 0.0137704 (W 0.00510506) | · | 🔵 colmat 3.08× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194334 ± 0.00175392 (W 0.000771252) | 0.218483 ± 0.00181147 (W 0.00103355) | 0.681619 ± 0.00217719 (W 0.00310451) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.174045 ± 0.00205687 (W 0.000823078) | 0.596901 ± 0.00368947 (W 0.00690044) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.182944 ± 0.00057887 (W 0.000948119) | 0.275351 ± 0.00257044 (W 0.0018303) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.73083 ± 0.0123153 (W 0.00559462) | 22.2346 ± 0.187469 (W 0.0690113) | - | 🔵 colmat 8.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.43121 ± 0.0235601 (W 0.0247947) | 7.95246 ± 0.00896814 (W 0.0275833) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.64512 ± 0.00283317 (W 0.00525006) | 37.1089 ± 0.757546 (W 8.36363) | - | 🔵 colmat 22.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.85862 ± 0.00486985 (W 0.172869) | 8.20298 ± 0.0839337 (W 0.217415) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.076447 ± 0.001236 (W 0.00119951) | 0.65658 ± 0.257655 (W 0.24536) | - | 🔵 colmat 8.59× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.130226 ± 0.000181475 (W 0.000218861) | 0.242252 ± 0.00572334 (W 0.00972233) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.321239 ± 0.00224674 (W 0.00180765) | 0.783335 ± 0.00104957 (W 0.00280107) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.335689 ± 0.0130758 (W 0.0060215) | 0.545953 ± 0.000522089 (W 0.00815256) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 8.61154 ± 0.0544368 (W 0.100506) | 32.0159 ± 0.217743 (W 0.044873) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.58442 ± 0.0417006 (W 0.164951) | 16.0129 ± 1.30107 (W 1.22838) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.24584 ± 0.0161242 (W 0.0072041) | 10.4601 ± 0.0140651 (W 0.0136831) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.862 ± 0.0272107 (W 0.143273) | 26.715 ± 0.156727 (W 0.225771) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.226613 ± 0.000385876 (W 0.000902702) | 0.504424 ± 0.00146073 (W 0.00197707) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.356289 ± 0.003057 (W 0.00144687) | 0.837373 ± 0.00692116 (W 0.00182863) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.368069 ± 0.00101788 (W 0.00173399) | 2.02418 ± 0.0357625 (W 0.0717553) | - | 🔵 colmat 5.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.4632 ± 0.0205496 (W 0.0151708) | 48.6088 ± 0.168269 (W 0.20866) | - | 🔵 colmat 7.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.44232 ± 0.18887 (W 0.0214106) | 5.624 ± 0.0499688 (W 0.0199139) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.386658 ± 0.00163882 (W 0.00442177) | 0.438816 ± 0.00172659 (W 0.00434282) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.443736 ± 0.001105 (W 0.00185585) | 2.07 ± 0.0285257 (W 0.0721792) | - | 🔵 colmat 4.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.64615 ± 0.000610109 (W 0.00368563) | 0.895562 ± 0.0151225 (W 0.0224394) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.8652 ± 0.235269 (W 0.0832612) | 52.2594 ± 0.376807 (W 0.277643) | - | 🔵 colmat 4.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 14.4294 ± 0.0112673 (W 0.0666303) | 20.3342 ± 1.99122 (W 0.0413196) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.69002 ± 0.109549 (W 0.0223906) | 5.82467 ± 0.107845 (W 0.0148657) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 5.66806 ± 0.00335009 (W 0.0455308) | 8.76663 ± 0.17337 (W 0.0105595) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.400517 ± 0.00372988 (W 0.00211638) | 0.452246 ± 0.00128811 (W 0.00271615) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.210603 ± 0.00573805 (W 0.00133769) | 0.34014 ± 0.0100216 (W 0.00249621) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.558302 ± 0.00373328 (W 0.00431159) | 0.988429 ± 0.00464814 (W 0.00335263) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.567903 ± 0.0069441 (W 0.00244843) | 0.993018 ± 0.00604378 (W 0.00413309) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.4309 ± 0.0203846 (W 0.0176514) | 19.6352 ± 0.0368251 (W 0.0350068) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.473 ± 0.0123024 (W 0.0346112) | 19.6337 ± 0.0455082 (W 0.0367782) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.40742 ± 0.0301933 (W 0.00844124) | 15.5652 ± 0.0525359 (W 0.0200625) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 9.38349 ± 0.0146385 (W 0.0106908) | 15.5738 ± 0.000372862 (W 0.01373) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.512113 ± 0.00344958 (W 0.00194757) | 0.94601 ± 0.00634109 (W 0.00280138) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.514884 ± 0.00108167 (W 0.00219481) | 0.94955 ± 0.00707971 (W 0.00861636) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.825324 ± 0.00136841 (W 0.00414711) | 1.35876 ± 0.00274674 (W 0.00318656) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.830864 ± 0.00108014 (W 0.00325283) | 1.37134 ± 0.00640427 (W 0.0107422) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 19.266 ± 0.035483 (W 0.0309997) | 25.4164 ± 0.0408846 (W 0.0371071) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 19.3658 ± 0.0265498 (W 0.0331732) | 25.5083 ± 0.020671 (W 0.0472598) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.2196 ± 0.0107921 (W 0.0313141) | 21.4877 ± 0.0593799 (W 0.0359042) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.2591 ± 0.010217 (W 0.0163568) | 21.5621 ± 0.04005 (W 0.0322952) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.774575 ± 0.00340422 (W 0.00276463) | 1.32257 ± 0.00188447 (W 0.00263879) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.779296 ± 0.00227018 (W 0.0029543) | 1.33154 ± 0.00399575 (W 0.005595) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.081098 ± 0.00112256 (W 0.00187846) | 0.075598 ± 0.000509346 (W 0.00125989) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.082508 ± 0.000592816 (W 0.00188622) | 0.074988 ± 0.000355008 (W 0.00071319) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.76798 ± 0.0077332 (W 0.0312385) | 3.73233 ± 0.0989709 (W 0.0916315) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.79728 ± 0.0386454 (W 0.0427941) | 3.78654 ± 0.100414 (W 0.118453) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.110596 ± 0.000744272 (W 0.000491095) | 0.212414 ± 0.000634374 (W 0.00160459) | 0.160925 ± 0.000736139 (W 0.00101584) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128805 ± 0.000653743 (W 0.000754637) | 0.228013 ± 0.00112174 (W 0.0019372) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.01215 ± 0.00347729 (W 0.00304606) | 3.66135 ± 0.00455027 (W 0.0079011) | 7.08627 ± 0.00692514 (W 0.00688066) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.20679 ± 0.0078161 (W 0.0106203) | 3.8964 ± 0.00432228 (W 0.0113633) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.53703 ± 0.00407988 (W 0.00935817) | 2.86509 ± 0.0329508 (W 0.198467) | 2.88931 ± 0.00419952 (W 0.00508249) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.76466 ± 0.00869286 (W 0.0110153) | 2.56016 ± 0.130921 (W 0.128687) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.058258 ± 0.000149778 (W 0.00027198) | 0.083797 ± 0.000924536 (W 0.00859242) | 0.137135 ± 0.00134465 (W 0.00223074) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.071678 ± 0.000457832 (W 0.000242238) | 0.098127 ± 0.00630409 (W 0.0115326) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.259172 ± 0.00922341 (W 0.00182955) | 0.527653 ± 0.00438046 (W 0.00715609) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.275272 ± 0.000412368 (W 0.00614419) | 0.489085 ± 0.00760219 (W 0.00621182) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.74479 ± 0.141826 (W 0.115437) | 10.3597 ± 0.0205528 (W 0.0180318) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.26285 ± 0.0828249 (W 0.120286) | 9.83312 ± 0.0252638 (W 0.0238011) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.82558 ± 0.0450107 (W 0.0154284) | 22.6003 ± 0.0473364 (W 0.131892) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.65769 ± 0.0326157 (W 0.00910279) | 20.9872 ± 0.171918 (W 0.0235727) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.30259 ± 0.00200779 (W 0.00199932) | 0.720288 ± 0.00555645 (W 0.00265075) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.298871 ± 0.000815758 (W 0.00176009) | 0.691128 ± 0.0100393 (W 0.00158393) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.31984 ± 0.00119716 (W 0.00183039) | 0.527183 ± 0.00319741 (W 0.0044572) | 0.227913 ± 8.544e-05 (W 0.00122648) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 5.71858 ± 0.00755363 (W 0.00589016) | 8.23908 ± 0.0401553 (W 0.0130154) | 6.72792 ± 0.0328922 (W 0.0405687) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.92218 ± 0.00140182 (W 0.00523244) | 3.04602 ± 0.00981905 (W 0.00848218) | 6.91193 ± 0.0372355 (W 0.00733464) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.127506 ± 0.000369639 (W 0.000447962) | 0.156235 ± 0.000542433 (W 0.00101342) | 0.235303 ± 0.00160451 (W 0.00171171) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.403697 ± 0.00143628 (W 0.00304456) | 0.614551 ± 0.00277367 (W 0.00386382) | 0.436037 ± 0.00158853 (W 0.00273745) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.589482 ± 0.00403345 (W 0.00352371) | 0.826174 ± 0.0205162 (W 0.0253672) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 9.42284 ± 0.0138757 (W 0.014245) | 11.9157 ± 0.0465653 (W 0.0262669) | 15.229 ± 0.0723735 (W 0.0379438) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 12.8081 ± 0.0832529 (W 0.0234774) | 13.0402 ± 1.4922 (W 0.0348302) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.11642 ± 0.00721075 (W 0.00476153) | 3.2497 ± 0.00501874 (W 0.00609555) | 7.47429 ± 0.001825 (W 0.0124128) | · | 🔵 colmat 2.40× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 3.43968 ± 0.00480388 (W 0.00667521) | 3.61267 ± 0.0126313 (W 0.00453182) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.138595 ± 0.000540685 (W 0.000331332) | 0.169624 ± 0.000105311 (W 0.0014361) | 0.257461 ± 0.000891482 (W 0.00117872) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.152905 ± 0.00065595 (W 0.000618405) | 0.187865 ± 0.000516324 (W 0.00180847) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.510904 ± 0.00134329 (W 0.00238707) | 0.935051 ± 0.00221618 (W 0.00226897) | 0.532813 ± 0.00382063 (W 0.00280345) | 🔵 colmat 1.83× faster than `faer` | · |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.516634 ± 0.00411515 (W 0.00184469) | 0.93675 ± 0.00434337 (W 0.00392206) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 9.31498 ± 0.00787274 (W 0.0155291) | 15.6257 ± 0.0469822 (W 0.0254131) | 12.9948 ± 0.225336 (W 0.0297104) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.32565 ± 0.0159318 (W 0.0154943) | 15.5821 ± 0.0445495 (W 0.0168236) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.3423 ± 0.0030311 (W 0.017673) | 19.6586 ± 0.0392629 (W 0.0310985) | 61.7706 ± 2.59154 (W 0.0385093) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 4.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.3615 ± 0.0215292 (W 0.0152084) | 19.6669 ± 0.0329814 (W 0.0281203) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.560132 ± 0.00289998 (W 0.00218929) | 0.979219 ± 0.00325206 (W 0.00317665) | 1.38797 ± 0.0102799 (W 0.00419754) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.560473 ± 0.00205467 (W 0.00552989) | 0.978069 ± 0.005241 (W 0.00374282) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.782326 ± 0.00130251 (W 0.00295439) | 1.32486 ± 0.00438789 (W 0.00333193) | 1.13736 ± 0.00171922 (W 0.00285292) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.787405 ± 0.00141741 (W 0.0020552) | 1.33509 ± 0.00288344 (W 0.00570968) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.2355 ± 0.0295566 (W 0.0178673) | 21.4673 ± 0.0228136 (W 0.0132843) | 29.4107 ± 0.0287663 (W 0.0601675) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.3245 ± 0.0396738 (W 0.0330705) | 21.5524 ± 0.0262151 (W 0.0519513) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 19.1624 ± 0.0175612 (W 0.0291902) | 25.4729 ± 0.0582548 (W 0.046522) | 76.5994 ± 1.88816 (W 1.75803) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 4.00× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.3118 ± 0.0470835 (W 0.0273329) | 25.5428 ± 0.0668714 (W 0.0322675) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.832133 ± 0.00323461 (W 0.00306636) | 1.36693 ± 0.0107384 (W 0.00647417) | 2.05991 ± 0.0192424 (W 0.0182929) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.833224 ± 0.00206981 (W 0.00376828) | 1.37451 ± 0.00845023 (W 0.00585529) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.104127 ± 0.00174983 (W 0.000646042) | 0.096977 ± 0.00234386 (W 0.000556911) | 0.283591 ± 0.00133515 (W 0.00358236) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.102747 ± 0.00242481 (W 0.000838801) | 0.096937 ± 0.00161034 (W 0.000416137) | 0.204613 ± 0.000829452 (W 0.00142873) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.80 of the difference) | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.55614 ± 0.0231099 (W 0.0219918) | 4.43541 ± 0.00589434 (W 0.0120218) | 9.28916 ± 0.140303 (W 0.023509) | · | 🔵 colmat 2.04× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.571 ± 0.0185521 (W 0.0130203) | 4.44646 ± 0.0469485 (W 0.020586) | 8.51239 ± 0.0193324 (W 0.0102077) | · | 🔵 colmat 1.86× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.33639 ± 0.00218055 (W 0.00187867) | 0.895012 ± 0.0479851 (W 0.00867132) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.379978 ± 0.00131519 (W 0.00103952) | 0.486775 ± 0.00341018 (W 0.00127335) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.72691 ± 0.0249445 (W 0.025567) | 41.4396 ± 0.135294 (W 0.1123) | - | 🔵 colmat 4.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.9245 ± 0.0275994 (W 0.0406878) | 17.6496 ± 0.0548802 (W 0.0349725) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.65564 ± 0.00586588 (W 0.0150641) | 39.799 ± 8.54504 (W 8.54769) | - | 🔵 colmat 8.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 8.07071 ± 0.0799135 (W 0.0444716) | 12.5579 ± 0.393638 (W 0.911561) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.161155 ± 0.00107635 (W 0.000623041) | 1.17882 ± 0.0261643 (W 0.204261) | - | 🔵 colmat 7.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.240962 ± 0.00124781 (W 0.00215219) | 0.32508 ± 0.0215818 (W 0.0181223) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.537963 ± 0.000891718 (W 0.00239296) | 1.82378 ± 0.0469844 (W 0.0184428) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.589581 ± 0.00641087 (W 0.00210084) | 1.17481 ± 0.00562885 (W 0.00273298) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 20.0845 ± 0.0718053 (W 0.034639) | 56.239 ± 0.105687 (W 0.0664283) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.631 ± 0.0498969 (W 0.0359923) | 33.7112 ± 0.128203 (W 0.0311277) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 18.1188 ± 0.00134435 (W 0.023478) | 20.6672 ± 0.0698621 (W 0.0161325) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 23.4768 ± 0.260494 (W 0.0632788) | 48.8055 ± 2.93563 (W 0.14888) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.406258 ± 0.00318548 (W 0.00123734) | 1.07452 ± 0.00376068 (W 0.00166677) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.535293 ± 0.00329729 (W 0.00231578) | 1.60284 ± 0.0484518 (W 0.00564382) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.683149 ± 0.00114019 (W 0.00213901) | 2.35533 ± 0.00713102 (W 0.0373432) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 16.9062 ± 0.0322462 (W 0.0198525) | 80.4444 ± 0.623792 (W 0.378847) | - | 🔵 colmat 4.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 11.6607 ± 0.327649 (W 0.016037) | 12.1914 ± 0.204027 (W 0.0358892) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.536863 ± 0.0015504 (W 0.00350305) | 0.594801 ± 0.00290128 (W 0.00276363) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.905852 ± 0.000944722 (W 0.00255995) | 2.63533 ± 0.0277224 (W 0.0279249) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.36074 ± 0.00666765 (W 0.00332648) | 1.67914 ± 0.00538312 (W 0.0164176) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 31.5543 ± 0.195425 (W 0.0566502) | 94.9751 ± 0.82069 (W 0.537188) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 39.7407 ± 0.0236736 (W 0.0724826) | 50.9032 ± 0.14038 (W 0.0950579) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 12.6237 ± 0.26961 (W 0.0199356) | 13.1489 ± 0.0674043 (W 0.0263894) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 13.9083 ± 0.0818841 (W 0.0456486) | 15.8576 ± 0.099231 (W 0.043321) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.571042 ± 0.00301611 (W 0.00516526) | 0.639791 ± 0.00362403 (W 0.00396682) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.469275 ± 0.00141139 (W 0.00196981) | 0.558982 ± 0.00224653 (W 0.00298478) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.96444 ± 0.00361883 (W 0.00270847) | 1.45842 ± 0.011445 (W 0.00629233) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.96486 ± 0.00181322 (W 0.00240002) | 1.45981 ± 0.0149955 (W 0.00404089) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 28.6007 ± 0.0586794 (W 0.0809073) | 39.005 ± 2.58181 (W 0.0565481) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 28.6665 ± 0.0321033 (W 0.0762262) | 39.1509 ± 2.45404 (W 0.0342869) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 20.1313 ± 0.029226 (W 0.0394261) | 30.1108 ± 0.0572187 (W 0.0321114) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 20.1393 ± 0.0304958 (W 0.0256474) | 30.1461 ± 0.253049 (W 0.0239641) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.908892 ± 0.0035971 (W 0.00204858) | 1.39245 ± 0.00281538 (W 0.00552221) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.905502 ± 0.00554729 (W 0.00220715) | 1.39173 ± 0.00553244 (W 0.0030229) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.45034 ± 0.00292786 (W 0.00347835) | 2.07474 ± 0.00183674 (W 0.00340122) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.46767 ± 0.00498933 (W 0.00492693) | 2.09407 ± 0.00637855 (W 0.00631387) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 45.5157 ± 0.0576573 (W 0.0661936) | 55.8356 ± 0.0825796 (W 0.107532) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 45.7696 ± 0.00948224 (W 0.0420462) | 56.1734 ± 0.103196 (W 0.0482684) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 37.3849 ± 0.026961 (W 0.0295273) | 47.3457 ± 0.0891034 (W 0.0815328) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 37.554 ± 0.0430561 (W 0.0216233) | 47.6999 ± 0.097751 (W 0.0704147) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.4097 ± 0.0018812 (W 0.00377434) | 2.03915 ± 0.00240804 (W 0.00326209) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.41955 ± 0.00163959 (W 0.00531701) | 2.05169 ± 0.00306069 (W 0.00459174) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.244283 ± 0.000825914 (W 0.0017332) | 0.228003 ± 0.00754211 (W 0.0016673) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.243902 ± 0.00319189 (W 0.00211709) | 0.227933 ± 0.00649992 (W 0.00127905) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.5086 ± 0.0359824 (W 0.0254355) | 13.1598 ± 0.0807797 (W 0.0923996) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.4887 ± 0.0139875 (W 0.0185676) | 13.1819 ± 0.0792596 (W 0.0866066) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.275691 ± 0.000398406 (W 0.00113554) | 0.386678 ± 0.000404475 (W 0.00180267) | 0.605281 ± 0.00418046 (W 0.00196989) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31372 ± 0.00111159 (W 0.00143752) | 0.420997 ± 0.00196704 (W 0.0017764) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.24647 ± 0.018687 (W 0.0184717) | 8.12114 ± 0.0135519 (W 0.0101563) | 31.1925 ± 0.0183681 (W 0.0568988) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 4.99× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 6.77536 ± 0.00962623 (W 0.0187637) | 8.70567 ± 0.0275077 (W 0.0201709) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.56663 ± 0.0215296 (W 0.00842004) | 7.5092 ± 0.838252 (W 0.594598) | 12.9151 ± 0.0372378 (W 0.0184978) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.1864 ± 0.00819977 (W 0.0161964) | 8.53306 ± 0.955967 (W 0.584758) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.135466 ± 0.000340686 (W 0.000393802) | 0.160255 ± 0.0241169 (W 0.0281032) | 0.3258 ± 0.00161688 (W 0.00112702) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.164715 ± 0.000147986 (W 0.000204857) | 0.188094 ± 0.022685 (W 0.0286015) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.475105 ± 0.00181621 (W 0.00195998) | 1.10148 ± 0.00530665 (W 0.000675028) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.507505 ± 0.00127032 (W 0.00121943) | 1.09728 ± 0.0177379 (W 0.00267549) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.2025 ± 0.0144972 (W 0.0154009) | 20.8182 ± 0.0406319 (W 0.035948) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.9059 ± 0.0583551 (W 0.0228546) | 20.4629 ± 0.0322087 (W 0.0205069) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 21.3656 ± 0.0121847 (W 0.0236791) | 42.0249 ± 0.0808745 (W 0.0509295) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.3475 ± 0.0838479 (W 0.0309775) | 39.2525 ± 0.0389815 (W 0.0972194) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.441076 ± 0.0062205 (W 0.00162909) | 1.55252 ± 0.0228549 (W 0.00589912) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.455095 ± 0.00190526 (W 0.00219078) | 1.49917 ± 0.0093213 (W 0.00632324) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.616521 ± 0.00499833 (W 0.00169972) | 0.903032 ± 0.00338027 (W 0.00285189) | 0.757656 ± 0.000575847 (W 0.00106839) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 14.5896 ± 0.0320389 (W 0.0206243) | 18.8549 ± 0.0406967 (W 0.0284059) | 19.199 ± 0.049915 (W 0.118052) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.50899 ± 0.025346 (W 0.00915434) | 9.70881 ± 0.0282505 (W 0.0171828) | 22.7398 ± 0.0425551 (W 0.0107854) | · | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.328239 ± 0.00136764 (W 0.00102668) | 0.360549 ± 0.00128394 (W 0.00125275) | 0.794585 ± 0.00117947 (W 0.00278271) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.885522 ± 0.00739658 (W 0.00250934) | 1.17108 ± 0.00233075 (W 0.00693885) | 1.46435 ± 0.00422456 (W 0.0028764) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.27972 ± 0.00574152 (W 0.00540399) | 1.60055 ± 0.00494524 (W 0.0164787) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 28.0897 ± 0.0263189 (W 0.0254146) | 32.5586 ± 0.0552611 (W 0.0345121) | 50.623 ± 0.0315419 (W 0.0581873) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 37.1785 ± 0.0869284 (W 0.0627291) | 42.0807 ± 0.068288 (W 0.0531263) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.1384 ± 0.0368462 (W 0.0242541) | 10.3357 ± 0.0234828 (W 0.0232371) | 25.369 ± 0.00145915 (W 0.014525) | · | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.5524 ± 0.0634175 (W 0.0135646) | 10.7937 ± 0.0234276 (W 0.0258808) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.363349 ± 0.00134396 (W 0.00139693) | 0.406348 ± 0.00131413 (W 0.00234005) | 0.867113 ± 0.00205173 (W 0.00240883) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.395877 ± 0.00118854 (W 0.00137909) | 0.447036 ± 0.002596 (W 0.00181782) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.915312 ± 0.00492963 (W 0.00615197) | 1.3959 ± 0.0046813 (W 0.00507065) | 1.70951 ± 0.00707333 (W 0.00670831) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.914552 ± 0.00561151 (W 0.00284684) | 1.4046 ± 0.00572298 (W 0.00613495) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 20.0744 ± 0.0154578 (W 0.0532648) | 30.1167 ± 0.104335 (W 0.0168247) | 30.4531 ± 0.140437 (W 0.0925448) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 20.1115 ± 0.0174148 (W 0.0394335) | 30.1073 ± 0.257945 (W 0.0215927) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 28.7297 ± 0.121731 (W 0.112174) | 39.0052 ± 2.57016 (W 0.0829663) | 59.3582 ± 1.7704 (W 1.05459) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 28.6717 ± 0.145562 (W 0.0915322) | 43.4262 ± 2.55321 (W 0.0381545) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.9645 ± 0.00526455 (W 0.00176487) | 1.47971 ± 0.0220992 (W 0.00265326) | 2.37102 ± 0.0148527 (W 0.00571022) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.969539 ± 0.00282439 (W 0.00268487) | 1.44998 ± 0.0193705 (W 0.00363768) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.39093 ± 0.00689641 (W 0.00443278) | 2.01367 ± 0.00274981 (W 0.00624594) | 3.42647 ± 0.00435823 (W 0.0066807) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.39813 ± 0.00178057 (W 0.00426371) | 2.03191 ± 0.00428771 (W 0.0034016) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 36.9883 ± 0.0254244 (W 0.0344753) | 46.9565 ± 0.114946 (W 0.0550848) | 81.5915 ± 0.0522687 (W 0.133747) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 37.2489 ± 0.06412 (W 0.0269036) | 47.2886 ± 0.0793953 (W 0.0504748) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 45.805 ± 0.0440271 (W 0.0320312) | 56.2654 ± 0.0702792 (W 0.0812003) | 126.631 ± 3.891 (W 3.34984) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 46.047 ± 0.0130049 (W 0.0898057) | 56.5248 ± 0.0522021 (W 0.0640557) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.48276 ± 0.0087471 (W 0.00405465) | 2.10666 ± 0.00142106 (W 0.00299175) | 4.75993 ± 0.0165149 (W 0.0132738) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.49054 ± 0.00640453 (W 0.00533702) | 2.11375 ± 0.00559673 (W 0.00359899) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.289461 ± 0.00300881 (W 0.00200572) | 0.263602 ± 0.0151388 (W 0.00154454) | 0.756406 ± 0.00372324 (W 0.00225561) | · | 🔵 colmat 2.61× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.29046 ± 0.00301784 (W 0.00171498) | 0.283301 ± 0.0114901 (W 0.00227836) | 0.754486 ± 0.00141898 (W 0.00223274) | · | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 15.2082 ± 0.0345326 (W 0.0594503) | 15.2341 ± 0.0136769 (W 0.0212967) | 39.9614 ± 0.322648 (W 0.0474354) | · | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 15.253 ± 0.0507511 (W 0.0430518) | 15.2505 ± 0.0157982 (W 0.0458954) | 31.0498 ± 0.0128578 (W 0.0382354) | · | 🔵 colmat 2.04× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.140006 ± 0.000311572 (W 0.00103246) | 0.525044 ± 0.00223396 (W 0.00491029) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160015 ± 0.000335012 (W 0.00058683) | 0.196373 ± 0.00239226 (W 0.00576033) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.14552 ± 0.00419676 (W 0.0212952) | 15.8069 ± 0.0164341 (W 0.0360308) | - | 🔵 colmat 7.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.8197 ± 0.0200528 (W 0.0276538) | 4.86218 ± 0.0155874 (W 0.0131407) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.975779 ± 0.00170858 (W 0.0038011) | 22.5364 ± 0.171691 (W 5.0013) | - | 🔵 colmat 23.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.33638 ± 0.0312529 (W 0.136071) | 7.02201 ± 0.125456 (W 0.159841) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.051608 ± 0.000314415 (W 0.000276194) | 1.09439 ± 0.0104152 (W 0.260916) | - | 🔵 colmat 21.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.126366 ± 0.000187172 (W 0.000504827) | 0.222583 ± 0.00800553 (W 0.00907642) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.251632 ± 0.000708872 (W 0.00179846) | 0.609921 ± 0.000468081 (W 0.00239556) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.268791 ± 0.00150089 (W 0.000818482) | 0.339229 ± 0.0106919 (W 0.00529205) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.22094 ± 0.0435152 (W 0.0247327) | 19.0169 ± 0.0785304 (W 0.0234304) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.92178 ± 0.0246203 (W 0.0293383) | 8.21964 ± 0.0113982 (W 0.0524154) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.47983 ± 0.00462839 (W 0.00561524) | 6.21343 ± 0.0111882 (W 0.00851391) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.24825 ± 0.0234005 (W 0.039084) | 17.4375 ± 1.24889 (W 0.099545) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.168714 ± 0.000684821 (W 0.00132502) | 0.304151 ± 0.00179152 (W 0.00171383) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.341969 ± 0.0416687 (W 0.00193726) | 0.696969 ± 0.00814213 (W 0.00136345) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30124 ± 0.000734759 (W 0.00149956) | 1.39248 ± 0.0212798 (W 0.0145962) | - | 🔵 colmat 4.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.61657 ± 0.00938126 (W 0.0236907) | 33.1901 ± 0.187052 (W 0.110253) | - | 🔵 colmat 7.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.10656 ± 0.0275955 (W 0.0142138) | 4.40633 ± 0.0150265 (W 0.0101131) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.375048 ± 0.00459107 (W 0.00453021) | 0.425157 ± 0.00281432 (W 0.00449256) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.352999 ± 0.00296182 (W 0.00124615) | 1.49758 ± 0.0132645 (W 0.026301) | - | 🔵 colmat 4.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.459006 ± 0.00107102 (W 0.00142355) | 0.615781 ± 0.0117702 (W 0.0133121) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.53457 ± 0.0966678 (W 0.0241358) | 35.1632 ± 0.081818 (W 0.0787226) | - | 🔵 colmat 5.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 8.60569 ± 0.00881864 (W 0.0189757) | 12.1526 ± 0.521232 (W 0.0136503) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.19627 ± 0.035522 (W 0.0124953) | 4.50621 ± 0.0150287 (W 0.0133605) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 4.58263 ± 0.0204615 (W 0.045226) | 7.66277 ± 0.262227 (W 0.0119891) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.385058 ± 0.00220541 (W 0.00554671) | 0.446436 ± 0.00173469 (W 0.00283998) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.228573 ± 0.00239586 (W 0.00319857) | 0.305201 ± 0.00355077 (W 0.00125443) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.457316 ± 0.00405586 (W 0.00306022) | 0.824574 ± 0.00633944 (W 0.00268699) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.460175 ± 0.00341844 (W 0.00246922) | 0.826314 ± 0.00477564 (W 0.00488073) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.93004 ± 0.0260619 (W 0.0202352) | 13.3827 ± 0.0147137 (W 0.0283712) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.92452 ± 0.0129593 (W 0.0126461) | 13.3979 ± 0.0364438 (W 0.0127641) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.77309 ± 0.0209899 (W 0.0130381) | 11.1554 ± 0.0261296 (W 0.0228072) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.73824 ± 0.0241182 (W 0.00730401) | 11.1955 ± 0.0574818 (W 0.0156718) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.414737 ± 0.00184776 (W 0.00311279) | 0.796195 ± 0.00372803 (W 0.0015092) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.416097 ± 0.000702567 (W 0.00129125) | 0.798015 ± 0.000622923 (W 0.00482677) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.63937 ± 0.00287893 (W 0.00188621) | 0.98178 ± 0.000913749 (W 0.00254887) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.64289 ± 0.00112298 (W 0.00251156) | 0.987329 ± 0.00159298 (W 0.00410298) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.873 ± 0.543933 (W 0.0127239) | 16.419 ± 0.0474273 (W 0.026878) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 12.0017 ± 0.506035 (W 0.0313606) | 16.5182 ± 0.0612035 (W 0.0351556) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.76804 ± 0.0854378 (W 0.0163618) | 14.6526 ± 0.0563627 (W 0.0218392) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.90483 ± 0.0957346 (W 0.0159552) | 14.6936 ± 0.0598039 (W 0.0513982) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.61191 ± 0.000886273 (W 0.00175121) | 0.974679 ± 0.0025738 (W 0.00645912) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.61796 ± 0.000593119 (W 0.00276901) | 0.982109 ± 0.00301406 (W 0.00337279) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.047858 ± 0.000298296 (W 0.00123709) | 0.043818 ± 0.000257618 (W 0.000685576) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.048999 ± 0.00120116 (W 0.0017222) | 0.044979 ± 0.000606658 (W 0.000736921) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.70771 ± 0.0122271 (W 0.00977744) | 1.66981 ± 0.00563563 (W 0.0056818) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.71316 ± 0.0142167 (W 0.00630915) | 1.6665 ± 0.00535814 (W 0.00589537) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085218 ± 0.000675167 (W 0.000514116) | 0.155805 ± 0.00119571 (W 0.00116554) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094167 ± 0.000459021 (W 0.0005563) | 0.163765 ± 0.000866333 (W 0.00190451) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.38693 ± 0.00899897 (W 0.00464447) | 2.51825 ± 0.00746835 (W 0.0109023) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.529 ± 0.000649026 (W 0.00504052) | 2.64585 ± 0.00344621 (W 0.0127379) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.01995 ± 0.00543981 (W 0.0037484) | 1.6528 ± 0.0859064 (W 0.154441) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.13776 ± 0.00751516 (W 0.00197147) | 1.63249 ± 0.116788 (W 0.15634) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.050118 ± 0.000255024 (W 0.000345058) | 0.076108 ± 0.00184578 (W 0.0104424) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.057009 ± 0.000241054 (W 0.000365152) | 0.084348 ± 0.00696367 (W 0.0109428) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.197624 ± 0.0019348 (W 0.0018943) | 0.3337 ± 0.00701096 (W 0.00150977) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.203034 ± 0.00172062 (W 0.00144297) | 0.304051 ± 0.00103014 (W 0.00174518) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.90625 ± 0.012237 (W 0.0111829) | 6.24514 ± 0.00392685 (W 0.0112634) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.62565 ± 0.00873568 (W 0.0133606) | 5.98399 ± 0.0453418 (W 0.0865476) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.78529 ± 0.0337446 (W 0.00854343) | 12.421 ± 0.0375306 (W 0.0300809) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.00482 ± 0.0530422 (W 0.00787038) | 11.5964 ± 0.162434 (W 0.0232438) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.282171 ± 0.00222984 (W 0.00145335) | 0.562593 ± 0.00119039 (W 0.0020981) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.274331 ± 0.00186229 (W 0.00145633) | 0.551392 ± 0.00349486 (W 0.00217965) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.249873 ± 0.000698126 (W 0.0011697) | 0.485525 ± 0.00445955 (W 0.00303444) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.89818 ± 0.0124806 (W 0.00832884) | 6.59029 ± 0.0467118 (W 0.0125557) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.99398 ± 0.00262878 (W 0.00260491) | 2.18749 ± 0.00463104 (W 0.00958741) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.100707 ± 0.000207926 (W 0.000163124) | 0.135245 ± 0.001251 (W 0.00119457) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.30243 ± 0.0012505 (W 0.00172019) | 0.536523 ± 0.00445945 (W 0.00209737) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.389208 ± 0.00153383 (W 0.00153305) | 0.576472 ± 0.00991218 (W 0.0130584) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 5.96282 ± 0.0297311 (W 0.0103512) | 8.56781 ± 0.07419 (W 0.0154097) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.41968 ± 0.027526 (W 0.0113553) | 9.13373 ± 0.805679 (W 0.0222436) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.12121 ± 0.00858966 (W 0.00464474) | 2.31842 ± 0.0118178 (W 0.0061009) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 2.29463 ± 0.0077745 (W 0.00470326) | 2.52508 ± 0.012102 (W 0.00830719) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.109686 ± 0.000292723 (W 0.000183383) | 0.152605 ± 0.00188077 (W 0.0011739) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.159505 ± 0.00125437 (W 0.00388888) | 0.164604 ± 0.00194842 (W 0.00114077) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.419897 ± 0.000941212 (W 0.001714) | 0.789895 ± 0.00369338 (W 0.00244329) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.419357 ± 0.000643739 (W 0.00117087) | 0.792305 ± 0.00401687 (W 0.00306375) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.65967 ± 0.0108323 (W 0.0139028) | 11.2385 ± 0.0595005 (W 0.0155014) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.66534 ± 0.0355244 (W 0.0065984) | 11.2253 ± 0.0225453 (W 0.0153139) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.83583 ± 0.00998411 (W 0.0137121) | 13.3476 ± 0.0185571 (W 0.025859) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.87418 ± 0.0166351 (W 0.00996583) | 13.4178 ± 0.022414 (W 0.0427597) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.453436 ± 0.00593037 (W 0.00512599) | 0.820825 ± 0.00142997 (W 0.00443825) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.456896 ± 0.00407069 (W 0.00507137) | 0.830474 ± 0.00126338 (W 0.007671) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.60969 ± 0.0017571 (W 0.00181984) | 0.980049 ± 0.00193374 (W 0.0054335) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.613331 ± 0.00133045 (W 0.00098876) | 0.986779 ± 0.00297027 (W 0.00379187) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.76089 ± 0.0439226 (W 0.020687) | 14.6617 ± 0.112405 (W 0.0287594) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.94992 ± 0.00952444 (W 0.0142912) | 14.7135 ± 0.0968795 (W 0.0410399) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.8635 ± 0.0260334 (W 0.0111649) | 16.4093 ± 0.471705 (W 0.0357303) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 11.9917 ± 0.0105362 (W 0.0146761) | 16.5393 ± 0.469718 (W 0.0499962) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.64296 ± 0.00115605 (W 0.0033376) | 0.97387 ± 0.00511776 (W 0.00226868) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.64458 ± 0.00115768 (W 0.00281664) | 0.978319 ± 0.00432598 (W 0.00323096) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.052708 ± 0.000786079 (W 0.000247742) | 0.050208 ± 0.000135277 (W 0.000240334) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.052599 ± 0.000488713 (W 0.00035078) | 0.050678 ± 0.000603358 (W 0.00097064) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.97121 ± 0.0037092 (W 0.0122985) | 1.93271 ± 0.0103111 (W 0.00437386) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.98705 ± 0.0115305 (W 0.00669924) | 1.92932 ± 0.00345813 (W 0.00369874) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.283981 ± 0.001205 (W 0.00136919) | 0.596771 ± 0.000790026 (W 0.00532951) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.30536 ± 0.00153871 (W 0.00146246) | 0.31605 ± 0.00331583 (W 0.00343602) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.98406 ± 0.0137927 (W 0.0137636) | 21.9184 ± 0.0846276 (W 0.0749323) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.13028 ± 0.0831083 (W 0.0848616) | 8.96163 ± 0.0273086 (W 0.00824417) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.66659 ± 0.00533578 (W 0.00721387) | 38.4044 ± 8.66549 (W 8.84206) | - | 🔵 colmat 14.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.57613 ± 0.0351547 (W 0.0180061) | 9.36973 ± 0.244289 (W 0.598049) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.117237 ± 0.000480538 (W 0.00119743) | 0.753996 ± 0.274472 (W 0.277264) | - | 🔵 colmat 6.43× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.178824 ± 0.000356417 (W 0.000778789) | 0.269252 ± 0.0108784 (W 0.0188773) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.389238 ± 0.00293412 (W 0.00155411) | 0.884372 ± 0.00646941 (W 0.00392131) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.411477 ± 0.000276104 (W 0.00122632) | 0.670179 ± 0.0046042 (W 0.0024266) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.6588 ± 0.0082157 (W 0.019583) | 32.859 ± 0.0144838 (W 0.061144) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.8544 ± 0.0279726 (W 0.0201249) | 17.7705 ± 0.0266417 (W 0.0169793) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.2014 ± 0.00979632 (W 0.0147448) | 11.3847 ± 0.0192311 (W 0.0129604) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.9987 ± 0.0402399 (W 0.012713) | 28.6371 ± 2.86884 (W 0.0825111) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.252562 ± 0.00078831 (W 0.00123421) | 0.569442 ± 0.00108531 (W 0.00148233) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.408457 ± 0.00125742 (W 0.00141808) | 0.93978 ± 0.00500589 (W 0.00203118) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.492044 ± 0.000989667 (W 0.00246727) | 2.06887 ± 0.0565097 (W 0.0782347) | - | 🔵 colmat 4.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 10.6361 ± 0.0112033 (W 0.0116434) | 47.1577 ± 0.15189 (W 0.159854) | - | 🔵 colmat 4.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.45 ± 0.0243823 (W 0.0153786) | 7.78028 ± 0.0305877 (W 0.0140464) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.431136 ± 0.00209974 (W 0.00414891) | 0.446016 ± 0.00347012 (W 0.00225094) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.613861 ± 0.00378532 (W 0.00227043) | 2.17557 ± 0.0477309 (W 0.080339) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.828144 ± 0.00211297 (W 0.00331427) | 1.13223 ± 0.0086981 (W 0.0255053) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.6178 ± 0.34937 (W 0.0234897) | 54.1869 ± 0.0982826 (W 0.222909) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 21.4335 ± 0.0222001 (W 0.0306569) | 24.8403 ± 2.05309 (W 0.0490352) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.82714 ± 0.0284953 (W 0.011294) | 8.14765 ± 0.0556547 (W 0.0185547) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 8.77104 ± 0.036163 (W 0.0205443) | 11.7985 ± 0.228673 (W 0.0164055) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.451575 ± 0.00133428 (W 0.00278021) | 0.476575 ± 0.000746405 (W 0.00251315) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.32274 ± 0.000790337 (W 0.00148456) | 0.448865 ± 0.00535716 (W 0.00239735) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.678799 ± 0.0015789 (W 0.00483035) | 1.13078 ± 0.00649565 (W 0.00308321) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.683788 ± 0.000841124 (W 0.00440816) | 1.13382 ± 0.00751871 (W 0.00323464) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 17.0596 ± 0.0203754 (W 0.0207958) | 23.7495 ± 0.0307065 (W 0.0243341) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 17.1225 ± 0.0374977 (W 0.0192308) | 23.7178 ± 0.0433504 (W 0.0345158) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.1611 ± 0.00599943 (W 0.0147018) | 19.6803 ± 0.0157326 (W 0.0365957) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.159 ± 0.00779308 (W 0.00926864) | 19.6717 ± 0.00637708 (W 0.0316124) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.63557 ± 0.000696563 (W 0.0016871) | 1.0667 ± 0.00479789 (W 0.0029228) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.638809 ± 0.000813019 (W 0.00186535) | 1.07135 ± 0.00220262 (W 0.00348137) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.983089 ± 0.00206476 (W 0.00283342) | 1.38612 ± 0.00180869 (W 0.00370587) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.983799 ± 0.00286187 (W 0.00493971) | 1.40141 ± 0.00501932 (W 0.00658655) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 25.6349 ± 0.0366475 (W 0.0279277) | 32.2727 ± 0.0248893 (W 0.0452455) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 25.7733 ± 0.0224516 (W 0.0283539) | 32.4453 ± 0.023186 (W 0.0355254) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 21.8514 ± 0.028208 (W 0.0270757) | 28.4584 ± 0.0693758 (W 0.0583067) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 22.0639 ± 0.0162233 (W 0.0215069) | 28.6219 ± 0.0527551 (W 0.0331415) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.95307 ± 0.00172627 (W 0.00197622) | 1.38328 ± 0.0028191 (W 0.00405608) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.95604 ± 0.000889033 (W 0.00331574) | 1.39448 ± 0.00441782 (W 0.00340517) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.133826 ± 0.00101066 (W 0.00099294) | 0.127186 ± 0.00109134 (W 0.000845742) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.133346 ± 0.00177269 (W 0.000868487) | 0.127196 ± 0.00256886 (W 0.00119003) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.3655 ± 0.0175458 (W 0.00731957) | 6.19586 ± 0.00947958 (W 0.00973956) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.35669 ± 0.0718398 (W 0.0125223) | 6.19872 ± 0.00847827 (W 0.00666764) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.219113 ± 0.000872315 (W 0.000544408) | 0.244702 ± 0.000773972 (W 0.00125274) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.239063 ± 0.000705273 (W 0.000961177) | 0.260652 ± 0.000186736 (W 0.00134516) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.12411 ± 0.00803321 (W 0.0150256) | 4.64654 ± 0.0021585 (W 0.00586888) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.34532 ± 0.00372846 (W 0.00652937) | 4.85935 ± 0.00911753 (W 0.00587771) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.69694 ± 0.00876651 (W 0.00728466) | 3.38287 ± 0.097455 (W 0.219195) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.94583 ± 0.00816348 (W 0.00686234) | 3.59599 ± 0.0155839 (W 0.199621) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.094167 ± 0.000451811 (W 0.000219591) | 0.117647 ± 0.0190717 (W 0.0287906) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.107516 ± 0.000255396 (W 0.000291455) | 0.131675 ± 0.00711274 (W 0.0201599) | - | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32161 ± 0.00150443 (W 0.00163601) | 0.604392 ± 0.00140626 (W 0.00110178) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.34025 ± 0.00103645 (W 0.0018856) | 0.611691 ± 0.00274731 (W 0.00513127) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.2457 ± 0.0123279 (W 0.0112713) | 11.638 ± 0.0164224 (W 0.0178696) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.2112 ± 0.010569 (W 0.0123212) | 11.5329 ± 0.00489131 (W 0.0224004) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 11.2648 ± 0.0249765 (W 0.0196165) | 23.7833 ± 0.113217 (W 0.137163) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.3253 ± 0.0105428 (W 0.011187) | 22.644 ± 0.0561829 (W 0.0356306) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.328879 ± 0.0016837 (W 0.00154636) | 0.811805 ± 0.0103493 (W 0.00152816) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.3296 ± 0.00411345 (W 0.00175769) | 0.800414 ± 0.0037575 (W 0.00270651) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.426487 ± 0.00268632 (W 0.00217424) | 0.738558 ± 0.000962296 (W 0.00361813) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 9.75754 ± 0.0151647 (W 0.00718375) | 13.1862 ± 0.0456026 (W 0.0174939) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.45254 ± 0.0364561 (W 0.00856929) | 5.63135 ± 0.0095914 (W 0.00485751) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.213083 ± 0.000373229 (W 0.00140024) | 0.249502 ± 0.000794733 (W 0.00129097) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.567092 ± 0.00365108 (W 0.00138149) | 0.880332 ± 0.00637923 (W 0.00351321) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.758746 ± 0.00458896 (W 0.00478575) | 1.08492 ± 0.0283815 (W 0.0305026) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 16.4891 ± 0.0180461 (W 0.0143451) | 19.8884 ± 0.0417872 (W 0.0186177) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 19.7471 ± 0.0665013 (W 0.0472796) | 20.6232 ± 0.0378677 (W 0.0356715) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.7761 ± 0.0138305 (W 0.00890554) | 6.00237 ± 0.00851257 (W 0.00816767) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 6.02983 ± 0.026778 (W 0.00321352) | 6.30034 ± 0.00449975 (W 0.00864201) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.234492 ± 0.000917842 (W 0.00098138) | 0.280591 ± 0.0012933 (W 0.00169145) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.251362 ± 0.000555908 (W 0.00120644) | 0.300741 ± 0.00111387 (W 0.00156784) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.63689 ± 0.00140902 (W 0.00226888) | 1.06976 ± 0.00230419 (W 0.00189445) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.63823 ± 0.00318506 (W 0.00268192) | 1.07079 ± 0.00443235 (W 0.00551619) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.1295 ± 0.0168045 (W 0.0128673) | 19.6527 ± 0.0177781 (W 0.0488567) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.1286 ± 0.0227115 (W 0.015123) | 19.6809 ± 0.00540047 (W 0.0666639) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 17.0927 ± 0.0387243 (W 0.0230698) | 23.7277 ± 0.024637 (W 0.0340177) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 17.1417 ± 0.0132852 (W 0.0235077) | 23.7548 ± 0.0196068 (W 0.0263457) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.678789 ± 0.00141573 (W 0.0025341) | 1.1148 ± 0.0067579 (W 0.00389246) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.685588 ± 0.000856493 (W 0.00739616) | 1.11871 ± 0.00896378 (W 0.00269001) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.93507 ± 0.00140581 (W 0.00187882) | 1.36812 ± 0.00376557 (W 0.00767783) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.93838 ± 0.00271017 (W 0.00154232) | 1.38082 ± 0.00139 (W 0.00872658) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.5806 ± 0.0202233 (W 0.0311031) | 28.269 ± 0.0278411 (W 0.0457961) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.7557 ± 0.0477521 (W 0.0247951) | 28.4589 ± 0.0419578 (W 0.0722186) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 25.896 ± 0.0124364 (W 0.0463269) | 32.5224 ± 0.106187 (W 0.0988494) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 26.0871 ± 0.0136984 (W 0.0285337) | 32.6473 ± 0.0742937 (W 0.0407787) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.00472 ± 0.00931513 (W 0.00396572) | 1.40751 ± 0.00240884 (W 0.00780323) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.00458 ± 0.00106171 (W 0.00320587) | 1.41167 ± 0.00411373 (W 0.00655176) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.151035 ± 0.00170272 (W 0.00113838) | 0.145485 ± 0.00182335 (W 0.000885676) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.151546 ± 0.00215804 (W 0.000961934) | 0.144416 ± 0.00434722 (W 0.00108626) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 7.32532 ± 0.0105371 (W 0.0131433) | 7.22684 ± 0.0100314 (W 0.0143755) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 7.31942 ± 0.0031124 (W 0.0108775) | 7.23313 ± 0.00324731 (W 0.0143608) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `b21e217ba50db8272ba0fc9c7cb542c4bbf1168f`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `41a404dc419a8332a7adbce11c347efa7b348b0f7ab05300ca04e3c2a16a5007`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-small-mkl-t4-a --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261225T224453Z-p276.2-small-mkl-t4-a/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 24 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2938948.153 kHz, median 2968905.0 kHz; max 47.75 °C; observer `8-15`; min_freq_khz 2850000 (18 cell(s), 5318 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (248 sample(s) across 14 cell(s); recorded; run kept).**
</details>

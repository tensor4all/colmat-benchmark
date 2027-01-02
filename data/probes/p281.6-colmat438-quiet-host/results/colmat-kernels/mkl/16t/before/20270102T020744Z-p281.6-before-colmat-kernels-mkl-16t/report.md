# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T02:13:53.038959Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.83%, worst 2451.26% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 68 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.70%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 4.98029e-05 (W 3.84994e-05) | 0.00507 ± 0.000143643 (W 0.000458776) | 0.00574 ± 0.00013 (W 0.000169689) | 🔵 colmat 5.17× faster than `faer` | 🔵 colmat 5.86× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00329 ± 0.000145717 (W 9.04434e-05) | 0.00665 ± 0.000176627 (W 0.0001945) | 0.00782 ± 0.00014 (W 0.000355186) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00418 ± 8.66045e-05 (W 0.000159311) | 0.01046 ± 0.00061992 (W 0.000649957) | 0.009349 ± 7.59408e-05 (W 0.000221559) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006789 ± 2.52389e-05 (W 0.0001805) | 0.01477 ± 0.000136504 (W 0.000628142) | 0.017769 ± 6.4291e-05 (W 0.000346973) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01534 ± 0.00025632 (W 0.000436816) | 0.02123 ± 0.000406731 (W 0.000606094) | 0.032269 ± 0.000177858 (W 0.000203544) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030229 ± 0.000147309 (W 0.000231668) | 0.345919 ± 0.00346864 (W 0.00347647) | 0.071047 ± 0.000910286 (W 0.000623463) | 🔵 colmat 11.44× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.088507 ± 0.00034479 (W 0.000371842) | 0.487104 ± 0.00220345 (W 0.00504858) | 0.188594 ± 0.000685055 (W 0.00132606) | 🔵 colmat 5.50× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.486505 ± 0.00132543 (W 0.00526785) | 0.798525 ± 0.0123507 (W 0.0256805) | 0.537613 ± 0.00219618 (W 0.00169524) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.18895 ± 0.00418138 (W 0.00825038) | 1.91303 ± 0.0621566 (W 0.0632606) | 1.35681 ± 0.000724628 (W 0.0062028) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036449 ± 0.000633167 (W 0.000768117) | 0.207694 ± 0.00140999 (W 0.00267547) | 0.127786 ± 0.00118347 (W 0.00107514) | 🔵 colmat 5.70× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.070158 ± 0.00149473 (W 0.00903483) | 0.148236 ± 0.00218383 (W 0.00232287) | 0.128976 ± 0.00629977 (W 0.00180967) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.037959 ± 0.000278747 (W 0.000829215) | 0.160065 ± 0.0004155 (W 0.0163147) | 0.094147 ± 5.2915e-05 (W 0.000407026) | 🔵 colmat 4.22× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.034149 ± 0.000334714 (W 0.000423001) | 0.049249 ± 0.000742316 (W 0.00185924) | 0.085918 ± 0.00197774 (W 0.000831193) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00102 ± 3.51188e-05 (W 2.44949e-05) | 0.00527 ± 0.000409186 (W 0.000396926) | 0.00533 ± 0.000304138 (W 0.000144873) | 🔵 colmat 5.17× faster than `faer` | 🔵 colmat 5.23× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00341 ± 0.0482451 (W 0.0715274) | 0.00677 ± 0.000523307 (W 0.000366033) | 0.00807 ± 0.000188237 (W 0.000254429) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00441 ± 5.85947e-05 (W 0.000139754) | 0.01122 ± 0.000589661 (W 0.000648715) | 0.00918 ± 0.000895068 (W 0.00030977) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00658 ± 7.76745e-05 (W 0.000172076) | 0.01535 ± 7.76745e-05 (W 0.000708889) | 0.017919 ± 0.000296766 (W 0.000964736) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.014749 ± 0.000378022 (W 0.000149356) | 0.021449 ± 0.000221886 (W 0.000418954) | 0.032539 ± 6.80686e-05 (W 0.000146185) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.03037 ± 0.000142479 (W 0.000191813) | 0.339709 ± 0.00219682 (W 0.00527488) | 0.071927 ± 0.0541073 (W 0.000235916) | 🔵 colmat 11.19× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.085877 ± 0.000351198 (W 0.000576834) | 0.487854 ± 0.00323385 (W 0.00359038) | 0.190024 ± 0.000350286 (W 0.000981992) | 🔵 colmat 5.68× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.483784 ± 0.00375539 (W 0.00273362) | 0.793814 ± 0.00597487 (W 0.027477) | 0.528573 ± 0.00532227 (W 0.00166489) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.19175 ± 0.00118708 (W 0.00789815) | 1.937 ± 0.00762886 (W 0.0857036) | 1.35861 ± 0.000161575 (W 0.00481806) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.027679 ± 0.000100167 (W 0.000417253) | 0.078307 ± 0.00144821 (W 0.00331932) | 0.129396 ± 0.00328165 (W 0.00133117) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 4.67× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.074648 ± 0.00073358 (W 0.00159135) | 0.192184 ± 0.00712268 (W 0.0100904) | 0.123786 ± 0.000991363 (W 0.00265644) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.037539 ± 0.00184825 (W 0.00172842) | 0.048769 ± 0.00126479 (W 0.000852946) | 0.086757 ± 0.000441826 (W 0.0017897) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037439 ± 0.000145717 (W 0.00256304) | 0.159185 ± 0.00117149 (W 0.00320845) | 0.094037 ± 0.153169 (W 0.00117817) | 🔵 colmat 4.25× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.003079 ± 3.4356e-05 (W 4.91142e-05) | 0.00329 ± 1.52753e-05 (W 2.07364e-05) | 0.012049 ± 0.000319641 (W 0.00120326) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 3.91× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0046 ± 8.02081e-05 (W 0.00010873) | 0.012249 ± 0.000370918 (W 0.000482243) | 0.012269 ± 0.000265029 (W 0.000755364) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.008339 ± 6.94286e-05 (W 8.6973e-05) | 0.01752 ± 0.000743579 (W 0.000657793) | 0.022179 ± 0.000101425 (W 0.000367735) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016179 ± 0.000115326 (W 0.000183178) | 0.022439 ± 0.00025482 (W 0.000385134) | 0.044549 ± 0.000496166 (W 0.000628602) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044009 ± 0.000215019 (W 0.000253662) | 0.057788 ± 0.000240604 (W 0.000821389) | 0.120726 ± 0.000763132 (W 0.00113219) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.100607 ± 0.000634376 (W 0.000470021) | 0.403608 ± 0.00242208 (W 0.00432092) | 0.284551 ± 0.00130049 (W 0.00159617) | 🔵 colmat 4.01× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.568942 ± 0.0028573 (W 0.00340038) | 0.931001 ± 0.0536214 (W 0.00333126) | 0.867933 ± 0.00228878 (W 0.00397108) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 1.08911 ± 0.00188573 (W 0.00620541) | 1.28794 ± 0.112977 (W 0.109039) | 1.97991 ± 0.00677453 (W 0.00791754) | · | 🔵 colmat 1.82× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.1436 ± 0.0304705 (W 0.0350516) | 3.13209 ± 0.00882504 (W 0.0802048) | 6.59139 ± 0.0317797 (W 0.0322666) | · | 🔵 colmat 2.10× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.111016 ± 0.000353144 (W 0.000597339) | 0.31309 ± 0.00225196 (W 0.00457457) | 0.468134 ± 1.46079 (W 0.00263156) | 🔵 colmat 2.82× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.136905 ± 0.00101791 (W 0.00230594) | 0.272192 ± 0.0010304 (W 0.00361579) | 0.428996 ± 0.00202917 (W 0.004124) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.097997 ± 0.000512478 (W 0.00107405) | 0.247472 ± 0.00312258 (W 0.00729218) | 0.367658 ± 0.0011642 (W 0.00225913) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 3.75× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100937 ± 0.000718965 (W 0.000612168) | 0.116696 ± 0.000859353 (W 0.00163418) | 0.459685 ± 0.0341941 (W 0.00469527) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 4.55× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00309 ± 0.000160728 (W 8.96103e-05) | 0.00328 ± 1.1547e-05 (W 3.27109e-05) | 0.01154 ± 0.000434749 (W 0.000640651) | · | 🔵 colmat 3.73× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00451 ± 4.98698e-05 (W 0.000110114) | 0.01251 ± 6.50922e-05 (W 0.000869955) | 0.012299 ± 0.000105311 (W 0.000369787) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.008439 ± 9.57096e-05 (W 0.000119248) | 0.01769 ± 0.000604963 (W 0.000737778) | 0.022009 ± 0.000315769 (W 0.000398471) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.015739 ± 9.83209e-05 (W 0.000201311) | 0.02224 ± 0.000179519 (W 0.000185352) | 0.044779 ± 0.000478992 (W 0.000785229) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042909 ± 0.000356273 (W 0.00036249) | 0.058518 ± 0.000215019 (W 0.000925446) | 0.120356 ± 0.00144665 (W 0.0819261) | 🔵 colmat 1.36× faster than `faer` | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  |
| `gemm/256x256x256/b1` | 0.099277 ± 0.000245832 (W 0.000513147) | 0.403727 ± 0.0140852 (W 0.0207551) | 0.29516 ± 0.000519904 (W 0.00214639) | 🔵 colmat 4.07× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.568662 ± 0.00116594 (W 0.00231453) | 0.931911 ± 0.00235698 (W 0.00654752) | 0.875022 ± 0.00275124 (W 0.00406947) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.09278 ± 0.00558441 (W 0.00781194) | 1.28888 ± 0.101288 (W 0.0807032) | 2.05288 ± 0.0077094 (W 0.00514482) | · | 🔵 colmat 1.88× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.15526 ± 0.0610546 (W 0.0181729) | 3.13123 ± 0.0488388 (W 0.0722182) | 6.61383 ± 0.013776 (W 0.0680373) | · | 🔵 colmat 2.10× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.100136 ± 0.000519468 (W 0.000308997) | 1.91954 ± 0.0440575 (W 0.172443) | 1.64144 ± 0.123031 (W 0.176695) | 🔵 colmat 19.17× faster than `faer` | 🔵 colmat 16.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.149326 ± 0.00264609 (W 0.00413833) | 0.33308 ± 0.00243152 (W 0.00609453) | 0.516333 ± 0.00212417 (W 0.0119309) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 3.46× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.100497 ± 0.000126242 (W 0.000325173) | 0.115897 ± 0.000926191 (W 0.00161115) | 0.463556 ± 0.00613235 (W 0.00941523) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 4.61× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097687 ± 0.000196977 (W 0.000847986) | 0.256022 ± 0.0154672 (W 0.010254) | 0.367558 ± 0.115732 (W 0.034291) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 3.76× faster than `lapack-mkl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 5.7735e-06 (W 3.1305e-05) | 0.00498 ± 0.00023516 (W 0.000465939) | 0.00523 ± 8.62168e-05 (W 0.000197899) | 🔵 colmat 8.16× faster than `faer` | 🔵 colmat 8.57× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003219 ± 6.22923e-05 (W 0.000185957) | 0.005589 ± 0.00013 (W 0.000421047) | 0.00583 ± 0.000445451 (W 0.000178578) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00412 ± 0.000142244 (W 0.00012472) | 0.00663 ± 0.000654319 (W 0.000442598) | 0.00838 ± 0.00049689 (W 0.000410365) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00469 ± 3.05014e-05 (W 0.000120533) | 0.010259 ± 0.000218518 (W 0.000605703) | 0.012039 ± 6.98594e-05 (W 0.000259523) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00862 ± 0.000154791 (W 9.98263e-05) | 0.020339 ± 0.000307078 (W 0.000676269) | 0.02559 ± 0.000602716 (W 0.00065947) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017099 ± 0.000181632 (W 0.000290906) | 0.393177 ± 0.00170314 (W 0.00923087) | 0.050218 ± 0.000595584 (W 0.00120899) | 🔵 colmat 22.99× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044688 ± 0.000144777 (W 0.000148816) | 0.64496 ± 0.00232643 (W 0.00357313) | 0.124166 ± 0.00107705 (W 0.00103094) | 🔵 colmat 14.43× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.104567 ± 0.00049977 (W 0.000314535) | 0.798075 ± 0.0124001 (W 0.121119) | 0.29694 ± 0.00245704 (W 0.00167958) | 🔵 colmat 7.63× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 0.677097 ± 0.00418874 (W 0.0041974) | 1.15148 ± 0.0047932 (W 0.00893292) | 0.890841 ± 0.00195865 (W 0.00410093) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031789 ± 0.000150444 (W 0.000163615) | 0.198754 ± 0.00315291 (W 0.00259783) | 0.082378 ± 0.000917911 (W 0.000927293) | 🔵 colmat 6.25× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.052929 ± 7.23418e-05 (W 0.000140111) | 0.083407 ± 0.00109856 (W 0.00330017) | 0.092158 ± 0.000245024 (W 0.00277907) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.019369 ± 0.000679949 (W 0.00067472) | 0.082107 ± 0.000454023 (W 0.00198782) | 0.077378 ± 0.00038932 (W 0.00194375) | 🔵 colmat 4.24× faster than `faer` | 🔵 colmat 3.99× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.022759 ± 0.000146401 (W 0.000253542) | 0.027959 ± 0.0006 (W 0.00129858) | 0.097107 ± 0.00144042 (W 0.00217034) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 4.27× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 5.7735e-06 (W 2.70185e-05) | 0.00523 ± 0.000276104 (W 0.000317818) | 0.00489 ± 0.000136504 (W 0.000113798) | 🔵 colmat 8.30× faster than `faer` | 🔵 colmat 7.76× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00328 ± 0.000128582 (W 6.14003e-05) | 0.00532 ± 0.000357957 (W 0.000705372) | 0.006569 ± 0.000461592 (W 0.000255063) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00388 ± 8.0829e-05 (W 7.66159e-05) | 0.00718 ± 0.000227597 (W 0.000434412) | 0.00869 ± 0.000320354 (W 0.000482713) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00476 ± 0.000135031 (W 0.000110318) | 0.01063 ± 0.000487996 (W 0.000390385) | 0.01209 ± 0.000256028 (W 0.000149774) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00862 ± 0.000164621 (W 7.43922e-05) | 0.02004 ± 5.9808e-05 (W 0.000666934) | 0.02613 ± 0.000389834 (W 0.000371562) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01649 ± 7.62911e-05 (W 0.000233778) | 0.394357 ± 0.00412209 (W 0.00700996) | 0.051078 ± 0.00044 (W 0.000290737) | 🔵 colmat 23.91× faster than `faer` | 🔵 colmat 3.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044349 ± 0.000306219 (W 0.000255686) | 0.642699 ± 0.00130981 (W 0.00687939) | 0.124356 ± 0.000581292 (W 0.00143991) | 🔵 colmat 14.49× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.104026 ± 0.000439739 (W 0.000518164) | 0.874461 ± 0.0834965 (W 0.140187) | 0.2954 ± 0.00202693 (W 0.00199158) | 🔵 colmat 8.41× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.675519 ± 0.000291589 (W 0.00420563) | 1.15634 ± 0.0119815 (W 0.00768248) | 0.892912 ± 0.00453987 (W 0.00432052) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.026319 ± 0.000430155 (W 9.37294e-05) | 0.475365 ± 0.00478905 (W 0.0285595) | 0.175074 ± 0.00184148 (W 0.00124561) | 🔵 colmat 18.06× faster than `faer` | 🔵 colmat 6.65× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.053369 ± 0.0019977 (W 0.000428432) | 0.071868 ± 0.00214996 (W 0.00352474) | 0.149345 ± 0.0040172 (W 0.00711681) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.022459 ± 0.000350286 (W 0.0003733) | 0.028129 ± 0.000306649 (W 0.00175725) | 0.099657 ± 0.00345751 (W 0.00224342) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 4.44× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.018969 ± 0.000410342 (W 0.000436062) | 0.082378 ± 0.0005495 (W 0.000822454) | 0.076288 ± 0.000799867 (W 0.00272305) | 🔵 colmat 4.34× faster than `faer` | 🔵 colmat 4.02× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00315 ± 0.000128582 (W 0.000106439) | 0.00505 ± 0.000195116 (W 0.000382619) | 0.00554 ± 0.000110151 (W 0.00031422) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00383 ± 4.50925e-05 (W 6.59939e-05) | 0.009519 ± 0.000523403 (W 0.000571631) | 0.00795 ± 0.000262298 (W 0.00017693) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0055 ± 0.00012741 (W 0.000125129) | 0.01721 ± 0.000723901 (W 0.000841682) | 0.015449 ± 8.49137e-05 (W 0.000485445) | 🔵 colmat 3.13× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.009919 ± 0.000205159 (W 0.000149731) | 0.021399 ± 0.000139632 (W 0.000361207) | 0.026469 ± 0.000568976 (W 0.000532212) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023649 ± 0.000172143 (W 0.000273313) | 0.030929 ± 8.3865e-05 (W 0.000607882) | 0.062198 ± 0.000416786 (W 0.000730124) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051419 ± 0.000159343 (W 0.000146219) | 0.354519 ± 0.00257078 (W 0.00586076) | 0.148145 ± 0.000318214 (W 0.00127911) | 🔵 colmat 6.89× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.160375 ± 0.000643188 (W 0.000433624) | 0.553322 ± 0.000705887 (W 0.00424874) | 0.434627 ± 0.000160222 (W 0.00257124) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.671169 ± 0.00159234 (W 0.00240433) | 0.968078 ± 0.00118714 (W 0.0231136) | 1.00383 ± 0.00446937 (W 0.00170382) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.85455 ± 0.0036214 (W 0.0048393) | 2.51106 ± 0.0409909 (W 0.309071) | 3.32852 ± 0.0119609 (W 0.0103165) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063928 ± 0.00240346 (W 0.00119345) | 0.30741 ± 0.00423611 (W 0.00324059) | 0.229793 ± 0.000669726 (W 0.00159906) | 🔵 colmat 4.81× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.070788 ± 0.000217332 (W 0.00145007) | 0.153385 ± 0.000674117 (W 0.00263596) | 0.202114 ± 0.000687328 (W 0.00179106) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.052228 ± 0.000456216 (W 0.000143556) | 0.176234 ± 0.0727796 (W 0.0126028) | 0.186324 ± 8.69502e-05 (W 0.000878038) | · | 🔵 colmat 3.57× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052378 ± 5.7735e-05 (W 0.000153001) | 0.064138 ± 0.00097823 (W 0.00135255) | 0.236003 ± 0.00247564 (W 0.00327626) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 4.51× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00274 ± 0.000126623 (W 5.26308e-05) | 0.00532 ± 0.000417413 (W 0.000438867) | 0.00553 ± 0.000222209 (W 0.000170661) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00378 ± 0.000119304 (W 0.000111893) | 0.00953 ± 0.000317832 (W 0.000579534) | 0.00844 ± 0.000219317 (W 0.000307583) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00535 ± 9.16515e-05 (W 7.24569e-05) | 0.016779 ± 0.000418187 (W 0.000563952) | 0.01499 ± 7.75263e-05 (W 0.000418408) | 🔵 colmat 3.14× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.009839 ± 0.0001205 (W 0.000225352) | 0.021329 ± 0.000326492 (W 0.000464264) | 0.026549 ± 0.000285325 (W 0.000453433) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02337 ± 0.000305778 (W 0.000217553) | 0.030459 ± 0.000490951 (W 0.000619511) | 0.062528 ± 0.000221133 (W 0.000649785) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051788 ± 0.000331286 (W 0.000205061) | 0.352409 ± 0.00322578 (W 0.00718889) | 0.148225 ± 0.000774287 (W 0.00154247) | 🔵 colmat 6.80× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.157945 ± 0.00105228 (W 0.0018619) | 0.549553 ± 0.000907888 (W 0.00249528) | 0.434116 ± 0.000978361 (W 0.00322427) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.668159 ± 0.00209739 (W 0.0046692) | 0.97203 ± 0.021227 (W 0.00573438) | 1.03007 ± 0.000713942 (W 0.00278672) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.85729 ± 0.00161933 (W 0.00520747) | 2.50198 ± 0.0152518 (W 0.0600239) | 3.3425 ± 0.00636665 (W 0.0119894) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.059178 ± 4.58258e-05 (W 0.000520317) | 0.980099 ± 0.0934202 (W 0.0518922) | 0.343819 ± 0.000419321 (W 0.00129851) | 🔵 colmat 16.56× faster than `faer` | 🔵 colmat 5.81× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.073438 ± 0.000417413 (W 0.0265584) | 0.194274 ± 0.00463863 (W 0.0145743) | 0.287441 ± 0.0180875 (W 0.00681639) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 3.91× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052468 ± 0.000160407 (W 0.000280951) | 0.061858 ± 0.000381051 (W 0.00211921) | 0.237612 ± 0.000429872 (W 0.00192969) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 4.53× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052628 ± 0.000144222 (W 0.000172117) | 0.173954 ± 0.00223005 (W 0.015673) | 0.185784 ± 0.000212211 (W 0.00104509) | 🔵 colmat 3.31× faster than `faer` | 🔵 colmat 3.53× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `75a502ed5241bf88aaaf98575949fae957512fdc877ba2b901b2d7cdbe86220b`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-mkl-16t --job-id 10949 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T020744Z-p281.6-before-colmat-kernels-mkl-16t/`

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
  - 16T: min 2000000 kHz, mean 2955113.888 kHz, median 2971770.0 kHz; max 56.625 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1153 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (32 sample(s) across 8 cell(s); recorded; run kept).**
</details>

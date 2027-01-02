# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-01T23:47:16.959684Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.59%, worst 11.00% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 4 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.33%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 5.7735e-06 (W 2.88097e-05) | 0.00094 ± 1.1547e-05 (W 2.77489e-05) | 0.00297 ± 5.7735e-06 (W 4.89101e-05) | · | 🔵 colmat 3.06× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006219 ± 4.17971e-05 (W 3.20031e-05) | 0.00622 ± 2.60832e-05 (W 4.74468e-05) | 0.016049 ± 1.70392e-05 (W 4.05869e-05) | · | 🔵 colmat 2.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0198 ± 1.51767e-05 (W 2.76803e-05) | 0.01978 ± 2.52389e-05 (W 4.57526e-05) | 0.041948 ± 0.000103055 (W 4.13679e-05) | · | 🔵 colmat 2.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047848 ± 0.000184464 (W 0.000204893) | 0.047678 ± 8.94446e-05 (W 0.000115876) | 0.110646 ± 9.21973e-05 (W 0.000884633) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.160185 ± 0.000390683 (W 0.00102948) | 0.159805 ± 0.000603517 (W 0.000825136) | 0.32002 ± 0.000113578 (W 0.00104723) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.380828 ± 0.0039952 (W 0.00151569) | 0.382819 ± 0.00305925 (W 0.00150586) | 0.795176 ± 0.00842245 (W 0.00200509) | · | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25013 ± 0.00853971 (W 0.00113996) | 1.25069 ± 0.00164802 (W 0.00105656) | 2.4732 ± 0.00302779 (W 0.00162938) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94148 ± 0.00193678 (W 0.00173263) | 2.93099 ± 0.00940522 (W 0.00326854) | 6.96465 ± 0.0106895 (W 0.00436285) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.0856 ± 0.0324131 (W 0.0166113) | 10.0634 ± 0.014245 (W 0.00607799) | 19.9213 ± 0.0336694 (W 0.145521) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.533923 ± 0.00416449 (W 0.00197723) | 0.525584 ± 0.00651204 (W 0.00164186) | 0.891892 ± 0.00435117 (W 0.00174223) | · | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.493714 ± 0.00349622 (W 0.00353276) | 0.502285 ± 0.00106824 (W 0.00285997) | 1.12753 ± 0.00206685 (W 0.00526696) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.386088 ± 0.00339236 (W 0.00133536) | 0.385078 ± 0.0011218 (W 0.00137907) | 1.01459 ± 0.00562067 (W 0.000818246) | · | 🔵 colmat 2.63× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.414167 ± 0.00132216 (W 0.00140367) | 0.414997 ± 0.00207544 (W 0.0014781) | 0.840034 ± 0.000257099 (W 0.00140808) | · | 🔵 colmat 2.03× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 3.21455e-05 (W 3.39116e-05) | 0.00096 ± 1e-05 (W 3.28634e-05) | 0.003 ± 1.1547e-05 (W 4.9295e-05) | · | 🔵 colmat 3.09× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00626 ± 4.52806e-05 (W 5.44169e-05) | 0.00626 ± 2.08167e-05 (W 4.84768e-05) | 0.016059 ± 3.49333e-05 (W 4.91355e-05) | · | 🔵 colmat 2.57× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019789 ± 3.56417e-05 (W 4.61118e-05) | 0.019919 ± 0.000163707 (W 7.0337e-05) | 0.041859 ± 3.46458e-05 (W 4.62309e-05) | · | 🔵 colmat 2.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047838 ± 0.000194517 (W 8.85116e-05) | 0.047758 ± 4.0129e-05 (W 0.000635436) | 0.111557 ± 3.04467e-05 (W 0.000336941) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.160055 ± 0.000304467 (W 0.00105999) | 0.159715 ± 0.000105357 (W 0.00122547) | 0.32106 ± 0.000378197 (W 0.00133422) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.378488 ± 0.00645094 (W 0.00154724) | 0.383468 ± 0.0014881 (W 0.00120734) | 0.801735 ± 0.000278388 (W 0.00174838) | · | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25373 ± 0.0216634 (W 0.00175907) | 1.25079 ± 0.00251532 (W 0.00198292) | 2.47645 ± 0.00255399 (W 0.00275672) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94606 ± 0.00193662 (W 0.00205397) | 2.94086 ± 0.00641412 (W 0.0027551) | 6.88107 ± 0.174768 (W 0.014415) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.1246 ± 0.0379962 (W 0.00962985) | 10.0857 ± 0.0304701 (W 0.0066327) | 20.1626 ± 0.207585 (W 0.183349) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.353849 ± 0.00413552 (W 0.00185647) | 0.348749 ± 0.00106533 (W 0.00141343) | 1.57969 ± 0.00298172 (W 0.00110653) | · | 🔵 colmat 4.46× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.509354 ± 0.000967747 (W 0.00200493) | 0.500794 ± 0.000463069 (W 0.00392783) | 1.12695 ± 0.0125127 (W 0.0593461) | · | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.413697 ± 0.00144357 (W 0.0014312) | 0.413237 ± 0.0129254 (W 0.00164555) | 0.839324 ± 0.00211762 (W 0.000890225) | · | 🔵 colmat 2.03× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.383668 ± 0.000529937 (W 0.00111278) | 0.385978 ± 0.00104484 (W 0.00150294) | 1.01195 ± 0.00145161 (W 0.00127737) | · | 🔵 colmat 2.64× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0033 ± 2.08167e-05 (W 2.80571e-05) | 0.00326 ± 5.7735e-07 (W 3.04007e-05) | 0.00747 ± 2.64575e-05 (W 7.43115e-05) | · | 🔵 colmat 2.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.02341 ± 6.76782e-05 (W 6.74107e-05) | 0.023409 ± 3.56417e-05 (W 5.38814e-05) | 0.054908 ± 0.000606647 (W 0.000368246) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077668 ± 0.000346555 (W 5.78559e-05) | 0.077657 ± 0.00010982 (W 0.0010798) | 0.181094 ± 0.00379453 (W 0.00199522) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.187104 ± 0.000401497 (W 0.00103776) | 0.186444 ± 0.00137557 (W 0.00112139) | 0.426036 ± 0.00699178 (W 0.00381133) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.61461 ± 0.00205434 (W 0.00170863) | 0.61367 ± 0.00266549 (W 0.00117043) | 1.42052 ± 0.00204609 (W 0.00485135) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.47297 ± 0.00788268 (W 0.00195109) | 1.47053 ± 0.00520756 (W 0.0018631) | 3.3675 ± 0.000329212 (W 0.00955377) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.86093 ± 0.00493132 (W 0.00264287) | 4.8547 ± 0.0070863 (W 0.0046554) | 11.2734 ± 0.00983481 (W 0.0294863) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5137 ± 0.0166237 (W 0.0068197) | 11.5333 ± 0.0192065 (W 0.00778633) | 26.6866 ± 0.0383975 (W 0.0209974) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.6808 ± 0.139553 (W 0.0287708) | 39.6403 ± 0.113106 (W 0.0449746) | 91.1662 ± 0.134493 (W 0.0405054) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.48346 ± 0.0066835 (W 0.00253639) | 1.49671 ± 0.0101397 (W 0.00152223) | 3.64264 ± 0.0129425 (W 0.00852502) | · | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.70395 ± 0.0303016 (W 0.0313168) | 1.60407 ± 0.00175472 (W 0.00262979) | 3.90544 ± 0.00361705 (W 0.0103404) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.4933 ± 0.0054759 (W 0.00218583) | 1.49141 ± 0.00244959 (W 0.00186444) | 3.42542 ± 0.00709045 (W 0.00781826) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51564 ± 0.00734275 (W 0.00179238) | 1.51565 ± 0.0149439 (W 0.00170447) | 3.56704 ± 0.00793866 (W 0.00953728) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0033 ± 2.08167e-05 (W 3.04959e-05) | 0.00327 ± 1.1547e-05 (W 3.40617e-05) | 0.00745 ± 3.78594e-05 (W 5.48935e-05) | · | 🔵 colmat 2.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023469 ± 0.000113271 (W 5.95248e-05) | 0.023469 ± 3.98372e-05 (W 4.54225e-05) | 0.054878 ± 0.00069 (W 0.000598742) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077538 ± 0.000162687 (W 8.51833e-05) | 0.077377 ± 0.000352406 (W 8.98571e-05) | 0.179044 ± 0.00277528 (W 0.00212311) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.184315 ± 0.00194286 (W 0.00115244) | 0.188154 ± 0.000472582 (W 0.00037466) | 0.433446 ± 0.00143389 (W 0.00373237) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.613671 ± 0.00390411 (W 0.00115378) | 0.618611 ± 0.00346669 (W 0.00171614) | 1.43529 ± 0.00383959 (W 0.00924895) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.46876 ± 0.00641851 (W 0.00635818) | 1.46549 ± 0.0049353 (W 0.00333025) | 3.42411 ± 0.00383818 (W 0.00919654) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.85515 ± 0.0114678 (W 0.00185156) | 4.85746 ± 0.00273061 (W 0.00176953) | 11.2841 ± 0.0218565 (W 0.025721) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5275 ± 0.0262869 (W 0.00787168) | 11.5382 ± 0.00149856 (W 0.0111109) | 27.0118 ± 0.0458411 (W 0.0547688) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.7311 ± 0.0763128 (W 0.0324623) | 39.6648 ± 0.132698 (W 0.0183603) | 91.0443 ± 0.198895 (W 0.0828358) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35385 ± 0.00444518 (W 0.00151754) | 1.3516 ± 0.00295594 (W 0.0017459) | 3.48876 ± 0.00767114 (W 0.00400403) | · | 🔵 colmat 2.58× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.60377 ± 0.00960542 (W 0.00194254) | 1.59732 ± 0.00470278 (W 0.00261851) | 3.87697 ± 0.0101572 (W 0.0159246) | · | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.51267 ± 0.00407059 (W 0.0104192) | 1.52787 ± 0.00793328 (W 0.00190061) | 3.77777 ± 0.00846223 (W 0.010284) | · | 🔵 colmat 2.50× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48212 ± 0.000537963 (W 0.00282711) | 1.49572 ± 0.00183165 (W 0.00173445) | 3.43419 ± 0.00637724 (W 0.00899232) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 5.7735e-06 (W 2.96648e-05) | 0.00054 ± 1.1547e-05 (W 2.94958e-05) | 0.00116 ± 1.73205e-05 (W 4.12311e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.99 of the difference) | 🔵 colmat 2.04× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00307 ± 3.51188e-05 (W 3.12922e-05) | 0.00305 ± 9.50438e-06 (W 4.33959e-05) | 0.007459 ± 3.78594e-05 (W 0.000108809) | · | 🔵 colmat 2.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00985 ± 1.48436e-05 (W 3.38851e-05) | 0.009819 ± 2.52389e-05 (W 3.56371e-05) | 0.023679 ± 0.000209381 (W 0.000305765) | · | 🔵 colmat 2.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024309 ± 7.20208e-05 (W 0.000225828) | 0.024249 ± 0.000235026 (W 0.000154156) | 0.054219 ± 0.0001249 (W 0.00106252) | · | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077458 ± 0.000207558 (W 5.31441e-05) | 0.077778 ± 0.000126361 (W 0.000827184) | 0.179705 ± 0.000631855 (W 0.00207195) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.185984 ± 0.000427197 (W 0.00110891) | 0.185454 ± 0.000277128 (W 0.00130095) | 0.427116 ± 0.00334942 (W 0.00452565) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.621501 ± 0.00202666 (W 0.00139265) | 0.62081 ± 0.00454656 (W 0.00165818) | 1.43355 ± 0.00648105 (W 0.00244732) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.45629 ± 0.00147751 (W 0.00161983) | 1.45959 ± 0.00223433 (W 0.00153582) | 3.36049 ± 0.00463599 (W 0.0101185) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.97765 ± 0.0298736 (W 0.00258061) | 5.01992 ± 0.0267067 (W 0.00590384) | 11.2587 ± 0.0163708 (W 0.0129739) | · | 🔵 colmat 2.26× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.235633 ± 0.000939521 (W 0.00142065) | 0.238083 ± 0.00249834 (W 0.0012069) | 0.483914 ± 0.00347467 (W 0.00272708) | · | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.193294 ± 0.000802517 (W 0.00109511) | 0.200254 ± 0.0040318 (W 0.001141) | 0.443217 ± 0.00125509 (W 0.00196971) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.184644 ± 0.00249447 (W 0.000857718) | 0.184084 ± 0.000423596 (W 0.00107728) | 0.452946 ± 0.00218696 (W 0.00103253) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.209483 ± 0.00254514 (W 0.00159631) | 0.212443 ± 0.0122294 (W 0.00167285) | 0.528794 ± 0.00294626 (W 0.0026404) | · | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 1.1547e-05 (W 2.50998e-05) | 0.00053 ± 5.7735e-06 (W 3.20936e-05) | 0.00114 ± 1.1547e-05 (W 4.9295e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.80 of the difference) | 🔵 colmat 2.00× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003049 ± 5.50757e-06 (W 2.95161e-05) | 0.00305 ± 5.7735e-06 (W 2.79285e-05) | 0.00748 ± 5.03322e-05 (W 0.000114469) | · | 🔵 colmat 2.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00988 ± 3.56417e-05 (W 3.47462e-05) | 0.009869 ± 1.95021e-05 (W 3.75007e-05) | 0.023629 ± 0.000221699 (W 0.000254451) | · | 🔵 colmat 2.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024429 ± 0.000162583 (W 0.000133732) | 0.02464 ± 0.000100732 (W 0.000182324) | 0.055958 ± 0.000654734 (W 0.000870592) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077668 ± 0.0001823 (W 0.00117297) | 0.077377 ± 0.000220303 (W 6.12968e-05) | 0.180684 ± 0.000580799 (W 0.00286744) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.185954 ± 0.000457967 (W 0.000731188) | 0.186514 ± 0.000635715 (W 0.00116465) | 0.429326 ± 0.000834626 (W 0.00323788) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.622271 ± 0.00262595 (W 0.00116481) | 0.620671 ± 0.00317954 (W 0.00182265) | 1.42824 ± 0.00250089 (W 0.00588411) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.45623 ± 0.000582266 (W 0.0015668) | 1.4588 ± 0.00204115 (W 0.00161922) | 3.3795 ± 0.0103842 (W 0.0126868) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03505 ± 0.0406907 (W 0.00582391) | 4.98497 ± 0.0235803 (W 0.00294428) | 11.2744 ± 0.0255048 (W 0.0161405) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.335379 ± 0.00123961 (W 0.00110715) | 0.33508 ± 0.000336779 (W 0.00124622) | 0.509854 ± 0.00176859 (W 0.00195763) | · | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.216783 ± 0.000436616 (W 0.00166031) | 0.220794 ± 0.00567094 (W 0.00127718) | 1.0456 ± 0.00398043 (W 0.00601138) | · | 🔵 colmat 4.82× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.206424 ± 0.000839059 (W 0.00092166) | 0.206414 ± 0.000881862 (W 0.00122841) | 0.528893 ± 0.00132455 (W 0.0032651) | · | 🔵 colmat 2.56× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.184395 ± 0.00021362 (W 0.000925268) | 0.185884 ± 0.000495177 (W 0.00113717) | 0.456906 ± 0.00392956 (W 0.00326409) | · | 🔵 colmat 2.48× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00164 ± 5.7735e-06 (W 3.43511e-05) | 0.001639 ± 1.51767e-05 (W 3.36333e-05) | 0.00372 ± 1.1547e-05 (W 4.13667e-05) | · | 🔵 colmat 2.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01224 ± 5.7735e-06 (W 0.000995661) | 0.012199 ± 4.16333e-05 (W 4.39124e-05) | 0.027209 ± 0.000631295 (W 0.000620822) | · | 🔵 colmat 2.22× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038669 ± 6.08276e-05 (W 5.15383e-05) | 0.038659 ± 6.08276e-06 (W 4.65317e-05) | 0.089567 ± 0.000947066 (W 0.00110877) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090837 ± 0.000198948 (W 0.00010043) | 0.090707 ± 0.00031749 (W 3.83836e-05) | 0.210144 ± 0.000717057 (W 0.00225748) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.306281 ± 0.00117455 (W 0.00129794) | 0.306331 ± 0.00129358 (W 0.00130968) | 0.712957 ± 0.00378942 (W 0.00842972) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.730277 ± 0.000857574 (W 0.00118641) | 0.731097 ± 0.00501297 (W 0.00746853) | 1.67437 ± 0.00709251 (W 0.0110985) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.43145 ± 0.0021181 (W 0.00173863) | 2.43248 ± 0.00335513 (W 0.00251845) | 5.62396 ± 0.0135526 (W 0.0220268) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.74847 ± 0.0228227 (W 0.00291134) | 5.73466 ± 0.00972767 (W 0.00385955) | 13.318 ± 0.00263769 (W 0.0281385) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.5642 ± 0.0152936 (W 0.0120441) | 19.5746 ± 0.0366722 (W 0.00931642) | 44.9249 ± 0.0428939 (W 0.0812581) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.761776 ± 0.00208583 (W 0.00222202) | 0.763106 ± 0.000777365 (W 0.00117304) | 1.74924 ± 0.00742362 (W 0.0029466) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.799485 ± 0.00165715 (W 0.00220697) | 0.799205 ± 0.00184177 (W 0.00574657) | 1.94423 ± 0.0449226 (W 0.0174778) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.773456 ± 0.00314616 (W 0.0013605) | 0.771017 ± 0.0047555 (W 0.00112685) | 1.72534 ± 0.00149221 (W 0.00480722) | · | 🔵 colmat 2.23× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.760476 ± 0.001005 (W 0.00224801) | 0.759116 ± 0.00565355 (W 0.00153126) | 1.88928 ± 0.00419633 (W 0.00644991) | · | 🔵 colmat 2.48× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001629 ± 5.50757e-06 (W 2.73861e-05) | 0.00161 ± 5.7735e-06 (W 2.28035e-05) | 0.003739 ± 1.67432e-05 (W 5.06182e-05) | · | 🔵 colmat 2.30× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01219 ± 1.57162e-05 (W 2.96193e-05) | 0.0122 ± 9.48174e-05 (W 4.79197e-05) | 0.027709 ± 0.000284312 (W 0.00031348) | · | 🔵 colmat 2.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038768 ± 4.12351e-05 (W 0.00103155) | 0.038719 ± 5.95007e-05 (W 4.04747e-05) | 0.089668 ± 0.00028006 (W 0.00179045) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090907 ± 7.81025e-05 (W 8.46759e-05) | 0.090817 ± 0.000207534 (W 6.98584e-05) | 0.212663 ± 0.000729596 (W 0.00403613) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.305041 ± 0.000981626 (W 0.00128722) | 0.30613 ± 0.000955202 (W 0.000827556) | 0.711187 ± 0.00239356 (W 0.0130103) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.731237 ± 0.00167015 (W 0.00144373) | 0.731308 ± 0.00121025 (W 0.00170709) | 1.68261 ± 0.00758153 (W 0.0106183) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.43069 ± 0.00623431 (W 0.0031096) | 2.4301 ± 0.00140418 (W 0.00142658) | 5.63125 ± 0.0113891 (W 0.0220042) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.72918 ± 0.00600814 (W 0.00991785) | 5.73726 ± 0.0358586 (W 0.0123016) | 13.532 ± 0.107681 (W 0.040708) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.5657 ± 0.0206366 (W 0.0281129) | 19.585 ± 0.0182215 (W 0.0131586) | 44.9863 ± 0.0511952 (W 0.0564601) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.795645 ± 0.00137556 (W 0.00126164) | 0.796055 ± 0.00171852 (W 0.00151477) | 1.74771 ± 0.00254424 (W 0.00354563) | · | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.801335 ± 0.002579 (W 0.00174735) | 0.797955 ± 0.00438184 (W 0.00403721) | 1.94516 ± 0.00199676 (W 0.0601441) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.762516 ± 0.00366246 (W 0.00145929) | 0.763297 ± 0.00600515 (W 0.00120237) | 1.88691 ± 0.0059462 (W 0.0130647) | · | 🔵 colmat 2.47× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.770916 ± 0.00168389 (W 0.00174437) | 0.769886 ± 0.00391619 (W 0.000964609) | 1.7255 ± 0.00113956 (W 0.00415942) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-mkl-1t --job-id 10946 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270101T234015Z-p281.6-before-colmat-kernels-mkl-1t/`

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
  - 1T: min 2961300 kHz, mean 2977944.854 kHz, median 2977930.0 kHz; max 41 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1395 sample(s))
</details>

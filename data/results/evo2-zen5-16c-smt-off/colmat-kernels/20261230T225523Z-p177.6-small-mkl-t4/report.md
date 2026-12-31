# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-30T23:59:36.818178Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.83%, worst 412.80% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 198 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.44%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00125 ± 0 (W 1.78885e-05) | 0.00206 ± 5.1316e-05 (W 0.000150732) | 0.00357 ± 6.50641e-05 (W 7.29877e-05) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00265 ± 2.5632e-05 (W 6.49615e-05) | 0.011659 ± 0.000258529 (W 0.00067843) | 0.009509 ± 3.78594e-05 (W 8.03691e-05) | 🔵 colmat 4.40× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006149 ± 3.09892e-05 (W 4.41848e-05) | 0.037148 ± 0.00899082 (W 0.00922821) | 0.014499 ± 1.58219e-05 (W 8.68291e-05) | 🔵 colmat 6.04× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.014179 ± 4.00042e-05 (W 9.85307e-05) | 0.032309 ± 0.00999171 (W 0.0063425) | 0.037929 ± 0.000190841 (W 0.000240725) | · | 🔵 colmat 2.68× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042339 ± 6.02771e-05 (W 9.60536e-05) | 0.078387 ± 0.00143476 (W 0.00231375) | 0.091057 ± 0.000362905 (W 0.000280089) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.098017 ± 0.000450256 (W 0.000220507) | 0.117676 ± 0.006105 (W 0.0141593) | 0.233082 ± 0.000325485 (W 0.000787497) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.72 of the difference) | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32586 ± 0.00341211 (W 0.000679544) | 0.332009 ± 0.00078059 (W 0.00341705) | 0.672578 ± 0.00383902 (W 0.00167093) | · | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.786435 ± 0.00231485 (W 0.00373491) | 0.786463 ± 0.00170235 (W 0.00204485) | 2.26494 ± 0.1328 (W 0.00761921) | · | 🔵 colmat 2.88× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.60781 ± 0.00506732 (W 0.00372387) | 2.62219 ± 0.0071166 (W 0.00837693) | 5.17528 ± 0.0191264 (W 0.0150232) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.134196 ± 0.00113 (W 0.00060082) | 0.186614 ± 0.000266521 (W 0.00109058) | 0.254932 ± 0.000754343 (W 0.00130555) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.162395 ± 0.0102695 (W 0.00970107) | 0.209754 ± 0.00115254 (W 0.000971509) | 0.336769 ± 0.000997146 (W 0.000993479) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100786 ± 0.00213196 (W 0.000101041) | 0.122656 ± 0.000552932 (W 0.00173309) | 0.261742 ± 0.00127735 (W 0.00123585) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.107676 ± 0.000240056 (W 0.00121852) | 0.119106 ± 5.54106e-05 (W 0.000878077) | 0.227373 ± 0.00278514 (W 0.00152208) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00123 ± 2.08167e-05 (W 1.30384e-05) | 0.00209 ± 0.000130128 (W 0.000109681) | 0.00358 ± 6.65833e-05 (W 9.59698e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00259 ± 5.68624e-05 (W 4.03733e-05) | 0.011099 ± 0.00011415 (W 0.00116717) | 0.009389 ± 8.14453e-05 (W 7.53406e-05) | 🔵 colmat 4.29× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00601 ± 3.51188e-05 (W 3.98898e-05) | 0.038449 ± 0.0100068 (W 0.00811941) | 0.01457 ± 4.07063e-05 (W 0.000159064) | 🔵 colmat 6.40× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01418 ± 8.69502e-05 (W 0.000112189) | 0.039428 ± 0.0108455 (W 0.00973742) | 0.037099 ± 7.91854e-05 (W 0.000716312) | 🔵 colmat 2.78× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 2.62× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042278 ± 3.05014e-05 (W 0.00010827) | 0.079258 ± 0.00132924 (W 0.00291502) | 0.091187 ± 0.000131149 (W 0.000966421) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.098416 ± 0.000426951 (W 0.000373103) | 0.125926 ± 0.00974795 (W 0.00477193) | 0.231642 ± 0.000231884 (W 0.000977251) | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 2.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.321089 ± 0.000756131 (W 0.00117095) | 0.329779 ± 0.00185201 (W 0.00383373) | 0.669758 ± 0.00140175 (W 0.00212178) | · | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.787644 ± 0.00135023 (W 0.00213921) | 0.785525 ± 0.000884223 (W 0.00223175) | 2.28513 ± 0.0841185 (W 0.00338174) | · | 🔵 colmat 2.90× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.60349 ± 0.00904144 (W 0.0105751) | 2.62142 ± 0.0048357 (W 0.00624072) | 5.16078 ± 0.00488901 (W 0.0100022) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095977 ± 0.000734938 (W 0.000227304) | 0.402257 ± 0.00134715 (W 0.0107393) | 0.401497 ± 0.00129245 (W 0.00129876) | 🔵 colmat 4.19× faster than `faer` | 🔵 colmat 4.18× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.144876 ± 0.000191547 (W 0.00539521) | 0.185345 ± 0.00191405 (W 0.00230767) | 0.340009 ± 3.46458e-05 (W 0.00150412) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.106766 ± 0.000392726 (W 0.000507643) | 0.119176 ± 0.000485386 (W 0.00153152) | 0.227403 ± 0.00172811 (W 0.00132764) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099917 ± 0.0017554 (W 0.000438577) | 0.122016 ± 0.000147309 (W 0.00195937) | 0.261872 ± 0.000363905 (W 0.000549522) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00173 ± 3.4641e-05 (W 3.96232e-05) | 0.00327 ± 0 (W 2.94958e-05) | 0.008969 ± 3.04467e-05 (W 9.48588e-05) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 5.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.007179 ± 4.59021e-05 (W 3.63634e-05) | 0.020479 ± 0.00100721 (W 0.00195811) | 0.023669 ± 0.000155671 (W 0.000383828) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020829 ± 6.02771e-05 (W 3.33062e-05) | 0.040799 ± 0.0013322 (W 0.00239416) | 0.065368 ± 0.000793494 (W 0.000997368) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047578 ± 0.000118462 (W 9.66866e-05) | 0.065898 ± 0.000340343 (W 0.00228559) | 0.155985 ± 0.000661614 (W 0.000405941) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.156275 ± 0.000256392 (W 0.000348167) | 0.159665 ± 0.000881391 (W 0.00111995) | 0.497464 ± 0.00286971 (W 0.00447178) | · | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.375177 ± 0.00425083 (W 0.00119881) | 0.381627 ± 0.000717765 (W 0.00128332) | 1.23372 ± 0.014471 (W 0.00388351) | · | 🔵 colmat 3.29× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23506 ± 0.00174972 (W 0.00403794) | 1.23189 ± 0.00151261 (W 0.00373662) | 3.83792 ± 0.00665494 (W 0.00735338) | · | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.92164 ± 0.00797968 (W 0.00738304) | 2.91724 ± 0.000288231 (W 0.0025312) | 9.17365 ± 0.0238821 (W 0.0106607) | · | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.05 ± 0.0405113 (W 0.00752766) | 9.95033 ± 0.0314446 (W 0.00853042) | 30.672 ± 0.00925703 (W 0.0217097) | · | 🔵 colmat 3.05× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.389858 ± 0.00309198 (W 0.00166747) | 0.557062 ± 0.00186229 (W 0.00101975) | 1.23783 ± 0.00563667 (W 0.00579434) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.413617 ± 0.0030054 (W 0.00250081) | 0.485604 ± 0.00160093 (W 0.00295957) | 1.35547 ± 0.0033969 (W 0.00588746) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.376408 ± 0.00106115 (W 0.00122134) | 0.409246 ± 0.000482998 (W 0.00299337) | 1.36186 ± 0.00169802 (W 0.00311784) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 3.62× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.384287 ± 0.00068612 (W 0.00175364) | 0.396357 ± 0.00151346 (W 0.00130868) | 1.27178 ± 0.00554444 (W 0.00436355) | · | 🔵 colmat 3.31× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00176 ± 3.66106e-05 (W 3.57771e-05) | 0.00326 ± 1.52753e-05 (W 2.79285e-05) | 0.008929 ± 3.59212e-05 (W 7.72612e-05) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 5.07× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00708 ± 4.3589e-05 (W 2.72819e-05) | 0.020049 ± 0.000747418 (W 0.00166002) | 0.023849 ± 4.6188e-05 (W 0.000322791) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02086 ± 8.44808e-05 (W 5.46196e-05) | 0.042278 ± 0.00404156 (W 0.00120486) | 0.066998 ± 0.0013754 (W 0.00122172) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047448 ± 0.000168049 (W 9.59338e-05) | 0.065567 ± 0.0012832 (W 0.00335925) | 0.154065 ± 0.00131032 (W 0.00200304) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.157245 ± 0.000394631 (W 0.000456235) | 0.159315 ± 0.00102686 (W 0.000788315) | 0.499233 ± 0.00254282 (W 0.0041155) | · | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.372218 ± 0.00235157 (W 0.00128244) | 0.381257 ± 0.000153731 (W 0.00140195) | 1.21712 ± 0.00697108 (W 0.00495991) | · | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23256 ± 0.00257905 (W 0.00462242) | 1.23385 ± 0.00160335 (W 0.00240272) | 3.82814 ± 0.00985574 (W 0.00696627) | · | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.9311 ± 0.0100647 (W 0.00613359) | 2.91919 ± 0.00728248 (W 0.00559744) | 9.09582 ± 0.014296 (W 0.0126892) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.012 ± 0.0225187 (W 0.0139178) | 9.9797 ± 0.031899 (W 0.00995261) | 30.6668 ± 0.0226578 (W 0.0233226) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345319 ± 0.000375899 (W 0.00114531) | 0.982558 ± 0.00482894 (W 0.0178079) | 12.4921 ± 0.0116387 (W 0.0355277) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 36.18× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.408617 ± 0.000879621 (W 0.00185142) | 0.461455 ± 0.00082198 (W 0.00253007) | 1.35788 ± 0.00233261 (W 0.00374668) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.387697 ± 0.00512788 (W 0.00185349) | 0.398428 ± 0.00248971 (W 0.00223257) | 1.22106 ± 0.00689576 (W 0.00551571) | · | 🔵 colmat 3.15× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376408 ± 0.00104314 (W 0.00128677) | 0.409117 ± 0.00192536 (W 0.00359151) | 1.35996 ± 0.0037079 (W 0.00648934) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 3.61× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00066 ± 2.08167e-05 (W 2.88097e-05) | 0.00181 ± 9.29157e-05 (W 0.000127475) | 0.00232 ± 5.1316e-05 (W 9.47164e-05) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0018 ± 7e-05 (W 6.10737e-05) | 0.00554 ± 0.000221209 (W 0.000976036) | 0.00553 ± 0.00013 (W 8.23238e-05) | 🔵 colmat 3.08× faster than `faer` | 🔵 colmat 3.07× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00339 ± 3.46458e-05 (W 3.11641e-05) | 0.01936 ± 0.000200326 (W 0.000624742) | 0.010459 ± 4.90951e-05 (W 8.58272e-05) | 🔵 colmat 5.71× faster than `faer` | 🔵 colmat 3.09× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00697 ± 3.751e-05 (W 2.36685e-05) | 0.044508 ± 0.000836799 (W 0.00507194) | 0.02391 ± 0.000150134 (W 0.000268673) | 🔵 colmat 6.39× faster than `faer` | 🔵 colmat 3.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02141 ± 6.05558e-05 (W 5.43167e-05) | 0.115827 ± 0.00103648 (W 0.0208745) | 0.066648 ± 0.000655769 (W 0.000550362) | 🔵 colmat 5.41× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.050968 ± 0.000286764 (W 0.000365188) | 0.126686 ± 0.00463182 (W 0.0162576) | 0.170224 ± 0.000318005 (W 0.00151711) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158994 ± 0.00024588 (W 0.00117048) | 0.230532 ± 0.0029934 (W 0.00577018) | 0.496694 ± 0.000921027 (W 0.00461236) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.371568 ± 0.00213745 (W 0.0013406) | 0.431727 ± 0.014315 (W 0.022016) | 1.19126 ± 0.0162342 (W 0.00855189) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29517 ± 0.00347714 (W 0.00542098) | 1.29926 ± 0.0072595 (W 0.00343845) | 3.83596 ± 0.00941634 (W 0.00593736) | · | 🔵 colmat 2.96× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063788 ± 0.000832646 (W 0.000270315) | 0.177184 ± 0.000362261 (W 0.000873652) | 0.176604 ± 0.00343374 (W 0.00124039) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.049618 ± 0.00020108 (W 0.000140961) | 0.085977 ± 0.000347635 (W 0.00123858) | 0.154265 ± 0.00168717 (W 0.000937353) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.048358 ± 0.000291834 (W 0.000109407) | 0.061238 ± 0.00033828 (W 0.000560161) | 0.244262 ± 0.00103321 (W 0.00201707) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 5.05× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.054958 ± 0.00178069 (W 0.000200861) | 0.064948 ± 0.000282666 (W 0.00110227) | 0.175945 ± 0.00467111 (W 0.00136476) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 3.20× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1e-05 (W 3.08221e-05) | 0.00165 ± 4.50925e-05 (W 0.000115629) | 0.00236 ± 0.000125831 (W 0.000107331) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 3.75× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00197 ± 5.7735e-06 (W 8.56154e-05) | 0.005839 ± 0.000116663 (W 0.000907656) | 0.00551 ± 3.21455e-05 (W 6.85945e-05) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00343 ± 3.51188e-05 (W 1.87083e-05) | 0.01916 ± 0.000239931 (W 0.000669113) | 0.010459 ± 8.08723e-05 (W 0.000111527) | 🔵 colmat 5.59× faster than `faer` | 🔵 colmat 3.05× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00685 ± 3.60555e-05 (W 4.14512e-05) | 0.045898 ± 0.00118058 (W 0.00437942) | 0.023769 ± 4.16333e-05 (W 0.000337891) | 🔵 colmat 6.70× faster than `faer` | 🔵 colmat 3.47× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021409 ± 7.26659e-05 (W 4.61768e-05) | 0.071828 ± 0.0246559 (W 0.0261809) | 0.066988 ± 0.000607069 (W 0.00116983) | 🔵 colmat 3.36× faster than `faer` (marginal: spread 0.85 of the difference) | 🔵 colmat 3.13× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051438 ± 0.000299388 (W 0.000161299) | 0.117667 ± 0.00572535 (W 0.00836514) | 0.170615 ± 0.000929656 (W 0.00264568) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158284 ± 0.000354679 (W 0.000313154) | 0.228552 ± 0.00229319 (W 0.00623006) | 0.497574 ± 0.0011088 (W 0.00268107) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.372238 ± 0.00128176 (W 0.00129387) | 0.447566 ± 0.0145423 (W 0.0144197) | 1.21403 ± 0.0139715 (W 0.00325478) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29793 ± 0.00901558 (W 0.00625647) | 1.29737 ± 0.00226525 (W 0.00871886) | 3.83615 ± 0.00212294 (W 0.00523789) | · | 🔵 colmat 2.96× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084938 ± 0.000304183 (W 0.000157287) | 0.242443 ± 0.000544564 (W 0.00131415) | 0.517853 ± 0.00404119 (W 0.00175599) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 6.10× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.057079 ± 0.000287698 (W 0.000144056) | 0.067048 ± 0.000445945 (W 0.000808455) | 0.357528 ± 0.00336868 (W 0.00407488) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 6.26× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.052029 ± 0.000935712 (W 0.000239228) | 0.065668 ± 0.000166533 (W 0.00196213) | 0.176744 ± 0.00142019 (W 0.00231396) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.40× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.048198 ± 0.000155671 (W 6.68581e-05) | 0.060268 ± 0.000431316 (W 0.00121358) | 0.245472 ± 0.000777003 (W 0.000954851) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 5.09× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00165 ± 4.04145e-05 (W 2.34521e-05) | 0.00283 ± 2e-05 (W 0.000128141) | 0.00367 ± 0.00011662 (W 5.78463e-05) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00392 ± 9.39521e-05 (W 4.32435e-05) | 0.01352 ± 0.000545133 (W 0.000618215) | 0.012869 ± 0.00016792 (W 0.000205702) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01085 ± 8.45596e-05 (W 2.49058e-05) | 0.044018 ± 0.000497591 (W 0.000447334) | 0.033908 ± 4.95681e-05 (W 0.000610345) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025249 ± 2.88675e-05 (W 0.000922464) | 0.040989 ± 0.00526067 (W 0.0035371) | 0.084547 ± 0.00068792 (W 0.00140154) | 🔵 colmat 1.62× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 3.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078227 ± 0.000220636 (W 0.000100927) | 0.108777 ± 0.00109555 (W 0.00241447) | 0.248872 ± 0.00105 (W 0.0039064) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.184364 ± 0.000747061 (W 0.00105291) | 0.211663 ± 0.000735452 (W 0.00621778) | 0.60099 ± 0.00289756 (W 0.00417762) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.61686 ± 0.00194452 (W 0.00141706) | 0.61708 ± 0.000424323 (W 0.00174177) | 1.93164 ± 0.00461114 (W 0.00639491) | · | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.47862 ± 0.00160295 (W 0.00388909) | 1.47827 ± 0.00267974 (W 0.00353976) | 4.75405 ± 0.0297297 (W 0.00498064) | · | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.95122 ± 0.00912857 (W 0.00563189) | 4.94782 ± 0.0062225 (W 0.00386334) | 15.1694 ± 0.0145712 (W 0.0343103) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209493 ± 0.000764918 (W 0.00136651) | 0.282081 ± 0.000310859 (W 0.000930763) | 0.604241 ± 0.000636108 (W 0.00247918) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.207583 ± 0.000919418 (W 0.0016076) | 0.264221 ± 0.00133593 (W 0.0109386) | 0.687648 ± 0.000938314 (W 0.0014046) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.197144 ± 0.00289726 (W 0.00183437) | 0.217102 ± 0.00128556 (W 0.00198065) | 0.681118 ± 0.00233017 (W 0.00224907) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.45× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195454 ± 0.00131341 (W 0.00120829) | 0.205633 ± 0.000602719 (W 0.00189495) | 0.60984 ± 0.000281017 (W 0.00564788) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 3.12× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00141 ± 3.4641e-05 (W 3.56371e-05) | 0.00278 ± 3.49333e-05 (W 0.000101263) | 0.00364 ± 5.08626e-05 (W 8.8713e-05) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00392 ± 5e-05 (W 2.77489e-05) | 0.013829 ± 0.000225744 (W 0.000687395) | 0.01273 ± 7.37111e-05 (W 0.000142181) | 🔵 colmat 3.53× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010809 ± 8.16721e-05 (W 0.000935666) | 0.043919 ± 0.000197122 (W 0.00832017) | 0.033929 ± 0.000346747 (W 0.000507267) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025409 ± 4.93288e-05 (W 9.23645e-05) | 0.055358 ± 0.00103535 (W 0.0082765) | 0.084827 ± 0.000606658 (W 0.00139596) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.078237 ± 0.000167432 (W 0.000129055) | 0.109846 ± 0.00159358 (W 0.00235176) | 0.248452 ± 0.000889401 (W 0.00332052) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.184404 ± 0.000713045 (W 0.000852332) | 0.212753 ± 0.00350709 (W 0.00584667) | 0.59696 ± 0.00547386 (W 0.00418119) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.24× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.61802 ± 0.00129387 (W 0.00195263) | 0.61852 ± 0.000624526 (W 0.0014467) | 1.92565 ± 0.00581012 (W 0.00544066) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.48213 ± 0.00253088 (W 0.00431438) | 1.48031 ± 0.00151987 (W 0.0027247) | 4.65553 ± 0.00623648 (W 0.0157947) | · | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.95483 ± 0.00268875 (W 0.00901614) | 4.94313 ± 0.00342561 (W 0.0164983) | 15.1514 ± 0.0138359 (W 0.0231549) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202363 ± 0.000334515 (W 0.00129636) | 0.516793 ± 0.00251302 (W 0.00429723) | 0.968369 ± 0.00483711 (W 0.00370272) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 4.79× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.205913 ± 0.000571577 (W 0.00149924) | 0.232863 ± 0.000429302 (W 0.00173211) | 0.674288 ± 0.000521236 (W 0.00191199) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.194584 ± 0.000533573 (W 0.00102208) | 0.204293 ± 0.000946753 (W 0.00117375) | 0.60634 ± 0.0136358 (W 0.00264296) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.197914 ± 0.00258746 (W 0.00119428) | 0.217063 ± 0.00180528 (W 0.00105535) | 0.680459 ± 0.00105506 (W 0.00152713) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00449 ± 4.3589e-05 (W 5.743e-05) | 0.00527 ± 2.5632e-05 (W 4.81664e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00586 ± 3.01164e-05 (W 6.31997e-05) | 0.0049 ± 4.6188e-05 (W 4.10024e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0174 ± 8.62168e-05 (W 0.00019341) | 0.023619 ± 9.07377e-05 (W 0.000873929) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020209 ± 0.000114893 (W 0.000150134) | 0.01968 ± 0.000153266 (W 0.000200051) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042469 ± 0.000497293 (W 0.000903608) | 0.057019 ± 0.000135709 (W 0.000590106) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.041229 ± 0.0005231 (W 0.000131989) | 0.048279 ± 0.000355144 (W 0.00133795) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074128 ± 0.000766442 (W 0.00134786) | 0.178164 ± 0.00032187 (W 0.00189179) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070658 ± 0.00099594 (W 0.00116724) | 0.094757 ± 0.00109842 (W 0.00217416) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.223142 ± 0.000688433 (W 0.00175601) | 1.53187 ± 0.00980468 (W 0.0315816) | - | 🔵 colmat 6.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.439326 ± 0.00229635 (W 0.0021221) | 0.498683 ± 0.0170197 (W 0.0145899) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.953819 ± 0.00444453 (W 0.0024217) | 9.72035 ± 0.123804 (W 0.340002) | - | 🔵 colmat 10.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.86401 ± 0.0189765 (W 0.00461967) | 3.89874 ± 0.0157828 (W 0.0551665) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.176085 ± 0.000649962 (W 0.00118523) | 0.595433 ± 0.00172192 (W 0.00801555) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.186164 ± 0.00456595 (W 0.0010482) | 0.275191 ± 0.00214855 (W 0.00293729) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.68376 ± 0.00754494 (W 0.00559093) | 22.2953 ± 0.0632633 (W 0.0764181) | - | 🔵 colmat 8.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.4572 ± 0.0491681 (W 0.0504267) | 7.97887 ± 0.0158148 (W 0.0157531) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.63487 ± 0.0118665 (W 0.0026218) | 34.6463 ± 7.81176 (W 0.363548) | - | 🔵 colmat 21.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.87916 ± 0.0568564 (W 0.0464012) | 8.70064 ± 1.87672 (W 0.601699) | - | 🔵 colmat 2.24× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.076888 ± 0.00109242 (W 0.00133053) | 0.661881 ± 0.00240274 (W 0.259792) | - | 🔵 colmat 8.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.138896 ± 0.0026157 (W 0.000812785) | 0.236513 ± 0.00802965 (W 0.0130646) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00682 ± 2.46374e-05 (W 3.06627e-05) | 0.00592 ± 0.000120625 (W 3.03183e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008519 ± 0.000196876 (W 7.00021e-05) | 0.00715 ± 0.000358734 (W 5.48015e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030279 ± 0.000193132 (W 5.59464e-05) | 0.027929 ± 0.000109697 (W 4.3359e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.036508 ± 0.000536731 (W 0.000378196) | 0.031089 ± 8.3865e-05 (W 8.21584e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.098477 ± 0.000840972 (W 0.00110564) | 0.079958 ± 0.000485723 (W 9.14675e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.118607 ± 0.0015785 (W 0.00187514) | 0.089117 ± 0.00028746 (W 0.00115351) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.186694 ± 0.0010982 (W 0.00141537) | 0.217603 ± 0.000824035 (W 0.0012454) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.201174 ± 0.000679375 (W 0.000864862) | 0.206213 ± 0.0007283 (W 0.001297) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.751126 ± 0.035397 (W 0.00249515) | 2.13874 ± 0.00691592 (W 0.00339496) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.909081 ± 0.00219084 (W 0.00555916) | 1.84224 ± 0.0255902 (W 0.00552256) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.52317 ± 0.0156861 (W 0.00380821) | 12.532 ± 0.0284952 (W 0.0132144) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.09447 ± 0.0129058 (W 0.0075345) | 12.9623 ± 0.682725 (W 0.0184792) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.338569 ± 0.00377655 (W 0.00306107) | 0.822983 ± 0.00451363 (W 0.00472727) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.340872 ± 0.00192606 (W 0.00199839) | 0.544304 ± 0.00401808 (W 0.00601012) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.66909 ± 0.0156352 (W 0.0178297) | 32.4434 ± 0.119127 (W 0.0710429) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.6577 ± 0.02912 (W 0.0224428) | 15.9262 ± 1.3418 (W 0.0190266) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.29763 ± 0.010759 (W 0.0160914) | 10.4318 ± 0.0373737 (W 0.0129002) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.674 ± 0.0591823 (W 0.0310396) | 30.9333 ± 5.79187 (W 1.86496) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.237433 ± 0.00192475 (W 0.00177494) | 0.515362 ± 0.00137283 (W 0.00158378) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.371378 ± 0.0016047 (W 0.00155798) | 0.818824 ± 0.00525258 (W 0.00392388) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00254 ± 0.00011682 (W 2.23875e-05) | 0.00266 ± 2.08167e-05 (W 1.94936e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00218 ± 3.51188e-05 (W 3.56371e-05) | 0.00214 ± 0.00010116 (W 2.58844e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008559 ± 6.0803e-05 (W 3.03677e-05) | 0.018989 ± 6.06658e-05 (W 0.000115197) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007619 ± 2.95014e-05 (W 4.51907e-05) | 0.00999 ± 1.76163e-05 (W 4.15596e-05) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018729 ± 6.40859e-05 (W 6.41888e-05) | 0.032059 ± 0.000135769 (W 0.0279491) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01783 ± 2.08167e-05 (W 7.84238e-05) | 0.02311 ± 0.00022902 (W 0.000166452) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029749 ± 0.000655515 (W 6.50385e-05) | 0.125706 ± 0.00047085 (W 0.051905) | - | 🔵 colmat 4.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034149 ± 6.65833e-05 (W 0.000262351) | 0.048098 ± 0.00174161 (W 0.00144316) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.100777 ± 0.000387857 (W 0.000423178) | 0.367508 ± 0.0266614 (W 0.0298394) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.130436 ± 0.00210588 (W 0.000293822) | 0.240932 ± 0.00476624 (W 0.00890074) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.413217 ± 0.00224446 (W 0.00252339) | 1.33744 ± 0.0255084 (W 0.0557874) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.528283 ± 0.00325319 (W 0.00225398) | 1.45052 ± 0.00607331 (W 0.0213337) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00053 ± 1.1547e-05 (W 1.78885e-05) | 0.00046 ± 1e-05 (W 1.30384e-05) | 0.00035 ± 5.7735e-06 (W 1.73205e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.51× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00112 ± 1.52753e-05 (W 1.75841e-05) | 0.000989 ± 5.50757e-06 (W 1.92666e-05) | 0.000739 ± 1.00167e-05 (W 1.73205e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.52× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00184 ± 1.52753e-05 (W 3.03315e-05) | 0.00171 ± 2.64575e-05 (W 2.40832e-05) | 0.00123 ± 1e-05 (W 1.78885e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.50× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00304 ± 1.52753e-05 (W 3.63318e-05) | 0.00292 ± 0.00016202 (W 4.50555e-05) | 0.00182 ± 5.7735e-06 (W 1.30384e-05) | · | 🔴 colmat 1.67× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00794 ± 6e-05 (W 0.00010757) | 0.00764 ± 7.55447e-05 (W 4.69915e-05) | 0.00521 ± 3.21455e-05 (W 3.04335e-05) | · | 🔴 colmat 1.52× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01956 ± 0.000138818 (W 0.000121829) | 0.020079 ± 0.000106397 (W 0.000231761) | 0.02015 ± 0.000904915 (W 0.000125133) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00486 ± 1.58219e-05 (W 4.40023e-05) | 0.00571 ± 8.54225e-05 (W 3.30484e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00674 ± 3.51188e-05 (W 2.80393e-05) | 0.00557 ± 5.7735e-06 (W 5.71839e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01643 ± 0.000121244 (W 0.000329145) | 0.024739 ± 0.000113725 (W 0.000105888) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021609 ± 6.245e-05 (W 7.78608e-05) | 0.019759 ± 0.000215019 (W 0.000465452) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034729 ± 0.000153731 (W 0.000465263) | 0.055478 ± 0.000145717 (W 0.000392785) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049559 ± 0.000778235 (W 0.000378026) | 0.046439 ± 0.000430663 (W 0.00150415) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.057338 ± 0.000494874 (W 0.000445253) | 0.138286 ± 0.00118435 (W 0.00185974) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.070717 ± 0.000133418 (W 0.000790907) | 0.093547 ± 0.00047 (W 0.00145186) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.230242 ± 0.0010789 (W 0.00140399) | 1.12403 ± 0.00792107 (W 0.020428) | - | 🔵 colmat 4.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.269571 ± 0.00114023 (W 0.00161175) | 0.460965 ± 0.0037979 (W 0.00602602) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.90934 ± 0.00747456 (W 0.00366611) | 7.57436 ± 0.177316 (W 0.140951) | - | 🔵 colmat 8.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.08297 ± 0.021283 (W 0.00127366) | 3.66661 ± 0.0194767 (W 0.0459847) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01341 ± 7.68136e-05 (W 0.000135526) | 0.028259 ± 9.29157e-05 (W 0.000299922) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.026669 ± 0.000137477 (W 0.000138734) | 0.137986 ± 0.000826844 (W 0.00176365) | - | 🔵 colmat 5.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.063548 ± 0.000244199 (W 0.000224658) | 0.283711 ± 0.00151447 (W 0.00195197) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.122946 ± 0.000659621 (W 0.000579025) | 0.477535 ± 0.00281667 (W 0.00365235) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.434676 ± 0.00100719 (W 0.00158029) | 2.04039 ± 0.0106004 (W 0.0110048) | - | 🔵 colmat 4.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.8052 ± 0.00115947 (W 0.00255118) | 12.3882 ± 0.138668 (W 0.0476061) | - | 🔵 colmat 6.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.363909 ± 0.00107222 (W 0.00105004) | 2.09256 ± 0.0889771 (W 0.0558367) | - | 🔵 colmat 5.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 5.50592 ± 0.0225261 (W 0.0100259) | 48.4233 ± 0.116002 (W 0.240543) | - | 🔵 colmat 8.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.50335 ± 0.347169 (W 0.0192073) | 5.66183 ± 0.0144257 (W 0.0166204) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.388279 ± 0.00125443 (W 0.00261619) | 0.439416 ± 0.00168099 (W 0.00318835) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02137 ± 2.91605e-05 (W 0.000126674) | 0.036369 ± 0.000397966 (W 0.000751031) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01387 ± 0.000114529 (W 6.2075e-05) | 0.031069 ± 0.000410366 (W 0.0002705) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.054608 ± 0.000608714 (W 0.000353844) | 0.161945 ± 0.00150946 (W 0.00179363) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.050458 ± 6.50641e-05 (W 0.00140283) | 0.121096 ± 0.000967281 (W 0.000949747) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.106717 ± 0.000276104 (W 0.000442756) | 0.325939 ± 0.00199836 (W 0.00183564) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.129376 ± 0.000662143 (W 0.00146411) | 0.258522 ± 0.00056758 (W 0.00172956) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.210373 ± 0.00148233 (W 0.00118555) | 0.562162 ± 0.00117006 (W 0.00229022) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.259881 ± 0.00123508 (W 0.00114652) | 0.422157 ± 0.00330428 (W 0.00291018) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.629739 ± 0.00302923 (W 0.00183697) | 2.2088 ± 0.0165729 (W 0.0136206) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.94165 ± 0.00823606 (W 0.00290889) | 1.41246 ± 0.00198697 (W 0.00340754) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.45267 ± 0.0130735 (W 0.00485) | 14.1513 ± 0.036713 (W 0.0420868) | - | 🔵 colmat 4.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.23764 ± 0.0145841 (W 0.00882578) | 6.59644 ± 0.199033 (W 0.0204452) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.480758 ± 0.00372588 (W 0.00302735) | 2.08545 ± 0.0697782 (W 0.0627491) | - | 🔵 colmat 4.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.638972 ± 0.00572327 (W 0.00269102) | 0.898031 ± 0.00240527 (W 0.021899) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.5338 ± 0.088142 (W 0.0141585) | 52.2478 ± 0.34421 (W 0.29232) | - | 🔵 colmat 4.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 13.2315 ± 0.0429814 (W 0.015097) | 20.273 ± 0.388731 (W 0.118201) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 6.07712 ± 0.409024 (W 0.0230628) | 5.94085 ± 0.29784 (W 0.0170897) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 5.66395 ± 0.03205 (W 0.032583) | 10.72 ± 2.63226 (W 0.0288072) | - | 🔵 colmat 1.89× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.399597 ± 0.00194574 (W 0.00327471) | 0.456326 ± 0.00370359 (W 0.00456692) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.219562 ± 0.00112972 (W 0.00118797) | 0.336749 ± 0.228009 (W 0.00507211) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039399 ± 0.000297377 (W 5.99683e-05) | 0.093407 ± 0.000219393 (W 0.000746572) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040278 ± 0.000242323 (W 0.000127512) | 0.093767 ± 0.000306105 (W 0.00021587) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.143515 ± 0.00107221 (W 0.000267405) | 0.341469 ± 0.000206505 (W 0.00102348) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144065 ± 0.000979765 (W 0.000765294) | 0.341999 ± 0.000440606 (W 0.000965339) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.353869 ± 0.00084135 (W 0.00128192) | 0.785705 ± 0.000423246 (W 0.00100983) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.352558 ± 0.00110614 (W 0.000856966) | 0.785414 ± 0.00429969 (W 0.00107225) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.671538 ± 0.00293582 (W 0.00211334) | 1.43659 ± 0.00418827 (W 0.0043773) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.676348 ± 0.00620953 (W 0.00287353) | 1.44003 ± 0.000409512 (W 0.00268937) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.93901 ± 0.0233452 (W 0.00767053) | 6.87753 ± 0.0120957 (W 0.00453502) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.9247 ± 0.00593016 (W 0.00346947) | 6.87163 ± 0.0073566 (W 0.00714626) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 17.2313 ± 0.647624 (W 0.0364799) | 30.451 ± 0.187475 (W 0.041617) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 17.2662 ± 0.742176 (W 0.0412578) | 30.4542 ± 0.097068 (W 0.0232462) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.555594 ± 0.0038767 (W 0.00388272) | 0.984716 ± 0.00602733 (W 0.00479133) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.560344 ± 0.00226254 (W 0.0042752) | 0.988096 ± 0.00619725 (W 0.00864826) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.833 ± 0.048752 (W 0.0140135) | 19.5505 ± 0.0128436 (W 0.0324029) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.8117 ± 0.0173728 (W 0.019762) | 19.5011 ± 0.0328677 (W 0.0221254) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.71969 ± 0.0232948 (W 0.0142198) | 15.5272 ± 0.019394 (W 0.0180161) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.73525 ± 0.0182638 (W 0.0100709) | 15.4944 ± 0.140615 (W 0.00949366) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.505774 ± 0.00375975 (W 0.00193218) | 0.939863 ± 0.0024676 (W 0.00422833) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.505954 ± 0.000714333 (W 0.00141187) | 0.944652 ± 0.00124909 (W 0.00345943) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.096697 ± 0.00249096 (W 0.000111728) | 0.121957 ± 0.00106001 (W 0.000906122) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097117 ± 0.000677614 (W 0.000960338) | 0.121606 ± 0.000556447 (W 0.00128572) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31179 ± 0.00036652 (W 0.00132187) | 0.5982 ± 0.000472864 (W 0.00103225) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31451 ± 0.00096241 (W 0.0013821) | 0.6013 ± 0.00113331 (W 0.00101318) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.634049 ± 0.00105818 (W 0.00229429) | 1.38257 ± 0.00334691 (W 0.00146512) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.63363 ± 0.00220608 (W 0.00196016) | 1.38867 ± 0.00384748 (W 0.00180961) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.13246 ± 0.000919054 (W 0.00348163) | 1.81885 ± 0.00694345 (W 0.00688687) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13502 ± 0.00308695 (W 0.00368532) | 1.82467 ± 0.00698576 (W 0.00615224) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.41315 ± 0.0131447 (W 0.00593722) | 8.43325 ± 0.00774367 (W 0.0124503) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.43007 ± 0.00401886 (W 0.00806513) | 8.42353 ± 0.0133619 (W 0.0174868) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 22.4669 ± 0.0534172 (W 0.0254565) | 37.0633 ± 0.0403928 (W 0.0351244) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 22.5522 ± 0.0515782 (W 0.0313692) | 37.1942 ± 0.0200955 (W 0.146518) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.771377 ± 0.0066793 (W 0.00511068) | 1.35015 ± 0.00594046 (W 0.00381199) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.779618 ± 0.00410412 (W 0.00370966) | 1.36565 ± 0.00678158 (W 0.00474178) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 17.6971 ± 0.0433499 (W 0.0206496) | 25.3334 ± 0.0708779 (W 0.0381334) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 17.8681 ± 0.0799343 (W 0.0287994) | 25.4267 ± 0.0992326 (W 0.0339594) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 13.6802 ± 0.0102356 (W 0.0175904) | 21.4383 ± 0.0686628 (W 0.0154876) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 13.7842 ± 0.0815433 (W 0.022325) | 21.5612 ± 0.0967775 (W 0.0231443) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.721717 ± 0.00123911 (W 0.00175516) | 1.32303 ± 0.00278077 (W 0.00355642) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.729187 ± 0.000460388 (W 0.00200978) | 1.33966 ± 0.00158689 (W 0.00714007) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041639 ± 6.29312e-05 (W 0.000186556) | 0.075348 ± 0.00018374 (W 0.000118234) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.041809 ± 0.000227531 (W 0.000155381) | 0.075548 ± 0.00027335 (W 0.000957236) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.114686 ± 0.000289742 (W 0.000337052) | 0.31896 ± 0.000568636 (W 0.000743434) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.121456 ± 0.0008807 (W 0.0003114) | 0.32036 ± 0.000478992 (W 0.00143511) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.227713 ± 0.000783411 (W 0.00203539) | 0.749225 ± 0.00261253 (W 0.00105387) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.229672 ± 0.000830089 (W 0.00104268) | 0.749615 ± 0.000866509 (W 0.00132247) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.399279 ± 0.00121907 (W 0.00148008) | 1.43539 ± 0.00241465 (W 0.0024579) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.401207 ± 0.00104541 (W 0.00221207) | 1.4377 ± 0.00452103 (W 0.00168863) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.40335 ± 0.00268529 (W 0.00275725) | 4.39891 ± 0.00713866 (W 0.00889818) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.4008 ± 0.00739627 (W 0.0023528) | 4.37623 ± 0.0291518 (W 0.00832999) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.19565 ± 0.01295 (W 0.0114144) | 16.4631 ± 0.304393 (W 0.0177485) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.0491 ± 0.0122198 (W 0.00486746) | 16.0361 ± 0.0716515 (W 0.0118192) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.188504 ± 0.000403952 (W 0.0014196) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.927629 ± 0.00163416 (W 0.00121404) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.16627 ± 0.0117848 (W 0.00534407) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.2865 ± 0.0204639 (W 0.00485259) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.7779 ± 0.0567889 (W 0.0426914) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 150.09 ± 0.440116 (W 0.0773607) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00503 ± 5.68624e-05 (W 9.35265e-05) | 0.00448 ± 1e-05 (W 7.66812e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00518 ± 6.65833e-05 (W 5.53823e-05) | 0.00449 ± 3.51188e-05 (W 2.60768e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01221 ± 4.53909e-05 (W 0.000173624) | 0.01163 ± 0.000115443 (W 0.000220386) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.012979 ± 0.000342842 (W 0.000241614) | 0.0115 ± 0.000115902 (W 0.000129808) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.024899 ± 0.000220681 (W 9.43197e-05) | 0.02459 ± 6.60328e-05 (W 0.000179745) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.025849 ± 9.92321e-05 (W 0.000398752) | 0.024499 ± 0.000159478 (W 0.000215977) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.044029 ± 0.00023418 (W 0.000478936) | 0.041489 ± 0.00023238 (W 0.000371578) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.044148 ± 0.000246976 (W 0.000351923) | 0.041048 ± 0.000287629 (W 0.000234521) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.238853 ± 0.000590254 (W 0.00150224) | 0.239603 ± 0.00170128 (W 0.00276574) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.240902 ± 0.000813905 (W 0.00162945) | 0.242412 ± 0.00128079 (W 0.00253488) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.63901 ± 0.0257546 (W 0.00394919) | 1.86152 ± 0.0483645 (W 0.00558762) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.63447 ± 0.0305455 (W 0.00692714) | 1.92568 ± 0.0138396 (W 0.0104705) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.082858 ± 0.00272331 (W 0.00258196) | 0.074748 ± 0.000908974 (W 0.00117076) | - | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.083848 ± 0.00193427 (W 0.00209979) | 0.074818 ± 0.00216038 (W 0.000948061) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.72977 ± 0.0636193 (W 0.00707897) | 3.62752 ± 0.121524 (W 0.0926816) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.73576 ± 0.070884 (W 0.00805606) | 3.59155 ± 0.00887696 (W 0.0928917) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00371 ± 4.16333e-05 (W 5.01996e-05) | 0.00397 ± 1e-05 (W 2.1429e-05) | 0.00701 ± 6.1101e-05 (W 4.44432e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004829 ± 2.66521e-05 (W 3.96384e-05) | 0.00488 ± 2.64575e-05 (W 4.72229e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01423 ± 0.000115327 (W 0.000104529) | 0.01643 ± 5.18684e-05 (W 0.000813138) | 0.022769 ± 0.000150997 (W 0.000182327) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01656 ± 5.2915e-05 (W 0.000141917) | 0.019169 ± 9.56399e-05 (W 0.000614823) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026999 ± 0.00014801 (W 0.000226606) | 0.036019 ± 0.00117134 (W 0.000922444) | 0.050528 ± 0.000200749 (W 0.001) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.032079 ± 3.78594e-05 (W 0.000368741) | 0.046899 ± 0.000219561 (W 0.00180649) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050518 ± 0.00028543 (W 0.000504262) | 0.072128 ± 0.00222532 (W 0.00315402) | 0.092487 ± 0.000231805 (W 0.000193649) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.057438 ± 0.000262869 (W 0.000610362) | 0.081607 ± 0.00163446 (W 0.00212351) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.190284 ± 0.00153435 (W 0.00207566) | 0.394077 ± 0.00245117 (W 0.0141337) | 0.190764 ± 0.00042004 (W 0.00169463) | 🔵 colmat 2.07× faster than `faer` | · |  |
| `lu/n256/b1 [api-inclusive]` | 0.379107 ± 0.00467375 (W 0.00285539) | 0.407347 ± 0.005144 (W 0.00910383) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.789875 ± 0.000597551 (W 0.00226217) | 1.81004 ± 0.0330506 (W 0.0473419) | 0.980838 ± 0.00470889 (W 0.00516495) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.60058 ± 0.00864253 (W 0.00231554) | 1.88612 ± 0.0367744 (W 0.0405274) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111358 ± 0.000181946 (W 0.000242734) | 0.212633 ± 0.000230877 (W 0.0016429) | 0.161805 ± 0.00104521 (W 0.00162534) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129506 ± 0.000176627 (W 0.000584159) | 0.229823 ± 0.00117848 (W 0.00163176) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.05669 ± 0.032072 (W 0.00451207) | 3.65918 ± 0.0113982 (W 0.00592491) | 7.15399 ± 0.0749965 (W 0.00925985) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 3.48× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.21779 ± 0.0238401 (W 0.0102719) | 3.90573 ± 0.0365117 (W 0.00728584) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.55436 ± 0.0120116 (W 0.0112849) | 2.85326 ± 0.105321 (W 0.344267) | 2.88469 ± 0.0066881 (W 0.00794425) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.77736 ± 0.00460427 (W 0.0029435) | 2.74196 ± 0.014108 (W 0.187924) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.058958 ± 0.000145717 (W 0.000278711) | 0.084368 ± 0.00308066 (W 0.0106974) | 0.136636 ± 0.00031628 (W 0.00253321) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.071658 ± 0.000235649 (W 0.000282953) | 0.101447 ± 0.000936162 (W 0.0144726) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00645 ± 1.1547e-05 (W 4.10512e-05) | 0.005839 ± 0.000128791 (W 4.26989e-05) | 0.016679 ± 3.82143e-05 (W 7.75584e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00757 ± 8e-05 (W 4.36383e-05) | 0.00704 ± 9.50438e-05 (W 4.62418e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029539 ± 0.000197315 (W 4.72229e-05) | 0.027979 ± 0.000105453 (W 0.000104848) | 0.128276 ± 0.000127594 (W 0.000331895) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 4.34× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.032009 ± 0.000155027 (W 0.000117061) | 0.030369 ± 9.71253e-05 (W 5.22494e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099187 ± 0.000665232 (W 0.000546883) | 0.079918 ± 0.000541449 (W 0.000714375) | 0.433296 ± 0.000240901 (W 0.00190816) | 🔴 colmat 1.24× slower than `faer` | 🔵 colmat 4.37× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.108497 ± 0.000733087 (W 0.000894448) | 0.088157 ± 0.00020502 (W 0.00152153) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.189793 ± 0.00114604 (W 0.00113774) | 0.211243 ± 0.000241786 (W 0.00206907) | 1.03776 ± 0.00105336 (W 0.0010261) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 5.47× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.188484 ± 0.00180884 (W 0.00115252) | 0.191974 ± 0.000392471 (W 0.00144167) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.720557 ± 0.00389518 (W 0.00202987) | 1.9451 ± 0.00131514 (W 0.00569438) | 8.80466 ± 0.00343189 (W 0.0166585) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 12.22× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.845292 ± 0.00601322 (W 0.00164343) | 1.73238 ± 0.00407803 (W 0.00428683) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.45655 ± 0.0146007 (W 0.0103738) | 10.7722 ± 0.0931643 (W 0.0127854) | 70.4889 ± 0.0578513 (W 0.0510861) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 20.39× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.85739 ± 0.0272444 (W 0.00788063) | 9.84211 ± 0.0112343 (W 0.00727312) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.268002 ± 0.000419514 (W 0.00206465) | 0.531577 ± 0.0079998 (W 0.00221345) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.285681 ± 0.00182424 (W 0.00227173) | 0.485235 ± 0.00172065 (W 0.00228737) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.74848 ± 0.0132579 (W 0.00757094) | 10.3051 ± 0.0257241 (W 0.0221925) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.24845 ± 0.0185078 (W 0.00828023) | 9.7284 ± 0.020895 (W 0.0149687) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 10.0703 ± 0.0290876 (W 0.0107419) | 23.2134 ± 0.040183 (W 0.0292742) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.50734 ± 0.0291821 (W 0.015976) | 20.9008 ± 0.153237 (W 0.0434134) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32768 ± 0.000504827 (W 0.00161001) | 0.761386 ± 0.00737323 (W 0.0025664) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.317169 ± 0.00265731 (W 0.00157545) | 0.685167 ± 0.0169922 (W 0.00249063) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00167 ± 2.64575e-05 (W 8.5557e-06) | 0.00167 ± 0.00012741 (W 8.94427e-06) | 0.00205 ± 2.88675e-05 (W 5.72713e-05) | · | 🔵 colmat 1.23× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00213 ± 3.751e-05 (W 2.28035e-05) | 0.00213 ± 0.000111879 (W 3.34664e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00612 ± 0.000263439 (W 3.27445e-05) | 0.00884 ± 0.000667308 (W 1.76437e-05) | 0.00794 ± 6.02522e-05 (W 7.00236e-05) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00748 ± 0.000265016 (W 3.55275e-05) | 0.01013 ± 0.000797952 (W 3.53299e-05) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01496 ± 4.6188e-05 (W 6.61007e-05) | 0.019269 ± 5.7735e-06 (W 0.000216281) | 0.02299 ± 0.000205257 (W 0.000106317) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01755 ± 3.05505e-05 (W 6.9118e-05) | 0.023249 ± 2.13776e-05 (W 0.000541838) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.0254 ± 0.000168405 (W 0.000151162) | 0.040428 ± 0.000527959 (W 0.00222808) | 0.056849 ± 0.000646194 (W 0.000184673) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.030209 ± 0.000325935 (W 0.000159625) | 0.045019 ± 0.00138818 (W 0.00106716) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.085697 ± 0.000600617 (W 0.000408355) | 0.171425 ± 0.00195803 (W 0.0069795) | 0.139446 ± 0.00200846 (W 0.00192628) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.104587 ± 0.000323161 (W 0.00097972) | 0.193734 ± 0.00341064 (W 0.00498764) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.373438 ± 0.00425961 (W 0.00230637) | 0.584951 ± 0.0132413 (W 0.0184104) | 0.845803 ± 0.00695716 (W 0.00619773) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.434946 ± 0.00216237 (W 0.00177225) | 0.63746 ± 0.0209603 (W 0.0304678) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000579 ± 5.50757e-06 (W 1.63156e-05) | 0.0005 ± 1e-05 (W 1.14018e-05) | 0.00034 ± 1e-05 (W 2.50998e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.70× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00125 ± 5.7735e-06 (W 1.93442e-05) | 0.00114 ± 1e-05 (W 1.17558e-05) | 0.00069 ± 0 (W 1.78885e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.81× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00205 ± 2e-05 (W 2.35627e-05) | 0.0019 ± 1e-05 (W 2.30217e-05) | 0.00114 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.80× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0035 ± 5.7735e-06 (W 3.26833e-05) | 0.00328 ± 3e-05 (W 3.11448e-05) | 0.00172 ± 0 (W 1.78885e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 2.03× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00871 ± 3.98372e-05 (W 9.44209e-05) | 0.00846 ± 9.80833e-05 (W 6.05492e-05) | 0.00502 ± 9.50438e-06 (W 2.17071e-05) | · | 🔴 colmat 1.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.022759 ± 0.000380044 (W 0.000635966) | 0.023749 ± 0.000331512 (W 0.000210692) | 0.021249 ± 0.00042548 (W 0.00126788) | · | 🔴 colmat 1.07× slower than `lapack-mkl` (marginal: spread 0.84 of the difference) |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004429 ± 0.000191051 (W 2.70777e-05) | 0.00431 ± 4.72582e-05 (W 3.67423e-05) | 0.00696 ± 6.65833e-05 (W 4.85613e-05) | · | 🔵 colmat 1.57× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00559 ± 2.88675e-05 (W 3.38999e-05) | 0.00523 ± 6.4291e-05 (W 3.75127e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.015299 ± 0.000195577 (W 0.000141408) | 0.016729 ± 0.000123423 (W 0.000487371) | 0.022369 ± 0.000170978 (W 0.000858389) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017709 ± 8.32666e-05 (W 9.97913e-05) | 0.019039 ± 0.000206713 (W 0.000169494) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029149 ± 5.50757e-05 (W 0.000125698) | 0.035368 ± 0.000138553 (W 0.000340515) | 0.049738 ± 0.000136077 (W 0.000666197) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.041039 ± 0.000175784 (W 0.00159333) | 0.045149 ± 0.000412129 (W 0.00177473) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051238 ± 0.000244111 (W 0.000269737) | 0.066748 ± 0.00239616 (W 0.00178793) | 0.091237 ± 0.000134536 (W 0.000769526) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.056988 ± 0.000427239 (W 0.000312018) | 0.076927 ± 0.0012326 (W 0.00188697) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.179744 ± 0.000567495 (W 0.00212858) | 0.349978 ± 0.0069141 (W 0.00660619) | 0.183055 ± 0.000743586 (W 0.00124268) | 🔵 colmat 1.95× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.380308 ± 0.0027136 (W 0.00281509) | 0.366668 ± 0.00168288 (W 0.0104583) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.720377 ± 0.00271592 (W 0.00149751) | 1.57885 ± 0.0248808 (W 0.036944) | 0.993048 ± 0.0115731 (W 0.00324906) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.55619 ± 0.00614978 (W 0.00294251) | 1.65192 ± 0.0187595 (W 0.0370671) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005749 ± 3.45977e-05 (W 3.12602e-05) | 0.020959 ± 0.000200333 (W 0.000236521) | 0.00716 ± 1.09697e-05 (W 4.30848e-05) | 🔵 colmat 3.65× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.02059 ± 8.63153e-05 (W 4.07345e-05) | 0.094447 ± 0.00116518 (W 0.000520029) | 0.035628 ± 0.000265174 (W 4.82701e-05) | 🔵 colmat 4.59× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.052088 ± 0.000173205 (W 0.00020643) | 0.192174 ± 0.00112429 (W 0.00204158) | 0.110577 ± 0.000389834 (W 0.00111022) | 🔵 colmat 3.69× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107447 ± 0.000477619 (W 0.000427675) | 0.277541 ± 0.00182541 (W 0.00142226) | 0.120807 ± 0.000800025 (W 0.000800169) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.382168 ± 0.00198344 (W 0.00163223) | 0.825023 ± 0.00493172 (W 0.00260788) | 0.388808 ± 0.00208146 (W 0.00281637) | 🔵 colmat 2.16× faster than `faer` | · |  |
| `qr_factor/n512/b1` | 1.62145 ± 0.00255788 (W 0.00357802) | 2.54551 ± 0.00909022 (W 0.00848383) | 2.24842 ± 0.00796999 (W 0.00847045) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30041 ± 0.000859386 (W 0.00170985) | 0.522807 ± 0.00160273 (W 0.00357401) | 0.228823 ± 0.00115344 (W 0.00116104) | 🔵 colmat 1.74× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 4.81091 ± 0.0395645 (W 0.00807616) | 8.22498 ± 0.0747078 (W 0.0120534) | 6.72593 ± 0.0144326 (W 0.0551894) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.92738 ± 0.00301871 (W 0.0017829) | 3.04252 ± 0.0339279 (W 0.00326836) | 6.9269 ± 0.00470136 (W 0.007508) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.128256 ± 0.000233024 (W 0.000229879) | 0.155665 ± 0.000650774 (W 0.00109657) | 0.234742 ± 0.0011526 (W 0.0015079) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01121 ± 0.00013 (W 4.51254e-05) | 0.028979 ± 0.000196419 (W 0.000275627) | 0.01427 ± 5.56776e-05 (W 7.66375e-05) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01279 ± 4.98698e-05 (W 5.09637e-05) | 0.030919 ± 0.000280951 (W 0.000195269) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.042699 ± 0.000223681 (W 0.000136115) | 0.115536 ± 0.00102942 (W 0.00120285) | 0.061468 ± 0.000322335 (W 0.00071925) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.046318 ± 0.000133717 (W 0.000204722) | 0.119526 ± 0.000796806 (W 0.00153079) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.091647 ± 0.000415692 (W 0.000260538) | 0.233913 ± 0.00274238 (W 0.00158436) | 0.161495 ± 0.000898462 (W 0.000649284) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.121806 ± 0.00122723 (W 0.00126299) | 0.259142 ± 0.00068662 (W 0.00130928) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.178245 ± 0.000897257 (W 0.00128465) | 0.346259 ± 0.00281841 (W 0.00118884) | 0.212973 ± 0.0012155 (W 0.00158484) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.244672 ± 0.00182717 (W 0.00113244) | 0.406007 ± 0.00220334 (W 0.00150586) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.574412 ± 0.00135847 (W 0.00137786) | 1.01129 ± 0.00153631 (W 0.00461757) | 1.0182 ± 0.00286486 (W 0.00367385) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.882872 ± 0.0059213 (W 0.00304603) | 1.31528 ± 0.00266575 (W 0.00506095) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.78149 ± 0.00947528 (W 0.00655945) | 3.68598 ± 0.0141639 (W 0.0120047) | 6.20116 ± 0.0202249 (W 0.021288) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.96511 ± 0.00717947 (W 0.00878668) | 4.90047 ± 0.195342 (W 0.00591061) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.38966 ± 0.000828193 (W 0.00171489) | 0.610582 ± 0.00443098 (W 0.00274491) | 0.432538 ± 0.00175997 (W 0.0018332) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.577704 ± 0.00223231 (W 0.00207409) | 0.833186 ± 0.0164284 (W 0.0221032) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 8.84899 ± 0.0147157 (W 0.0171975) | 11.8993 ± 0.0148864 (W 0.0169975) | 15.1987 ± 0.341877 (W 0.0389097) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 11.8965 ± 0.0679288 (W 0.0122915) | 15.7553 ± 1.8676 (W 0.267337) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.13078 ± 0.00419204 (W 0.00282821) | 3.24916 ± 0.00520408 (W 0.00481896) | 7.51202 ± 0.0162268 (W 0.00603592) | · | 🔵 colmat 2.40× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 3.4401 ± 0.00869141 (W 0.00432727) | 3.62486 ± 0.0800313 (W 0.00818973) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.140755 ± 0.000579051 (W 0.000299483) | 0.170074 ± 0.00181101 (W 0.00104833) | 0.258411 ± 0.000830747 (W 0.00167945) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.155075 ± 0.00076742 (W 0.0004071) | 0.188164 ± 0.000920652 (W 0.00123637) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039709 ± 0.000168226 (W 0.000119253) | 0.094737 ± 0.00018735 (W 0.000179792) | 0.037289 ± 0.000151327 (W 0.000989708) | 🔵 colmat 2.39× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.039929 ± 0.000206051 (W 0.000536144) | 0.094997 ± 0.000232451 (W 0.000936259) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145695 ± 0.000496017 (W 0.000153669) | 0.355378 ± 0.000341174 (W 0.00111008) | 0.162875 ± 0.000115036 (W 0.000985017) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.145635 ± 0.000583293 (W 0.000347624) | 0.355599 ± 0.000309995 (W 0.00207097) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.357749 ± 0.000689072 (W 0.00107034) | 0.789284 ± 0.000766923 (W 0.00126158) | 0.381218 ± 0.000752602 (W 0.000823289) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.362248 ± 0.00345416 (W 0.00134234) | 0.791404 ± 0.0026694 (W 0.000908047) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.657839 ± 0.00159732 (W 0.00206705) | 1.39426 ± 0.000929677 (W 0.00428745) | 0.714247 ± 0.00184004 (W 0.00159347) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.661019 ± 0.000980459 (W 0.00111032) | 1.3943 ± 0.0046875 (W 0.00359884) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.83524 ± 0.00213309 (W 0.00675097) | 6.77756 ± 0.0143787 (W 0.00394505) | 3.95175 ± 0.0255622 (W 0.00938254) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.84331 ± 0.00336503 (W 0.00926618) | 6.76455 ± 0.00352192 (W 0.0087984) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.04 ± 0.015085 (W 0.0275864) | 28.5678 ± 0.06038 (W 0.0196051) | 18.4964 ± 0.272085 (W 0.220217) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 14.0338 ± 0.0100942 (W 0.0158051) | 28.4846 ± 0.0464072 (W 0.0227601) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.505795 ± 0.000703786 (W 0.00191032) | 0.931184 ± 0.00418136 (W 0.00407455) | 0.531487 ± 0.00073845 (W 0.00232413) | 🔵 colmat 1.84× faster than `faer` | · |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.506236 ± 0.000658681 (W 0.00152417) | 0.934907 ± 0.00213117 (W 0.00356116) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.64867 ± 0.041 (W 0.0144549) | 15.5427 ± 0.0247448 (W 0.0208761) | 13.1833 ± 1.03017 (W 0.0443099) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.66702 ± 0.0630674 (W 0.0104815) | 15.5228 ± 0.0165142 (W 0.0242835) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.7044 ± 0.00881726 (W 0.0145504) | 19.5988 ± 0.0266908 (W 0.0288958) | 62.0621 ± 0.114023 (W 0.135006) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 4.89× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.755 ± 0.020361 (W 0.0160137) | 19.6288 ± 0.0142816 (W 0.0379679) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.551912 ± 0.0026299 (W 0.00393742) | 0.979641 ± 0.00384828 (W 0.00835007) | 1.383 ± 0.00438402 (W 0.00470574) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.554223 ± 0.00168923 (W 0.00400351) | 0.985071 ± 0.0033539 (W 0.00530083) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.096227 ± 0.000796011 (W 0.000128452) | 0.121936 ± 0.000317857 (W 0.000360319) | 0.116526 ± 0.000327073 (W 0.000521818) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097467 ± 0.000384318 (W 6.3065e-05) | 0.123326 ± 0.00553003 (W 0.000121141) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.31238 ± 0.00131145 (W 0.000816015) | 0.62851 ± 0.00102076 (W 0.00133474) | 0.422236 ± 0.000505101 (W 0.00167525) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.314109 ± 0.0014326 (W 0.00146585) | 0.631639 ± 0.00212899 (W 0.00115579) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.63888 ± 0.00126337 (W 0.00187254) | 1.38029 ± 0.00161393 (W 0.00197742) | 0.891671 ± 0.00144203 (W 0.00157699) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.63905 ± 0.000602653 (W 0.00196756) | 1.38763 ± 0.00374132 (W 0.00170802) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.11756 ± 0.00186584 (W 0.00379518) | 1.7918 ± 0.00513866 (W 0.0062468) | 1.67381 ± 0.00203598 (W 0.00433137) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.11913 ± 0.00255476 (W 0.00397635) | 1.80809 ± 0.0078506 (W 0.00446888) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.32611 ± 0.00782063 (W 0.00404515) | 8.37352 ± 0.0214657 (W 0.0113717) | 8.14982 ± 0.0120858 (W 0.00733367) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.34504 ± 0.00674754 (W 0.00607617) | 8.38752 ± 0.0240461 (W 0.0139706) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 20.4605 ± 0.0152118 (W 0.0233034) | 35.1716 ± 0.0273339 (W 0.0291272) | 44.7633 ± 1.09431 (W 0.165975) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 20.6095 ± 0.0480055 (W 0.0209251) | 35.2488 ± 0.0306892 (W 0.0986681) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.7265 ± 0.00269982 (W 0.00227569) | 1.31646 ± 0.00360132 (W 0.00334063) | 1.13325 ± 0.00159447 (W 0.00197523) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.735049 ± 0.00285637 (W 0.00197191) | 1.33327 ± 0.00576767 (W 0.00836837) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 13.7144 ± 0.0208761 (W 0.0202955) | 21.46 ± 0.0164105 (W 0.0230539) | 29.0689 ± 0.120331 (W 0.0511072) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 13.8654 ± 0.0779812 (W 0.019964) | 21.5128 ± 0.0760752 (W 0.0197249) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 17.6793 ± 0.184643 (W 0.018385) | 25.4105 ± 0.0441076 (W 0.0436334) | 76.7068 ± 0.0441179 (W 0.0816917) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 4.34× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 17.7741 ± 0.0745935 (W 0.0208876) | 25.5649 ± 0.0704078 (W 0.0356296) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.775075 ± 0.00580007 (W 0.00455463) | 1.36535 ± 0.00310007 (W 0.00297603) | 2.05778 ± 0.0103276 (W 0.0209529) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.780865 ± 0.00244042 (W 0.0038565) | 1.37778 ± 0.00617227 (W 0.00238801) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041729 ± 0.000139954 (W 0.000182338) | 0.075268 ± 0.000108214 (W 8.53188e-05) | 0.067528 ± 0.000130424 (W 0.000137295) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.042208 ± 0.000146323 (W 0.000284943) | 0.075508 ± 0.000176918 (W 0.00110218) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.114876 ± 0.000490884 (W 0.000248478) | 0.319019 ± 0.000170295 (W 0.0012362) | 0.175914 ± 0.000259018 (W 0.00115634) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.122076 ± 0.00170128 (W 0.000474415) | 0.320219 ± 0.000326548 (W 0.000941704) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.228833 ± 0.000217348 (W 0.000982801) | 0.748436 ± 0.00100808 (W 0.00153053) | 0.386018 ± 0.00216004 (W 0.00176857) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.229653 ± 0.0008903 (W 0.000818828) | 0.749465 ± 0.000417852 (W 0.00169348) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.39724 ± 0.00151538 (W 0.00259102) | 1.42887 ± 0.00169484 (W 0.00127063) | 0.697828 ± 0.00132013 (W 0.00233785) | 🔵 colmat 3.60× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.398667 ± 0.00201374 (W 0.00153808) | 1.43349 ± 0.000352855 (W 0.00184614) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.37182 ± 0.00131993 (W 0.00351509) | 4.36611 ± 0.0043736 (W 0.00712805) | 3.09661 ± 0.0091745 (W 0.0087767) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.36687 ± 0.00547377 (W 0.00306939) | 4.3356 ± 0.0142111 (W 0.00730738) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.06775 ± 0.0196068 (W 0.0115466) | 15.1048 ± 0.0193342 (W 0.0228426) | 13.7068 ± 0.0823313 (W 0.0440008) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 6.0145 ± 0.0888042 (W 0.0114487) | 15.2088 ± 0.0477625 (W 0.0151224) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.203533 ± 0.0002995 (W 0.0015084) | - | 0.206863 ± 0.000353883 (W 0.0016093) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.91618 ± 0.00209833 (W 0.00180907) | - | 1.20023 ± 0.00207573 (W 0.00121354) | - | 🔵 colmat 1.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.01995 ± 0.0187962 (W 0.00239742) | - | 3.61428 ± 0.0031087 (W 0.00211227) | - | 🔵 colmat 1.20× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.14106 ± 0.000906011 (W 0.00778123) | - | 6.79478 ± 0.0295518 (W 0.00917897) | - | 🔵 colmat 1.32× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 22.2248 ± 0.046828 (W 0.0341067) | - | 26.9306 ± 0.10745 (W 0.022401) | - | 🔵 colmat 1.21× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 153.068 ± 1.23983 (W 0.0902278) | - | 320.398 ± 0.139776 (W 0.368071) | - | 🔵 colmat 2.09× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00461 ± 6.4291e-05 (W 6.11081e-05) | 0.0045 ± 2e-05 (W 5.12835e-05) | 0.026219 ± 0.000730776 (W 0.00173329) | · | 🔵 colmat 5.69× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00471 ± 6.37207e-05 (W 0.000116492) | 0.00448 ± 4e-05 (W 8.18181e-05) | 0.00782 ± 3e-05 (W 9.1214e-06) | 🔴 colmat 1.05× slower than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01214 ± 3.23574e-05 (W 0.00019539) | 0.0119 ± 2e-05 (W 9.85606e-05) | 0.063488 ± 0.00203077 (W 0.00329234) | · | 🔵 colmat 5.23× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01209 ± 8.18535e-05 (W 0.000150457) | 0.01173 ± 0.000218251 (W 0.000147279) | 0.025439 ± 0.000185203 (W 0.000212556) | · | 🔵 colmat 2.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02482 ± 6.30106e-05 (W 0.000553048) | 0.02407 ± 0.000130193 (W 0.000304372) | 0.085057 ± 0.00415973 (W 0.00306593) | · | 🔵 colmat 3.43× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.024609 ± 2.64575e-05 (W 0.000336981) | 0.024309 ± 0.000135769 (W 0.000273093) | 0.048428 ± 0.000301292 (W 0.00015808) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.043548 ± 0.000172502 (W 0.000498681) | 0.041988 ± 0.000390474 (W 0.000251253) | 0.274501 ± 0.00114691 (W 0.00403941) | · | 🔵 colmat 6.30× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.042759 ± 0.000558957 (W 0.000268909) | 0.042209 ± 0.000282773 (W 0.000255731) | 0.091967 ± 0.000403122 (W 0.000360458) | · | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.236743 ± 0.00149643 (W 0.0010253) | 0.239472 ± 0.000611262 (W 0.00146862) | 1.32706 ± 0.0160024 (W 0.00437447) | · | 🔵 colmat 5.61× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.240714 ± 0.00103137 (W 0.000888983) | 0.241022 ± 0.00093739 (W 0.00169069) | 0.632039 ± 0.00151018 (W 0.00332621) | · | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.63173 ± 0.0182739 (W 0.00404535) | 1.90126 ± 0.0322828 (W 0.00521022) | 10.7043 ± 0.0451212 (W 0.0105502) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 6.56× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.62488 ± 0.000861487 (W 0.0050646) | 1.85471 ± 0.0391972 (W 0.00346349) | 3.89533 ± 0.028691 (W 0.0144235) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.104577 ± 0.00140385 (W 0.000907731) | 0.100777 ± 0.000550506 (W 0.00125129) | 0.284752 ± 0.0260385 (W 0.00544198) | · | 🔵 colmat 2.72× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.103037 ± 0.00283243 (W 0.000943594) | 0.100788 ± 0.00100594 (W 0.00135983) | 0.204205 ± 0.000942836 (W 0.00079848) | · | 🔵 colmat 1.98× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.4528 ± 0.016859 (W 0.00265512) | 4.39179 ± 0.120736 (W 0.0168604) | 16.5204 ± 5.11835 (W 0.0519828) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 4.78× faster than `lapack-mkl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.45075 ± 0.106633 (W 0.0182999) | 4.35907 ± 0.0437929 (W 0.008995) | 8.85779 ± 1.05352 (W 0.0595963) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00925 ± 2.51661e-05 (W 3.81733e-05) | 0.006829 ± 5.50757e-06 (W 3.25454e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010949 ± 3.82143e-05 (W 0.000100041) | 0.00749 ± 0.000153948 (W 8.43754e-05) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.036789 ± 0.000147309 (W 0.000373606) | 0.031149 ± 8.88819e-05 (W 0.000130269) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038789 ± 8.544e-05 (W 0.000362515) | 0.030559 ± 0.000198578 (W 0.000231776) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.079247 ± 0.00123529 (W 0.00106797) | 0.078468 ± 0.000335008 (W 0.000972368) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.118506 ± 0.000306627 (W 0.000931998) | 0.078047 ± 0.000233988 (W 0.00116247) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.131215 ± 0.000633222 (W 0.000822903) | 0.367449 ± 0.00225472 (W 0.00208536) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.217783 ± 0.00145255 (W 0.0012201) | 0.182674 ± 0.00109685 (W 0.00160972) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.489175 ± 0.000371565 (W 0.00236922) | 2.85658 ± 0.0468724 (W 0.0741323) | - | 🔵 colmat 5.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.898371 ± 0.00270962 (W 0.00226281) | 1.04695 ± 0.115424 (W 0.00729249) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.18077 ± 0.00236542 (W 0.00482873) | 10.9598 ± 0.364284 (W 0.462709) | - | 🔵 colmat 5.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.83127 ± 0.00619374 (W 0.00687639) | 4.96955 ± 0.0507997 (W 0.0665125) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.349951 ± 0.00320024 (W 0.00127894) | 0.841226 ± 0.029671 (W 0.01223) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.386059 ± 0.000792112 (W 0.00205448) | 0.463107 ± 0.00476518 (W 0.00189402) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.57459 ± 0.0204474 (W 0.023166) | 41.8393 ± 0.0941791 (W 0.123868) | - | 🔵 colmat 4.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.9479 ± 0.049028 (W 0.0533848) | 17.3093 ± 0.0592606 (W 0.040084) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.67404 ± 0.076741 (W 0.0158324) | 42.0457 ± 3.37748 (W 0.512984) | - | 🔵 colmat 9.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 7.90365 ± 0.0796687 (W 0.0725907) | 19.4623 ± 44.5875 (W 3.40702) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.163995 ± 0.0012613 (W 0.00166291) | 0.757375 ± 0.266582 (W 0.265869) | - | 🔵 colmat 4.62× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.240299 ± 0.000485185 (W 0.00113151) | 0.32134 ± 0.0281381 (W 0.0238912) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01016 ± 9.25041e-05 (W 4.41848e-05) | 0.00911 ± 2.3388e-05 (W 4.58498e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01313 ± 0.000118955 (W 6.10434e-05) | 0.01035 ± 6.28517e-05 (W 5.4427e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.065018 ± 0.000903899 (W 0.000319562) | 0.055519 ± 0.000145878 (W 0.000116276) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.076778 ± 0.000587055 (W 0.000185033) | 0.060158 ± 0.000120554 (W 0.000227882) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.163625 ± 0.000907827 (W 0.000871043) | 0.173584 ± 0.000212211 (W 0.000799321) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.222863 ± 0.00138343 (W 0.00155709) | 0.175474 ± 0.000276827 (W 0.00166947) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.262961 ± 0.00221209 (W 0.00103057) | 0.544782 ± 0.00120427 (W 0.00328828) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.372028 ± 0.00145438 (W 0.00242321) | 0.509794 ± 0.00276221 (W 0.00234225) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.16426 ± 0.0276072 (W 0.00467901) | 4.39527 ± 0.0248424 (W 0.0047305) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.58475 ± 0.00644527 (W 0.00412136) | 4.14816 ± 0.103805 (W 0.00434585) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 6.57735 ± 0.163906 (W 0.0111807) | 19.1114 ± 0.0938122 (W 0.0231215) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.23649 ± 0.00699492 (W 0.0133081) | 19.4908 ± 0.0432084 (W 0.0257057) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.564554 ± 0.000743788 (W 0.00214534) | 1.87246 ± 0.0534811 (W 0.0144763) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.604802 ± 0.00402845 (W 0.00264498) | 1.19461 ± 0.00296137 (W 0.00224603) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 20.4329 ± 0.238662 (W 0.044145) | 56.6754 ± 0.164397 (W 0.0626673) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.7569 ± 0.129455 (W 0.0540765) | 34.0174 ± 0.0714777 (W 0.072573) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 18.0791 ± 0.044725 (W 0.0293955) | 20.669 ± 0.256516 (W 0.0174983) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 22.9466 ± 1.26553 (W 0.132631) | 45.4575 ± 3.26826 (W 0.0559896) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.419957 ± 0.001237 (W 0.00199861) | 1.06826 ± 0.0301895 (W 0.00268966) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.535324 ± 0.00499619 (W 0.00535866) | 1.69961 ± 0.572374 (W 0.0107186) | - | 🔵 colmat 3.17× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.004249 ± 0.00013004 (W 3.42666e-05) | 0.00602 ± 5.7735e-06 (W 1.80056e-05) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00381 ± 2.0502e-05 (W 3.67451e-05) | 0.003489 ± 1.09697e-05 (W 2.60231e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.019289 ± 0.000141067 (W 5.77079e-05) | 0.046359 ± 0.000133167 (W 0.000170327) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01872 ± 3.04467e-05 (W 0.000164858) | 0.020199 ± 4.59021e-05 (W 6.71506e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044818 ± 0.000553164 (W 0.000208507) | 0.078718 ± 0.0120779 (W 0.000201073) | - | 🔵 colmat 1.76× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.045508 ± 0.000241868 (W 0.000251291) | 0.050449 ± 0.000133167 (W 0.00035778) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.078618 ± 0.000603217 (W 0.0006878) | 0.488214 ± 0.0874688 (W 0.0684126) | - | 🔵 colmat 6.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.085737 ± 0.000204287 (W 0.000213764) | 0.106596 ± 0.000648072 (W 0.00239228) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.267632 ± 0.0014904 (W 0.00117066) | 1.18034 ± 0.00363527 (W 0.0851501) | - | 🔵 colmat 4.41× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.30621 ± 0.00221536 (W 0.00197875) | 0.507764 ± 0.0590764 (W 0.00883943) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 1.03915 ± 0.00228974 (W 0.00207393) | 2.88082 ± 0.0450642 (W 0.0696419) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.42753 ± 0.00360015 (W 0.0262038) | 2.13743 ± 0.0280307 (W 0.0418243) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00085 ± 1.52753e-05 (W 2.44949e-05) | 0.00071 ± 9.50438e-06 (W 1.34164e-05) | 0.00065 ± 0 (W 1.52381e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00202 ± 1.1547e-05 (W 2.67993e-05) | 0.00175 ± 1.1547e-05 (W 2.16795e-05) | 0.00166 ± 0 (W 2.34521e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.22× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00359 ± 1.47309e-05 (W 2.58844e-05) | 0.00319 ± 2.08167e-05 (W 1.58114e-05) | 0.00312 ± 1e-05 (W 0.000299633) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` (marginal: spread 0.64 of the difference) | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00535 ± 5.19615e-06 (W 3.22056e-05) | 0.00485 ± 6.08276e-05 (W 4.48129e-05) | 0.00504 ± 1e-05 (W 2.18906e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.06× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01357 ± 7.9689e-05 (W 6.82144e-05) | 0.01518 ± 0.000157788 (W 8.08536e-05) | 0.017299 ± 2.3388e-05 (W 7.09458e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.036169 ± 0.00032078 (W 0.000171843) | 0.041089 ± 0.000449926 (W 0.000390687) | 0.064988 ± 0.000332916 (W 0.000846647) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00955 ± 2.25167e-05 (W 5.27191e-05) | 0.007639 ± 8.69502e-05 (W 4.52239e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01193 ± 2.08167e-05 (W 0.000105239) | 0.00844 ± 3.21455e-05 (W 3.14674e-05) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033359 ± 0.000301993 (W 0.00020489) | 0.032809 ± 0.000147422 (W 0.000315362) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040029 ± 7.93725e-05 (W 0.000183791) | 0.032419 ± 0.00021 (W 0.000191625) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.068118 ± 0.000446019 (W 0.000539194) | 0.079767 ± 0.000300916 (W 0.000941226) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079678 ± 0.000175244 (W 0.000320787) | 0.080517 ± 0.000886093 (W 0.00146448) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.111736 ± 0.000130679 (W 0.000476626) | 0.251402 ± 0.000904732 (W 0.00372581) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.139665 ± 0.000617738 (W 0.000520416) | 0.175214 ± 0.000970253 (W 0.00260974) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.473335 ± 0.00166108 (W 0.00161439) | 2.16247 ± 0.0306169 (W 0.0393214) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.557672 ± 0.00530201 (W 0.00275673) | 0.9275 ± 0.0140505 (W 0.0109193) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.10738 ± 0.00392868 (W 0.00426975) | 8.66871 ± 0.15343 (W 0.269226) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.78803 ± 0.0145498 (W 0.0137491) | 4.82262 ± 0.0156688 (W 0.0655498) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024779 ± 0.000269679 (W 0.000386127) | 0.039879 ± 0.000480729 (W 0.00143762) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.060718 ± 0.000316596 (W 0.000235627) | 0.185214 ± 0.00185004 (W 0.000744479) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.184274 ± 0.000437531 (W 0.00153029) | 0.369239 ± 0.00228931 (W 0.0019163) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.295531 ± 0.000123087 (W 0.00106146) | 0.652199 ± 0.00278967 (W 0.00243969) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.931551 ± 0.00199943 (W 0.00145495) | 3.14705 ± 0.0230716 (W 0.00788531) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.4553 ± 0.013642 (W 0.00792219) | 13.7368 ± 0.167365 (W 0.0299403) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.665782 ± 0.000451646 (W 0.00156234) | 2.45241 ± 0.0471686 (W 0.0493783) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 14.5339 ± 0.0141425 (W 0.0223111) | 80.4887 ± 0.126056 (W 0.469332) | - | 🔵 colmat 5.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 11.8406 ± 0.784937 (W 0.0152638) | 12.5797 ± 0.105797 (W 0.00984156) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.537913 ± 0.00481965 (W 0.00283112) | 0.595472 ± 0.00226937 (W 0.00443257) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.045758 ± 0.000251827 (W 0.000244653) | 0.061258 ± 0.000287112 (W 0.000345934) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024629 ± 0.000690097 (W 3.70162e-05) | 0.054588 ± 0.00031802 (W 0.000966017) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.101027 ± 0.000409878 (W 0.000188903) | 0.249042 ± 0.0013457 (W 0.000916259) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.104777 ± 0.00015201 (W 0.000204047) | 0.211164 ± 0.00188816 (W 0.00165655) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.268771 ± 0.000307208 (W 0.0012614) | 0.468505 ± 0.00129445 (W 0.00265321) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.338679 ± 0.000651887 (W 0.00235576) | 0.431606 ± 0.00177934 (W 0.00237345) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.451306 ± 0.00197328 (W 0.0026213) | 0.824464 ± 0.00212116 (W 0.00258389) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.585382 ± 0.00185359 (W 0.00290125) | 0.726357 ± 0.00205469 (W 0.00337142) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.55172 ± 0.00419141 (W 0.00521422) | 3.92259 ± 0.0389997 (W 0.00995099) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.17996 ± 0.00677582 (W 0.00555962) | 2.94556 ± 0.0154081 (W 0.00446566) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.22447 ± 0.31564 (W 0.00984738) | 18.4517 ± 0.558426 (W 0.0511954) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.7764 ± 0.026729 (W 0.0158205) | 13.5763 ± 0.0649317 (W 0.0229254) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.917645 ± 0.00139603 (W 0.00336853) | 2.67812 ± 0.0465147 (W 0.0345779) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.35093 ± 0.00753359 (W 0.00292599) | 1.69242 ± 0.0200373 (W 0.022554) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 32.9222 ± 0.111878 (W 0.116846) | 93.7709 ± 1.0541 (W 0.471337) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 37.3601 ± 0.198611 (W 0.0696196) | 42.8837 ± 4.49502 (W 0.375941) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 12.8545 ± 0.586705 (W 0.0192472) | 13.7264 ± 0.509391 (W 0.0195005) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 14.0182 ± 0.0426415 (W 0.0594636) | 17.1097 ± 11.1785 (W 0.0206984) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.581062 ± 0.00258357 (W 0.00309524) | 0.64449 ± 0.00513984 (W 0.00304793) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.470795 ± 0.00314543 (W 0.00286983) | 0.559192 ± 0.00155275 (W 0.00202433) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049639 ± 0.00018221 (W 5.33882e-05) | 0.107206 ± 0.000221209 (W 0.000113258) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.050088 ± 0.000190875 (W 0.000101288) | 0.107417 ± 0.000214888 (W 0.000753286) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.214073 ± 0.0007494 (W 0.00107428) | 0.433516 ± 0.00133986 (W 0.00132912) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.215962 ± 0.000733315 (W 0.000746054) | 0.432026 ± 0.00161084 (W 0.00119496) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.527543 ± 0.0028408 (W 0.00238513) | 1.01332 ± 0.000801572 (W 0.000504757) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.525203 ± 0.00240421 (W 0.0013492) | 1.01352 ± 0.00199276 (W 0.00131013) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.980938 ± 0.00209266 (W 0.0042083) | 2.02339 ± 0.00131914 (W 0.00317657) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.98065 ± 0.00158997 (W 0.00297964) | 2.02106 ± 0.00253996 (W 0.00377648) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.24491 ± 0.12771 (W 0.00887736) | 11.2385 ± 0.0696231 (W 0.0164828) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 4.25692 ± 0.146958 (W 0.0119107) | 11.235 ± 0.0149559 (W 0.0154465) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 23.869 ± 0.169036 (W 0.104718) | 41.3581 ± 1.09301 (W 0.140982) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 23.2391 ± 0.605411 (W 0.279657) | 40.3257 ± 0.145442 (W 0.0608188) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.968244 ± 0.00507223 (W 0.00266222) | 1.47008 ± 0.0198648 (W 0.00384345) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.971433 ± 0.00739693 (W 0.00268492) | 1.4713 ± 0.0227952 (W 0.00370401) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.051 ± 0.0785375 (W 0.0603774) | 39.5236 ± 0.014995 (W 0.0544023) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 26.9758 ± 0.08032 (W 0.0231994) | 39.7045 ± 0.0450637 (W 0.0619176) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.4347 ± 0.0199248 (W 0.0152321) | 30.7016 ± 0.0234038 (W 0.0476223) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 18.4342 ± 0.0113577 (W 0.0339247) | 30.7413 ± 0.409315 (W 0.028651) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.910041 ± 0.00187063 (W 0.00260114) | 1.40407 ± 0.00208634 (W 0.00403711) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.90977 ± 0.00241185 (W 0.00394516) | 1.40072 ± 0.00328409 (W 0.00387312) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.127006 ± 0.000499433 (W 0.00102361) | 0.155755 ± 0.000101489 (W 0.00101819) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126166 ± 0.00038 (W 0.00101078) | 0.156114 ± 0.00181665 (W 0.000922161) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.431146 ± 0.00141001 (W 0.00158241) | 0.742356 ± 0.00202298 (W 0.00130159) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.431766 ± 0.000743326 (W 0.00163441) | 0.742326 ± 0.000951122 (W 0.00116039) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.916281 ± 0.00408386 (W 0.0024054) | 1.80896 ± 0.00161376 (W 0.00115859) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.922301 ± 0.00208174 (W 0.0031783) | 1.80737 ± 0.00355741 (W 0.00256559) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.65146 ± 0.0121186 (W 0.00459652) | 2.61751 ± 0.00296155 (W 0.00519603) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.65418 ± 0.00415768 (W 0.00457477) | 2.62377 ± 0.00571245 (W 0.00704643) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.76617 ± 0.158949 (W 0.0104147) | 13.8678 ± 0.0425775 (W 0.02503) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.77215 ± 0.0356898 (W 0.0147603) | 13.8279 ± 0.0282025 (W 0.0222107) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 37.0978 ± 0.117883 (W 0.384198) | 55.186 ± 1.3837 (W 0.436758) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 37.3226 ± 0.14248 (W 0.0936294) | 54.2642 ± 0.550529 (W 0.515927) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.40878 ± 0.00393646 (W 0.00270414) | 2.10518 ± 0.00887263 (W 0.00388041) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.41893 ± 0.00581456 (W 0.00394384) | 2.11732 ± 0.0202277 (W 0.00423212) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 43.2659 ± 0.0210167 (W 0.0516695) | 56.4453 ± 0.317647 (W 0.123941) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 43.4653 ± 0.0399846 (W 0.0409507) | 56.654 ± 0.0288211 (W 0.0547417) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 35.3204 ± 0.18147 (W 0.0348801) | 47.8947 ± 0.0783208 (W 0.0635) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 35.2105 ± 0.0680443 (W 0.0371961) | 48.2049 ± 0.130832 (W 0.0478959) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.36834 ± 0.00246236 (W 0.00255332) | 2.05756 ± 0.011619 (W 0.00294488) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.38094 ± 0.00596073 (W 0.00466235) | 2.07192 ± 0.00625226 (W 0.00843728) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052118 ± 0.000157162 (W 0.000122899) | 0.093667 ± 5.2915e-05 (W 0.000906559) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052598 ± 3.84318e-05 (W 0.000195541) | 0.093947 ± 0.000124231 (W 0.000185472) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.166955 ± 0.000799083 (W 0.00103743) | 0.394748 ± 0.000176315 (W 0.00114567) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.167655 ± 0.00013593 (W 0.00024968) | 0.395627 ± 0.00134179 (W 0.00129381) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.348189 ± 0.00258595 (W 0.00191663) | 0.92064 ± 0.00195725 (W 0.00134749) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.351848 ± 0.00156331 (W 0.00180219) | 0.92324 ± 0.00150699 (W 0.00111902) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.605281 ± 0.00138239 (W 0.00233762) | 1.80475 ± 0.00135841 (W 0.0085371) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.609831 ± 0.000342287 (W 0.00187502) | 1.80955 ± 0.00246209 (W 0.00241701) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.4482 ± 0.00548811 (W 0.00367586) | 7.05582 ± 0.0337589 (W 0.0146718) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.45977 ± 0.0076741 (W 0.00396467) | 7.09688 ± 0.0601903 (W 0.0134717) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.2855 ± 0.0269748 (W 0.0210105) | 26.9526 ± 0.175223 (W 0.0213565) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 13.4532 ± 0.092766 (W 0.0440532) | 27.1986 ± 0.346674 (W 0.325978) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.408266 ± 0.00131247 (W 0.00156526) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.19749 ± 0.0040484 (W 0.00285324) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.66778 ± 0.00948991 (W 0.00348679) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1052 ± 0.0226208 (W 0.00865504) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 45.4707 ± 0.0675021 (W 0.058351) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 187.026 ± 0.359727 (W 0.149185) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00938 ± 6.65833e-05 (W 0.000184218) | 0.013839 ± 5.45008e-05 (W 2.81656e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009449 ± 7.35323e-05 (W 7.69233e-05) | 0.013799 ± 3.05505e-05 (W 8.0853e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.036159 ± 3e-05 (W 0.000575938) | 0.036219 ± 0.000340196 (W 0.000143008) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.036149 ± 0.000255799 (W 0.000190053) | 0.036369 ± 7.26659e-05 (W 0.000268204) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.077097 ± 0.000137588 (W 0.000555248) | 0.078807 ± 0.000310452 (W 0.000508367) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.077087 ± 0.000262565 (W 0.000345024) | 0.078387 ± 0.000359305 (W 0.000487172) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.122866 ± 0.000165025 (W 0.000717544) | 0.124626 ± 0.000732757 (W 0.000623757) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.122566 ± 0.00050319 (W 0.00182605) | 0.124406 ± 0.0003751 (W 0.00124089) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.769955 ± 0.00290419 (W 0.00381046) | 0.775876 ± 0.0062158 (W 0.00158582) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.771705 ± 0.00897431 (W 0.00253252) | 0.775394 ± 0.00609888 (W 0.00147636) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.32758 ± 0.0283248 (W 0.00490462) | 5.30554 ± 0.00779476 (W 0.00618858) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.36413 ± 0.0186852 (W 0.00590876) | 5.30269 ± 0.0148198 (W 0.00461784) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.214823 ± 0.00103957 (W 0.00121332) | 0.237263 ± 0.00167154 (W 0.00202359) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.215113 ± 0.000695009 (W 0.000975664) | 0.229672 ± 0.0035962 (W 0.00128933) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.7476 ± 0.0345615 (W 0.111695) | 13.1786 ± 0.141389 (W 0.0924365) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.6275 ± 0.142244 (W 0.0723493) | 13.0791 ± 0.0735713 (W 0.0686871) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0083 ± 0.000115902 (W 4.9983e-05) | 0.0065 ± 1.73205e-05 (W 4.57515e-05) | 0.01067 ± 9.39521e-05 (W 6.03672e-05) | 🔴 colmat 1.28× slower than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0097 ± 5.91636e-05 (W 5.92723e-05) | 0.00764 ± 5.19615e-06 (W 4.0917e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030249 ± 0.000185023 (W 0.00034576) | 0.026169 ± 0.00010065 (W 4.59804e-05) | 0.052638 ± 0.000171892 (W 0.000106434) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034478 ± 5.48361e-05 (W 0.000403014) | 0.02953 ± 0.00017198 (W 7.795e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061668 ± 0.000621155 (W 0.000255832) | 0.067658 ± 0.000880587 (W 0.000661438) | 0.133695 ± 0.000247124 (W 0.000960098) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107187 ± 0.00106057 (W 0.000672974) | 0.075488 ± 0.000104532 (W 0.00120445) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.110166 ± 0.000586202 (W 0.000775963) | 0.146825 ± 0.00150097 (W 0.00241395) | 0.284551 ± 0.000661614 (W 0.00132709) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.199984 ± 0.000936162 (W 0.00240567) | 0.157875 ± 0.000448144 (W 0.00263441) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.427586 ± 0.00189779 (W 0.00167554) | 0.706167 ± 0.00899876 (W 0.0124366) | 0.575981 ± 0.00182592 (W 0.0019625) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.834213 ± 0.00237789 (W 0.00363484) | 0.771326 ± 0.00159629 (W 0.00512559) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.97363 ± 0.00725112 (W 0.00421339) | 2.97182 ± 0.0457408 (W 0.0564376) | 3.62309 ± 0.0324562 (W 0.00911973) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 3.52426 ± 0.00955217 (W 0.00470219) | 3.15719 ± 0.022556 (W 0.0314264) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.278661 ± 0.00300945 (W 0.0016657) | 0.362009 ± 0.00276171 (W 0.00209183) | 0.595263 ± 0.00495919 (W 0.00841901) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.317642 ± 0.00164725 (W 0.00184334) | 0.393488 ± 0.00250299 (W 0.00171118) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.23742 ± 0.0212393 (W 0.0139055) | 7.84242 ± 0.0278044 (W 0.021769) | 32.7265 ± 2.28399 (W 0.130283) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 5.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 6.82837 ± 0.0231266 (W 0.0220786) | 8.41144 ± 0.0483639 (W 0.0118881) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.51265 ± 0.0150586 (W 0.00542114) | 7.7951 ± 0.376957 (W 0.538086) | 12.8951 ± 0.0378445 (W 0.0105746) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.00424 ± 0.0333528 (W 0.00822484) | 8.02136 ± 0.192867 (W 0.822944) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.136796 ± 0.00061136 (W 0.000473864) | 0.156272 ± 0.00878672 (W 0.0203343) | 0.32944 ± 0.00206259 (W 0.00196902) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.165025 ± 0.00101107 (W 0.00111469) | 0.196264 ± 0.0241638 (W 0.0248453) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0104 ± 2.51064e-05 (W 5.18093e-05) | 0.00918 ± 4.78226e-05 (W 4.3014e-05) | 0.01462 ± 0.00011662 (W 3.57253e-05) | 🔴 colmat 1.13× slower than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011689 ± 0.000102357 (W 6.01357e-05) | 0.01057 ± 7.42765e-05 (W 6.96082e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.067037 ± 0.000416674 (W 0.000416345) | 0.055268 ± 0.000105357 (W 0.000241137) | 0.098627 ± 0.000268887 (W 0.00013895) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071268 ± 5.97523e-05 (W 0.000359661) | 0.059018 ± 0.000320885 (W 0.000250539) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.169935 ± 0.000431946 (W 0.000474334) | 0.174274 ± 0.000384105 (W 0.00116658) | 0.31283 ± 0.00073228 (W 0.000930436) | · | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.211023 ± 0.00058731 (W 0.00143731) | 0.173564 ± 0.000143643 (W 0.000747604) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.270722 ± 0.00131926 (W 0.00154167) | 0.514183 ± 0.00333247 (W 0.00397382) | 0.815043 ± 0.00394396 (W 0.00371123) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 3.01× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.349579 ± 0.00542959 (W 0.0017174) | 0.491055 ± 0.0005026 (W 0.00569842) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.15765 ± 0.00566267 (W 0.00314301) | 4.03331 ± 0.0277142 (W 0.00591686) | 6.58606 ± 0.0465278 (W 0.00889238) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 5.69× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.51089 ± 0.00346169 (W 0.00506713) | 3.85709 ± 0.0417193 (W 0.00547061) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 6.78513 ± 0.0387435 (W 0.00576574) | 17.489 ± 0.16848 (W 0.041287) | 49.2429 ± 0.0951126 (W 0.0329193) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 7.26× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.93567 ± 0.0246682 (W 0.014083) | 16.2808 ± 0.214476 (W 0.0112107) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.489246 ± 0.007215 (W 0.00277471) | 1.1194 ± 0.00512355 (W 0.00175713) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.523715 ± 0.00591539 (W 0.00217209) | 1.1168 ± 0.0035818 (W 0.00327119) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.2061 ± 0.0397847 (W 0.0205688) | 21.0609 ± 0.327402 (W 0.0204241) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.964 ± 0.261859 (W 0.0428211) | 20.8861 ± 0.270603 (W 0.0287562) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 21.4908 ± 0.182483 (W 0.0295274) | 42.0375 ± 0.0580582 (W 0.0445927) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 19.5747 ± 0.285782 (W 0.0333796) | 39.2284 ± 0.16166 (W 0.115674) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.459429 ± 0.0816896 (W 0.00168408) | 1.59242 ± 0.047492 (W 0.00616549) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.450356 ± 0.00628638 (W 0.00717031) | 1.48028 ± 0.0258735 (W 0.00547937) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00303 ± 7.23418e-05 (W 1.79499e-05) | 0.00297 ± 6.30106e-05 (W 2.07364e-05) | 0.00463 ± 3.60555e-05 (W 3.96232e-05) | · | 🔵 colmat 1.53× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00374 ± 2.0502e-05 (W 3.79368e-05) | 0.00349 ± 1.67432e-05 (W 3.11448e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0158 ± 0.000248898 (W 0.000166827) | 0.018399 ± 5.25389e-05 (W 4.04636e-05) | 0.027479 ± 0.000429302 (W 8.73499e-05) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018549 ± 7.95634e-05 (W 6.86899e-05) | 0.019959 ± 5.45619e-05 (W 7.61137e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039409 ± 0.000188336 (W 0.000141451) | 0.045418 ± 0.000101573 (W 0.000111885) | 0.078807 ± 0.000791006 (W 0.000361225) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.045039 ± 0.000142397 (W 0.000118319) | 0.049188 ± 0.000301164 (W 0.000512792) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.068478 ± 0.000202535 (W 0.000257754) | 0.093037 ± 0.00109162 (W 0.00192023) | 0.263222 ± 0.0014798 (W 0.00177259) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 3.84× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.077418 ± 0.000109134 (W 0.000193694) | 0.098887 ± 0.000853932 (W 0.00176873) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.243672 ± 0.00109162 (W 0.00107122) | 0.367348 ± 0.00228187 (W 0.00549276) | 0.340029 ± 0.000355528 (W 0.00819159) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.273781 ± 0.00340431 (W 0.00135628) | 0.410187 ± 0.00116372 (W 0.00645608) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.977889 ± 0.0278721 (W 0.00115833) | 1.31878 ± 0.00701342 (W 0.0407191) | 1.90854 ± 0.0350497 (W 0.00759544) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.26604 ± 0.0331487 (W 0.0227435) | 1.41376 ± 0.00976552 (W 0.050519) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00089 ± 1.73205e-05 (W 1.80056e-05) | 0.00083 ± 0 (W 1.64317e-05) | 0.00064 ± 0 (W 2.50998e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00215 ± 1.52753e-05 (W 2.66683e-05) | 0.00211 ± 1.52753e-05 (W 2.09093e-05) | 0.00166 ± 5.7735e-06 (W 2.38747e-05) | · | 🔴 colmat 1.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00351 ± 1.73205e-05 (W 2.25655e-05) | 0.00356 ± 6.08276e-06 (W 1.92666e-05) | 0.00314 ± 1e-05 (W 1.22474e-05) | · | 🔴 colmat 1.12× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00535 ± 4.45758e-05 (W 3.22986e-05) | 0.00547 ± 4.30155e-05 (W 1.67988e-05) | 0.00509 ± 1.73205e-05 (W 2.04939e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.014049 ± 0.000175072 (W 0.000171418) | 0.016779 ± 0.000161658 (W 9.97111e-05) | 0.017859 ± 1.47309e-05 (W 6.73298e-05) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.040219 ± 0.000464263 (W 0.000331982) | 0.045808 ± 0.00036969 (W 0.00035592) | 0.067048 ± 0.000417892 (W 0.000995647) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00928 ± 0.000231157 (W 3.52605e-05) | 0.0071 ± 5.2915e-05 (W 3.92199e-05) | 0.010589 ± 1.12694e-05 (W 5.23192e-05) | 🔴 colmat 1.31× slower than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010619 ± 0.000115659 (W 7.61393e-05) | 0.00829 ± 5.7735e-06 (W 4.10024e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031469 ± 4.16333e-05 (W 0.000237213) | 0.028079 ± 0.000180093 (W 3.63318e-05) | 0.051478 ± 0.000205687 (W 0.000111073) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.035179 ± 0.000249867 (W 0.00035414) | 0.031089 ± 8.7178e-05 (W 7.09225e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.061638 ± 0.000333816 (W 0.000359444) | 0.071248 ± 0.000832923 (W 0.000832168) | 0.129666 ± 0.000225167 (W 0.000311434) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.068908 ± 0.000301717 (W 0.000218571) | 0.076297 ± 0.00167669 (W 0.00119827) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.109716 ± 0.000340764 (W 0.000644736) | 0.140275 ± 0.00135371 (W 0.00266195) | 0.274102 ± 0.000812786 (W 0.00103263) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.200683 ± 0.00134823 (W 0.00157789) | 0.152855 ± 0.000745743 (W 0.0011915) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.413517 ± 0.000767876 (W 0.00198345) | 0.644869 ± 0.00600655 (W 0.00995502) | 0.490904 ± 0.000325608 (W 0.002154) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.824394 ± 0.000941134 (W 0.00673693) | 0.693628 ± 0.0029486 (W 0.01029) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.94042 ± 0.00810422 (W 0.00404133) | 2.93417 ± 0.0300848 (W 0.0634229) | 3.26068 ± 0.0105046 (W 0.00715452) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 3.42801 ± 0.00628238 (W 0.0152608) | 3.01037 ± 0.0395866 (W 0.0920952) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.010019 ± 5.70117e-05 (W 4.85314e-05) | 0.031289 ± 0.000166433 (W 0.000433763) | 0.01685 ± 0.00016241 (W 5.85944e-05) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052338 ± 0.000325781 (W 6.19944e-05) | 0.133106 ± 0.000982293 (W 0.00155119) | 0.099647 ± 0.00109911 (W 0.000130001) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.168925 ± 0.00202688 (W 0.000877904) | 0.266771 ± 0.0025505 (W 0.00163617) | 0.31114 ± 0.000809588 (W 0.00111441) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.271301 ± 0.00173298 (W 0.000891934) | 0.410757 ± 0.00208983 (W 0.00169165) | 0.271291 ± 0.000464363 (W 0.000937897) | 🔵 colmat 1.51× faster than `faer` | · |  |
| `qr_factor/n256/b1` | 0.867294 ± 0.00140568 (W 0.00122734) | 1.44415 ± 0.00873 (W 0.00384053) | 1.0401 ± 0.00415238 (W 0.00374548) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 4.23416 ± 0.0226386 (W 0.00514548) | 5.24128 ± 0.0144054 (W 0.00529105) | 7.29913 ± 0.00525967 (W 0.00769083) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.600702 ± 0.00342774 (W 0.00195844) | 0.917515 ± 0.00213228 (W 0.00159356) | 0.758249 ± 0.000354218 (W 0.00210108) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 12.5738 ± 0.0439854 (W 0.019728) | 18.9769 ± 0.211936 (W 0.0249176) | 19.3152 ± 0.102879 (W 0.113153) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.4645 ± 0.0313553 (W 0.00781266) | 9.59906 ± 0.0204507 (W 0.0107537) | 22.699 ± 0.0269938 (W 0.0104356) | · | 🔵 colmat 2.40× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.32944 ± 0.000458814 (W 0.0014212) | 0.362079 ± 0.00130731 (W 0.00160979) | 0.792174 ± 0.000963157 (W 0.00187439) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021109 ± 5.1316e-05 (W 5.0322e-05) | 0.052018 ± 0.000581599 (W 0.000337491) | 0.034219 ± 0.000217025 (W 5.47723e-05) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023289 ± 2.47049e-05 (W 3.95626e-05) | 0.054058 ± 0.000565184 (W 0.000366656) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.093227 ± 0.000821361 (W 0.000244806) | 0.189554 ± 0.000100167 (W 0.000695687) | 0.173014 ± 0.000378083 (W 0.00188644) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.101087 ± 0.000781767 (W 0.000272043) | 0.211104 ± 0.000670378 (W 0.00194893) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.246852 ± 0.00132342 (W 0.00136129) | 0.356789 ± 0.00154156 (W 0.00109855) | 0.471995 ± 0.00127343 (W 0.00143763) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.329649 ± 0.00273026 (W 0.00181347) | 0.428766 ± 0.000659492 (W 0.00105469) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.414946 ± 0.000761043 (W 0.00237288) | 0.569842 ± 0.00036731 (W 0.00260574) | 0.579721 ± 0.00262558 (W 0.00359791) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.561872 ± 0.000936898 (W 0.00190269) | 0.710237 ± 0.00279575 (W 0.00291519) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.45033 ± 0.000641159 (W 0.00277114) | 2.05377 ± 0.00579055 (W 0.00293475) | 2.84611 ± 0.00471214 (W 0.00888647) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.10399 ± 0.0136229 (W 0.00496121) | 2.69655 ± 0.00116345 (W 0.00848151) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.15541 ± 0.0455302 (W 0.0109351) | 9.16867 ± 0.0384515 (W 0.0134211) | 17.6848 ± 0.0211086 (W 0.0316066) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 10.4543 ± 0.0225264 (W 0.00680291) | 11.6608 ± 0.0325597 (W 0.0188742) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.863266 ± 0.00146484 (W 0.00145379) | 1.19786 ± 0.0161524 (W 0.00267365) | 1.46535 ± 0.0065354 (W 0.00449436) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.27323 ± 0.00365655 (W 0.0042353) | 1.60628 ± 0.00681654 (W 0.0217254) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 26.8315 ± 0.106508 (W 0.0235425) | 32.7585 ± 0.108467 (W 0.0328451) | 50.9829 ± 0.653999 (W 0.104864) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 34.337 ± 0.109072 (W 0.0407335) | 41.562 ± 0.083472 (W 0.403881) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.1029 ± 0.0231948 (W 0.0217139) | 10.3345 ± 0.0688773 (W 0.0372304) | 25.3491 ± 0.0341346 (W 0.0171511) | · | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.5262 ± 0.0313263 (W 0.0116088) | 10.7731 ± 0.0491955 (W 0.0319452) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.365599 ± 0.00109127 (W 0.00143804) | 0.405698 ± 0.00227921 (W 0.00185303) | 0.863865 ± 0.00106055 (W 0.00450286) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.398977 ± 0.000923021 (W 0.00197264) | 0.444787 ± 0.000476047 (W 0.00179651) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050308 ± 0.000128946 (W 4.23592e-05) | 0.105636 ± 7.83603e-05 (W 0.000978665) | 0.063698 ± 0.00010583 (W 0.000821663) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050548 ± 0.000121533 (W 9.38952e-05) | 0.106076 ± 0.000227156 (W 0.00106826) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.212503 ± 0.00110322 (W 0.000926537) | 0.415876 ± 0.000485558 (W 0.00158536) | 0.30436 ± 0.00219362 (W 0.00138055) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.214353 ± 0.000728583 (W 0.000969056) | 0.415397 ± 0.000735928 (W 0.0012447) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.523123 ± 0.00338223 (W 0.00212442) | 0.996598 ± 0.00370101 (W 0.000677014) | 0.863343 ± 0.00382089 (W 0.00105341) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.523803 ± 0.00206546 (W 0.00121084) | 0.996978 ± 0.00159771 (W 0.00079878) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.968958 ± 0.00290581 (W 0.00211416) | 2.00109 ± 0.00182274 (W 0.0025252) | 1.2812 ± 0.00148925 (W 0.0036491) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.963111 ± 0.00410996 (W 0.00214257) | 2.00562 ± 0.00418016 (W 0.00257757) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.03249 ± 0.0017215 (W 0.0146287) | 10.9671 ± 0.0899616 (W 0.019031) | 8.01792 ± 0.151032 (W 0.0160109) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 4.06815 ± 0.0184696 (W 0.0225825) | 10.94 ± 0.0847799 (W 0.0144649) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 20.8357 ± 0.0676227 (W 0.05217) | 39.1971 ± 0.0993721 (W 0.0398793) | 44.6329 ± 0.0619046 (W 0.0468168) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 20.7338 ± 0.141997 (W 0.072213) | 39.3022 ± 0.511081 (W 0.0335212) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.912445 ± 0.00253225 (W 0.00227902) | 1.41469 ± 0.00451227 (W 0.00242323) | 1.7171 ± 0.0172778 (W 0.0028235) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.919134 ± 0.00290912 (W 0.00264273) | 1.41758 ± 0.00681408 (W 0.00362135) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.4765 ± 0.0357581 (W 0.0376458) | 31.0824 ± 0.349124 (W 0.0544101) | 30.6705 ± 0.416667 (W 0.142955) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 18.4119 ± 0.0268647 (W 0.0248916) | 31.0614 ± 0.24478 (W 0.0748305) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 26.9837 ± 0.0894626 (W 0.0279476) | 39.4922 ± 0.0445908 (W 0.0659509) | 58.0366 ± 0.923775 (W 1.33697) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.0926 ± 0.0564121 (W 0.0410961) | 43.8056 ± 2.52308 (W 0.036092) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.964449 ± 0.000926176 (W 0.00327474) | 1.45896 ± 0.0410099 (W 0.00265909) | 2.38907 ± 0.028618 (W 0.00712183) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.970859 ± 0.00293451 (W 0.0018444) | 1.4758 ± 0.0213264 (W 0.00363396) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.126116 ± 0.00065 (W 0.000177003) | 0.153266 ± 0.000279786 (W 0.00116929) | 0.170505 ± 0.000392059 (W 0.000762752) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.127816 ± 0.00433064 (W 0.000649361) | 0.154315 ± 0.000524595 (W 0.00112321) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.428367 ± 0.000557393 (W 0.00088894) | 0.762915 ± 0.00178463 (W 0.0014407) | 0.655009 ± 0.00155281 (W 0.00146649) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.428877 ± 0.0034684 (W 0.00149621) | 0.762895 ± 0.000745006 (W 0.00137424) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.91439 ± 0.00217128 (W 0.00243406) | 1.78161 ± 0.000767103 (W 0.00301636) | 1.61665 ± 0.000560525 (W 0.00402894) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.91997 ± 0.0010492 (W 0.00257028) | 1.77905 ± 0.000637414 (W 0.00216498) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.62952 ± 0.00415642 (W 0.00525021) | 2.60735 ± 0.0036445 (W 0.00558887) | 2.64415 ± 0.00520397 (W 0.00517197) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.63938 ± 0.00143431 (W 0.0040555) | 2.61174 ± 0.00122678 (W 0.00845083) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.55316 ± 0.0169636 (W 0.00916352) | 13.5387 ± 0.02146 (W 0.0212607) | 14.8399 ± 0.00630199 (W 0.0177636) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 6.56432 ± 0.0224936 (W 0.0214099) | 13.5699 ± 0.017897 (W 0.0188241) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 34.1849 ± 0.0619417 (W 0.0586887) | 53.297 ± 0.901931 (W 0.116973) | 87.4198 ± 0.55657 (W 0.343639) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 34.1897 ± 0.193744 (W 0.0510634) | 52.1761 ± 0.45791 (W 0.35056) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.3509 ± 0.00638994 (W 0.00275134) | 2.05238 ± 0.0148725 (W 0.0044648) | 3.41491 ± 0.0278623 (W 0.00832918) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.35616 ± 0.00487863 (W 0.00671704) | 2.05463 ± 0.00916867 (W 0.00351784) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 34.8657 ± 0.125713 (W 0.0652831) | 47.5222 ± 0.0651029 (W 0.0589989) | 82.409 ± 0.354853 (W 0.232519) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 34.9474 ± 0.0616279 (W 0.0677008) | 47.8884 ± 0.0509117 (W 0.106902) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 43.5765 ± 0.176502 (W 0.0914708) | 56.8497 ± 0.0327142 (W 0.0616432) | 122.588 ± 1.48046 (W 2.10414) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 43.6812 ± 0.0615792 (W 0.0423594) | 57.0228 ± 0.0428693 (W 0.050312) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.42883 ± 0.00385786 (W 0.002997) | 2.12073 ± 0.0104914 (W 0.00509334) | 4.73653 ± 0.0497596 (W 0.0143784) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.44396 ± 0.00364573 (W 0.00330009) | 2.13451 ± 0.0051496 (W 0.00607756) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052128 ± 0.000177764 (W 0.000136635) | 0.093717 ± 8.14453e-05 (W 0.000565818) | 0.097767 ± 0.000135525 (W 0.000820731) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.052608 ± 0.000216564 (W 9.01676e-05) | 0.094107 ± 0.000115902 (W 0.000891583) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.168164 ± 0.00246883 (W 0.000425744) | 0.394498 ± 0.000255754 (W 0.00111564) | 0.350519 ± 0.000349643 (W 0.00147828) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.168204 ± 0.0026587 (W 0.00120436) | 0.395688 ± 0.000823098 (W 0.0013681) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.348289 ± 0.00194363 (W 0.00132598) | 0.92146 ± 0.0102392 (W 0.00116182) | 0.722786 ± 0.00135499 (W 0.00268828) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.350599 ± 0.00103947 (W 0.00122322) | 0.92336 ± 0.00116134 (W 0.000782621) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.595321 ± 0.000863501 (W 0.00164541) | 1.79995 ± 0.000824085 (W 0.00391276) | 1.2657 ± 0.00536559 (W 0.00488283) | 🔵 colmat 3.02× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.599381 ± 0.00122609 (W 0.00187989) | 1.79788 ± 0.000399298 (W 0.00227335) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.41615 ± 0.0923122 (W 0.00429392) | 6.92737 ± 0.0295061 (W 0.013923) | 6.2063 ± 0.0114599 (W 0.0159959) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.42406 ± 0.00727454 (W 0.00530923) | 6.95521 ± 0.00532786 (W 0.0113235) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.2212 ± 0.088764 (W 0.0153077) | 26.0723 ± 0.218035 (W 0.0200513) | 31.8759 ± 0.0676468 (W 0.0429595) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 13.2115 ± 0.0283333 (W 0.0122345) | 25.8896 ± 0.0832987 (W 0.203842) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.409237 ± 0.00151163 (W 0.000856901) | - | 0.632219 ± 0.00117191 (W 0.00134537) | - | 🔵 colmat 1.54× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.1846 ± 0.00279736 (W 0.00252326) | - | 3.62019 ± 0.0261819 (W 0.00370691) | - | 🔵 colmat 1.66× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.81704 ± 0.00866186 (W 0.00518517) | - | 8.86497 ± 0.00860537 (W 0.00517704) | - | 🔵 colmat 1.52× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.0861 ± 0.0330918 (W 0.0122255) | - | 17.0802 ± 0.0354533 (W 0.038121) | - | 🔵 colmat 1.69× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 45.1389 ± 0.0765087 (W 0.0481491) | - | 70.4506 ± 0.265436 (W 0.0592998) | - | 🔵 colmat 1.56× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 182.87 ± 0.357896 (W 0.205394) | - | 461.119 ± 4.4867 (W 0.489057) | - | 🔵 colmat 2.52× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00969 ± 0.000159478 (W 0.000150304) | 0.013679 ± 3.50761e-05 (W 5.18874e-05) | 0.011669 ± 4.63717e-05 (W 7.38871e-05) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00981 ± 5.50757e-05 (W 8.63609e-05) | 0.013659 ± 2.5632e-05 (W 7.69558e-05) | 0.021369 ± 4.6188e-05 (W 1.73868e-05) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.036099 ± 0.000265016 (W 0.000307977) | 0.036269 ± 0.00013653 (W 0.000177874) | 0.061679 ± 0.000671841 (W 0.0012982) | · | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.035969 ± 0.000174261 (W 0.000380254) | 0.036608 ± 0.000286898 (W 0.000274181) | 0.067517 ± 0.000219317 (W 0.000326538) | · | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.075218 ± 0.000712889 (W 0.000357506) | 0.077018 ± 0.00043715 (W 0.000263029) | 0.140105 ± 5.03322e-05 (W 0.000940253) | · | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.074188 ± 0.00026126 (W 0.000750437) | 0.077018 ± 9.15442e-05 (W 0.000365363) | 0.157475 ± 0.000596574 (W 0.000397026) | · | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.121126 ± 0.000941134 (W 0.00116493) | 0.122326 ± 0.0003005 (W 0.00194638) | 0.466545 ± 0.00308676 (W 0.00347126) | · | 🔵 colmat 3.85× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.121066 ± 0.00123517 (W 0.000861992) | 0.122136 ± 0.000816895 (W 0.000338231) | 0.298041 ± 0.00125787 (W 0.00273374) | · | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.766895 ± 0.00151494 (W 0.00264917) | 0.794724 ± 0.0128357 (W 0.00305289) | 3.47475 ± 0.0349042 (W 0.0113621) | · | 🔵 colmat 4.53× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.765495 ± 0.00104472 (W 0.00150285) | 0.774715 ± 0.00770773 (W 0.0025545) | 1.8525 ± 0.000445243 (W 0.0081009) | · | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.27755 ± 0.0124572 (W 0.00731413) | 5.2622 ± 0.00697769 (W 0.00741448) | 20.1998 ± 0.301237 (W 0.0317058) | · | 🔵 colmat 3.83× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.29063 ± 0.0148902 (W 0.00780084) | 5.25406 ± 0.0125026 (W 0.00917733) | 10.8882 ± 0.0369441 (W 0.0253145) | · | 🔵 colmat 2.06× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.223974 ± 0.00189712 (W 0.000854722) | 0.264802 ± 0.0217685 (W 0.00190341) | 0.747306 ± 0.0097409 (W 0.00305487) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.92 of the difference) | 🔵 colmat 3.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.226522 ± 0.00040287 (W 0.00120171) | 0.286912 ± 0.0166265 (W 0.00134732) | 0.757709 ± 0.00357152 (W 0.00450538) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.2127 ± 0.0137727 (W 0.0300088) | 15.0765 ± 0.243604 (W 0.0144876) | 40.1399 ± 1.07316 (W 0.0424294) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.04× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.1458 ± 0.0288733 (W 0.0366452) | 15.0517 ± 0.0888042 (W 0.0119427) | 31.3677 ± 0.200195 (W 0.0305075) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00423 ± 4.98029e-05 (W 4.39113e-05) | 0.00508 ± 4.6188e-05 (W 2.99366e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00552 ± 9.26841e-05 (W 5.81309e-05) | 0.00469 ± 1.51767e-05 (W 5.12269e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01315 ± 0 (W 6.43141e-05) | 0.02304 ± 0.000302187 (W 0.000276093) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01729 ± 2.58908e-05 (W 7.79442e-05) | 0.01696 ± 4.7085e-05 (W 0.000818191) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035588 ± 0.000136847 (W 0.00118598) | 0.058148 ± 0.000450037 (W 0.000276622) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036469 ± 9.45163e-05 (W 0.000247063) | 0.038909 ± 0.000190421 (W 0.000678064) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055418 ± 0.000145946 (W 0.00147952) | 0.114336 ± 0.00250632 (W 0.00100182) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059879 ± 0.000306345 (W 0.000759638) | 0.073927 ± 0.00107048 (W 0.00144942) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.179614 ± 0.000323161 (W 0.00192668) | 0.948139 ± 0.0208732 (W 0.0258663) | - | 🔵 colmat 5.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.288771 ± 0.00190144 (W 0.0022622) | 0.374798 ± 0.00395993 (W 0.00178452) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.705688 ± 0.00114119 (W 0.00355436) | 5.33408 ± 0.113135 (W 0.176895) | - | 🔵 colmat 7.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.21127 ± 0.00776903 (W 0.00235436) | 1.88217 ± 0.0292393 (W 0.033929) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.142716 ± 0.000704367 (W 0.00147348) | 0.521395 ± 0.00518364 (W 0.0072152) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161686 ± 0.00134204 (W 0.000738734) | 0.195304 ± 0.000240208 (W 0.00504174) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.16406 ± 0.00569775 (W 0.0139636) | 15.8699 ± 0.0852915 (W 0.045852) | - | 🔵 colmat 7.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.82933 ± 0.0332191 (W 0.0498655) | 4.86354 ± 0.0093161 (W 0.0133104) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.01095 ± 0.0456799 (W 0.00298729) | 22.3803 ± 3.44233 (W 3.96689) | - | 🔵 colmat 22.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.3988 ± 0.0627994 (W 0.408635) | 14.2398 ± 4.44486 (W 0.290237) | - | 🔵 colmat 4.19× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.050549 ± 0.000204842 (W 0.000521627) | 1.08515 ± 0.00383162 (W 0.20069) | - | 🔵 colmat 21.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.126106 ± 0.000270062 (W 0.000658445) | 0.218263 ± 0.00664885 (W 0.00887971) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006949 ± 6.96443e-05 (W 2.17532e-05) | 0.00552 ± 0.000126295 (W 1.81163e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00866 ± 3.51188e-05 (W 2.51237e-05) | 0.006559 ± 7.83603e-05 (W 6.93268e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025599 ± 0.000197181 (W 3.0532e-05) | 0.023349 ± 0.000115326 (W 2.74991e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030169 ± 0.00026 (W 8.20366e-05) | 0.025789 ± 0.000157735 (W 5.50291e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062178 ± 0.000411866 (W 7.4364e-05) | 0.058258 ± 0.00066053 (W 6.04094e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071007 ± 0.000102763 (W 0.000129071) | 0.062018 ± 0.000432088 (W 0.000367874) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.133435 ± 0.000929746 (W 0.000436769) | 0.124776 ± 0.000946811 (W 0.00087912) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.157985 ± 0.000282135 (W 0.000712566) | 0.133726 ± 0.000401846 (W 0.00110007) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.596471 ± 0.0200992 (W 0.00230339) | 0.896491 ± 0.00536377 (W 0.0038614) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.673845 ± 0.00277772 (W 0.00217828) | 0.841233 ± 0.00298347 (W 0.00282896) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.2041 ± 0.121184 (W 0.00667774) | 6.92465 ± 0.00775692 (W 0.0104238) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.70012 ± 0.00612773 (W 0.00884592) | 6.31008 ± 0.0528544 (W 0.0128178) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.262241 ± 0.00144284 (W 0.00623063) | 0.603001 ± 0.00735604 (W 0.0034374) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.278181 ± 0.00124828 (W 0.00595587) | 0.34111 ± 0.00486901 (W 0.00829644) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.25512 ± 0.0203132 (W 0.040028) | 19.0956 ± 0.0603364 (W 0.0247546) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.99998 ± 0.0331746 (W 0.0488823) | 8.20976 ± 0.0189989 (W 0.0195305) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.5532 ± 0.0199155 (W 0.00375675) | 6.34435 ± 0.108435 (W 0.00571762) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.22922 ± 0.0811914 (W 0.0855903) | 22.8495 ± 5.44032 (W 0.177252) | - | 🔵 colmat 3.16× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.176045 ± 0.000788917 (W 0.00098238) | 0.30368 ± 0.00047 (W 0.000979096) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.362678 ± 0.00100429 (W 0.00145205) | 0.701198 ± 0.0028628 (W 0.00441971) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.002189 ± 0.000112429 (W 2.30261e-05) | 0.002609 ± 1.12694e-05 (W 8.31865e-06) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00178 ± 1e-05 (W 5.41295e-05) | 0.00173 ± 5.7735e-06 (W 3.27109e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00923 ± 4.6188e-05 (W 2.51635e-05) | 0.01897 ± 0.000177286 (W 0.000113852) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.006869 ± 2.28108e-05 (W 4.40136e-05) | 0.00675 ± 6.4291e-05 (W 4.76256e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01711 ± 0.000620672 (W 7.25693e-05) | 0.030339 ± 0.000483839 (W 0.0278477) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01355 ± 1.70392e-05 (W 7.76614e-05) | 0.017079 ± 0.00020502 (W 0.000313522) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029559 ± 0.000293995 (W 0.00019773) | 0.120717 ± 0.0367211 (W 0.0284778) | - | 🔵 colmat 4.08× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024689 ± 0.000141846 (W 8.89674e-05) | 0.031369 ± 0.000961457 (W 0.000818077) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.091227 ± 0.00299345 (W 0.000737564) | 0.388848 ± 0.0356682 (W 0.0429848) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.105986 ± 0.000246261 (W 0.00127674) | 0.171956 ± 0.00179599 (W 0.00467153) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.365399 ± 0.00139969 (W 0.00254013) | 0.887262 ± 0.0468384 (W 0.067965) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.385932 ± 0.000548439 (W 0.00221763) | 0.748866 ± 0.0880517 (W 0.0316567) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00054 ± 1.09697e-05 (W 1.67332e-05) | 0.00047 ± 0 (W 1.09545e-05) | 0.00031 ± 0 (W 2.23607e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0011 ± 1.21244e-05 (W 2e-05) | 0.00097 ± 0 (W 1.34164e-05) | 0.0006 ± 5.7735e-06 (W 2.82843e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.83× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00184 ± 1.52753e-05 (W 2.04939e-05) | 0.00164 ± 2.64575e-05 (W 1.30384e-05) | 0.00093 ± 5.7735e-06 (W 2.1822e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.98× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00237 ± 1.52753e-05 (W 2.50998e-05) | 0.00218 ± 5.7735e-06 (W 1.81659e-05) | 0.00132 ± 0 (W 1.64317e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.80× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00638 ± 5.1316e-05 (W 2.72452e-05) | 0.005949 ± 1.57162e-05 (W 3.40617e-05) | 0.00338 ± 5.7735e-06 (W 2.19089e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.89× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01488 ± 5.2915e-05 (W 9.74792e-05) | 0.01378 ± 9.89966e-05 (W 0.00012536) | 0.010359 ± 0.000225655 (W 6.42822e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004949 ± 6.09945e-05 (W 4.06473e-05) | 0.005609 ± 1.95021e-05 (W 4.00649e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00658 ± 2.3094e-05 (W 2.51635e-05) | 0.00536 ± 0.000121655 (W 0.000108305) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01284 ± 0.000164418 (W 4.66615e-05) | 0.023569 ± 0.000261024 (W 0.000347396) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0186 ± 7.02163e-05 (W 6.05417e-05) | 0.017479 ± 0.000103523 (W 0.000440969) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.030249 ± 0.000774231 (W 0.000683791) | 0.055658 ± 0.000820386 (W 0.000452204) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037919 ± 9.20887e-05 (W 0.000745793) | 0.037689 ± 0.000245024 (W 0.000502251) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045258 ± 0.000162482 (W 0.000775243) | 0.110536 ± 0.00171977 (W 0.000606178) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.061848 ± 0.0004805 (W 0.000276532) | 0.073278 ± 0.000560426 (W 0.000673584) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.185606 ± 0.000319908 (W 0.00158768) | 0.663766 ± 0.00783691 (W 0.00948869) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.210883 ± 0.00133652 (W 0.0013737) | 0.358003 ± 0.00207066 (W 0.00549815) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.677619 ± 0.000641439 (W 0.00218038) | 4.13144 ± 0.138779 (W 0.127744) | - | 🔵 colmat 6.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.848441 ± 0.00966886 (W 0.00298471) | 1.83915 ± 0.0426945 (W 0.0371794) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01258 ± 3.04467e-05 (W 0.000100585) | 0.025379 ± 0.000170587 (W 0.000295896) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.023949 ± 0.000656917 (W 0.000178045) | 0.131256 ± 0.000563116 (W 0.00188047) | - | 🔵 colmat 5.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.052198 ± 8.0829e-05 (W 0.000447159) | 0.273652 ± 0.00235446 (W 0.00236831) | - | 🔵 colmat 5.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.093297 ± 4.95008e-05 (W 0.00046551) | 0.433776 ± 0.00155462 (W 0.00195989) | - | 🔵 colmat 4.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.377258 ± 0.00179293 (W 0.00214372) | 1.53929 ± 0.00790723 (W 0.00602443) | - | 🔵 colmat 4.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.37135 ± 0.00645643 (W 0.00245903) | 7.60257 ± 0.0445128 (W 0.0371213) | - | 🔵 colmat 5.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.289651 ± 0.000677673 (W 0.00175883) | 1.43822 ± 0.00843274 (W 0.0259473) | - | 🔵 colmat 4.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.01906 ± 0.00508082 (W 0.0241773) | 33.3352 ± 0.148938 (W 0.149148) | - | 🔵 colmat 8.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.11751 ± 0.0566345 (W 0.0113615) | 4.96484 ± 0.405143 (W 0.0177804) | - | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.376588 ± 0.00149179 (W 0.00229652) | 0.430736 ± 0.00325701 (W 0.00345221) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01974 ± 0.000379153 (W 8.78709e-05) | 0.032279 ± 0.000244336 (W 0.000173868) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01377 ± 0.000302875 (W 0.000130757) | 0.027909 ± 0.000122517 (W 0.000234989) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.044978 ± 0.000193443 (W 0.000193161) | 0.158734 ± 0.00179907 (W 0.00120984) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046498 ± 0.000187705 (W 0.000285906) | 0.118396 ± 0.000980867 (W 0.0011813) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.095577 ± 0.000707036 (W 0.00042665) | 0.323869 ± 0.000876419 (W 0.00245588) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.098317 ± 0.000166433 (W 0.000483463) | 0.233962 ± 0.0023023 (W 0.000893113) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.162775 ± 0.000604128 (W 0.00114764) | 0.517303 ± 0.00205933 (W 0.00279018) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.182944 ± 0.000738179 (W 0.00125027) | 0.368978 ± 0.0012357 (W 0.00132089) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.505689 ± 0.00117737 (W 0.00182502) | 1.64531 ± 0.00701716 (W 0.0115361) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.666925 ± 0.00194591 (W 0.00240099) | 1.10882 ± 0.00855865 (W 0.00263354) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.10971 ± 0.0066143 (W 0.00496912) | 8.34126 ± 0.214792 (W 0.0222259) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.77162 ± 0.0100639 (W 0.00764066) | 4.11414 ± 0.0396858 (W 0.0207587) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.385618 ± 0.00433195 (W 0.00918126) | 1.47937 ± 0.0120981 (W 0.0146144) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.457556 ± 0.00265594 (W 0.000872857) | 0.618431 ± 0.00137158 (W 0.0138607) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 7.27733 ± 0.0495282 (W 0.0168376) | 35.363 ± 0.122748 (W 0.100423) | - | 🔵 colmat 4.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 8.65694 ± 0.017932 (W 0.0192493) | 11.2141 ± 0.888737 (W 0.0159519) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.12668 ± 0.0475154 (W 0.0101302) | 4.51085 ± 0.0286106 (W 0.0159818) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 4.55885 ± 0.018165 (W 0.0367579) | 7.7697 ± 2.50909 (W 0.0205774) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.390848 ± 0.00112249 (W 0.00378649) | 0.447156 ± 0.0022281 (W 0.00368559) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.235183 ± 0.000842307 (W 0.00320628) | 0.30666 ± 0.0013689 (W 0.00155391) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032419 ± 7.2111e-05 (W 6.1887e-05) | 0.073068 ± 7.50555e-05 (W 7.67222e-05) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032849 ± 5.2915e-05 (W 9.1214e-05) | 0.073408 ± 9.97848e-05 (W 0.00100832) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.114106 ± 0.00021159 (W 0.000284721) | 0.264091 ± 0.00112681 (W 0.00101885) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.114376 ± 0.000245017 (W 0.000688257) | 0.265541 ± 0.000328664 (W 0.00104002) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.255862 ± 0.000848548 (W 0.000877085) | 0.586681 ± 0.00107932 (W 0.00164898) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.256291 ± 0.00125822 (W 0.00141885) | 0.585741 ± 0.00107296 (W 0.00123642) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.469587 ± 0.00248664 (W 0.00134884) | 0.950424 ± 0.00243667 (W 0.00159478) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.470947 ± 0.00272729 (W 0.000925018) | 0.951874 ± 0.0178155 (W 0.00205851) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.02194 ± 0.00643003 (W 0.00686982) | 4.35645 ± 0.00827103 (W 0.00795144) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.0096 ± 0.00483591 (W 0.00402036) | 4.35596 ± 0.0124508 (W 0.00614141) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.22987 ± 0.263854 (W 0.0126506) | 19.0104 ± 0.148861 (W 0.0155111) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 8.24062 ± 0.0239869 (W 0.0110807) | 18.9279 ± 0.213707 (W 0.0257903) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.446477 ± 0.00103373 (W 0.00466592) | 0.826421 ± 0.00506596 (W 0.00373374) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.451938 ± 0.000750595 (W 0.0028974) | 0.826714 ± 0.0012147 (W 0.00267624) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.57635 ± 0.0132529 (W 0.0161119) | 13.3382 ± 0.0359166 (W 0.0185745) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.54945 ± 0.0249249 (W 0.0137539) | 13.4227 ± 0.538661 (W 0.0178861) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.39113 ± 0.00978036 (W 0.00447854) | 11.116 ± 0.0244034 (W 0.0219537) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.42576 ± 0.0193024 (W 0.0127143) | 11.1137 ± 0.0570332 (W 0.0128762) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.412666 ± 0.00154156 (W 0.0013942) | 0.795424 ± 0.000936447 (W 0.0026278) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.412476 ± 0.000531633 (W 0.00123448) | 0.795265 ± 0.00206412 (W 0.00395899) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.081477 ± 0.0009912 (W 0.000363611) | 0.090537 ± 0.000447363 (W 0.000677621) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.081947 ± 3.05505e-05 (W 0.00099152) | 0.091157 ± 0.000257099 (W 9.18651e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.237913 ± 0.00090706 (W 0.00183408) | 0.358999 ± 0.00216813 (W 0.00135486) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.248442 ± 0.000835165 (W 0.00195543) | 0.358339 ± 0.0023651 (W 0.000542062) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.453706 ± 0.00091 (W 0.00334921) | 1.01079 ± 0.00251028 (W 0.000853778) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.453665 ± 0.000109576 (W 0.0014551) | 1.01153 ± 0.00152422 (W 0.00112246) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.775548 ± 0.0013935 (W 0.00189881) | 1.18327 ± 0.00114867 (W 0.00445938) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.777863 ± 0.00140356 (W 0.00189364) | 1.18789 ± 0.00112544 (W 0.00267146) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.80151 ± 0.006931 (W 0.00420058) | 5.3435 ± 0.0186301 (W 0.0248653) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.8123 ± 0.0152172 (W 0.00617011) | 5.4152 ± 0.0147186 (W 0.0295918) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 11.4775 ± 0.0843248 (W 0.0165352) | 22.6684 ± 0.0547854 (W 0.0318387) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 11.3948 ± 0.00791348 (W 0.0217742) | 23.1931 ± 0.275077 (W 0.105172) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.600191 ± 0.00373452 (W 0.00257975) | 0.971214 ± 0.00459577 (W 0.00234091) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.603882 ± 0.00432153 (W 0.00434573) | 0.977079 ± 0.00312559 (W 0.00337602) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.0485 ± 0.0581076 (W 0.00955361) | 16.4595 ± 0.568976 (W 0.0293804) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 11.2797 ± 0.0150098 (W 0.0530838) | 17.3656 ± 0.506907 (W 0.0290021) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 8.97513 ± 0.0677124 (W 0.0172182) | 14.6665 ± 0.0845378 (W 0.0414102) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.12173 ± 0.0493401 (W 0.0446729) | 14.6965 ± 0.0730432 (W 0.0321497) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.563122 ± 0.000500633 (W 0.00204276) | 0.976938 ± 0.00216509 (W 0.00150617) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.568622 ± 0.000714381 (W 0.00232329) | 0.984948 ± 0.00500099 (W 0.0031947) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037229 ± 0.000245017 (W 0.000189386) | 0.058018 ± 0.000299734 (W 0.00108967) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.037658 ± 0.000266721 (W 0.000410049) | 0.058348 ± 0.000187662 (W 0.000111464) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.102837 ± 0.000247683 (W 0.000395272) | 0.216923 ± 0.000855823 (W 0.000479985) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.103687 ± 0.00157735 (W 0.000560091) | 0.218263 ± 0.000618088 (W 0.000887226) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.212323 ± 0.00099544 (W 0.00129979) | 0.495714 ± 0.00217514 (W 0.00133851) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.213473 ± 0.000847591 (W 0.0016953) | 0.497914 ± 0.000986053 (W 0.000863626) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.348019 ± 0.000826662 (W 0.00190795) | 0.958129 ± 0.00188447 (W 0.00118426) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.349389 ± 0.00255301 (W 0.00149209) | 0.95853 ± 0.00162133 (W 0.00139908) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.14486 ± 0.00117086 (W 0.00201129) | 2.64623 ± 0.00158793 (W 0.0109495) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.15705 ± 0.00373573 (W 0.00350039) | 2.66298 ± 0.000862031 (W 0.00824643) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.41044 ± 0.00601667 (W 0.00595894) | 9.3268 ± 0.0381016 (W 0.00893039) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.41081 ± 0.004428 (W 0.00933823) | 9.289 ± 0.0326288 (W 0.0137529) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00396 ± 0.000108167 (W 6.89289e-05) | 0.00402 ± 1e-05 (W 5.21536e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.004 ± 4.0129e-05 (W 0.000108785) | 0.00404 ± 4.16333e-05 (W 2.28035e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.009279 ± 0.000127738 (W 0.000258283) | 0.008909 ± 6.02522e-05 (W 0.000196128) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00918 ± 7.03586e-05 (W 0.000195842) | 0.008719 ± 3.5171e-05 (W 0.000184736) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.020259 ± 0.000249721 (W 0.000303981) | 0.0194 ± 0.000270512 (W 0.000637798) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.02131 ± 0.000374567 (W 0.0004441) | 0.01937 ± 0.0002757 (W 0.000561644) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.029219 ± 0.000167432 (W 0.000272085) | 0.027129 ± 0.000225581 (W 0.000195021) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.030829 ± 0.000362261 (W 0.000520817) | 0.027219 ± 0.000197315 (W 0.000208318) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.134446 ± 0.000956776 (W 0.0008338) | 0.134005 ± 0.0009795 (W 0.00141344) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.135377 ± 0.000624741 (W 0.00074962) | 0.134006 ± 0.000720023 (W 0.00102406) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.862507 ± 0.00307807 (W 0.0022885) | 0.849113 ± 0.0102226 (W 0.00274942) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.859157 ± 0.00276305 (W 0.00324613) | 0.853963 ± 0.00375271 (W 0.00450089) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.049298 ± 0.00125845 (W 0.00162041) | 0.044058 ± 0.000396834 (W 0.000868071) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.047988 ± 0.000152218 (W 0.00123476) | 0.044259 ± 0.000791316 (W 0.00113225) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.70472 ± 0.0139844 (W 0.00257553) | 1.66261 ± 0.00374538 (W 0.00463273) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.70394 ± 0.0089744 (W 0.00431081) | 1.66107 ± 0.00597897 (W 0.00521408) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00339 ± 2.3094e-05 (W 2.77489e-05) | 0.00363 ± 2.3094e-05 (W 3.37964e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.004219 ± 6.08276e-06 (W 3.16259e-05) | 0.00451 ± 5.32948e-05 (W 5.54977e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01144 ± 0.000150444 (W 0.000124965) | 0.014369 ± 0.00015885 (W 0.000470906) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01305 ± 8.46778e-05 (W 0.000106053) | 0.01627 ± 2.08167e-05 (W 0.000385574) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023889 ± 6.70099e-05 (W 0.000212418) | 0.033209 ± 0.000517977 (W 0.000476057) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026539 ± 0.000164621 (W 0.000258188) | 0.037029 ± 0.000450814 (W 0.000672034) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039549 ± 0.000340735 (W 0.00038592) | 0.064198 ± 0.000940284 (W 0.000872274) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.044178 ± 0.000204932 (W 0.000305624) | 0.070298 ± 0.000654505 (W 0.00123752) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.129686 ± 0.00103058 (W 0.00201034) | 0.281971 ± 0.00458501 (W 0.00868199) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222223 ± 0.000466798 (W 0.00256878) | 0.30863 ± 0.00394102 (W 0.00688978) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.542313 ± 0.00045352 (W 0.00264905) | 1.18177 ± 0.0369346 (W 0.045506) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.93618 ± 0.00544515 (W 0.00310142) | 1.25897 ± 0.0251893 (W 0.0273436) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085498 ± 0.00118333 (W 0.000499388) | 0.156115 ± 0.00148906 (W 0.00211482) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094977 ± 0.000103055 (W 0.000901814) | 0.162245 ± 0.000919395 (W 0.00158636) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.38352 ± 0.00351811 (W 0.00452253) | 2.50586 ± 0.0144861 (W 0.00672119) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.5249 ± 0.000192065 (W 0.00485112) | 2.65169 ± 0.0149808 (W 0.0118278) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02301 ± 0.0019418 (W 0.00228431) | 1.62159 ± 0.0840093 (W 0.13097) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.14538 ± 0.00329686 (W 0.0030791) | 1.65081 ± 0.110157 (W 0.128574) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.050139 ± 0.000315013 (W 0.000229448) | 0.076618 ± 0.00850522 (W 0.0118186) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.057468 ± 0.000134288 (W 0.0003354) | 0.082987 ± 0.00694611 (W 0.00963854) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00646 ± 1.1547e-05 (W 3.23605e-05) | 0.00558 ± 1.58219e-05 (W 2.97187e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00741 ± 6e-05 (W 4.31648e-05) | 0.00657 ± 7e-05 (W 5.36675e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.024149 ± 0.00019126 (W 6.47163e-05) | 0.023689 ± 0.000441626 (W 0.000883011) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025929 ± 0.000245724 (W 5.46736e-05) | 0.025379 ± 0.000492375 (W 0.000107746) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059198 ± 0.000271846 (W 0.000379566) | 0.056499 ± 0.000156238 (W 0.000809898) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.062458 ± 0.00120176 (W 0.00047634) | 0.060698 ± 0.000661614 (W 0.0016692) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.135007 ± 0.000785275 (W 0.000420029) | 0.123087 ± 0.000202823 (W 0.000122822) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.140535 ± 0.0167616 (W 0.00115471) | 0.128327 ± 0.00106194 (W 0.00101416) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.538523 ± 0.00199314 (W 0.00162538) | 0.832374 ± 0.000916756 (W 0.00316872) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.604177 ± 0.00450246 (W 0.0029244) | 0.774035 ± 0.00364652 (W 0.00640758) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.18331 ± 0.0357316 (W 0.00653074) | 5.98209 ± 0.00807003 (W 0.011145) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.4201 ± 0.0124829 (W 0.00608355) | 5.66036 ± 0.0182337 (W 0.0156027) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.205764 ± 0.00493302 (W 0.00644712) | 0.318921 ± 0.00876067 (W 0.0036531) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.216124 ± 0.0025875 (W 0.0044287) | 0.300782 ± 0.00355821 (W 0.0083936) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.02207 ± 0.0170685 (W 0.0230659) | 6.2564 ± 0.0190005 (W 0.00708649) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.71017 ± 0.00746829 (W 0.00458339) | 5.92462 ± 0.00493387 (W 0.00519774) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.54823 ± 0.0256402 (W 0.00592175) | 12.3909 ± 0.0443007 (W 0.0231175) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.97886 ± 0.0451635 (W 0.00482054) | 11.7424 ± 0.0190627 (W 0.127083) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.30236 ± 0.00182354 (W 0.0013192) | 0.554952 ± 0.00927777 (W 0.00613945) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.374838 ± 0.0451996 (W 0.00128492) | 0.553342 ± 0.00499113 (W 0.00506021) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 1.52753e-05 (W 1.34164e-05) | 0.00129 ± 5.7735e-06 (W 1.78885e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00173 ± 4.16333e-05 (W 4.76445e-05) | 0.00166 ± 5.7735e-05 (W 2.48998e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00576 ± 5.56776e-05 (W 1.52381e-05) | 0.00564 ± 6.71342e-05 (W 1.85257e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.006789 ± 1.95021e-05 (W 3.46165e-05) | 0.00661 ± 1.52753e-05 (W 3.80421e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01125 ± 2.94449e-05 (W 3.0468e-05) | 0.0142 ± 0.000290443 (W 0.000261305) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013289 ± 1.18462e-05 (W 7.68199e-05) | 0.016559 ± 0.000493829 (W 0.000378673) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.020199 ± 0.000136236 (W 0.000104486) | 0.027719 ± 0.000688012 (W 0.000905845) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.0241 ± 0.00012995 (W 0.000150984) | 0.030739 ± 0.000615663 (W 0.00063042) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.067907 ± 0.000120876 (W 0.00037374) | 0.133086 ± 0.00216477 (W 0.00445285) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.081748 ± 0.000948276 (W 0.000214152) | 0.147756 ± 0.00102113 (W 0.00308573) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.233572 ± 0.000351543 (W 0.000810453) | 0.389667 ± 0.00362477 (W 0.0108276) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.283264 ± 0.0016127 (W 0.00262369) | 0.466965 ± 0.0201883 (W 0.027647) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00058 ± 1.52753e-05 (W 2.50998e-05) | 0.00052 ± 1.52753e-05 (W 1.58114e-05) | 0.00031 ± 0 (W 2.58844e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00124 ± 1.1547e-05 (W 2.28035e-05) | 0.0011 ± 1.1547e-05 (W 1.73205e-05) | 0.00058 ± 5.7735e-06 (W 2.07171e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 2.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00192 ± 1.52753e-05 (W 2.94958e-05) | 0.00174 ± 0 (W 1.30384e-05) | 0.00089 ± 1.1547e-05 (W 2.30217e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.16× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0028 ± 2.08167e-05 (W 1.92354e-05) | 0.00257 ± 1.52753e-05 (W 2.15221e-05) | 0.00125 ± 5.7735e-06 (W 2.28035e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 2.24× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00738 ± 5.1316e-05 (W 3.65814e-05) | 0.00717 ± 1.18462e-05 (W 3.34664e-05) | 0.003209 ± 1.12694e-05 (W 1.30843e-05) | · | 🔴 colmat 2.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.017609 ± 5.54106e-05 (W 0.000200782) | 0.017869 ± 0.000146186 (W 0.000236669) | 0.00997 ± 0.000175024 (W 5.18286e-05) | · | 🔴 colmat 1.77× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00413 ± 1.52753e-05 (W 3.02523e-05) | 0.00403 ± 3.05505e-05 (W 2.7225e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005229 ± 4.0501e-05 (W 5.72713e-05) | 0.00495 ± 6.08276e-06 (W 2.81283e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0122 ± 1.76163e-05 (W 2.77182e-05) | 0.014649 ± 6.67108e-05 (W 0.000363221) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01398 ± 0.000190308 (W 0.000102095) | 0.016589 ± 5.57704e-05 (W 0.000333151) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025019 ± 0.000197122 (W 7.82253e-05) | 0.032389 ± 0.000240069 (W 0.000357113) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027749 ± 0.000113725 (W 0.000192691) | 0.035479 ± 0.000188768 (W 0.000421188) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040579 ± 0.000275923 (W 0.000294148) | 0.063308 ± 0.00104301 (W 0.00118015) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044589 ± 0.000560964 (W 0.000837253) | 0.067358 ± 0.000826049 (W 0.00164796) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.132967 ± 0.00129846 (W 0.000851907) | 0.264344 ± 0.0013555 (W 0.00422037) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.223293 ± 0.00223234 (W 0.00141706) | 0.290614 ± 0.00179917 (W 0.00318071) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.507734 ± 0.00127619 (W 0.00149889) | 1.11544 ± 0.00932426 (W 0.0369506) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.91531 ± 0.00816074 (W 0.00303594) | 1.17411 ± 0.027695 (W 0.0376303) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00577 ± 6.65833e-05 (W 5.96087e-05) | 0.019869 ± 0.000284781 (W 0.000281104) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01913 ± 0.000308319 (W 0.000186888) | 0.092457 ± 0.00149239 (W 0.000862253) | - | 🔵 colmat 4.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.041459 ± 0.000232308 (W 0.00026251) | 0.183055 ± 0.00282663 (W 0.00171063) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.078138 ± 5.25389e-05 (W 0.000323824) | 0.268544 ± 0.000901892 (W 0.00097182) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.3198 ± 0.00790987 (W 0.00124062) | 0.755926 ± 0.0087146 (W 0.00274458) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.19425 ± 0.000686573 (W 0.00183982) | 2.15938 ± 0.0197263 (W 0.00920875) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.233792 ± 0.00248259 (W 0.00122822) | 0.487246 ± 0.00341062 (W 0.00413784) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.3062 ± 0.0136887 (W 0.00544888) | 6.59129 ± 0.0215848 (W 0.0225555) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.01561 ± 0.00986134 (W 0.00574009) | 2.19943 ± 0.00611888 (W 0.00754089) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.104877 ± 0.000885965 (W 0.000245048) | 0.135725 ± 9.83379e-05 (W 0.000676121) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011149 ± 8.88819e-05 (W 8.48369e-05) | 0.026209 ± 0.000194679 (W 0.00062344) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01256 ± 0.000149701 (W 0.000233498) | 0.027889 ± 5.80259e-05 (W 0.00019578) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.039289 ± 0.000169589 (W 0.00013895) | 0.112616 ± 0.00161571 (W 0.000932734) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.042319 ± 0.000151767 (W 0.000400988) | 0.114716 ± 0.00166815 (W 0.00142389) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.083938 ± 0.000128829 (W 0.00133389) | 0.226573 ± 0.000873002 (W 0.00137987) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.088397 ± 0.000313422 (W 0.00115236) | 0.230472 ± 0.000778522 (W 0.00160238) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.141465 ± 0.000141237 (W 0.000945543) | 0.33559 ± 0.00374966 (W 0.00161231) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.167727 ± 0.000376301 (W 0.0020319) | 0.358118 ± 0.00366189 (W 0.00247059) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.451598 ± 0.00221564 (W 0.00138341) | 0.880772 ± 0.00271035 (W 0.00389378) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.603003 ± 0.0029489 (W 0.00274304) | 0.996038 ± 0.0189598 (W 0.00875036) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.85734 ± 0.00341777 (W 0.00491419) | 2.83096 ± 0.0129121 (W 0.008878) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.50418 ± 0.01033 (W 0.00718002) | 3.45819 ± 0.00126218 (W 0.00470401) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.294542 ± 0.000805808 (W 0.000863022) | 0.540405 ± 0.00334991 (W 0.00290098) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.387599 ± 0.0013665 (W 0.00192918) | 0.582592 ± 0.0144557 (W 0.0144319) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.05751 ± 0.00735639 (W 0.0166258) | 8.5728 ± 0.084917 (W 0.0287623) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.54276 ± 0.0310534 (W 0.0143125) | 9.13969 ± 0.0683332 (W 0.0235255) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.14306 ± 0.00332201 (W 0.00464948) | 2.34528 ± 0.00664838 (W 0.0135213) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 2.30896 ± 0.00708444 (W 0.00585046) | 2.54712 ± 0.00143617 (W 0.0103475) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.114277 ± 0.000315119 (W 0.00129896) | 0.152365 ± 0.00106608 (W 0.00127753) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.166524 ± 0.000745326 (W 0.00273521) | 0.164695 ± 0.000367152 (W 0.000945085) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033259 ± 0.000215948 (W 0.000789538) | 0.072738 ± 0.000123005 (W 0.00086328) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033579 ± 0.000255799 (W 0.000102127) | 0.072867 ± 7.05006e-05 (W 0.000176599) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115097 ± 0.00104091 (W 0.000426733) | 0.264941 ± 0.000159343 (W 0.00111081) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115946 ± 0.000729856 (W 0.000949702) | 0.265681 ± 0.0013082 (W 0.000795917) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.257672 ± 0.000109911 (W 0.000846965) | 0.574091 ± 0.000846599 (W 0.00175309) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.258502 ± 0.000387427 (W 0.001046) | 0.575321 ± 0.000988753 (W 0.0013645) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.464669 ± 0.00117588 (W 0.00114652) | 0.92742 ± 0.000644147 (W 0.000606515) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.464739 ± 0.00165468 (W 0.001601) | 0.928185 ± 0.000829631 (W 0.000921179) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.9452 ± 0.00790986 (W 0.00333647) | 4.23688 ± 0.00701297 (W 0.00670598) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.94151 ± 0.00404864 (W 0.00308942) | 4.22891 ± 0.0142819 (W 0.00303177) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.67248 ± 0.0396747 (W 0.0108486) | 18.1913 ± 0.0405191 (W 0.0201514) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.67515 ± 0.00594318 (W 0.00882638) | 18.1548 ± 0.0736528 (W 0.0155513) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.415277 ± 0.000539134 (W 0.00128344) | 0.796693 ± 0.00775565 (W 0.00317805) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.416947 ± 0.00152093 (W 0.00141147) | 0.791364 ± 0.00595514 (W 0.00578253) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.34105 ± 0.0130796 (W 0.0146071) | 11.1509 ± 0.0250367 (W 0.0145782) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.35338 ± 0.0149996 (W 0.00503523) | 11.157 ± 0.0274668 (W 0.00753084) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.46057 ± 0.0265571 (W 0.0263628) | 13.3535 ± 0.0554813 (W 0.015722) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.45953 ± 0.0259015 (W 0.00982463) | 13.3658 ± 0.593481 (W 0.0241582) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.449085 ± 0.000619209 (W 0.00223787) | 0.824013 ± 0.00201432 (W 0.00492731) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.450565 ± 0.00314528 (W 0.00243181) | 0.824844 ± 0.00245007 (W 0.00592647) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.084598 ± 0.000845859 (W 0.000309959) | 0.096757 ± 0.000115326 (W 0.00102439) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.084547 ± 0.00020232 (W 0.000265462) | 0.097747 ± 0.00042151 (W 0.000105024) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.236112 ± 0.000629045 (W 0.000731695) | 0.360048 ± 0.000565007 (W 0.00159331) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.243352 ± 0.000414045 (W 0.0021602) | 0.364858 ± 0.00127353 (W 0.00137263) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.456146 ± 0.000863736 (W 0.00148299) | 1.00627 ± 0.0015137 (W 0.0015441) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.456395 ± 0.00186951 (W 0.000621481) | 1.00847 ± 0.00217117 (W 0.00184417) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.773015 ± 0.00252534 (W 0.0027596) | 1.18889 ± 0.00151888 (W 0.0026314) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.775126 ± 0.0019588 (W 0.00254627) | 1.18874 ± 0.000496446 (W 0.00456052) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.73746 ± 0.000430965 (W 0.00594446) | 5.34011 ± 0.0242111 (W 0.0194687) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.73689 ± 0.00178002 (W 0.00478039) | 5.36332 ± 0.0429406 (W 0.0212602) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 10.7875 ± 0.0448752 (W 0.0158403) | 22.1316 ± 0.0683296 (W 0.0471914) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 10.7872 ± 0.0352694 (W 0.0251145) | 22.1498 ± 0.0590906 (W 0.11208) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.568802 ± 0.000533676 (W 0.0020645) | 0.98352 ± 0.00162486 (W 0.0052456) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.579153 ± 0.00612688 (W 0.00154178) | 0.988358 ± 0.00997984 (W 0.00253593) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.0744 ± 0.031448 (W 0.0124025) | 14.6078 ± 0.0304531 (W 0.0307166) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.14051 ± 0.0181651 (W 0.0524426) | 14.7087 ± 0.06037 (W 0.0229717) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.0661 ± 0.0261146 (W 0.0294815) | 16.3176 ± 0.524156 (W 0.0217084) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 11.2104 ± 0.014786 (W 0.0142458) | 16.4467 ± 0.0547628 (W 0.0502268) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.598841 ± 0.00229419 (W 0.00212908) | 0.970029 ± 0.00267924 (W 0.00356057) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.60285 ± 0.000638981 (W 0.00226199) | 0.972139 ± 0.00422972 (W 0.00278915) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037509 ± 0.000361193 (W 0.000211772) | 0.057748 ± 0.000184752 (W 0.000148068) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.037599 ± 0.000280238 (W 0.000132364) | 0.058358 ± 0.000131149 (W 0.000284197) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.102737 ± 0.000477214 (W 0.000460273) | 0.217233 ± 0.000240069 (W 0.000969908) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.103597 ± 0.00100374 (W 0.000531509) | 0.217913 ± 0.000575702 (W 0.00125731) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.214083 ± 0.00181247 (W 0.00119644) | 0.496854 ± 0.00278122 (W 0.00191731) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.212793 ± 0.000380395 (W 0.00142231) | 0.496314 ± 0.00143807 (W 0.0017138) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.349699 ± 0.00316279 (W 0.00153498) | 0.95691 ± 0.00289019 (W 0.00139366) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.348329 ± 0.000501512 (W 0.00167125) | 0.96024 ± 0.00472281 (W 0.00234954) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.12084 ± 0.00118057 (W 0.00273787) | 2.63825 ± 0.0115454 (W 0.0141402) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.12938 ± 0.00158534 (W 0.00325102) | 2.65256 ± 0.00709542 (W 0.0124527) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.29688 ± 0.0102045 (W 0.0106635) | 9.18054 ± 0.0461295 (W 0.011797) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.30127 ± 0.00232797 (W 0.0061123) | 9.08943 ± 0.0136584 (W 0.0159662) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004129 ± 7.50355e-05 (W 8.52643e-05) | 0.00439 ± 1.52753e-05 (W 4.39318e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00422 ± 5.1316e-05 (W 8.56049e-05) | 0.00439 ± 1.1547e-05 (W 4.26052e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00916 ± 6e-05 (W 0.000212556) | 0.008739 ± 8.52467e-05 (W 0.00028343) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00931 ± 0.000100848 (W 0.000142001) | 0.00868 ± 3.49333e-05 (W 0.000288196) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.018129 ± 0.000116863 (W 6.70164e-05) | 0.01761 ± 0.000200326 (W 0.000447553) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.018329 ± 9.21973e-05 (W 0.000152949) | 0.017379 ± 4.68722e-05 (W 0.000174729) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.030959 ± 0.000113578 (W 0.000188884) | 0.030049 ± 0.00043715 (W 0.000307945) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.030019 ± 0.000225581 (W 0.000174728) | 0.029569 ± 0.000112694 (W 0.000176282) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.140126 ± 0.000653261 (W 0.00144093) | 0.141005 ± 0.0010554 (W 0.00159641) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.139936 ± 0.000591172 (W 0.000999225) | 0.139716 ± 0.000409684 (W 0.000438243) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.872142 ± 0.00349606 (W 0.00311537) | 0.848143 ± 0.0104802 (W 0.00393234) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.865583 ± 0.000711686 (W 0.00335764) | 0.843603 ± 0.00928747 (W 0.00275591) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.053388 ± 0.000755156 (W 0.000330603) | 0.049948 ± 0.000223698 (W 0.000152994) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.052428 ± 0.000251913 (W 0.000431352) | 0.050278 ± 0.000509772 (W 0.00021242) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.72813 ± 0.00371482 (W 0.00294766) | 1.9359 ± 0.00579264 (W 0.00547194) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.72869 ± 0.00465248 (W 0.00301298) | 1.93534 ± 0.0140578 (W 0.00277995) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00701 ± 6.08276e-06 (W 8.55114e-05) | 0.00659 ± 0 (W 1.54337e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008409 ± 6.97878e-05 (W 7.7738e-05) | 0.00626 ± 2.64575e-05 (W 6.05739e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.027919 ± 0.00111884 (W 0.000992519) | 0.029499 ± 0.0001 (W 0.000272085) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.028519 ± 0.00011185 (W 0.00014818) | 0.025049 ± 0.00016 (W 0.000694483) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060118 ± 0.000560979 (W 0.0011455) | 0.072388 ± 0.000326022 (W 0.00117986) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.065408 ± 0.000425323 (W 0.00148122) | 0.060328 ± 0.000410671 (W 0.00118593) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.097658 ± 0.000574926 (W 0.00121349) | 0.199895 ± 0.00197303 (W 0.00272048) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.098597 ± 0.000370446 (W 0.00039519) | 0.118707 ± 0.000313784 (W 0.00159192) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.345703 ± 0.00125457 (W 0.0020543) | 1.57462 ± 0.0403392 (W 0.0329407) | - | 🔵 colmat 4.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.550269 ± 0.00459452 (W 0.00207909) | 0.558389 ± 0.00727406 (W 0.00627067) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.50416 ± 0.00466571 (W 0.00424938) | 9.92853 ± 0.20978 (W 0.244387) | - | 🔵 colmat 6.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.43618 ± 0.00998557 (W 0.00375454) | 4.01679 ± 0.0132606 (W 0.031039) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.288801 ± 0.00342146 (W 0.00142694) | 0.601901 ± 0.00130222 (W 0.00246205) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.307151 ± 0.00100872 (W 0.00075708) | 0.308596 ± 0.00226019 (W 0.00390855) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.98939 ± 0.0209356 (W 0.00612646) | 21.9209 ± 0.131264 (W 0.0853629) | - | 🔵 colmat 4.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.17537 ± 0.0109424 (W 0.0303283) | 8.95639 ± 0.0107588 (W 0.0140124) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.67475 ± 0.0387929 (W 0.0073076) | 38.5183 ± 1.43094 (W 0.431253) | - | 🔵 colmat 14.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.57349 ± 0.0300351 (W 0.0796612) | 8.89333 ± 2.72213 (W 0.689304) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.115166 ± 0.00166984 (W 0.00159306) | 0.746266 ± 0.269239 (W 0.207747) | - | 🔵 colmat 6.48× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.180484 ± 0.000365559 (W 0.000956644) | 0.288581 ± 0.0193979 (W 0.0191973) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00825 ± 6.22923e-05 (W 2.6987e-05) | 0.00707 ± 6.50641e-05 (W 3.9436e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01068 ± 4.6694e-05 (W 3.48037e-05) | 0.00819 ± 5.50757e-05 (W 3.9488e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037609 ± 0.000196977 (W 9.45103e-05) | 0.034689 ± 0.000109637 (W 4.2145e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044839 ± 0.000125831 (W 0.000158251) | 0.037969 ± 0.000177305 (W 5.62779e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.113206 ± 0.000157162 (W 0.000477969) | 0.099717 ± 0.000341516 (W 0.000105642) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.136955 ± 0.00108059 (W 0.00198389) | 0.108637 ± 0.00029348 (W 0.0015694) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.198275 ± 0.00128466 (W 0.000982662) | 0.238206 ± 0.000206933 (W 0.00136274) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.227615 ± 0.001152 (W 0.0016156) | 0.252223 ± 0.000471326 (W 0.00104994) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.836667 ± 0.0208868 (W 0.00225913) | 2.27866 ± 0.0107053 (W 0.00990675) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.01626 ± 0.00847437 (W 0.00350602) | 2.15663 ± 0.0146578 (W 0.00565914) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.86809 ± 0.105764 (W 0.00574654) | 12.9028 ± 0.023691 (W 0.0275396) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.82244 ± 0.0249432 (W 0.00931784) | 13.009 ± 0.0110861 (W 0.0133438) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.396017 ± 0.00320637 (W 0.00203414) | 0.894881 ± 0.0038604 (W 0.00927316) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.415447 ± 0.00119183 (W 0.00237575) | 0.667639 ± 0.00345333 (W 0.00349667) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.7234 ± 0.0266597 (W 0.0134607) | 33.1276 ± 0.0406605 (W 0.038643) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.9556 ± 0.014164 (W 0.0457777) | 17.7658 ± 0.0910792 (W 0.0180363) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.26588 ± 0.00491837 (W 0.0120325) | 11.5065 ± 0.053538 (W 0.0240118) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.7953 ± 0.0906282 (W 0.0409401) | 35.8941 ± 8.58866 (W 2.19002) | - | 🔵 colmat 2.81× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.260482 ± 0.00122367 (W 0.00141383) | 0.573011 ± 0.00125416 (W 0.00192922) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.407257 ± 0.00144253 (W 0.00117905) | 0.93991 ± 0.00568399 (W 0.0024714) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008569 ± 2.0664e-05 (W 4.19547e-05) | 0.00599 ± 5.7735e-07 (W 1.22556e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00811 ± 2.64575e-05 (W 5.29462e-05) | 0.00804 ± 5.7735e-06 (W 3.98271e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046918 ± 0.000175529 (W 0.000114133) | 0.046099 ± 5.1316e-05 (W 4.11619e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044628 ± 4.59384e-05 (W 0.000137798) | 0.044579 ± 5.45924e-05 (W 0.000945294) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070587 ± 3.56417e-05 (W 0.000175512) | 0.095837 ± 0.0127176 (W 0.105593) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.067988 ± 0.000194679 (W 0.000189948) | 0.071268 ± 1.51767e-05 (W 0.000560923) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.121768 ± 0.000340339 (W 0.000246723) | 0.328552 ± 0.114941 (W 0.109836) | - | 🔵 colmat 2.70× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.120718 ± 0.000186506 (W 0.000356867) | 0.132307 ± 0.000615007 (W 0.00172877) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.36602 ± 0.00147746 (W 0.00231782) | 0.608975 ± 0.116789 (W 0.171435) | - | 🔵 colmat 1.66× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.349883 ± 0.00101747 (W 0.00122236) | 0.435392 ± 0.00611768 (W 0.0129825) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.12124 ± 0.00651915 (W 0.011802) | 2.25192 ± 0.290579 (W 0.15247) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.09645 ± 0.0125251 (W 0.00741268) | 1.94831 ± 0.0418334 (W 0.0389585) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00077 ± 5.7735e-06 (W 1.92354e-05) | 0.00064 ± 5.7735e-06 (W 1.81659e-05) | 0.00069 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00172 ± 1.52753e-05 (W 2.68328e-05) | 0.00145 ± 1.1547e-05 (W 1.41421e-05) | 0.0015 ± 1.73205e-05 (W 2.23607e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00293 ± 5.7735e-06 (W 2.40832e-05) | 0.00256 ± 3.60555e-05 (W 2.50998e-05) | 0.00255 ± 5.7735e-06 (W 3.56371e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00419 ± 3.15753e-05 (W 2.34521e-05) | 0.00372 ± 1.18462e-05 (W 2.30695e-05) | 0.003829 ± 5.50757e-06 (W 1.67988e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01071 ± 8.01686e-05 (W 4.78247e-05) | 0.01008 ± 8.18535e-05 (W 2.91067e-05) | 0.011189 ± 4.14769e-05 (W 2.73898e-05) | 🔴 colmat 1.06× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02592 ± 0.000110546 (W 0.000233556) | 0.024999 ± 0.000123452 (W 0.000184432) | 0.037589 ± 0.000141892 (W 0.000148088) | · | 🔵 colmat 1.45× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007629 ± 4.6694e-05 (W 6.04583e-05) | 0.00717 ± 2.6839e-05 (W 3.99274e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00949 ± 2.46374e-05 (W 6.08786e-05) | 0.007179 ± 1.09697e-05 (W 3.76723e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026559 ± 0.000127671 (W 0.000408385) | 0.030959 ± 0.000274651 (W 0.000621506) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.029959 ± 0.000175594 (W 0.000141138) | 0.025719 ± 0.000141774 (W 0.000454912) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.052218 ± 0.00035451 (W 0.000449122) | 0.071098 ± 0.000843781 (W 0.000425492) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.067198 ± 0.000105357 (W 0.00172622) | 0.060639 ± 0.000396674 (W 0.000475552) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.083698 ± 0.000771866 (W 0.000704374) | 0.160816 ± 0.00373211 (W 0.00178361) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.098778 ± 0.000463358 (W 0.000255055) | 0.120117 ± 0.00134957 (W 0.00135175) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.335209 ± 0.00113094 (W 0.00151404) | 1.1656 ± 0.0220266 (W 0.0238961) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.376002 ± 0.002508 (W 0.00151698) | 0.518319 ± 0.00590864 (W 0.00634595) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.41375 ± 0.00122052 (W 0.0072115) | 7.66058 ± 0.155774 (W 0.0849341) | - | 🔵 colmat 5.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.67448 ± 0.00137372 (W 0.00568022) | 3.83532 ± 0.0167751 (W 0.0406615) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.020389 ± 0.000225677 (W 8.16529e-05) | 0.032829 ± 0.000185203 (W 0.000277903) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.046219 ± 0.00026184 (W 0.000162789) | 0.162874 ± 0.00140778 (W 0.000983659) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.136136 ± 0.000261598 (W 0.000877021) | 0.323329 ± 0.00138752 (W 0.00214601) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.210376 ± 0.000125835 (W 0.00123745) | 0.529767 ± 0.00361357 (W 0.00214982) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.616775 ± 0.00215741 (W 0.00189734) | 2.06255 ± 0.0151644 (W 0.00498699) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.69255 ± 0.00337293 (W 0.00279919) | 12.6571 ± 0.592336 (W 0.0337984) | - | 🔵 colmat 4.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.479414 ± 0.00130606 (W 0.00130683) | 2.02414 ± 0.0483267 (W 0.0615071) | - | 🔵 colmat 4.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 8.48633 ± 0.0161079 (W 0.00757978) | 47.0936 ± 0.1363 (W 0.219048) | - | 🔵 colmat 5.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.56488 ± 0.260205 (W 0.01076) | 7.8272 ± 0.00700703 (W 0.0191508) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.432136 ± 0.00262429 (W 0.00407306) | 0.448056 ± 0.00142879 (W 0.00459453) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034599 ± 0.00022745 (W 0.000138218) | 0.046309 ± 0.0001345 (W 0.000420607) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024019 ± 0.00020306 (W 6.94996e-05) | 0.041889 ± 0.000132616 (W 0.000318616) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.079848 ± 0.000260231 (W 0.000416462) | 0.203403 ± 0.0011632 (W 0.00137327) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.079817 ± 0.000351895 (W 0.000207794) | 0.152605 ± 0.00283507 (W 0.00200922) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.193634 ± 0.000876898 (W 0.00148258) | 0.393528 ± 0.00173157 (W 0.00167449) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.220403 ± 0.00091526 (W 0.00214805) | 0.31397 ± 0.000523294 (W 0.00170518) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.322034 ± 0.000914703 (W 0.0019914) | 0.655944 ± 0.00168822 (W 0.00258681) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.379332 ± 0.00215594 (W 0.00191028) | 0.516708 ± 0.00507243 (W 0.00143657) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.951421 ± 0.00244821 (W 0.00189852) | 2.40105 ± 0.0110645 (W 0.00610615) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.28472 ± 0.00288356 (W 0.00487917) | 1.81757 ± 0.0459491 (W 0.00470967) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 5.01407 ± 0.0109258 (W 0.0104998) | 14.1371 ± 0.0942443 (W 0.0345148) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 6.04693 ± 0.0381586 (W 0.00775044) | 8.94148 ± 0.22863 (W 0.0118902) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.64047 ± 0.00260539 (W 0.00266735) | 2.14208 ± 0.054626 (W 0.0552791) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.835075 ± 0.00379121 (W 0.00265754) | 1.18352 ± 0.00831147 (W 0.0289439) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.5512 ± 0.0900657 (W 0.0323329) | 54.1195 ± 0.141337 (W 0.449767) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 20.0653 ± 0.0713835 (W 0.086323) | 28.4284 ± 1.87579 (W 0.334015) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 8.1425 ± 0.201853 (W 0.0185995) | 8.22437 ± 0.086596 (W 0.0170432) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 8.83518 ± 0.0248517 (W 0.0216169) | 12.7169 ± 1.17401 (W 0.0410015) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.458235 ± 0.00339315 (W 0.00255545) | 0.478165 ± 0.000464363 (W 0.00205753) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.328649 ± 0.000335107 (W 0.00144626) | 0.440576 ± 0.000324731 (W 0.00254134) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039829 ± 0.000135795 (W 7.35609e-05) | 0.078118 ± 6.1403e-05 (W 4.47023e-05) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040028 ± 0.000224916 (W 8.10506e-05) | 0.078208 ± 8.53834e-05 (W 0.000760751) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.150215 ± 0.000922623 (W 0.00049689) | 0.297791 ± 0.000565007 (W 0.00106112) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.153876 ± 0.00321562 (W 0.000301579) | 0.298131 ± 0.000163157 (W 0.0016733) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.359759 ± 0.00132251 (W 0.000778239) | 0.685619 ± 0.000399508 (W 0.00119161) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.361079 ± 0.0024776 (W 0.00106667) | 0.687988 ± 0.0053442 (W 0.00109685) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.686993 ± 0.00359494 (W 0.00282318) | 1.20023 ± 0.0017455 (W 0.00304632) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.696176 ± 0.00667405 (W 0.00310345) | 1.20468 ± 0.000645143 (W 0.00261478) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.89551 ± 0.0367039 (W 0.0587504) | 6.33354 ± 0.0305059 (W 0.0141706) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.8856 ± 0.00927719 (W 0.0161347) | 6.35684 ± 0.0731864 (W 0.01004) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 15.7793 ± 0.724108 (W 0.403289) | 29.2201 ± 0.0368206 (W 0.0248057) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 15.5912 ± 0.462474 (W 0.356224) | 29.195 ± 0.0425052 (W 0.0293112) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.676398 ± 0.00299551 (W 0.0035592) | 1.14614 ± 0.00625512 (W 0.00438285) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.678188 ± 0.00216063 (W 0.00300887) | 1.14305 ± 0.00600622 (W 0.00591028) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 15.6399 ± 0.0769955 (W 0.0748937) | 23.944 ± 0.0675367 (W 0.0569116) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 15.5973 ± 0.0244656 (W 0.0606717) | 23.9359 ± 0.0463247 (W 0.0422254) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.6588 ± 0.0537745 (W 0.0359515) | 19.8808 ± 0.0168372 (W 0.0165693) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.696 ± 0.0243018 (W 0.0665064) | 19.8814 ± 0.0252266 (W 0.0188844) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.63607 ± 0.000370405 (W 0.00153126) | 1.08545 ± 0.00304295 (W 0.00307881) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.636569 ± 0.00188993 (W 0.00184841) | 1.08683 ± 0.000219317 (W 0.00317005) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101107 ± 0.000508953 (W 8.97736e-05) | 0.112617 ± 0.00675746 (W 0.000964764) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102687 ± 0.000843155 (W 0.000127762) | 0.113516 ± 0.000555068 (W 9.41398e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.301591 ± 0.00127839 (W 0.00103153) | 0.417127 ± 0.00453715 (W 0.00147623) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.302301 ± 0.00176893 (W 0.0012177) | 0.416327 ± 0.0010751 (W 0.00119944) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.613731 ± 0.00352561 (W 0.00179397) | 1.18522 ± 0.00160397 (W 0.00112448) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.62032 ± 0.00337088 (W 0.00311769) | 1.18575 ± 0.00175037 (W 0.00180932) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.10438 ± 0.00428643 (W 0.00281223) | 1.57918 ± 0.000910773 (W 0.00111059) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.10241 ± 0.0136122 (W 0.00243584) | 1.59064 ± 0.00880201 (W 0.00425405) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.23172 ± 0.0033456 (W 0.045801) | 7.97929 ± 0.0302434 (W 0.0200157) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.25095 ± 0.00847411 (W 0.0149113) | 8.01574 ± 0.00328075 (W 0.0391324) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 22.0967 ± 0.768971 (W 0.316407) | 36.5469 ± 0.896756 (W 0.0738753) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 21.0402 ± 0.0610041 (W 0.40794) | 36.6546 ± 0.0158111 (W 0.0506736) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.945261 ± 0.00291967 (W 0.00257408) | 1.41443 ± 0.0116314 (W 0.00455395) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.9518 ± 0.00368814 (W 0.00248693) | 1.4137 ± 0.0107863 (W 0.00837769) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 24.0265 ± 0.10937 (W 0.0928031) | 32.5971 ± 0.0886617 (W 0.0469729) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 24.0247 ± 0.0924141 (W 0.0724124) | 32.6673 ± 0.0386209 (W 0.0270584) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 20.0867 ± 0.040639 (W 0.0408925) | 28.7372 ± 0.00815677 (W 0.0595991) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 20.1589 ± 0.0364436 (W 0.0567279) | 28.8775 ± 0.0555275 (W 0.0338142) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.915971 ± 0.00216538 (W 0.00169134) | 1.40142 ± 0.00473302 (W 0.0101271) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.922181 ± 0.00291925 (W 0.00261143) | 1.40161 ± 0.00616577 (W 0.00599003) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047889 ± 0.000362537 (W 0.0001568) | 0.068698 ± 0.000133979 (W 8.63493e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047778 ± 0.000435546 (W 0.000132594) | 0.069238 ± 0.000215423 (W 0.000978851) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.134526 ± 0.000677348 (W 0.000255567) | 0.256151 ± 0.000313731 (W 0.000685446) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.135556 ± 0.000692127 (W 0.00019661) | 0.256941 ± 0.000799661 (W 0.000879619) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.290211 ± 0.00101869 (W 0.00100767) | 0.575392 ± 0.00148194 (W 0.00166208) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.290671 ± 0.000670888 (W 0.00127124) | 0.574671 ± 0.00122683 (W 0.0011905) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.496659 ± 0.00143709 (W 0.00209168) | 1.1595 ± 0.00160011 (W 0.00219447) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.500644 ± 0.00123783 (W 0.00132111) | 1.16339 ± 0.00531906 (W 0.00249016) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.7664 ± 0.0120265 (W 0.00560599) | 4.10299 ± 0.00717723 (W 0.0656358) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.76884 ± 0.00313109 (W 0.00355654) | 4.11178 ± 0.00859875 (W 0.0635038) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.32524 ± 0.0265664 (W 0.00969306) | 16.5329 ± 0.408347 (W 0.0202284) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.28825 ± 0.028542 (W 0.00869099) | 15.9753 ± 0.255949 (W 0.0278539) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0065 ± 8.32666e-05 (W 0.000119876) | 0.00924 ± 2.12211e-05 (W 6.96369e-05) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00643 ± 6.02771e-05 (W 0.000115681) | 0.00922 ± 5.63057e-05 (W 4.1039e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.02201 ± 0.00013502 (W 0.000274221) | 0.02149 ± 0.00018523 (W 0.000275009) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022279 ± 0.000142339 (W 0.000252456) | 0.021589 ± 0.000219887 (W 0.000136423) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.044989 ± 0.000175861 (W 0.000326423) | 0.045429 ± 0.00017198 (W 0.000218832) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.045659 ± 0.000393358 (W 0.000424494) | 0.045369 ± 0.000342924 (W 0.000384903) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072617 ± 0.000153258 (W 0.000406896) | 0.072449 ± 4.03361e-05 (W 0.000482265) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.073098 ± 0.000425813 (W 0.000726109) | 0.072718 ± 0.00035 (W 0.000385908) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.41875 ± 0.00300227 (W 0.00204467) | 0.41601 ± 0.00247928 (W 0.00164916) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.42156 ± 0.00236653 (W 0.00210918) | 0.41815 ± 0.00326263 (W 0.0015596) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.80198 ± 0.00573901 (W 0.00401262) | 2.78096 ± 0.00520765 (W 0.00559821) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.80114 ± 0.00740013 (W 0.00604572) | 2.78186 ± 0.0283206 (W 0.00371019) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.134566 ± 0.00112793 (W 0.00107361) | 0.125896 ± 0.000773132 (W 0.00116509) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.133606 ± 0.00212651 (W 0.00106781) | 0.127606 ± 0.0010304 (W 0.000596674) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.38836 ± 0.00560734 (W 0.0102804) | 6.16848 ± 0.00505311 (W 0.0104149) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.37893 ± 0.0241409 (W 0.00743584) | 6.16184 ± 0.00345263 (W 0.00717984) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00598 ± 2.08167e-05 (W 4.8859e-05) | 0.005199 ± 1.53948e-05 (W 1.92666e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00709 ± 5.80259e-05 (W 0.000103277) | 0.006209 ± 1.12694e-05 (W 6.62284e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02114 ± 0.000149332 (W 0.000134857) | 0.021709 ± 7.5368e-05 (W 0.000125392) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023619 ± 1.52753e-05 (W 0.000155673) | 0.024229 ± 0.000133167 (W 0.000164618) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044269 ± 0.000150467 (W 0.000151186) | 0.048849 ± 0.000222824 (W 0.000429641) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.054778 ± 0.000369514 (W 0.00159555) | 0.058698 ± 0.00028 (W 0.000526754) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074148 ± 0.000427356 (W 0.000285941) | 0.096618 ± 0.000345278 (W 0.00153405) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.081378 ± 0.000232881 (W 0.00037822) | 0.105636 ± 0.0006574 (W 0.00149056) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.287773 ± 0.00117528 (W 0.00159549) | 0.429292 ± 0.00831296 (W 0.00855883) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.475877 ± 0.00025267 (W 0.00318433) | 0.458918 ± 0.00201802 (W 0.00294575) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.31503 ± 0.00495991 (W 0.0030047) | 1.91281 ± 0.0472988 (W 0.0459619) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.1097 ± 0.00307751 (W 0.00554015) | 1.98054 ± 0.0116617 (W 0.0389049) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.222543 ± 0.00128615 (W 0.0012679) | 0.240942 ± 0.00148765 (W 0.00158034) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.242709 ± 0.002959 (W 0.000803636) | 0.259131 ± 0.00113976 (W 0.00159671) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.10589 ± 0.0367064 (W 0.00801478) | 4.64389 ± 0.00495985 (W 0.00881582) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.36147 ± 0.000660822 (W 0.00505062) | 4.85146 ± 0.0153442 (W 0.0101532) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.64959 ± 0.00357708 (W 0.00911306) | 3.39532 ± 0.0830926 (W 0.240816) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.87397 ± 0.00175148 (W 0.00674364) | 3.60759 ± 0.137247 (W 0.241933) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.095067 ± 0.000304138 (W 0.000234707) | 0.119206 ± 0.0117769 (W 0.0205955) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109336 ± 9.88956e-05 (W 0.000385191) | 0.132776 ± 0.0222819 (W 0.0231124) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00831 ± 6.45523e-05 (W 1.83902e-05) | 0.00706 ± 3.51188e-05 (W 4.36829e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0093 ± 4.45758e-05 (W 7.94248e-05) | 0.00803 ± 3.78594e-05 (W 3.33811e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037679 ± 0.000115902 (W 3.67859e-05) | 0.034619 ± 0.00021 (W 3.20936e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040179 ± 6.65833e-05 (W 8.33918e-05) | 0.036999 ± 0.00012446 (W 0.000869575) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.116447 ± 0.000174519 (W 0.000358179) | 0.099877 ± 0.000343123 (W 0.000655402) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.127976 ± 0.000334215 (W 0.00164469) | 0.107906 ± 0.000464722 (W 0.00151925) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.217634 ± 0.0116385 (W 0.00139441) | 0.236775 ± 0.00101321 (W 0.00168756) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.210635 ± 0.000846172 (W 0.00109001) | 0.236774 ± 0.000786295 (W 0.000851471) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.776049 ± 0.00640865 (W 0.00764487) | 2.1022 ± 0.0101566 (W 0.00659064) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.944591 ± 0.012233 (W 0.00231056) | 2.05915 ± 0.00496348 (W 0.00540441) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.82536 ± 0.00343738 (W 0.00796548) | 11.3507 ± 0.0257645 (W 0.0206362) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.48789 ± 0.0134002 (W 0.00582536) | 11.0577 ± 0.0911362 (W 0.00717849) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32607 ± 0.00226389 (W 0.00089822) | 0.607881 ± 0.0016157 (W 0.00230418) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.349344 ± 0.00200033 (W 0.00131414) | 0.611952 ± 0.00175023 (W 0.00188335) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.3287 ± 0.0143902 (W 0.0133483) | 11.7221 ± 0.0157207 (W 0.0178265) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.2459 ± 0.0122992 (W 0.00915729) | 11.5149 ± 0.0161946 (W 0.0119973) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 11.0385 ± 0.0195122 (W 0.00996079) | 23.99 ± 0.199117 (W 0.0440251) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.2477 ± 0.0359801 (W 0.017001) | 22.5167 ± 0.0944629 (W 0.029277) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.339679 ± 0.00161688 (W 0.00184529) | 0.820564 ± 0.00570389 (W 0.00288736) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.341359 ± 0.00262203 (W 0.00170706) | 0.800715 ± 0.000754809 (W 0.00293286) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00763 ± 1.18462e-05 (W 3.20187e-05) | 0.007619 ± 1.70392e-05 (W 1.87963e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00811 ± 1.0504e-05 (W 4.43881e-05) | 0.00801 ± 6.08276e-06 (W 3.90551e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043298 ± 5.53203e-05 (W 0.000121517) | 0.043328 ± 7.68136e-05 (W 0.000147487) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044598 ± 0.000130001 (W 7.4413e-05) | 0.044479 ± 0.000102031 (W 0.000151114) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064698 ± 0.000145029 (W 0.000138311) | 0.067808 ± 0.000260832 (W 0.000201963) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068148 ± 0.000226053 (W 0.000649746) | 0.071208 ± 0.000516437 (W 0.000304548) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112407 ± 0.000176163 (W 0.000192762) | 0.123767 ± 0.000672109 (W 0.0017357) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.117527 ± 0.000155027 (W 0.000207242) | 0.128616 ± 0.0012769 (W 0.00101294) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.300382 ± 2.19393e-05 (W 0.000998513) | 0.368401 ± 0.00256938 (W 0.00931929) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.320513 ± 0.000328503 (W 0.00144789) | 0.390699 ± 0.00467057 (W 0.00447906) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.891059 ± 0.00226267 (W 0.00238847) | 1.05681 ± 0.0259947 (W 0.0430062) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.99506 ± 0.0120719 (W 0.00332864) | 1.15517 ± 0.0263231 (W 0.0422187) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0008 ± 5.7735e-06 (W 1.94936e-05) | 0.00075 ± 0 (W 1.14018e-05) | 0.00064 ± 1e-05 (W 2.48998e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00174 ± 1e-05 (W 2.40042e-05) | 0.00166 ± 5.7735e-06 (W 1.14018e-05) | 0.00141 ± 0 (W 1.51658e-05) | · | 🔴 colmat 1.23× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00282 ± 4.58258e-05 (W 3.28634e-05) | 0.00269 ± 5.7735e-06 (W 2.10998e-05) | 0.00242 ± 5.7735e-06 (W 1.31985e-05) | · | 🔴 colmat 1.17× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00444 ± 5.7735e-06 (W 3.54993e-05) | 0.00435 ± 4.72582e-05 (W 1.67332e-05) | 0.00365 ± 5.7735e-06 (W 1.35351e-05) | · | 🔴 colmat 1.22× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010789 ± 3.04467e-05 (W 0.000136419) | 0.010619 ± 4.7085e-05 (W 4.28404e-05) | 0.01094 ± 2.64575e-05 (W 2.02287e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02931 ± 0.00280579 (W 0.0012917) | 0.027949 ± 0.000271539 (W 0.000157472) | 0.038029 ± 0.000113168 (W 0.000160094) | · | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.006779 ± 2.28108e-05 (W 3.7659e-05) | 0.00589 ± 5.7735e-06 (W 2.94958e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00806 ± 1.52753e-05 (W 6.81557e-05) | 0.00687 ± 1.95021e-05 (W 3.09871e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022609 ± 0.000110604 (W 9.18929e-05) | 0.022589 ± 0.000202897 (W 0.000872473) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025039 ± 0.00018735 (W 8.47774e-05) | 0.02489 ± 4.32474e-05 (W 0.000117474) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.044889 ± 0.000245153 (W 0.000313443) | 0.049228 ± 0.000132288 (W 0.000236547) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.056948 ± 6.07481e-05 (W 0.000229063) | 0.059298 ± 0.00025632 (W 0.00145752) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.075959 ± 0.0004405 (W 0.000392156) | 0.094138 ± 0.000161122 (W 0.00102634) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.080968 ± 0.000710845 (W 0.00021339) | 0.104367 ± 0.00110088 (W 0.000518105) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.272643 ± 0.000613887 (W 0.00105872) | 0.394582 ± 0.00694915 (W 0.00683698) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30696 ± 0.000339771 (W 0.00248485) | 0.430012 ± 0.00216387 (W 0.00614401) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.20325 ± 0.00321136 (W 0.00383296) | 1.7248 ± 0.0291532 (W 0.0633746) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.04795 ± 0.013759 (W 0.0159246) | 1.80113 ± 0.00827771 (W 0.0394182) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00925 ± 0.000144362 (W 3.8682e-05) | 0.025939 ± 7.0946e-05 (W 0.000187185) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040009 ± 0.000928957 (W 6.19693e-05) | 0.111457 ± 0.000466634 (W 0.000870289) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.123166 ± 0.00078256 (W 0.00120857) | 0.222883 ± 0.00155629 (W 0.00190052) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.193216 ± 0.000458258 (W 0.00115325) | 0.332952 ± 0.00437761 (W 0.002156) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.558549 ± 0.00166879 (W 0.00143129) | 1.06098 ± 0.0090581 (W 0.00350809) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.49562 ± 0.276078 (W 0.0102044) | 3.58843 ± 0.0118487 (W 0.00857687) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.413497 ± 0.00222343 (W 0.0013473) | 0.756976 ± 0.00420519 (W 0.00357585) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.6361 ± 0.0208697 (W 0.0058726) | 13.4592 ± 0.0256669 (W 0.0150131) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.46767 ± 0.00274803 (W 0.00701174) | 5.65041 ± 0.00225953 (W 0.00840426) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.216953 ± 0.00061922 (W 0.000798173) | 0.249721 ± 0.00054435 (W 0.00167276) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021369 ± 0.000197122 (W 2.55988e-05) | 0.040148 ± 0.000329212 (W 0.000270836) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02291 ± 0.000172338 (W 3.13081e-05) | 0.041739 ± 0.000387952 (W 0.000348887) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.071688 ± 0.000582752 (W 0.000234408) | 0.146326 ± 0.000825234 (W 0.00125909) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.075778 ± 0.000845346 (W 0.000130833) | 0.151175 ± 0.000806214 (W 0.000595397) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.179874 ± 0.000466083 (W 0.000571511) | 0.282951 ± 0.00338217 (W 0.00147841) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.210823 ± 0.000289327 (W 0.00194209) | 0.31192 ± 0.00298009 (W 0.00206156) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.294293 ± 0.00041134 (W 0.00106557) | 0.444901 ± 0.00245644 (W 0.00223667) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.364101 ± 0.000587436 (W 0.00124871) | 0.503228 ± 0.000496005 (W 0.00207221) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.88514 ± 0.00159381 (W 0.0013952) | 1.39805 ± 0.0167318 (W 0.00664977) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.21322 ± 0.00353844 (W 0.00305656) | 1.71048 ± 0.0114948 (W 0.00648416) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.54084 ± 0.00777513 (W 0.00613241) | 5.64864 ± 0.00903003 (W 0.0153107) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.73118 ± 0.00799621 (W 0.0106808) | 6.89761 ± 0.20782 (W 0.0160513) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.559413 ± 0.00119745 (W 0.00151127) | 0.898721 ± 0.00402443 (W 0.00300843) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.765826 ± 0.00375459 (W 0.00321662) | 1.13708 ± 0.00799757 (W 0.00571891) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 15.081 ± 0.0742548 (W 0.0484587) | 20.2262 ± 0.023083 (W 0.0105066) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 18.3278 ± 0.0520419 (W 0.0428255) | 21.1128 ± 1.74445 (W 0.0795187) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.80931 ± 0.0172464 (W 0.0079953) | 6.02178 ± 0.0103422 (W 0.0105316) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 6.03077 ± 0.00659726 (W 0.00968082) | 6.40291 ± 0.0663247 (W 0.00697131) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.239002 ± 0.00035303 (W 0.000676883) | 0.278711 ± 0.00075162 (W 0.00115856) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.254981 ± 0.00126322 (W 0.00168092) | 0.30098 ± 0.000356791 (W 0.00160743) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040159 ± 5.72742e-05 (W 6.99085e-05) | 0.078288 ± 0.000290517 (W 9.58765e-05) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040518 ± 6.40859e-05 (W 7.07764e-05) | 0.078328 ± 0.0002255 (W 0.00080096) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.149176 ± 7.55006e-05 (W 0.000182804) | 0.293731 ± 0.000430407 (W 0.000861892) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.153075 ± 0.000257294 (W 0.000262873) | 0.29362 ± 0.000641215 (W 0.000841439) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.363349 ± 0.000606512 (W 0.00126909) | 0.686688 ± 0.002818 (W 0.00249902) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.364008 ± 0.00150163 (W 0.00128014) | 0.679318 ± 0.00606637 (W 0.00105179) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.670907 ± 0.0014164 (W 0.00238012) | 1.18983 ± 0.00273743 (W 0.00246953) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.675513 ± 0.00220723 (W 0.00176613) | 1.1944 ± 0.000848872 (W 0.00420595) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.7977 ± 0.0178407 (W 0.0503353) | 6.26504 ± 0.00997648 (W 0.00236635) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.80877 ± 0.00767272 (W 0.0715137) | 6.28767 ± 0.0319816 (W 0.00813121) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.5101 ± 0.0525957 (W 0.253579) | 27.7469 ± 0.365564 (W 0.0368912) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.5672 ± 0.051932 (W 0.171871) | 27.0957 ± 0.309358 (W 0.0245419) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.637381 ± 0.00140493 (W 0.00107225) | 1.09186 ± 0.00403767 (W 0.00366502) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.63888 ± 0.00127362 (W 0.00167296) | 1.09553 ± 0.00164039 (W 0.00364088) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 11.6188 ± 0.010516 (W 0.0554743) | 19.8876 ± 0.0094591 (W 0.0165111) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.716 ± 0.0656752 (W 0.0795742) | 19.8601 ± 0.026245 (W 0.01884) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 15.6871 ± 0.0544184 (W 0.0675649) | 23.9056 ± 0.044469 (W 0.01877) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 15.6888 ± 0.0446932 (W 0.0477487) | 23.9243 ± 1.35547 (W 0.0199624) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.682478 ± 0.00124933 (W 0.00345771) | 1.12755 ± 0.00633514 (W 0.00392793) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.682588 ± 0.000384318 (W 0.00510458) | 1.12963 ± 0.00322918 (W 0.00502996) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101207 ± 0.00270078 (W 0.000120205) | 0.114257 ± 0.000231172 (W 0.000931652) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.101417 ± 0.000622923 (W 0.00126905) | 0.115886 ± 0.000743357 (W 0.00095287) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.298241 ± 0.00103467 (W 0.00117211) | 0.424826 ± 0.00236157 (W 0.00125528) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.29962 ± 0.000376294 (W 0.00167326) | 0.423047 ± 0.00585749 (W 0.00116064) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.615681 ± 0.00178553 (W 0.00191132) | 1.19761 ± 0.00109135 (W 0.000937997) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.61682 ± 0.00339211 (W 0.0019498) | 1.19861 ± 0.000772563 (W 0.00193845) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.08629 ± 0.000555572 (W 0.00280779) | 1.56554 ± 0.00237686 (W 0.00319985) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.0912 ± 0.00640402 (W 0.00289509) | 1.58157 ± 0.00249808 (W 0.00345842) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.15596 ± 0.021203 (W 0.0122194) | 7.86509 ± 0.0445478 (W 0.0180427) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.18789 ± 0.0354419 (W 0.0486535) | 7.91749 ± 0.0312063 (W 0.0211077) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.8105 ± 0.0809875 (W 0.215104) | 34.6768 ± 0.0916474 (W 0.0406102) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 18.9664 ± 0.0166642 (W 0.0920798) | 34.7039 ± 0.0465577 (W 0.129938) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.904801 ± 0.000418075 (W 0.00202472) | 1.39692 ± 0.00130862 (W 0.00412408) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.911102 ± 0.00114917 (W 0.00247463) | 1.40153 ± 0.00509072 (W 0.00420151) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 19.9078 ± 0.0787438 (W 0.0847892) | 28.5116 ± 0.0272961 (W 0.0349749) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 19.9292 ± 0.0174944 (W 0.045903) | 28.6176 ± 0.0238743 (W 0.0310145) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 24.1857 ± 0.0945836 (W 0.067128) | 32.7121 ± 0.0934192 (W 0.0361788) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 24.3018 ± 0.0788822 (W 0.0851643) | 32.8627 ± 0.0422113 (W 0.694227) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.967129 ± 0.00423507 (W 0.00523024) | 1.42511 ± 0.00400762 (W 0.00445003) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.971589 ± 0.00527508 (W 0.00499799) | 1.42921 ± 0.00638811 (W 0.00328805) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047319 ± 0.000170354 (W 0.000128161) | 0.068958 ± 5e-05 (W 8.07465e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047558 ± 8.35484e-05 (W 0.000232644) | 0.069308 ± 9.2376e-05 (W 0.00169688) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.134345 ± 0.000138156 (W 0.000371781) | 0.255822 ± 0.000330807 (W 0.000670135) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.135386 ± 0.000520577 (W 0.00060242) | 0.256641 ± 0.000388806 (W 0.000940757) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.28948 ± 0.000311288 (W 0.00129779) | 0.574782 ± 0.000306431 (W 0.00133866) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.291341 ± 0.000769173 (W 0.00127112) | 0.576311 ± 0.0011343 (W 0.0014811) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.495154 ± 0.00113984 (W 0.00214559) | 1.15838 ± 0.00152672 (W 0.00308039) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.496375 ± 0.00216597 (W 0.00165698) | 1.16175 ± 0.00348223 (W 0.00215128) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.72873 ± 0.00244632 (W 0.00339723) | 4.19362 ± 0.0793481 (W 0.079526) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.73776 ± 0.00629377 (W 0.00278661) | 4.0756 ± 0.079926 (W 0.0793741) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.16895 ± 0.0153008 (W 0.0121187) | 15.1429 ± 0.0534158 (W 0.0106991) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.24039 ± 0.060653 (W 0.0168633) | 15.1666 ± 0.0665223 (W 0.0310781) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00662 ± 0.000165025 (W 0.000186749) | 0.009309 ± 5.31068e-05 (W 6.10516e-05) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00678 ± 0.000176627 (W 9.18216e-05) | 0.00939 ± 4.98029e-05 (W 6.23402e-05) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.021749 ± 0.000168009 (W 0.000196818) | 0.021359 ± 0.000145258 (W 0.000177804) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.021599 ± 0.000111355 (W 0.000200824) | 0.02141 ± 0.000112829 (W 0.000129786) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.045359 ± 0.000213963 (W 0.000322319) | 0.045269 ± 0.000240375 (W 0.000295987) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.044889 ± 0.000157068 (W 0.000831891) | 0.045178 ± 7.19745e-05 (W 0.000245799) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072558 ± 0.00071143 (W 0.000180705) | 0.073228 ± 0.000701853 (W 0.00124801) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072228 ± 0.000497226 (W 0.000237529) | 0.073498 ± 0.000232044 (W 0.000971621) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.420067 ± 0.0027054 (W 0.00178221) | 0.41591 ± 0.00204802 (W 0.00167002) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.42124 ± 0.0012315 (W 0.00186726) | 0.41752 ± 0.000209963 (W 0.00163813) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.84496 ± 0.00648537 (W 0.00428349) | 2.8143 ± 0.000654547 (W 0.00367688) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.84695 ± 0.00200628 (W 0.00311) | 2.81459 ± 0.00334407 (W 0.00673535) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.150515 ± 0.00244103 (W 0.00131543) | 0.144446 ± 0.00125334 (W 0.000836311) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.151876 ± 0.00484101 (W 0.000896889) | 0.144606 ± 0.00277026 (W 0.000815635) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.37204 ± 0.0124889 (W 0.00494084) | 7.16737 ± 0.013871 (W 0.0273559) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.35009 ± 0.00813181 (W 0.00507566) | 7.22524 ± 0.0622544 (W 0.0182893) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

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
- harness commit: `8b60775fa138e4ce063958647f83c8643933a761`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `510d679d4bcbce038a99a694839a5a9150264766098e0b2dbcd97fb728aacf7d`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms mkl --threads 4 --label p177.6-small-mkl-t4`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261230T225523Z-p177.6-small-mkl-t4/`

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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2952198.012 kHz, median 2969042.5 kHz; max 48 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 13599 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (477 sample(s) across 16 cell(s); recorded; run kept).**
</details>

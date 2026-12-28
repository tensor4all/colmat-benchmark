# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T17:06:31.347004Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.86%, worst 73.93% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 32 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.63%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00118 ± 1.73205e-05 (W 1.92354e-05) | 0.00201 ± 5.85947e-05 (W 9.42348e-05) | 0.00344 ± 0.000100167 (W 7.23187e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00252 ± 2.51661e-05 (W 1.64317e-05) | 0.010819 ± 0.000214524 (W 0.000402155) | 0.009299 ± 1.51767e-05 (W 7.62778e-05) | 🔵 colmat 4.29× faster than `faer` | 🔵 colmat 3.69× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006 ± 4.50925e-05 (W 3.44993e-05) | 0.022249 ± 0.00946238 (W 0.00855685) | 0.014419 ± 6.55769e-05 (W 8.49959e-05) | · | 🔵 colmat 2.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.014189 ± 0.000114936 (W 8.83985e-05) | 0.035079 ± 0.00510014 (W 0.00970461) | 0.036939 ± 0.000113725 (W 0.000182352) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042408 ± 0.000237593 (W 7.49286e-05) | 0.078078 ± 0.00112767 (W 0.00295282) | 0.091378 ± 0.000383615 (W 0.000219727) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.098117 ± 0.000288751 (W 0.000931386) | 0.139656 ± 0.00236406 (W 0.0135172) | 0.231402 ± 0.000595324 (W 0.00106121) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.325269 ± 0.00204818 (W 0.0010992) | 0.328609 ± 0.000526039 (W 0.00240856) | 0.670208 ± 0.00145534 (W 0.0022196) | · | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.786205 ± 0.00369834 (W 0.0022369) | 0.781856 ± 0.000589263 (W 0.0029265) | 2.42234 ± 0.174267 (W 0.00656811) | · | 🔵 colmat 3.08× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.60741 ± 0.00386602 (W 0.00932237) | 2.62138 ± 0.00358768 (W 0.0031038) | 5.13465 ± 0.0178212 (W 0.00774048) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133706 ± 0.000330454 (W 0.000871077) | 0.186644 ± 0.000515881 (W 0.00122661) | 0.254222 ± 0.00035171 (W 0.00114007) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.163195 ± 0.0100113 (W 0.00251104) | 0.209763 ± 0.000930151 (W 0.00526953) | 0.33596 ± 0.000812299 (W 0.00125385) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100277 ± 0.000443562 (W 0.000448471) | 0.121616 ± 0.0009992 (W 0.00152226) | 0.259202 ± 0.000587566 (W 0.00139663) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.108377 ± 0.00261366 (W 0.000754813) | 0.118356 ± 0.000136956 (W 0.00116112) | 0.227423 ± 0.00250815 (W 0.00147627) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00121 ± 5.7735e-06 (W 1.92354e-05) | 0.00209 ± 8.3865e-05 (W 8.08084e-05) | 0.00347 ± 5.1316e-05 (W 0.000102251) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.87× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00252 ± 2.88675e-05 (W 2.70185e-05) | 0.010769 ± 0.000524935 (W 0.0005866) | 0.00919 ± 2.51661e-05 (W 7.80654e-05) | 🔵 colmat 4.27× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005949 ± 1.00167e-05 (W 1.63768e-05) | 0.038119 ± 0.00869488 (W 0.00752951) | 0.01435 ± 6.5041e-05 (W 2.93649e-05) | 🔵 colmat 6.41× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.014239 ± 4.98029e-05 (W 0.00010207) | 0.041138 ± 0.00181742 (W 0.0126288) | 0.036759 ± 0.000134536 (W 0.000176766) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042278 ± 0.000145258 (W 0.000112784) | 0.077297 ± 0.00138177 (W 0.00129693) | 0.091137 ± 0.000644849 (W 0.00021594) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.097807 ± 0.00049813 (W 0.000279964) | 0.120526 ± 0.0097326 (W 0.0116907) | 0.231082 ± 0.000556747 (W 0.000824095) | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32849 ± 0.00535662 (W 0.000959872) | 0.328149 ± 0.0026499 (W 0.00356279) | 0.668729 ± 0.00289217 (W 0.00160842) | · | 🔵 colmat 2.04× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.782005 ± 0.00148368 (W 0.00273155) | 0.782555 ± 0.000735697 (W 0.00233064) | 2.42292 ± 0.168245 (W 0.00446087) | · | 🔵 colmat 3.10× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.60174 ± 0.00892326 (W 0.00875036) | 2.6203 ± 0.0123091 (W 0.00683897) | 5.12737 ± 0.00726151 (W 0.0105268) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096247 ± 0.000127017 (W 0.000165219) | 0.403167 ± 0.00244759 (W 0.00387875) | 0.400238 ± 0.00119336 (W 0.00135122) | 🔵 colmat 4.19× faster than `faer` | 🔵 colmat 4.16× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.145045 ± 0.000417086 (W 0.00587426) | 0.184324 ± 0.000594295 (W 0.00196565) | 0.33867 ± 0.000753313 (W 0.00117829) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.106606 ± 0.00425564 (W 0.000780162) | 0.119117 ± 0.000321373 (W 0.00141598) | 0.228933 ± 0.0015499 (W 0.0011619) | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 2.15× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099897 ± 0.000147751 (W 0.000341658) | 0.121916 ± 0.0018045 (W 0.000899673) | 0.258532 ± 0.00143298 (W 0.00153099) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001659 ± 4.74377e-05 (W 4.30116e-05) | 0.00324 ± 5.7735e-06 (W 2.82843e-05) | 0.00936 ± 0.000121244 (W 7.83537e-05) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 5.64× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00709 ± 5.56507e-05 (W 1.37913e-05) | 0.019489 ± 0.00145651 (W 0.00145529) | 0.0241 ± 0.000228386 (W 0.000289348) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 3.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020829 ± 4.32474e-05 (W 6.61082e-05) | 0.039959 ± 0.00119274 (W 0.00113) | 0.065638 ± 0.000213378 (W 0.00105521) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047609 ± 0.00012356 (W 0.000727221) | 0.064938 ± 0.0016163 (W 0.00460105) | 0.155295 ± 0.000492747 (W 0.00225936) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.156245 ± 5.7735e-07 (W 0.000319855) | 0.161305 ± 0.000612073 (W 0.00177698) | 0.498144 ± 0.00337299 (W 0.00189262) | · | 🔵 colmat 3.19× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.372088 ± 0.0130463 (W 0.00156584) | 0.383198 ± 0.00134726 (W 0.00235646) | 1.22242 ± 0.00573535 (W 0.00562651) | · | 🔵 colmat 3.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 1.23659 ± 0.00274728 (W 0.00777296) | 1.23396 ± 0.00106504 (W 0.00204231) | 3.83817 ± 0.00343817 (W 0.012234) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.92095 ± 0.00578121 (W 0.00595006) | 2.92715 ± 0.00319965 (W 0.00453383) | 9.1871 ± 0.00887612 (W 0.0134093) | · | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.98309 ± 0.0134116 (W 0.0109042) | 9.96805 ± 0.0130982 (W 0.00504355) | 30.7329 ± 0.0187541 (W 0.0241292) | · | 🔵 colmat 3.08× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.389677 ± 0.00250345 (W 0.00161139) | 0.561532 ± 0.00257432 (W 0.00203254) | 1.23879 ± 0.00959628 (W 0.00385205) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.408057 ± 0.0005866 (W 0.00204643) | 0.494344 ± 0.000680566 (W 0.00200979) | 1.36054 ± 0.00750267 (W 0.0035587) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.378268 ± 0.000455302 (W 0.001633) | 0.406267 ± 0.00223225 (W 0.00353722) | 1.36409 ± 0.000994853 (W 0.00391261) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 3.61× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.384018 ± 0.00223324 (W 0.00183395) | 0.397427 ± 0.000409512 (W 0.00156396) | 1.29752 ± 0.00298731 (W 0.00431517) | · | 🔵 colmat 3.38× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00169 ± 2.51661e-05 (W 4.01522e-05) | 0.00325 ± 6.08276e-06 (W 2.95161e-05) | 0.009329 ± 9.78621e-05 (W 0.000116757) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 5.52× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00703 ± 4.0501e-05 (W 2.29826e-05) | 0.019959 ± 0.000415251 (W 0.00121945) | 0.023909 ± 0.000235443 (W 0.000368591) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 3.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02089 ± 1.53948e-05 (W 5.34724e-05) | 0.042799 ± 0.00141732 (W 0.00450475) | 0.065608 ± 0.00108519 (W 0.000583412) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047619 ± 0.000158925 (W 0.000120517) | 0.063288 ± 0.00590013 (W 0.00265321) | 0.156295 ± 0.000984344 (W 0.00175544) | 🔵 colmat 1.33× faster than `faer` (marginal: spread 0.72 of the difference) | 🔵 colmat 3.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.157035 ± 0.000825288 (W 0.000339779) | 0.160935 ± 0.000646323 (W 0.00118663) | 0.496614 ± 0.00374528 (W 0.00335922) | · | 🔵 colmat 3.16× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.372178 ± 0.00546114 (W 0.00148611) | 0.383777 ± 0.000550515 (W 0.00141194) | 1.19981 ± 0.00530051 (W 0.00850028) | · | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23587 ± 0.000975473 (W 0.00193954) | 1.23379 ± 0.00169954 (W 0.00303896) | 3.83466 ± 0.0139515 (W 0.010941) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.91812 ± 0.00454808 (W 0.00588262) | 2.9221 ± 0.00571337 (W 0.00688643) | 9.11737 ± 0.00900684 (W 0.0221723) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.98766 ± 0.0253914 (W 0.00595323) | 9.96129 ± 0.00604341 (W 0.00785371) | 30.6963 ± 0.0213171 (W 0.0199691) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345539 ± 0.00041328 (W 0.00136928) | 0.978849 ± 0.00323441 (W 0.0060663) | 6.84483 ± 1.30349 (W 0.00451339) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 19.81× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.405627 ± 0.00216135 (W 0.00573776) | 0.463686 ± 0.00184212 (W 0.00371809) | 1.35962 ± 0.00170354 (W 0.0024358) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.35× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.381197 ± 0.0019401 (W 0.00181833) | 0.399028 ± 0.00151675 (W 0.00232859) | 1.24319 ± 0.00149813 (W 0.00419786) | · | 🔵 colmat 3.26× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.377388 ± 0.00199144 (W 0.00123609) | 0.409717 ± 0.00559872 (W 0.00402718) | 1.36946 ± 0.000428766 (W 0.00251204) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.73205e-05 (W 4.08656e-05) | 0.001709 ± 3.56417e-05 (W 0.000140425) | 0.00236 ± 9.20887e-05 (W 9.05384e-05) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 3.81× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00176 ± 5.7735e-06 (W 2.79285e-05) | 0.0059 ± 4.93288e-05 (W 0.000545237) | 0.00575 ± 9.29157e-05 (W 0.000783882) | 🔵 colmat 3.35× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0034 ± 5.50757e-05 (W 2.86915e-05) | 0.01888 ± 6.87047e-05 (W 0.000609191) | 0.01033 ± 5.82266e-05 (W 0.000122108) | 🔵 colmat 5.55× faster than `faer` | 🔵 colmat 3.04× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00678 ± 3.51188e-05 (W 4.81892e-05) | 0.043948 ± 0.000433221 (W 0.00507943) | 0.024329 ± 0.0001861 (W 0.000301954) | 🔵 colmat 6.48× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021489 ± 3.21455e-05 (W 8.72651e-05) | 0.115206 ± 0.00116754 (W 0.0193701) | 0.066358 ± 0.000472864 (W 0.000514939) | 🔵 colmat 5.36× faster than `faer` | 🔵 colmat 3.09× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051168 ± 0.00020664 (W 0.000169901) | 0.110326 ± 0.00984543 (W 0.0159353) | 0.171125 ± 8.93141e-05 (W 0.00144306) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158705 ± 0.000512087 (W 0.00096566) | 0.230862 ± 0.0022106 (W 0.00278261) | 0.498605 ± 0.00190621 (W 0.00297801) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.372788 ± 0.00109494 (W 0.00117145) | 0.430567 ± 0.00985897 (W 0.0192167) | 1.22435 ± 0.00326623 (W 0.00372223) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.29501 ± 0.00310615 (W 0.00503085) | 1.29887 ± 0.00299531 (W 0.00457547) | 3.83963 ± 0.00509044 (W 0.0102223) | · | 🔵 colmat 2.96× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064658 ± 0.000282194 (W 0.000169794) | 0.178594 ± 0.000287889 (W 0.00114964) | 0.176864 ± 0.00334105 (W 0.00198938) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.049509 ± 0.000296193 (W 0.000145705) | 0.085617 ± 0.000308983 (W 0.00103732) | 0.155416 ± 0.000879358 (W 0.00146844) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.048348 ± 0.000143063 (W 6.80441e-05) | 0.061768 ± 0.000916897 (W 0.000722496) | 0.241972 ± 0.00113413 (W 0.000924628) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 5.00× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052549 ± 0.00115125 (W 0.000179637) | 0.066877 ± 0.000780658 (W 0.00182002) | 0.178054 ± 0.00234772 (W 0.00198868) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 5.7735e-06 (W 3.34664e-05) | 0.0017 ± 7.37111e-05 (W 9.52365e-05) | 0.00229 ± 4.93288e-05 (W 6.99085e-05) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00175 ± 2.08167e-05 (W 1.92354e-05) | 0.00544 ± 0.00029023 (W 0.000741706) | 0.00563 ± 0.000102504 (W 7.50333e-05) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00333 ± 4e-05 (W 3.4641e-05) | 0.01882 ± 0.000161205 (W 0.000675037) | 0.010329 ± 5.87963e-05 (W 0.000103031) | 🔵 colmat 5.65× faster than `faer` | 🔵 colmat 3.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00677 ± 4.58258e-05 (W 4.20714e-05) | 0.043658 ± 0.00158641 (W 0.0038682) | 0.024279 ± 0.000440341 (W 0.000315544) | 🔵 colmat 6.45× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021319 ± 6.1403e-05 (W 5.63587e-05) | 0.115386 ± 0.000585064 (W 0.0201813) | 0.067618 ± 0.000666658 (W 0.00077966) | 🔵 colmat 5.41× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.050959 ± 0.000358637 (W 9.93846e-05) | 0.121856 ± 0.00921874 (W 0.0107119) | 0.170915 ± 0.000328836 (W 0.00169928) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 3.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158244 ± 0.00018921 (W 0.000616412) | 0.233043 ± 0.0035018 (W 0.00384796) | 0.500254 ± 0.00128791 (W 0.00204501) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.371618 ± 0.000843584 (W 0.00165358) | 0.443146 ± 0.00994644 (W 0.0129927) | 1.20948 ± 0.00658002 (W 0.00386897) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.29382 ± 0.00555874 (W 0.00781175) | 1.30223 ± 0.00905243 (W 0.00660611) | 3.83672 ± 0.00219588 (W 0.009602) | · | 🔵 colmat 2.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085337 ± 6.1101e-05 (W 0.000919125) | 0.242433 ± 0.0032167 (W 0.00465805) | 0.494704 ± 0.000655515 (W 0.00212013) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 5.80× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.057558 ± 0.000120708 (W 0.000146076) | 0.067448 ± 0.000137477 (W 0.000597984) | 0.209954 ± 0.0200552 (W 0.00781304) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.052398 ± 0.000235373 (W 8.3666e-05) | 0.065368 ± 0.000826559 (W 0.00108071) | 0.174604 ± 0.00204507 (W 0.00116623) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.048359 ± 0.000130512 (W 9.67895e-05) | 0.060228 ± 0.000496689 (W 0.00124313) | 0.242782 ± 0.000372066 (W 0.00162983) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 5.02× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00174 ± 1e-05 (W 2.34521e-05) | 0.0028 ± 0.000107858 (W 0.000115758) | 0.0035 ± 2.08167e-05 (W 8.24391e-05) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00379 ± 2.08167e-05 (W 4.16437e-05) | 0.013339 ± 0.000757188 (W 0.00057614) | 0.01274 ± 6.4291e-05 (W 0.000228329) | 🔵 colmat 3.52× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010669 ± 7.62911e-05 (W 2.4986e-05) | 0.042989 ± 0.000365295 (W 0.000720332) | 0.033699 ± 0.000113725 (W 0.000306056) | 🔵 colmat 4.03× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025279 ± 1.1547e-05 (W 6.71878e-05) | 0.050298 ± 0.00742999 (W 0.00840028) | 0.085627 ± 0.00109706 (W 0.00111731) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078087 ± 0.000251668 (W 0.00019697) | 0.109687 ± 0.000955613 (W 0.00333878) | 0.248512 ± 0.00283162 (W 0.00436725) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.183334 ± 0.000655159 (W 0.000312378) | 0.212173 ± 0.0011277 (W 0.00674416) | 0.600951 ± 0.00092901 (W 0.00223578) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.61633 ± 0.00168986 (W 0.00149113) | 0.618681 ± 0.00203237 (W 0.00327186) | 1.92703 ± 0.00482463 (W 0.00692105) | · | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.47836 ± 0.00396442 (W 0.00516074) | 1.47688 ± 0.00169895 (W 0.0035877) | 4.75601 ± 0.0222519 (W 0.00767084) | · | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.95743 ± 0.00402464 (W 0.0076336) | 4.95068 ± 0.00762933 (W 0.00974725) | 15.1726 ± 0.00740622 (W 0.0280714) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209333 ± 6.1101e-05 (W 0.00122635) | 0.283161 ± 0.000436616 (W 0.00150999) | 0.596851 ± 0.00190637 (W 0.00312355) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.207033 ± 0.000319797 (W 0.00174042) | 0.273022 ± 0.00124878 (W 0.00779428) | 0.684799 ± 0.00179331 (W 0.00298577) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.196494 ± 0.00192425 (W 0.000936042) | 0.217213 ± 0.00053507 (W 0.00221359) | 0.682589 ± 0.00186989 (W 0.00162974) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 3.47× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.192634 ± 0.000652163 (W 0.00168184) | 0.204143 ± 0.00125526 (W 0.00134396) | 0.61436 ± 0.000923676 (W 0.00314566) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00138 ± 4.3589e-05 (W 2.58844e-05) | 0.00275 ± 6.08276e-05 (W 0.000109087) | 0.00362 ± 5.50757e-05 (W 8.27599e-05) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00385 ± 3.55012e-05 (W 2.07364e-05) | 0.013519 ± 0.000180334 (W 0.000903108) | 0.01277 ± 2.13776e-05 (W 0.000239427) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010649 ± 6.96443e-05 (W 2.97204e-05) | 0.043539 ± 0.000326078 (W 0.00232908) | 0.033749 ± 4.04145e-05 (W 0.000420333) | 🔵 colmat 4.09× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025379 ± 0.000100201 (W 0.000493385) | 0.051829 ± 0.00855491 (W 0.00820765) | 0.085997 ± 0.000548896 (W 0.00140054) | 🔵 colmat 2.04× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 3.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077818 ± 0.0007245 (W 0.000138843) | 0.111087 ± 0.00170704 (W 0.00324595) | 0.249822 ± 0.00248359 (W 0.00215375) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.183714 ± 0.000612599 (W 0.00125799) | 0.212203 ± 0.00149697 (W 0.0020453) | 0.597851 ± 0.00108088 (W 0.0016392) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.615281 ± 0.00067337 (W 0.00144188) | 0.61966 ± 0.00159615 (W 0.00347965) | 1.92424 ± 0.00424575 (W 0.0151407) | · | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.48166 ± 0.00168769 (W 0.00323345) | 1.4809 ± 0.00140902 (W 0.00428891) | 4.67928 ± 0.00415893 (W 0.00955266) | · | 🔵 colmat 3.16× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.95214 ± 0.000497293 (W 0.00577751) | 4.94034 ± 0.00565969 (W 0.00443178) | 15.1741 ± 0.010852 (W 0.0246783) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202834 ± 0.000511645 (W 0.00125989) | 0.511174 ± 0.00413537 (W 0.0112582) | 0.980239 ± 0.0028461 (W 0.0031879) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 4.83× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.204884 ± 0.000174041 (W 0.0017642) | 0.244412 ± 0.000555452 (W 0.00200369) | 0.674668 ± 0.00110025 (W 0.00189795) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.194104 ± 0.00232612 (W 0.00142797) | 0.205134 ± 0.00048356 (W 0.00187036) | 0.614501 ± 0.00193581 (W 0.00323921) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.198004 ± 0.00117161 (W 0.00118197) | 0.217273 ± 0.00103968 (W 0.000972602) | 0.680878 ± 0.000694766 (W 0.00167753) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `c63250478af66254768098ed1f59e7db8d89e7876a9c7165d5c71c902d72def7`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-mkl-4t --job-id 4609 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T170013Z-p281.5-after-colmat-kernels-mkl-4t/`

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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2952654.014 kHz, median 2966910.5 kHz; max 46 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1200 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (30 sample(s) across 6 cell(s); recorded; run kept).**
</details>

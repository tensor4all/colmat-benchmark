# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T05:22:38.083677Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.93%, worst 747.12% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 245 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.52%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00135 ± 1.1547e-05 (W 1.47037e-05) | 0.00247 ± 7.93725e-05 (W 0.000107458) | 0.00339 ± 9.84886e-05 (W 5.51471e-05) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00278 ± 0.000133167 (W 0.000141242) | 0.004849 ± 8.63153e-05 (W 0.000143597) | 0.006469 ± 0.000190238 (W 8.35296e-05) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00408 ± 4.50925e-05 (W 6.41872e-05) | 0.00957 ± 0.000135031 (W 0.000189642) | 0.00954 ± 7.64875e-05 (W 8.02695e-05) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00778 ± 4.50925e-05 (W 2.97859e-05) | 0.068947 ± 0.016398 (W 0.0162243) | 0.02062 ± 8.12835e-05 (W 0.000120359) | 🔵 colmat 8.86× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021799 ± 7.37111e-05 (W 7.68459e-05) | 0.120697 ± 0.00323065 (W 0.0196208) | 0.049338 ± 0.00119884 (W 0.000712945) | 🔵 colmat 5.54× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.052249 ± 0.000323028 (W 0.000215778) | 0.155035 ± 0.00258746 (W 0.0249332) | 0.121606 ± 0.000219317 (W 0.000206954) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.161645 ± 0.000140119 (W 0.000791412) | 0.237752 ± 0.00186501 (W 0.00447551) | 0.346089 ± 0.00310213 (W 0.00255995) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.416586 ± 0.00048551 (W 0.00317244) | 0.474165 ± 0.00647167 (W 0.0123686) | 1.21649 ± 0.0151499 (W 0.00419202) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.34895 ± 0.0024792 (W 0.00481505) | 1.34642 ± 0.0024996 (W 0.00512315) | 2.67547 ± 0.00811356 (W 0.0227834) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068688 ± 0.000154662 (W 0.000310071) | 0.188004 ± 0.000804544 (W 0.000698002) | 0.155755 ± 0.000366606 (W 0.00122774) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.138516 ± 0.0114483 (W 0.00173525) | 0.141006 ± 0.00390912 (W 0.00282367) | 0.245352 ± 0.000270759 (W 0.0240137) | · | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.051339 ± 0.00028589 (W 0.000187281) | 0.096247 ± 0.00173663 (W 0.00236724) | 0.138226 ± 0.000484717 (W 0.00125825) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053338 ± 0.000280238 (W 0.000115794) | 0.075527 ± 0.00025064 (W 0.000308984) | 0.120786 ± 0.000777967 (W 0.000510645) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0013 ± 1.52753e-05 (W 2.29608e-05) | 0.00221 ± 6.95725e-05 (W 0.000160232) | 0.00328 ± 6.50641e-05 (W 8.54178e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0029 ± 1e-05 (W 2.48435e-05) | 0.00469 ± 0.000170098 (W 0.000201742) | 0.00652 ± 8.5049e-05 (W 9.85961e-05) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00397 ± 2.3094e-05 (W 3.95626e-05) | 0.009579 ± 0.0001005 (W 0.000182555) | 0.00942 ± 2.64575e-05 (W 0.000126429) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.008459 ± 5.55908e-05 (W 4.9295e-05) | 0.044219 ± 0.0157879 (W 0.0167435) | 0.020739 ± 4.14769e-05 (W 4.14644e-05) | 🔵 colmat 5.23× faster than `faer` (marginal: spread 0.81 of the difference) | 🔵 colmat 2.45× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022959 ± 5.03322e-05 (W 5.38814e-05) | 0.120686 ± 0.0262681 (W 0.0217908) | 0.049578 ± 0.000214174 (W 8.4831e-05) | 🔵 colmat 5.26× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.052519 ± 0.000576108 (W 0.000327247) | 0.154005 ± 0.0191034 (W 0.0300561) | 0.122006 ± 0.000276104 (W 0.000193213) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.167635 ± 0.00100671 (W 0.00108583) | 0.241542 ± 0.00253279 (W 0.0022832) | 0.346479 ± 0.000941754 (W 0.00128454) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.416037 ± 0.000515141 (W 0.00383174) | 0.466395 ± 0.00693909 (W 0.0139406) | 1.24901 ± 0.00535543 (W 0.00373275) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.34515 ± 0.00372717 (W 0.00493643) | 1.34239 ± 0.00500762 (W 0.00609784) | 2.67453 ± 0.00255931 (W 0.0224844) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052618 ± 4.09512e-05 (W 0.00010053) | 0.734857 ± 0.0101242 (W 0.0103602) | 0.222113 ± 0.000395769 (W 0.00143907) | 🔵 colmat 13.97× faster than `faer` | 🔵 colmat 4.22× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.140105 ± 0.00671108 (W 0.000742756) | 0.166495 ± 0.0113195 (W 0.000994017) | 0.248112 ± 0.0008177 (W 0.0032858) | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.76 of the difference) | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053098 ± 0.000348263 (W 0.000124761) | 0.075268 ± 0.000377452 (W 0.000678874) | 0.121366 ± 0.00068821 (W 0.00111652) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051539 ± 0.000147986 (W 0.000238735) | 0.094447 ± 0.00434939 (W 0.00522529) | 0.138546 ± 0.00059808 (W 0.000437054) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00193 ± 3.4641e-05 (W 4.50555e-05) | 0.00327 ± 1.73205e-05 (W 1.94936e-05) | 0.009499 ± 0.000386316 (W 0.000342691) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 4.92× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00439 ± 8.0829e-05 (W 3.42958e-05) | 0.010569 ± 0.000100135 (W 0.000103166) | 0.010609 ± 0.0001905 (W 0.000102914) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01148 ± 5.03322e-05 (W 5.43535e-05) | 0.014989 ± 7.55667e-05 (W 0.000154545) | 0.028599 ± 0.000137961 (W 0.000276188) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.026009 ± 9.01684e-05 (W 6.70172e-05) | 0.063038 ± 0.00500223 (W 0.00822181) | 0.063448 ± 0.000289885 (W 0.00436315) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.079067 ± 0.00049987 (W 0.000726785) | 0.114956 ± 0.000418534 (W 0.00255931) | 0.199864 ± 0.00119266 (W 0.00216074) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.187104 ± 0.001048 (W 0.000859671) | 0.220433 ± 0.00249418 (W 0.00368271) | 0.467846 ± 0.0044689 (W 0.00240373) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.62794 ± 0.00431427 (W 0.00227608) | 0.63194 ± 0.00109701 (W 0.00355872) | 1.48685 ± 0.00208003 (W 0.00545162) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49757 ± 0.00170343 (W 0.00427357) | 1.49607 ± 0.00253128 (W 0.00513384) | 3.48094 ± 0.00178249 (W 0.00817968) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03706 ± 0.00783472 (W 0.0097764) | 5.03153 ± 0.00673449 (W 0.00825223) | 11.8599 ± 0.0397023 (W 0.0228346) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.219993 ± 0.00258163 (W 0.00139206) | 0.288401 ± 0.00101619 (W 0.0018141) | 0.535553 ± 0.00247885 (W 0.0028924) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.31694 ± 0.00109047 (W 0.0240121) | 0.28837 ± 0.0183978 (W 0.00706185) | 0.706608 ± 0.000697878 (W 0.00117476) | · | 🔵 colmat 2.23× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.189834 ± 0.00037072 (W 0.00100135) | 0.229613 ± 0.0077171 (W 0.0152065) | 0.483355 ± 0.000700595 (W 0.00175066) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195844 ± 0.000137961 (W 0.00111148) | 0.201103 ± 0.000579511 (W 0.00116399) | 0.533333 ± 0.00493242 (W 0.00746865) | · | 🔵 colmat 2.72× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00193 ± 2.3094e-05 (W 3.04959e-05) | 0.00328 ± 2.51661e-05 (W 2.54951e-05) | 0.00988 ± 0.000220198 (W 0.000620261) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 5.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00458 ± 3.60555e-05 (W 2.93121e-05) | 0.01054 ± 7e-05 (W 0.000130251) | 0.0107 ± 0.00015308 (W 0.000113615) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01151 ± 3.4641e-05 (W 4.3292e-05) | 0.015029 ± 0.000106819 (W 0.000643195) | 0.028589 ± 0.000205508 (W 0.00037347) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024929 ± 9.50438e-05 (W 5.80517e-05) | 0.065588 ± 0.005 (W 0.00746666) | 0.063638 ± 0.000259422 (W 0.000595961) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.080407 ± 0.000375953 (W 0.000495486) | 0.115556 ± 0.00122964 (W 0.00324765) | 0.197303 ± 0.00061283 (W 0.00167825) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.197064 ± 0.000641358 (W 0.00142452) | 0.216303 ± 0.00344596 (W 0.0048509) | 0.488114 ± 0.00038686 (W 0.00148674) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.63168 ± 0.00093 (W 0.00239732) | 0.629561 ± 0.00190358 (W 0.00260046) | 1.49474 ± 0.00351767 (W 0.00553881) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.49694 ± 0.003185 (W 0.00408435) | 1.49864 ± 0.00488919 (W 0.00373604) | 3.5852 ± 0.00543344 (W 0.0111163) | · | 🔵 colmat 2.40× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.03728 ± 0.0139469 (W 0.00446707) | 5.02482 ± 0.00591908 (W 0.00280622) | 11.8334 ± 0.00426672 (W 0.0258212) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.189094 ± 0.000306649 (W 0.000652288) | 1.58614 ± 0.0141971 (W 0.00918286) | 6.67264 ± 0.15508 (W 0.00980147) | 🔵 colmat 8.39× faster than `faer` | 🔵 colmat 35.29× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.277831 ± 0.0239996 (W 0.00315677) | 0.323879 ± 0.00067813 (W 0.00250353) | 0.698968 ± 0.00100947 (W 0.00409239) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.91 of the difference) | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.196434 ± 0.00136048 (W 0.00139526) | 0.200813 ± 0.000189033 (W 0.0013213) | 0.566662 ± 0.00229308 (W 0.00274856) | · | 🔵 colmat 2.88× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.190634 ± 0.00040501 (W 0.00118565) | 0.239743 ± 0.0144506 (W 0.00793142) | 0.481355 ± 0.000546382 (W 0.00139962) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 1.52753e-05 (W 2.38747e-05) | 0.00228 ± 8.14453e-05 (W 0.000155628) | 0.00263 ± 1e-05 (W 7.70013e-05) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 4.05× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00215 ± 1.52753e-05 (W 0.000187697) | 0.00317 ± 9.86577e-05 (W 0.000115716) | 0.00359 ± 7.63763e-05 (W 7.8059e-05) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00417 ± 1.1547e-05 (W 4.19428e-05) | 0.00503 ± 9.0185e-05 (W 0.000147662) | 0.00688 ± 0.000154759 (W 0.000145325) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00489 ± 4.72582e-05 (W 8.33739e-05) | 0.046438 ± 0.00134966 (W 0.00581714) | 0.01056 ± 0.000116762 (W 0.000144849) | 🔵 colmat 9.50× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011769 ± 6.02246e-05 (W 6.12642e-05) | 0.087017 ± 0.0401427 (W 0.0394571) | 0.028419 ± 0.000235018 (W 0.00025807) | 🔵 colmat 7.39× faster than `faer` (marginal: spread 0.93 of the difference) | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026159 ± 1.52753e-05 (W 6.55835e-05) | 0.095727 ± 0.0780212 (W 0.0654676) | 0.061898 ± 0.000119304 (W 0.000275536) | · | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.080367 ± 0.000332866 (W 9.28671e-05) | 0.271161 ± 0.0617366 (W 0.0620234) | 0.195514 ± 0.00166506 (W 0.00153012) | 🔵 colmat 3.37× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 2.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.197904 ± 0.000711899 (W 0.00114182) | 0.387458 ± 0.00438717 (W 0.03695) | 0.461615 ± 0.00057135 (W 0.00143549) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 0.688478 ± 0.00148288 (W 0.00272659) | 0.805364 ± 0.000974238 (W 0.00488033) | 1.48227 ± 0.00223724 (W 0.00181246) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036959 ± 0.000413078 (W 0.000214281) | 0.178454 ± 0.000493288 (W 0.00166013) | 0.082177 ± 0.000483356 (W 0.000367484) | 🔵 colmat 4.83× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.026449 ± 0.000127671 (W 0.000173159) | 0.055938 ± 0.0034524 (W 0.00310485) | 0.075438 ± 0.000533514 (W 0.000374708) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.025229 ± 0.000135769 (W 6.63325e-05) | 0.048309 ± 0.000665973 (W 0.0011786) | 0.080408 ± 0.000606957 (W 0.000357086) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02747 ± 8.937e-05 (W 0.00010567) | 0.038909 ± 0.000771751 (W 0.00041282) | 0.096737 ± 0.00270424 (W 0.00158715) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 1e-05 (W 3.1305e-05) | 0.0021 ± 0.000157162 (W 9.83626e-05) | 0.00245 ± 4.50925e-05 (W 8.79204e-05) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 3.77× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00213 ± 0.000120968 (W 7.04358e-05) | 0.00306 ± 1.52753e-05 (W 0.000142583) | 0.00369 ± 6e-05 (W 0.000172847) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003 ± 4e-05 (W 6.08128e-05) | 0.00509 ± 6.02771e-05 (W 0.000109909) | 0.00695 ± 4.2194e-05 (W 0.000105182) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00442 ± 5.85947e-05 (W 7.1751e-05) | 0.046538 ± 0.00503097 (W 0.00536108) | 0.010739 ± 0.0001205 (W 0.000118251) | 🔵 colmat 10.53× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.0119 ± 0.000133167 (W 7.67678e-05) | 0.158285 ± 0.00195413 (W 0.0307334) | 0.02894 ± 0.000160126 (W 0.000231072) | 🔵 colmat 13.30× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027309 ± 4.72582e-05 (W 0.000134441) | 0.096807 ± 0.00828619 (W 0.0612136) | 0.062508 ± 0.000351919 (W 0.000319667) | 🔵 colmat 3.54× faster than `faer` (marginal: spread 0.88 of the difference) | 🔵 colmat 2.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.082148 ± 0.000394956 (W 0.00121265) | 0.272561 ± 0.0330642 (W 0.0687746) | 0.197124 ± 0.000865569 (W 0.00122651) | 🔵 colmat 3.32× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.194724 ± 0.00162477 (W 0.000945849) | 0.388588 ± 0.00444725 (W 0.0608438) | 0.465796 ± 0.000840248 (W 0.00149923) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 0.688388 ± 0.00110119 (W 0.00191787) | 0.803814 ± 0.0027116 (W 0.00859157) | 1.48496 ± 0.00158412 (W 0.00290326) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045869 ± 2.12211e-05 (W 5.93574e-05) | 0.384368 ± 0.0100965 (W 0.00811789) | 0.251312 ± 0.00582449 (W 0.00145259) | 🔵 colmat 8.38× faster than `faer` | 🔵 colmat 5.48× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.030359 ± 0.000834646 (W 0.000238265) | 0.047539 ± 0.000259294 (W 0.000654009) | 0.161335 ± 0.00130412 (W 0.00294988) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 5.31× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.027729 ± 0.000236432 (W 7.52994e-05) | 0.038928 ± 0.000821024 (W 0.000408362) | 0.098757 ± 0.00213132 (W 0.00140742) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.56× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.025199 ± 0.000155597 (W 4.0351e-05) | 0.047569 ± 0.00114692 (W 0.0015668) | 0.080968 ± 0.000251337 (W 0.00114413) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00189 ± 1e-05 (W 2.28035e-05) | 0.002869 ± 5.45924e-05 (W 0.00010461) | 0.00304 ± 0.000115036 (W 7.25948e-05) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00449 ± 3.60555e-05 (W 3.63318e-05) | 0.00759 ± 3.60555e-05 (W 0.000117865) | 0.00618 ± 3.21455e-05 (W 0.000131447) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00621 ± 6.0803e-05 (W 3.36779e-05) | 0.01477 ± 5.95007e-05 (W 0.000117202) | 0.015289 ± 3.23574e-05 (W 0.000210467) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0131 ± 6.35085e-05 (W 6.43141e-05) | 0.076068 ± 0.000704621 (W 0.0138476) | 0.031969 ± 0.00028746 (W 0.000236495) | 🔵 colmat 5.81× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040269 ± 1.47309e-05 (W 5.07563e-05) | 0.139705 ± 0.00786299 (W 0.0126766) | 0.099777 ± 0.000604511 (W 0.00104894) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.097297 ± 0.00023029 (W 0.000201817) | 0.162215 ± 0.0104145 (W 0.0198418) | 0.227672 ± 0.000756241 (W 0.00146268) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.30863 ± 0.00107772 (W 0.00127855) | 0.376198 ± 0.0027185 (W 0.00456487) | 0.747036 ± 0.00306342 (W 0.00335382) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.761476 ± 0.00135632 (W 0.00321185) | 0.788255 ± 0.00296028 (W 0.00988933) | 1.75196 ± 0.0103044 (W 0.00421791) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.51136 ± 0.00672076 (W 0.00536258) | 2.51044 ± 0.00437663 (W 0.00491412) | 5.82489 ± 0.00878136 (W 0.0143912) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.103217 ± 0.000165025 (W 0.000251907) | 0.285581 ± 0.000529182 (W 0.00121021) | 0.269682 ± 0.000751113 (W 0.00120318) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.163295 ± 0.00105718 (W 0.00235248) | 0.172054 ± 0.000639961 (W 0.0012485) | 0.366568 ± 0.0110535 (W 0.012967) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.099407 ± 0.000340441 (W 0.00018636) | 0.143135 ± 0.00195051 (W 0.00478211) | 0.252802 ± 0.000995791 (W 0.00152883) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096767 ± 0.000430543 (W 0.000521229) | 0.109437 ± 0.000341223 (W 0.000958877) | 0.32321 ± 0.0196653 (W 0.00173702) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00152 ± 3.60555e-05 (W 1.91364e-05) | 0.00295 ± 8.3865e-05 (W 0.000103586) | 0.00308 ± 8.62168e-05 (W 0.000125897) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00344 ± 3e-05 (W 2.26097e-05) | 0.00767 ± 0.000189597 (W 0.000113235) | 0.00616 ± 0.000184481 (W 0.000108029) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00648 ± 5.89661e-05 (W 4.16317e-05) | 0.01478 ± 3.01164e-05 (W 0.000121611) | 0.015309 ± 0.000127241 (W 0.000154309) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01367 ± 1.53948e-05 (W 4.49255e-05) | 0.074298 ± 0.0153954 (W 0.0136303) | 0.032489 ± 0.00022301 (W 0.000263534) | 🔵 colmat 5.44× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040449 ± 0.000192589 (W 0.000163607) | 0.137566 ± 0.00412093 (W 0.00922977) | 0.099407 ± 0.000540956 (W 0.00135471) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.094337 ± 0.000851587 (W 0.00016288) | 0.167225 ± 0.0108948 (W 0.016732) | 0.230423 ± 7.91854e-05 (W 0.00229182) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31648 ± 0.00275564 (W 0.00135459) | 0.378877 ± 0.00206591 (W 0.00478323) | 0.748206 ± 0.00256922 (W 0.005571) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.761996 ± 0.000784188 (W 0.00206621) | 0.787316 ± 0.00161848 (W 0.00727162) | 1.80472 ± 0.000478362 (W 0.00367401) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.5118 ± 0.00778592 (W 0.00409902) | 2.50549 ± 0.00135776 (W 0.00426184) | 5.83437 ± 0.00616842 (W 0.013909) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109327 ± 0.000240327 (W 0.00744477) | 0.788995 ± 0.00769378 (W 0.0103488) | 0.499295 ± 0.000591267 (W 0.00150023) | 🔵 colmat 7.22× faster than `faer` | 🔵 colmat 4.57× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.140346 ± 0.00628765 (W 0.00584272) | 0.170745 ± 0.00169813 (W 0.00144422) | 0.357348 ± 0.0142414 (W 0.0150287) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096927 ± 0.000357631 (W 0.000664355) | 0.109306 ± 0.000595427 (W 0.000403217) | 0.32555 ± 0.0105484 (W 0.00303962) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099627 ± 0.000360611 (W 0.000105688) | 0.142265 ± 0.00366771 (W 0.00466027) | 0.253252 ± 0.000687047 (W 0.00112749) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.004459 ± 1.00167e-05 (W 2.97019e-05) | 0.0053 ± 4.16333e-05 (W 2.82701e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00585 ± 7.54983e-05 (W 3.82126e-05) | 0.00494 ± 2.47049e-05 (W 3.85772e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01651 ± 0.000138023 (W 0.000127958) | 0.02393 ± 7.45453e-05 (W 0.000107509) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020099 ± 0.000126623 (W 8.91252e-05) | 0.020049 ± 0.000168226 (W 0.000168355) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.038139 ± 0.00101115 (W 0.00641553) | 0.058849 ± 0.000217525 (W 0.000989459) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040408 ± 0.000336557 (W 0.000121788) | 0.049998 ± 0.000182392 (W 0.00155225) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077338 ± 0.000145258 (W 0.00153868) | 0.175304 ± 0.00130817 (W 0.00141722) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070388 ± 0.000627631 (W 0.000440953) | 0.093567 ± 0.000782515 (W 0.00055788) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.191774 ± 0.000378726 (W 0.00121605) | 1.5006 ± 0.0114379 (W 0.0129546) | - | 🔵 colmat 7.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.428746 ± 0.00112649 (W 0.00347526) | 0.505094 ± 0.0143815 (W 0.0152157) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.740926 ± 0.000655409 (W 0.00829378) | 8.69827 ± 0.0514439 (W 0.172172) | - | 🔵 colmat 11.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.73152 ± 0.0114126 (W 0.00326511) | 3.90023 ± 0.030258 (W 0.0455771) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.157045 ± 0.000981546 (W 0.000817331) | 0.62668 ± 0.00533105 (W 0.00523995) | - | 🔵 colmat 3.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.183444 ± 0.000359212 (W 0.00145042) | 0.288071 ± 0.00190339 (W 0.00144787) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.8782 ± 0.0108609 (W 0.00425415) | 21.9222 ± 0.0625181 (W 0.0474367) | - | 🔵 colmat 11.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.90523 ± 0.0592778 (W 0.0223265) | 7.7257 ± 0.0173554 (W 0.0305735) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.01828 ± 0.0255062 (W 0.00720737) | 20.1017 ± 3.2733 (W 0.159029) | - | 🔵 colmat 19.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.14943 ± 0.0212814 (W 0.0730024) | 7.67469 ± 0.339401 (W 0.407359) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.062208 ± 0.000749689 (W 0.00110457) | 0.636839 ± 0.00755124 (W 0.00613074) | - | 🔵 colmat 10.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.115316 ± 0.00440596 (W 0.000792839) | 0.246472 ± 0.0105222 (W 0.00469367) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00694 ± 6.1101e-05 (W 4.51132e-05) | 0.00604 ± 3.84318e-05 (W 1.93442e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00878 ± 5.56776e-05 (W 0.000106716) | 0.00727 ± 4.50925e-05 (W 4.41158e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029939 ± 0.000338674 (W 3.83406e-05) | 0.027939 ± 9.64365e-05 (W 4.02492e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035659 ± 0.000724507 (W 0.000406196) | 0.031359 ± 0.000185203 (W 7.46324e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100067 ± 0.000885545 (W 0.00107851) | 0.079907 ± 0.000199851 (W 8.63209e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.120497 ± 0.0015401 (W 0.00258527) | 0.089707 ± 0.000200749 (W 7.04982e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.191484 ± 0.000777367 (W 0.00142432) | 0.218083 ± 0.000529679 (W 0.00123704) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.205103 ± 0.00150053 (W 0.00192509) | 0.206674 ± 0.000350552 (W 0.00228835) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.693098 ± 0.00464465 (W 0.00411071) | 2.14752 ± 0.00692799 (W 0.00543572) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.917001 ± 0.00247717 (W 0.00266113) | 1.83007 ± 0.00534207 (W 0.010226) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.57887 ± 0.00479111 (W 0.00630839) | 11.8959 ± 0.139144 (W 0.0112601) | - | 🔵 colmat 4.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.39411 ± 0.0356099 (W 0.00673379) | 12.6468 ± 0.0846938 (W 0.0666409) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.3243 ± 0.00239452 (W 0.0028411) | 0.82982 ± 0.00415713 (W 0.00403859) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.354369 ± 0.00460726 (W 0.0021633) | 0.543583 ± 0.00154552 (W 0.0034748) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.68784 ± 0.0174735 (W 0.0278525) | 27.8411 ± 0.0723016 (W 0.0662546) | - | 🔵 colmat 4.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.484 ± 0.00786886 (W 0.00932879) | 10.7411 ± 0.012639 (W 0.0284152) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.82855 ± 0.0140373 (W 0.00444749) | 7.14024 ± 0.0470118 (W 0.0207283) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.92937 ± 0.0214152 (W 0.0613925) | 24.8395 ± 2.74277 (W 0.459493) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.240032 ± 0.00205344 (W 0.00195447) | 0.516953 ± 0.000324834 (W 0.00204748) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.366598 ± 0.000939516 (W 0.00132269) | 0.830634 ± 0.00465872 (W 0.00243548) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00258 ± 5.7735e-06 (W 1.58114e-05) | 0.00264 ± 2.08167e-05 (W 1.92354e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00218 ± 1.47309e-05 (W 3.1305e-05) | 0.00215 ± 9.29157e-05 (W 2.78604e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008469 ± 1.0504e-05 (W 4.2145e-05) | 0.019519 ± 0.0064752 (W 0.00012136) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00762 ± 4.16333e-05 (W 5.31244e-05) | 0.011309 ± 0.000757124 (W 3.37979e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018959 ± 5.45008e-05 (W 7.10021e-05) | 0.032489 ± 0.000212838 (W 0.000236918) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017979 ± 0.000109697 (W 9.19038e-05) | 0.023429 ± 0.0016688 (W 0.000200215) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029799 ± 0.000150444 (W 0.000150399) | 0.064508 ± 0.0004272 (W 0.0011254) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034549 ± 0.000257099 (W 0.00024135) | 0.043769 ± 5.05008e-05 (W 0.000632216) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.098097 ± 0.000378197 (W 0.00052509) | 0.354909 ± 0.00431322 (W 0.00400797) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.125926 ± 0.000959114 (W 0.000711372) | 0.218224 ± 0.0133663 (W 0.0120723) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.32379 ± 0.00303335 (W 0.0018178) | 1.25655 ± 0.00691375 (W 0.0232662) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.488135 ± 0.0161868 (W 0.00173188) | 1.41573 ± 0.0117154 (W 0.0166611) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00052 ± 5.7735e-06 (W 1.51658e-05) | 0.00045 ± 1.1547e-05 (W 1.51658e-05) | 0.00036 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00112 ± 2.51661e-05 (W 3.08221e-05) | 0.001 ± 1.1547e-05 (W 1.81659e-05) | 0.00073 ± 5.7735e-06 (W 1.64317e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.53× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00191 ± 2.08167e-05 (W 2.53417e-05) | 0.00178 ± 1.52753e-05 (W 2.89517e-05) | 0.00122 ± 5.7735e-06 (W 1.94936e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.57× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00308 ± 6.9282e-05 (W 3.75926e-05) | 0.00284 ± 3.05505e-05 (W 3.11448e-05) | 0.00182 ± 0 (W 1.30384e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.69× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.007829 ± 4.38216e-05 (W 5.92891e-05) | 0.00759 ± 5.50757e-05 (W 3.97894e-05) | 0.00526 ± 7.57188e-05 (W 2.04255e-05) | · | 🔴 colmat 1.49× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01943 ± 0.000447884 (W 0.000209443) | 0.019769 ± 0.000387986 (W 0.000186776) | 0.02103 ± 6.80686e-05 (W 0.000246064) | · | 🔵 colmat 1.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004799 ± 2.09841e-05 (W 2.58844e-05) | 0.00566 ± 6.35085e-06 (W 4.41724e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00677 ± 6.08276e-06 (W 3.60167e-05) | 0.00557 ± 1.1547e-05 (W 4.31995e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0157 ± 0.000128376 (W 0.000117287) | 0.024949 ± 2.3388e-05 (W 0.000236453) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02178 ± 2.85832e-05 (W 0.00011146) | 0.020599 ± 0.000125033 (W 0.000258591) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.032948 ± 0.000196826 (W 0.000396548) | 0.055488 ± 0.000603241 (W 0.000402261) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.042619 ± 8.56757e-05 (W 9.73103e-05) | 0.048428 ± 8.5049e-05 (W 0.00179159) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.059188 ± 0.000292973 (W 0.00045225) | 0.137055 ± 0.000273381 (W 0.00114014) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.073938 ± 0.00120379 (W 0.000180015) | 0.091707 ± 6.65833e-05 (W 0.00117264) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.201074 ± 0.00070713 (W 0.00136084) | 1.09997 ± 0.0212669 (W 0.0183075) | - | 🔵 colmat 5.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.261571 ± 0.0056268 (W 0.00207184) | 0.445316 ± 0.0144554 (W 0.0147419) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.699258 ± 0.00350806 (W 0.00189061) | 6.73657 ± 0.00211185 (W 0.0389024) | - | 🔵 colmat 9.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.995599 ± 0.0150022 (W 0.00230772) | 3.63202 ± 0.0253825 (W 0.0455229) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.013079 ± 0.000165802 (W 0.000106852) | 0.034138 ± 0.000458127 (W 0.000847052) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.027139 ± 0.000381576 (W 0.000126013) | 0.162814 ± 0.00117691 (W 0.00172071) | - | 🔵 colmat 6.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.059979 ± 0.000156174 (W 0.000198787) | 0.334669 ± 0.00580353 (W 0.00293009) | - | 🔵 colmat 5.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.117067 ± 0.000742527 (W 0.000203409) | 0.551273 ± 0.00574886 (W 0.00280529) | - | 🔵 colmat 4.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.420647 ± 0.000702662 (W 0.00151636) | 2.2086 ± 0.0098618 (W 0.0105007) | - | 🔵 colmat 5.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.25236 ± 0.00720842 (W 0.0024513) | 12.6104 ± 0.0793777 (W 0.0627753) | - | 🔵 colmat 10.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.336728 ± 0.0014555 (W 0.00132577) | 2.07058 ± 0.0595138 (W 0.055501) | - | 🔵 colmat 6.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 4.0678 ± 0.00915554 (W 0.0088303) | 47.4077 ± 0.179226 (W 0.163708) | - | 🔵 colmat 11.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.33398 ± 2.3116 (W 0.0400918) | 5.31094 ± 0.0532129 (W 0.0572206) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.359869 ± 0.00282667 (W 0.0034384) | 0.475665 ± 0.00298463 (W 0.005577) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02138 ± 0.000170001 (W 0.000101815) | 0.043119 ± 0.000440534 (W 0.000581891) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.0137 ± 9.84886e-05 (W 4.38212e-05) | 0.036569 ± 0.000852193 (W 0.000388215) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.054748 ± 0.000472734 (W 0.00073154) | 0.189224 ± 0.00554459 (W 0.00199202) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.051238 ± 0.00038553 (W 8.58505e-05) | 0.150955 ± 0.00293159 (W 0.000946192) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.115296 ± 0.000743929 (W 0.00143333) | 0.381938 ± 0.00747911 (W 0.00244814) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.131996 ± 0.0010366 (W 0.00091892) | 0.32298 ± 0.00581403 (W 0.003145) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.211804 ± 0.000555695 (W 0.00184299) | 0.637689 ± 0.00658356 (W 0.00353235) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.260262 ± 0.00142732 (W 0.00158662) | 0.513784 ± 0.00805382 (W 0.00353584) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.559672 ± 0.00268296 (W 0.00285286) | 2.46185 ± 0.0171902 (W 0.017823) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.899282 ± 0.00196054 (W 0.00323929) | 1.45186 ± 2.54965 (W 0.0829183) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.22552 ± 0.00873076 (W 0.00546011) | 14.0083 ± 0.119158 (W 0.0525242) | - | 🔵 colmat 6.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.26991 ± 0.045878 (W 0.00897843) | 6.35801 ± 0.191481 (W 0.221882) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.481563 ± 0.00234043 (W 0.00399032) | 2.08211 ± 0.0104927 (W 0.0961931) | - | 🔵 colmat 4.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.62501 ± 0.00252466 (W 0.00261472) | 0.765465 ± 0.00563808 (W 0.0133945) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 7.91592 ± 0.08467 (W 0.0106143) | 51.0486 ± 0.329724 (W 0.157757) | - | 🔵 colmat 6.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 11.0783 ± 0.0622588 (W 0.0185053) | 18.4845 ± 0.612639 (W 0.580066) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.63461 ± 1.49001 (W 0.0231252) | 5.61738 ± 0.126601 (W 0.0406634) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.39575 ± 0.0284648 (W 0.0454606) | 8.44167 ± 1.83531 (W 0.0726586) | - | 🔵 colmat 1.92× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.371409 ± 0.00183745 (W 0.00451885) | 0.500275 ± 0.00400378 (W 0.0036591) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.194324 ± 0.00661178 (W 0.000822291) | 0.386918 ± 0.0124653 (W 0.00509029) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039709 ± 0.00017088 (W 7.89189e-05) | 0.093477 ± 0.000123423 (W 0.000518019) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039998 ± 0.00011537 (W 0.000104433) | 0.094067 ± 0.000335609 (W 0.000782675) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.144546 ± 0.000626826 (W 0.000178903) | 0.341518 ± 0.000840901 (W 0.00132678) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144875 ± 0.000662042 (W 0.000765098) | 0.342709 ± 0.000325167 (W 0.000896001) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.355999 ± 0.00089534 (W 0.00143091) | 0.781835 ± 0.00179758 (W 0.00132069) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.358218 ± 0.00216205 (W 0.00155044) | 0.785465 ± 0.00179138 (W 0.00104395) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.684608 ± 0.000760789 (W 0.00331114) | 1.44243 ± 0.00292161 (W 0.00449899) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.683629 ± 0.00138523 (W 0.00264036) | 1.43948 ± 0.00273665 (W 0.00284043) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.92937 ± 0.00484158 (W 0.00782044) | 6.95928 ± 0.0317138 (W 0.00814162) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.92141 ± 0.0172199 (W 0.00913635) | 6.94707 ± 0.0177137 (W 0.00720238) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.2309 ± 0.0104528 (W 0.0226579) | 29.3358 ± 0.659955 (W 0.0271533) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 13.2306 ± 0.0329515 (W 0.0159427) | 29.3134 ± 0.0107163 (W 0.0222299) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.563122 ± 0.00372958 (W 0.00285066) | 1.05689 ± 0.00679472 (W 0.00282317) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.561342 ± 0.00388611 (W 0.00373117) | 1.05389 ± 0.00850539 (W 0.00717077) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.0686 ± 0.044364 (W 0.0261001) | 20.9029 ± 1.33914 (W 0.0465371) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.0453 ± 0.0393074 (W 0.0229566) | 23.056 ± 1.28205 (W 0.0295654) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 7.92998 ± 0.0147079 (W 0.0216211) | 16.7265 ± 0.0269992 (W 0.0441615) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 7.91703 ± 0.0107302 (W 0.011895) | 16.7397 ± 0.060084 (W 0.0621377) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.511744 ± 0.00126263 (W 0.00153796) | 1.00202 ± 0.0086075 (W 0.00421653) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.512484 ± 6.65833e-05 (W 0.00182788) | 1.00985 ± 0.00520866 (W 0.00577434) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095947 ± 0.000465761 (W 0.000152578) | 0.121246 ± 0.00291577 (W 0.000677739) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096007 ± 0.000113578 (W 0.000101485) | 0.122226 ± 0.000500833 (W 0.000262298) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31538 ± 0.0025329 (W 0.00110215) | 0.60556 ± 0.000698496 (W 0.00172924) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31522 ± 0.00131367 (W 0.00134003) | 0.607491 ± 0.00323575 (W 0.00176955) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.64292 ± 0.00243847 (W 0.00139278) | 1.39621 ± 0.00270287 (W 0.00339066) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.643469 ± 0.000830287 (W 0.00199409) | 1.40181 ± 0.00311195 (W 0.00317002) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.14314 ± 0.00272161 (W 0.00312452) | 1.83466 ± 0.00194856 (W 0.00313197) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.14961 ± 0.00307761 (W 0.00342178) | 1.84271 ± 0.00718043 (W 0.00368281) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.18541 ± 0.0102495 (W 0.0105492) | 8.57654 ± 0.00448441 (W 0.0116169) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.20062 ± 0.00719479 (W 0.00715007) | 8.577 ± 0.0219537 (W 0.0241695) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.9614 ± 0.0122672 (W 0.015631) | 35.9366 ± 0.0697219 (W 0.0522355) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 18.0609 ± 0.0218239 (W 0.033594) | 37.3791 ± 0.788613 (W 0.838472) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.755966 ± 0.00214593 (W 0.00522462) | 1.4237 ± 0.00224606 (W 0.00423928) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.764426 ± 0.00285084 (W 0.00377793) | 1.44193 ± 0.00692548 (W 0.00871699) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.186 ± 0.0246459 (W 0.0325346) | 27.2131 ± 0.0976359 (W 0.0517816) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.3178 ± 0.0348629 (W 0.0307113) | 27.3424 ± 0.0964403 (W 0.647042) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.1206 ± 0.00847044 (W 0.0241681) | 23.1397 ± 0.00380261 (W 0.0581105) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 11.2737 ± 0.0165917 (W 0.0223071) | 23.1893 ± 0.128188 (W 0.0608381) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.704107 ± 0.00219212 (W 0.00191174) | 1.38788 ± 0.0519303 (W 0.00527963) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.714638 ± 0.00398934 (W 0.00256603) | 1.40935 ± 0.0478337 (W 0.0107364) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041419 ± 0.000150965 (W 0.000113121) | 0.075507 ± 0.000280797 (W 0.000755507) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.041759 ± 3.21455e-05 (W 0.000194647) | 0.075788 ± 9.60902e-05 (W 0.000117185) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112666 ± 0.000229566 (W 0.000534163) | 0.31987 ± 0.0021262 (W 0.00150884) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.120316 ± 0.00057761 (W 0.000806449) | 0.321539 ± 0.00128285 (W 0.0015952) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.218293 ± 0.0029967 (W 0.000769643) | 0.758266 ± 0.00372793 (W 0.00187086) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.219483 ± 0.00112322 (W 0.00125863) | 0.757195 ± 0.00238908 (W 0.00183608) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.375318 ± 0.000335619 (W 0.00150779) | 1.44633 ± 0.00294733 (W 0.00355455) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.377748 ± 0.00185669 (W 0.00156315) | 1.44676 ± 0.00362145 (W 0.00325938) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.23202 ± 0.0105286 (W 0.0024788) | 4.43739 ± 0.0214795 (W 0.0218702) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.23565 ± 0.00149018 (W 0.00193726) | 4.41675 ± 0.000722589 (W 0.00979724) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.56645 ± 0.0273569 (W 0.00459303) | 15.4277 ± 0.31765 (W 0.0200877) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.53825 ± 0.00233816 (W 0.00377557) | 15.4586 ± 0.309712 (W 0.0245253) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.188774 ± 0.00037 (W 0.000673488) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.92935 ± 0.000719477 (W 0.00151389) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.18515 ± 0.00468601 (W 0.00381854) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.3439 ± 0.00527834 (W 0.00472279) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.9016 ± 0.0660178 (W 0.0370209) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 147.124 ± 0.972102 (W 0.0962668) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0054 ± 4.50592e-05 (W 0.000166965) | 0.00455 ± 2.88675e-05 (W 7.98887e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00534 ± 0.000242693 (W 0.000138943) | 0.00453 ± 4.7648e-05 (W 6.12144e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.010879 ± 8.50706e-05 (W 0.000296176) | 0.012969 ± 0.00017989 (W 0.00125276) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0099 ± 0.000125898 (W 0.000119609) | 0.013089 ± 0.00012079 (W 0.000505263) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02107 ± 0.000170998 (W 0.000306588) | 0.033589 ± 8.18535e-05 (W 0.000663046) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.019889 ± 6.18897e-05 (W 0.000325044) | 0.034049 ± 0.000595007 (W 0.000442629) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.036229 ± 0.000535008 (W 0.000648591) | 0.055898 ± 0.00141047 (W 0.00152355) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.035829 ± 0.000636977 (W 0.00085766) | 0.056319 ± 0.000802357 (W 0.00126758) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.145725 ± 0.00063534 (W 0.00286659) | 0.220254 ± 0.00727174 (W 0.0081427) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.145496 ± 0.00104766 (W 0.00117899) | 0.219283 ± 0.00279507 (W 0.00579821) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.922891 ± 0.00698384 (W 0.00435805) | 1.30205 ± 0.134475 (W 0.116502) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.914871 ± 0.0129455 (W 0.00456954) | 1.29785 ± 0.0125327 (W 0.119684) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.063638 ± 0.000562168 (W 0.00212987) | 0.071407 ± 0.00098415 (W 0.00240128) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.065188 ± 0.00188744 (W 0.0012938) | 0.074828 ± 0.000832164 (W 0.00185255) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.1713 ± 0.0290144 (W 0.0231611) | 2.70537 ± 0.0292892 (W 0.297503) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.19914 ± 0.0224323 (W 0.0133088) | 2.71355 ± 0.00698217 (W 0.217964) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00379 ± 2.88675e-05 (W 5.1672e-05) | 0.00398 ± 5.68624e-05 (W 3.07604e-05) | 0.00708 ± 2e-05 (W 5.12172e-05) | · | 🔵 colmat 1.87× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0047 ± 1.1547e-05 (W 7.84219e-05) | 0.00484 ± 2.12211e-05 (W 3.60444e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01435 ± 9.0813e-05 (W 0.000118183) | 0.016819 ± 0.000100135 (W 0.000167837) | 0.022989 ± 7e-05 (W 0.000264636) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016489 ± 5.5109e-05 (W 0.000201622) | 0.019579 ± 0.000115976 (W 0.000208219) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027069 ± 9.45163e-05 (W 0.000186778) | 0.037179 ± 0.00019975 (W 0.000895807) | 0.051288 ± 0.000346458 (W 0.00012203) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032249 ± 0.000283549 (W 0.000190971) | 0.048388 ± 0.000314844 (W 0.00137826) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050308 ± 0.000296704 (W 0.000598415) | 0.069558 ± 0.00042713 (W 0.00124367) | 0.093297 ± 0.000115902 (W 0.00100048) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057098 ± 0.000150123 (W 0.000259508) | 0.079678 ± 0.000769799 (W 0.000516022) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.176214 ± 0.00106196 (W 0.000749486) | 0.389008 ± 0.0151598 (W 0.0144446) | 0.186234 ± 0.00128187 (W 0.00154235) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.369348 ± 0.00110889 (W 0.0019671) | 0.422566 ± 0.00334709 (W 0.0148209) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.64594 ± 0.00165105 (W 0.00201658) | 1.77941 ± 0.0208515 (W 0.0491986) | 0.757416 ± 0.0017546 (W 0.00297428) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.43943 ± 0.0132897 (W 0.00343988) | 1.87136 ± 0.0197627 (W 0.0331724) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.109766 ± 0.000605337 (W 0.00100517) | 0.214213 ± 0.00198779 (W 0.00220227) | 0.165004 ± 0.0006305 (W 0.00163344) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128696 ± 0.000464363 (W 0.00061954) | 0.230993 ± 0.000198578 (W 0.00222713) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.5053 ± 0.0138359 (W 0.00105664) | 3.37041 ± 0.00536361 (W 0.00743836) | 1.36822 ± 0.00949698 (W 0.00173497) | 🔵 colmat 2.24× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 1.79085 ± 0.027408 (W 0.00412498) | 3.66646 ± 0.00896585 (W 0.0137749) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.867323 ± 0.00271469 (W 0.00279921) | 1.81123 ± 0.0305972 (W 0.0967885) | 1.58597 ± 0.00309267 (W 0.00305158) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.1384 ± 0.00433545 (W 0.00921253) | 1.84038 ± 0.0581203 (W 0.0744812) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.038879 ± 0.000189033 (W 0.00025635) | 0.066827 ± 0.00228801 (W 0.00221434) | 0.068908 ± 0.00168432 (W 0.00110903) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.056058 ± 0.000301054 (W 0.000129531) | 0.089297 ± 0.00124928 (W 0.00264658) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00659 ± 9.0185e-05 (W 2.68552e-05) | 0.00595 ± 3.60555e-05 (W 1.93442e-05) | 0.0167 ± 9.48701e-05 (W 4.62526e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00751 ± 9.53939e-05 (W 3.06464e-05) | 0.00701 ± 7.60723e-05 (W 2.71514e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029869 ± 0.000206478 (W 5.84739e-05) | 0.028019 ± 8.18535e-05 (W 7.5028e-05) | 0.127855 ± 0.000577382 (W 0.000307243) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 4.28× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.032029 ± 0.0002 (W 6.32456e-05) | 0.030639 ± 0.000145258 (W 0.000115888) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100797 ± 0.000661891 (W 0.000464572) | 0.079777 ± 0.000159813 (W 8.63209e-05) | 0.432096 ± 0.000884553 (W 0.0012192) | 🔴 colmat 1.26× slower than `faer` | 🔵 colmat 4.29× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.110047 ± 0.000576897 (W 0.00123311) | 0.088327 ± 0.000185635 (W 0.00168468) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.194814 ± 0.000955528 (W 0.00137566) | 0.213453 ± 0.00127005 (W 0.00129516) | 1.03499 ± 0.00178554 (W 0.00224949) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 5.31× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.189854 ± 0.0008743 (W 0.00113059) | 0.192114 ± 0.000565184 (W 0.00116575) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.722417 ± 0.00770993 (W 0.0033409) | 1.9468 ± 0.00743207 (W 0.00455339) | 8.79575 ± 0.0274177 (W 0.0108031) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 12.18× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.852963 ± 0.00242143 (W 0.00310556) | 1.7429 ± 0.00828376 (W 0.00361765) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.52884 ± 0.0101765 (W 0.00689253) | 10.0537 ± 0.0255468 (W 0.00955769) | 70.5726 ± 0.151686 (W 0.065667) | 🔵 colmat 3.98× faster than `faer` | 🔵 colmat 27.91× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.11151 ± 0.0247868 (W 0.00611757) | 9.354 ± 0.0259409 (W 0.0171238) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.268901 ± 0.00248165 (W 0.00136438) | 0.530903 ± 0.00231845 (W 0.0020872) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.28799 ± 0.000530306 (W 0.00144925) | 0.488374 ± 0.000909714 (W 0.0016588) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.29443 ± 0.0082109 (W 0.00355794) | 6.94839 ± 0.0411059 (W 0.0399214) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.1845 ± 0.0268491 (W 0.00478694) | 6.72949 ± 0.0199915 (W 0.0213447) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.24728 ± 0.0437531 (W 0.00784355) | 18.5597 ± 0.109399 (W 0.0178379) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.76714 ± 0.0173956 (W 0.00974219) | 17.2674 ± 0.0504325 (W 0.0271599) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31509 ± 0.00254213 (W 0.00208277) | 0.758236 ± 0.00399073 (W 0.00258831) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.311711 ± 0.0114288 (W 0.00118154) | 0.688349 ± 0.00285533 (W 0.00205651) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00164 ± 0.000117189 (W 1.78885e-05) | 0.00168 ± 0.000136137 (W 2.50998e-05) | 0.00201 ± 5.50757e-05 (W 3.78153e-05) | · | 🔵 colmat 1.23× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00213 ± 3.78594e-05 (W 4.82701e-05) | 0.00212 ± 0.00012897 (W 4.20619e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.006109 ± 0.000257896 (W 2.86042e-05) | 0.00881 ± 0.000768165 (W 3.57239e-05) | 0.00795 ± 0.000344432 (W 6.49015e-05) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00755 ± 3.01164e-05 (W 7.53605e-05) | 0.01011 ± 0.000736546 (W 3.96131e-05) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01504 ± 2.13776e-05 (W 0.000115811) | 0.019699 ± 0.001058 (W 0.000206998) | 0.022099 ± 9.76746e-05 (W 0.000133008) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01771 ± 4.38216e-05 (W 9.07541e-05) | 0.023869 ± 0.000819805 (W 0.000353947) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025049 ± 6.55744e-05 (W 9.86408e-05) | 0.037029 ± 0.00146729 (W 0.000301288) | 0.056118 ± 0.000907568 (W 0.000169107) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.030389 ± 0.00012741 (W 0.000145671) | 0.042739 ± 0.0013164 (W 0.000287373) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.082187 ± 0.000546016 (W 0.000585534) | 0.157635 ± 0.00251078 (W 0.0144847) | 0.164634 ± 0.00131986 (W 0.00180125) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.103196 ± 0.000493853 (W 0.000326054) | 0.178075 ± 0.00226017 (W 0.0151672) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.302471 ± 0.000809869 (W 0.00189672) | 0.563373 ± 0.00382549 (W 0.0185335) | 0.666489 ± 0.00532245 (W 0.0178519) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.371039 ± 0.00163228 (W 0.00127074) | 0.617951 ± 0.0131135 (W 0.0130955) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 1.1547e-05 (W 1.78885e-05) | 0.00051 ± 1e-05 (W 1.22474e-05) | 0.00034 ± 0 (W 2.48998e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.68× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00133 ± 1.1547e-05 (W 2.50998e-05) | 0.00122 ± 1.52753e-05 (W 1.7782e-05) | 0.00069 ± 1.1547e-05 (W 2.50998e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.93× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00223 ± 1.52753e-05 (W 2.54951e-05) | 0.00211 ± 1e-05 (W 1.79499e-05) | 0.00114 ± 5.7735e-06 (W 1.73205e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.96× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00347 ± 1.52753e-05 (W 6.76018e-05) | 0.00332 ± 2e-05 (W 3.91152e-05) | 0.00171 ± 1.1547e-05 (W 1.30384e-05) | · | 🔴 colmat 2.03× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00848 ± 7.71168e-05 (W 0.000230294) | 0.00823 ± 0.000141539 (W 5.24338e-05) | 0.00503 ± 3.05505e-05 (W 1.73205e-05) | · | 🔴 colmat 1.69× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.022429 ± 0.00017088 (W 0.000963966) | 0.022279 ± 9.60902e-05 (W 0.000235111) | 0.02176 ± 0.00105028 (W 0.000121001) | · | · | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00439 ± 5.7735e-06 (W 3.04828e-05) | 0.004289 ± 1.18462e-05 (W 2.30695e-05) | 0.00706 ± 2.3094e-05 (W 7.22648e-05) | · | 🔵 colmat 1.61× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00554 ± 1.52753e-05 (W 3.74059e-05) | 0.00529 ± 1.52753e-05 (W 4.97916e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.015049 ± 6.5041e-05 (W 4.73212e-05) | 0.016949 ± 7.3146e-05 (W 8.12361e-05) | 0.022569 ± 8.19776e-05 (W 9.35906e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01764 ± 0.000126057 (W 7.80532e-05) | 0.019299 ± 0.000328462 (W 0.000258289) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028949 ± 0.000285015 (W 0.000104738) | 0.034829 ± 0.000261687 (W 0.000211904) | 0.050178 ± 0.000240763 (W 0.000136844) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.034749 ± 0.000356791 (W 0.000201202) | 0.046749 ± 0.000366579 (W 0.00164907) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047558 ± 0.000216002 (W 0.000184519) | 0.063468 ± 0.000265393 (W 0.000287089) | 0.092757 ± 0.000650103 (W 0.000215685) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.058108 ± 0.000110151 (W 0.000257391) | 0.076838 ± 0.000313209 (W 0.00104058) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.169405 ± 0.000332506 (W 0.00142699) | 0.33838 ± 0.0163171 (W 0.0177196) | 0.179564 ± 0.00105407 (W 0.00202293) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.369709 ± 0.00167653 (W 0.00329864) | 0.350539 ± 0.0164499 (W 0.0157316) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.598921 ± 0.00341128 (W 0.00369858) | 1.53623 ± 0.048117 (W 0.0275883) | 0.721127 ± 0.00587925 (W 0.00312517) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.42098 ± 0.00633902 (W 0.00366837) | 1.59376 ± 0.0844128 (W 0.0741188) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00558 ± 6.97639e-05 (W 5.59464e-05) | 0.026379 ± 0.000402616 (W 0.00045095) | 0.0071 ± 4.3589e-05 (W 0.000955133) | 🔵 colmat 4.73× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` (marginal: spread 0.63 of the difference) | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020799 ± 6.78994e-05 (W 8.57864e-05) | 0.124586 ± 0.00142871 (W 0.00112625) | 0.035278 ± 9.41293e-05 (W 5.13537e-05) | 🔵 colmat 5.99× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.052098 ± 7.54343e-05 (W 7.35751e-05) | 0.247492 ± 0.00364642 (W 0.00182208) | 0.109516 ± 0.000559625 (W 0.00144128) | 🔵 colmat 4.75× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107847 ± 0.000102144 (W 0.000431544) | 0.352479 ± 0.00543603 (W 0.0020358) | 0.095607 ± 0.000761665 (W 0.000935752) | 🔵 colmat 3.27× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.386658 ± 0.000501199 (W 0.00144912) | 1.03986 ± 0.00737415 (W 0.00660225) | 0.32939 ± 0.0012532 (W 0.00196567) | 🔵 colmat 2.69× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 1.13845 ± 0.00361587 (W 0.00166646) | 2.94245 ± 0.0301292 (W 0.00926639) | 1.35556 ± 0.00233187 (W 0.00330195) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30228 ± 0.000442573 (W 0.00174285) | 0.583171 ± 0.00628281 (W 0.00701993) | 0.166935 ± 0.00169932 (W 0.00114822) | 🔵 colmat 1.93× faster than `faer` | 🔴 colmat 1.81× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 3.92595 ± 0.0365622 (W 0.0061247) | 9.28057 ± 0.0551538 (W 0.0404677) | 3.78258 ± 0.00493 (W 0.0216175) | 🔵 colmat 2.36× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.81351 ± 0.00279262 (W 0.00271433) | 2.65348 ± 0.0231043 (W 0.0479435) | 3.49714 ± 0.011212 (W 0.00969557) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.105666 ± 0.000969954 (W 0.000227392) | 0.203763 ± 0.00146232 (W 0.00305603) | 0.133126 ± 0.000197569 (W 0.00104431) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01112 ± 2.52389e-05 (W 4.4523e-05) | 0.034179 ± 0.000225019 (W 0.000773091) | 0.013909 ± 9.30609e-05 (W 7.25968e-05) | 🔵 colmat 3.07× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01264 ± 0.000162583 (W 6.24916e-05) | 0.035789 ± 0.000361663 (W 0.000461623) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.043718 ± 0.000244357 (W 0.000167604) | 0.150305 ± 0.00367457 (W 0.00117367) | 0.056658 ± 0.000793946 (W 0.0009212) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.047379 ± 9.84395e-05 (W 0.000192339) | 0.151985 ± 0.000266333 (W 0.00183386) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.094637 ± 0.000200083 (W 0.0002094) | 0.288881 ± 0.00103982 (W 0.00139688) | 0.143885 ± 0.000777967 (W 0.00134629) | 🔵 colmat 3.05× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.123646 ± 6.245e-05 (W 0.000878056) | 0.32054 ± 0.00161072 (W 0.0031303) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.178264 ± 0.00088636 (W 0.000921936) | 0.433107 ± 0.00738448 (W 0.00308882) | 0.154825 ± 0.000807733 (W 0.00212307) | 🔵 colmat 2.43× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.247802 ± 0.000828438 (W 0.0014896) | 0.499695 ± 0.00624769 (W 0.00215714) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.510584 ± 0.00164015 (W 0.00171796) | 1.25934 ± 0.00606611 (W 0.00977436) | 0.655919 ± 0.00101336 (W 0.00238141) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.840573 ± 0.000315959 (W 0.00252324) | 1.33456 ± 0.00166937 (W 0.00992935) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.79757 ± 0.00595009 (W 0.00660562) | 4.13895 ± 0.0119674 (W 0.0241078) | 3.46856 ± 0.109059 (W 0.0099997) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 3.05048 ± 0.0193702 (W 0.00863831) | 4.34198 ± 0.16661 (W 0.33326) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.366878 ± 0.00134347 (W 0.00170732) | 0.687398 ± 0.0086607 (W 0.00466861) | 0.3121 ± 0.000312334 (W 0.00129275) | 🔵 colmat 1.87× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.561173 ± 0.00328658 (W 0.00269231) | 0.721187 ± 0.0146797 (W 0.0190597) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.40867 ± 0.067839 (W 0.0162222) | 13.3098 ± 0.111361 (W 0.0600469) | 9.47054 ± 0.0612158 (W 0.0224703) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 9.54895 ± 0.0106875 (W 0.0238355) | 14.3768 ± 0.594485 (W 1.78384) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.94209 ± 0.0040406 (W 0.00439024) | 2.92707 ± 0.0355086 (W 0.0599081) | 3.85517 ± 0.00215927 (W 0.00893061) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.22671 ± 0.00614564 (W 0.00674779) | 3.18592 ± 0.0261986 (W 0.0513197) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.119476 ± 0.00019432 (W 0.000604273) | 0.218343 ± 0.0014652 (W 0.00264498) | 0.155395 ± 0.000969966 (W 0.00189278) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.137036 ± 0.000850823 (W 0.00023654) | 0.240623 ± 0.000621134 (W 0.00379708) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039849 ± 8.0829e-05 (W 7.16394e-05) | 0.094807 ± 0.000179258 (W 0.000146799) | 0.037079 ± 2.64575e-05 (W 5.21843e-05) | 🔵 colmat 2.38× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040299 ± 0.000290775 (W 0.000139947) | 0.095417 ± 0.000295691 (W 0.000216979) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145756 ± 0.000243284 (W 0.000239456) | 0.354859 ± 0.000569316 (W 0.000944759) | 0.164435 ± 0.000585483 (W 0.000798015) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.146265 ± 0.000433055 (W 0.000212048) | 0.355399 ± 0.000800513 (W 0.000864445) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.360749 ± 0.00202627 (W 0.00128232) | 0.787535 ± 0.00108 (W 0.00218006) | 0.374768 ± 0.000553805 (W 0.00115247) | 🔵 colmat 2.18× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.360858 ± 0.00178024 (W 0.00093) | 0.791035 ± 0.00094659 (W 0.00129483) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.668248 ± 0.0021205 (W 0.00201025) | 1.39825 ± 0.00187145 (W 0.00370797) | 0.700578 ± 0.000314325 (W 0.00305685) | 🔵 colmat 2.09× faster than `faer` | · |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.670099 ± 0.00180326 (W 0.00184998) | 1.39856 ± 0.0030203 (W 0.00259403) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.84022 ± 0.00689074 (W 0.0139898) | 6.84204 ± 0.00506578 (W 0.0104053) | 3.81805 ± 0.0262582 (W 0.00344959) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.84832 ± 0.00481589 (W 0.00609712) | 6.84373 ± 0.0014305 (W 0.00501163) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.298 ± 0.0340902 (W 0.0105828) | 27.992 ± 0.389208 (W 0.0291558) | 15.8982 ± 0.0775929 (W 0.017189) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 11.3309 ± 0.0519553 (W 0.0251268) | 27.4036 ± 0.026025 (W 0.0377507) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.513593 ± 0.00248079 (W 0.00133971) | 1.00653 ± 0.000358943 (W 0.00473261) | 0.470435 ± 0.00516802 (W 0.00308047) | 🔵 colmat 1.96× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.512554 ± 0.00108795 (W 0.00209285) | 1.0014 ± 0.00110085 (W 0.00702518) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 7.84177 ± 0.0212919 (W 0.013885) | 16.7043 ± 0.0843582 (W 0.0671733) | 9.63492 ± 0.21034 (W 0.0183798) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 7.86681 ± 0.0147127 (W 0.0145245) | 16.7407 ± 0.0430153 (W 0.0695061) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.9474 ± 0.576303 (W 0.0385148) | 20.9154 ± 0.0586921 (W 0.0272309) | 54.9101 ± 0.0895365 (W 0.171777) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 4.60× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.9122 ± 0.546776 (W 0.0266562) | 20.9239 ± 1.24949 (W 0.0361526) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.559212 ± 0.00225189 (W 0.00328116) | 1.04202 ± 0.0134118 (W 0.0118546) | 1.35036 ± 0.00798193 (W 0.00374848) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.562072 ± 0.00184137 (W 0.00835803) | 1.05312 ± 0.00707982 (W 0.00847381) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.105357 ± 0.0066708 (W 0.000492651) | 0.122286 ± 0.00126686 (W 0.000962767) | 0.117007 ± 0.000219584 (W 0.000956316) | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.78 of the difference) | · | `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097537 ± 0.000348712 (W 0.000881015) | 0.123646 ± 0.00600458 (W 0.00101401) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.31507 ± 0.000995205 (W 0.00156515) | 0.63297 ± 0.000960278 (W 0.00168777) | 0.416827 ± 0.000306649 (W 0.00103845) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31749 ± 0.00158237 (W 0.00164229) | 0.63432 ± 0.00413439 (W 0.00178685) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.64549 ± 0.00317163 (W 0.00149452) | 1.3939 ± 0.00344829 (W 0.00360521) | 0.851972 ± 0.00175779 (W 0.00176483) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.643899 ± 0.00111946 (W 0.00149309) | 1.40157 ± 0.00264953 (W 0.00458951) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.13004 ± 0.0026792 (W 0.00272778) | 1.81752 ± 0.00137231 (W 0.00362381) | 1.59653 ± 0.00297323 (W 0.00446111) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13245 ± 0.00274093 (W 0.00176182) | 1.82809 ± 0.000859448 (W 0.0036856) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.08874 ± 0.000683316 (W 0.0104295) | 8.49952 ± 0.010537 (W 0.0144439) | 7.47289 ± 0.0383959 (W 0.0188693) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.09794 ± 0.0103895 (W 0.00591543) | 8.51954 ± 0.0197772 (W 0.0249505) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 16.0518 ± 0.0611459 (W 0.0190005) | 33.8768 ± 0.0319667 (W 0.0412452) | 38.1406 ± 0.254796 (W 0.225615) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 16.0465 ± 0.02257 (W 0.0319268) | 34.0059 ± 0.365388 (W 0.275974) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.712708 ± 0.00567069 (W 0.00149581) | 1.39226 ± 0.00430393 (W 0.00761856) | 1.04887 ± 0.00135276 (W 0.00382776) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.719677 ± 0.00457192 (W 0.0018487) | 1.4101 ± 0.00547459 (W 0.0058897) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.1785 ± 0.0394837 (W 0.0219916) | 23.1475 ± 0.0958364 (W 0.0870062) | 22.0826 ± 0.139204 (W 0.0327401) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 11.3209 ± 0.0287843 (W 0.0290442) | 23.2421 ± 0.000345483 (W 0.660855) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.2004 ± 0.0765146 (W 0.0275044) | 27.0983 ± 0.141637 (W 0.0478349) | 67.8442 ± 0.120887 (W 0.295772) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 4.46× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.27 ± 0.0454495 (W 0.0307185) | 27.2429 ± 0.0940329 (W 0.0957768) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.756086 ± 0.000841487 (W 0.00364197) | 1.44215 ± 0.008237 (W 0.00801581) | 1.98514 ± 0.00690275 (W 0.0108458) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.761136 ± 0.00196105 (W 0.00332601) | 1.44674 ± 0.0233234 (W 0.00586708) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041358 ± 0.000248731 (W 0.000207616) | 0.075318 ± 9.12707e-05 (W 0.000795205) | 0.068428 ± 0.00019 (W 0.000811197) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.041689 ± 7.20902e-05 (W 0.000116319) | 0.075767 ± 0.00024609 (W 0.000126251) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.112617 ± 0.000420904 (W 0.000479901) | 0.321449 ± 0.000966515 (W 0.00133033) | 0.170905 ± 0.00081791 (W 0.000747127) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.120676 ± 0.000325039 (W 0.00103462) | 0.322599 ± 0.000740784 (W 0.00216274) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.216663 ± 0.00109738 (W 0.00149687) | 0.753936 ± 0.00214918 (W 0.00232231) | 0.371069 ± 8.5967e-05 (W 0.0013058) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.219813 ± 0.00127798 (W 0.000986813) | 0.758806 ± 0.00116954 (W 0.00207857) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.371719 ± 0.00187606 (W 0.00104863) | 1.44415 ± 0.00222995 (W 0.00223466) | 0.655589 ± 0.00146809 (W 0.00228339) | 🔵 colmat 3.89× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.375279 ± 0.00295356 (W 0.00183704) | 1.44505 ± 0.00277322 (W 0.00227531) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.20056 ± 0.00859081 (W 0.00223068) | 4.40833 ± 0.00340709 (W 0.0207711) | 2.55833 ± 0.00533842 (W 0.00545484) | 🔵 colmat 3.67× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.20991 ± 0.0068614 (W 0.00351975) | 4.40731 ± 0.00699585 (W 0.0119172) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.42361 ± 0.0229048 (W 0.00823748) | 14.5114 ± 0.0201998 (W 0.0201227) | 9.45674 ± 0.0993119 (W 0.0181702) | 🔵 colmat 3.28× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 4.39326 ± 0.0170472 (W 0.018185) | 14.6193 ± 0.0294589 (W 0.0863904) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.204464 ± 0.000386083 (W 0.00118942) | - | 0.205623 ± 0.000200899 (W 0.00128806) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.915941 ± 0.00282682 (W 0.00118105) | - | 1.20272 ± 0.00188557 (W 0.00195195) | - | 🔵 colmat 1.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.02579 ± 0.0164554 (W 0.00372026) | - | 3.60766 ± 0.00866206 (W 0.00406079) | - | 🔵 colmat 1.19× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.19772 ± 0.00558095 (W 0.0139611) | - | 6.81421 ± 0.00374624 (W 0.0180501) | - | 🔵 colmat 1.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 22.1693 ± 0.0369777 (W 0.0389114) | - | 26.5891 ± 0.00493885 (W 0.0286058) | - | 🔵 colmat 1.20× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 148.442 ± 0.270271 (W 0.107918) | - | 315.695 ± 1.61042 (W 1.11064) | - | 🔵 colmat 2.13× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004939 ± 8.55005e-05 (W 9.74023e-05) | 0.00452 ± 5.68624e-05 (W 7.34861e-05) | 0.037109 ± 0.00102929 (W 0.00173411) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 7.51× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00503 ± 8.95005e-05 (W 0.000129345) | 0.00456 ± 1.0504e-05 (W 3.1305e-05) | 0.00787 ± 0.000138349 (W 3.33946e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.0098 ± 2.64575e-05 (W 0.000163166) | 0.012249 ± 0.000129616 (W 0.0003244) | 0.034569 ± 7.50555e-05 (W 0.00063065) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 3.53× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.009909 ± 0.000149823 (W 0.000183691) | 0.012329 ± 8.87149e-05 (W 0.000173989) | 0.01991 ± 8.02517e-05 (W 0.000328349) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.018479 ± 6.40859e-05 (W 0.000160808) | 0.032079 ± 0.000456107 (W 0.000551117) | 0.091757 ± 0.00138659 (W 0.0061484) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 4.97× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.018539 ± 7.37111e-05 (W 0.000254134) | 0.032129 ± 0.000281839 (W 0.000640991) | 0.033719 ± 0.000317296 (W 0.000350257) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.033149 ± 0.000172143 (W 0.000331919) | 0.054778 ± 0.000492375 (W 0.000587767) | 0.263652 ± 0.00034176 (W 0.00723497) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 7.95× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.033379 ± 0.000153948 (W 0.000324469) | 0.055948 ± 0.000366106 (W 0.000917405) | 0.058908 ± 0.000480715 (W 0.000363764) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.143296 ± 0.00229948 (W 0.00126988) | 0.215634 ± 0.00336359 (W 0.0034349) | 1.17985 ± 0.00607916 (W 0.00719848) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 8.23× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.145396 ± 0.000485963 (W 0.00159506) | 0.220223 ± 0.00305162 (W 0.00739597) | 0.32276 ± 0.00104613 (W 0.00264193) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.907842 ± 0.00314347 (W 0.002813) | 1.36138 ± 0.151768 (W 0.11387) | 9.43046 ± 0.299178 (W 0.0106621) | 🔵 colmat 1.50× faster than `faer` (marginal: spread 0.60 of the difference) | 🔵 colmat 10.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.903932 ± 0.00379824 (W 0.00416943) | 1.37759 ± 0.0282769 (W 0.130857) | 2.08349 ± 0.133951 (W 0.01071) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.072077 ± 0.00102446 (W 0.000447149) | 0.096857 ± 0.00221276 (W 0.00258459) | 0.234822 ± 0.00194816 (W 0.00408262) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.071908 ± 0.00185658 (W 0.000697726) | 0.096747 ± 0.000725695 (W 0.00212789) | 0.142386 ± 0.000469117 (W 0.000861708) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.87148 ± 0.0452002 (W 0.00831771) | 3.17502 ± 0.0122698 (W 0.230402) | 6.99352 ± 0.59291 (W 0.0167427) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 3.74× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.93989 ± 0.826707 (W 0.00492165) | 3.16947 ± 0.2641 (W 0.286949) | 5.59939 ± 0.030824 (W 0.00586527) | · | 🔵 colmat 2.89× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00927 ± 7.3328e-05 (W 4.85922e-05) | 0.00687 ± 1.1547e-05 (W 2.87263e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01094 ± 0.000115902 (W 6.07388e-05) | 0.00751 ± 7e-05 (W 5.05193e-05) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.034269 ± 6.16468e-05 (W 0.000229935) | 0.031169 ± 3.05505e-05 (W 7.91833e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039279 ± 5.0797e-05 (W 0.000247387) | 0.030629 ± 8.544e-05 (W 0.000191494) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.079917 ± 0.000526182 (W 0.000917574) | 0.080458 ± 0.00158147 (W 0.00134969) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119257 ± 0.000204647 (W 0.000819335) | 0.078747 ± 0.000590678 (W 0.000999115) | - | 🔴 colmat 1.51× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.129886 ± 0.000325781 (W 0.00166421) | 0.358868 ± 0.0014439 (W 0.0027726) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.213724 ± 0.000541387 (W 0.00140709) | 0.168865 ± 0.00151071 (W 0.000918877) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.399617 ± 0.00148011 (W 0.00185076) | 2.71852 ± 0.02134 (W 0.0276884) | - | 🔵 colmat 6.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.848945 ± 0.00364682 (W 0.00258902) | 0.984761 ± 0.0101232 (W 0.00544749) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.55814 ± 0.00443897 (W 0.00443131) | 9.19081 ± 0.0558453 (W 0.0560837) | - | 🔵 colmat 5.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.17672 ± 0.0125606 (W 0.00328754) | 4.47659 ± 0.0237928 (W 0.00957561) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.324519 ± 0.00290381 (W 0.000991829) | 0.879122 ± 0.0154475 (W 0.00764758) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.375078 ± 0.00263401 (W 0.0020231) | 0.445536 ± 0.00316147 (W 0.00172507) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.88491 ± 0.0115563 (W 0.018575) | 40.1857 ± 0.033525 (W 0.0676239) | - | 🔵 colmat 6.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.94638 ± 0.0866046 (W 0.0828721) | 15.85 ± 0.0234988 (W 0.0631542) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.68291 ± 0.0156808 (W 0.00829399) | 22.1386 ± 0.277174 (W 0.0961713) | - | 🔵 colmat 8.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.83355 ± 0.0100527 (W 0.0698248) | 16.4149 ± 4.24069 (W 0.778416) | - | 🔵 colmat 2.81× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.114187 ± 0.000113271 (W 0.00076245) | 0.685008 ± 0.00447442 (W 0.107725) | - | 🔵 colmat 6.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.191984 ± 0.000950158 (W 0.000891481) | 0.272612 ± 0.21288 (W 0.00879461) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01 ± 2.47049e-05 (W 5.51208e-05) | 0.00917 ± 5.55908e-05 (W 4.31544e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013059 ± 4.63717e-05 (W 8.58505e-05) | 0.01042 ± 3.01164e-05 (W 6.30658e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.066228 ± 0.000372424 (W 0.000222531) | 0.056178 ± 0.000386355 (W 0.000171482) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.081278 ± 0.00119102 (W 0.000359627) | 0.060198 ± 0.000173877 (W 0.000215685) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.166865 ± 0.000191398 (W 0.00167964) | 0.173885 ± 0.00048631 (W 0.00130995) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.226403 ± 0.000937806 (W 0.00137769) | 0.175374 ± 0.000445013 (W 0.00116265) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.275302 ± 0.00702854 (W 0.00163651) | 0.543773 ± 0.00386898 (W 0.00425662) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.378618 ± 0.00122282 (W 0.00221896) | 0.510615 ± 0.00194609 (W 0.00461148) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.00406 ± 0.00287364 (W 0.00143742) | 4.38788 ± 0.00549935 (W 0.00721512) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.41912 ± 0.0115698 (W 0.00260255) | 4.11508 ± 0.108233 (W 0.0110891) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.288 ± 0.00359872 (W 0.00775854) | 17.5441 ± 0.139053 (W 0.0135972) | - | 🔵 colmat 4.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.84762 ± 0.02797 (W 0.0099697) | 17.9568 ± 0.680944 (W 0.0666947) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.487305 ± 0.00222654 (W 0.00206786) | 1.83356 ± 0.0315955 (W 0.0230835) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.534313 ± 0.00140268 (W 0.00100701) | 1.19933 ± 0.011892 (W 0.00487643) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 12.1223 ± 0.0095802 (W 0.0191995) | 47.1197 ± 0.0961905 (W 0.182829) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.119 ± 0.0639666 (W 0.044444) | 26.6239 ± 2.73703 (W 2.06443) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 10.0424 ± 0.0217835 (W 0.0225472) | 12.9325 ± 0.158992 (W 0.0133791) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.3985 ± 0.116446 (W 0.0559932) | 38.1887 ± 3.39299 (W 0.345793) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.352189 ± 0.00485163 (W 0.00173774) | 1.0699 ± 0.0014283 (W 0.0017872) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.449906 ± 0.00435429 (W 0.00181) | 1.66381 ± 0.066654 (W 0.00688549) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00424 ± 0.000161298 (W 2.07364e-05) | 0.00603 ± 1e-05 (W 1.47716e-05) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00375 ± 3.21455e-05 (W 4.87852e-05) | 0.00346 ± 8.88819e-05 (W 2.88479e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018949 ± 2.04206e-05 (W 0.000107412) | 0.046219 ± 0.000168049 (W 0.000197596) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018839 ± 0.00025721 (W 9.84393e-05) | 0.02028 ± 0.000292877 (W 5.44637e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044848 ± 0.000144915 (W 9.4118e-05) | 0.079287 ± 0.0125841 (W 0.0755324) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.046099 ± 0.000310817 (W 0.00017992) | 0.050748 ± 7.19745e-05 (W 0.000287606) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.078507 ± 0.000548386 (W 0.000328485) | 0.169815 ± 0.0913448 (W 0.0910985) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.086368 ± 0.000734425 (W 0.000202638) | 0.097867 ± 0.00082282 (W 0.00117763) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.242812 ± 0.00186751 (W 0.00109934) | 0.886602 ± 0.0856182 (W 0.137129) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.288041 ± 0.00194744 (W 0.00129148) | 0.500614 ± 0.0120933 (W 0.0106019) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.756936 ± 0.00302937 (W 0.00143655) | 2.14908 ± 0.0781027 (W 0.157246) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.17809 ± 0.00671235 (W 0.0336053) | 1.89329 ± 0.000857187 (W 0.0115366) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00085 ± 5.7735e-06 (W 1.92354e-05) | 0.0007 ± 1.1547e-05 (W 1.51658e-05) | 0.00065 ± 5.7735e-06 (W 1.51658e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00202 ± 5.7735e-06 (W 3.39116e-05) | 0.001759 ± 1.12694e-05 (W 1.80887e-05) | 0.00167 ± 9.50438e-06 (W 1.64317e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00358 ± 2.51661e-05 (W 3.17836e-05) | 0.0032 ± 1.73205e-05 (W 2.39625e-05) | 0.00312 ± 5.7735e-06 (W 1.60062e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.005359 ± 3.5171e-05 (W 2.77489e-05) | 0.00482 ± 4.16333e-05 (W 3.3826e-05) | 0.00503 ± 1.52753e-05 (W 2.10523e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01359 ± 0.000187172 (W 5.92815e-05) | 0.015539 ± 0.000225167 (W 0.000118955) | 0.01756 ± 0.000201669 (W 7.2016e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.033709 ± 0.000555041 (W 0.00016772) | 0.038479 ± 0.000619435 (W 0.000304536) | 0.064838 ± 0.000222037 (W 0.000221201) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00953 ± 1.78979e-05 (W 3.43118e-05) | 0.00763 ± 4.58258e-05 (W 6.35783e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011979 ± 0.000101425 (W 3.76736e-05) | 0.00836 ± 8.44808e-05 (W 3.64582e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031389 ± 7.54983e-05 (W 0.000137768) | 0.033329 ± 0.000788606 (W 0.000219727) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.041019 ± 0.000172946 (W 0.000289369) | 0.032699 ± 0.000160416 (W 8.52643e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.069018 ± 0.000257164 (W 0.00026383) | 0.080748 ± 0.000322863 (W 0.000541798) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.078968 ± 0.000160459 (W 0.000192123) | 0.080418 ± 0.000424617 (W 0.00146353) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108337 ± 0.000389693 (W 0.000648965) | 0.246743 ± 0.0024232 (W 0.00255824) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.133676 ± 0.000249867 (W 0.000494115) | 0.165235 ± 0.000392726 (W 0.00154821) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.404317 ± 0.00161373 (W 0.00162322) | 2.11469 ± 0.0153595 (W 0.0147029) | - | 🔵 colmat 5.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.501834 ± 0.00166016 (W 0.00175305) | 1.06347 ± 0.086862 (W 0.021273) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.47623 ± 0.000919777 (W 0.00300654) | 7.57551 ± 0.0276761 (W 0.0338207) | - | 🔵 colmat 5.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.24162 ± 0.00605761 (W 0.0119703) | 4.33223 ± 0.0150595 (W 0.0143405) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024669 ± 5.03322e-05 (W 0.000176967) | 0.044919 ± 0.000617455 (W 0.000356347) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.060318 ± 0.000676698 (W 0.000109407) | 0.206134 ± 9.45357e-05 (W 0.00288205) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.176594 ± 0.00106925 (W 0.00147092) | 0.402287 ± 0.00709211 (W 0.00338013) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.275982 ± 0.000790785 (W 0.00106931) | 0.700698 ± 0.00807421 (W 0.00472939) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.883752 ± 0.00736112 (W 0.00518803) | 3.3019 ± 0.0366246 (W 0.0172259) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.54883 ± 0.00902684 (W 0.0112567) | 13.1519 ± 0.0696246 (W 0.0675278) | - | 🔵 colmat 5.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.582721 ± 0.00187649 (W 0.00189358) | 2.47762 ± 0.068525 (W 0.0276985) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 10.3413 ± 0.11208 (W 0.0156647) | 80.39 ± 1.26315 (W 0.699555) | - | 🔵 colmat 7.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.54814 ± 0.173218 (W 0.0112092) | 9.34931 ± 2.01068 (W 0.285576) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.429546 ± 0.00357485 (W 0.00158676) | 0.596261 ± 0.00560278 (W 0.00649191) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.045938 ± 0.000155779 (W 0.000279699) | 0.066258 ± 0.000795676 (W 0.000660212) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024669 ± 0.000176163 (W 7.827e-05) | 0.058909 ± 0.000857792 (W 0.000621319) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.106437 ± 0.000758387 (W 0.000439092) | 0.268661 ± 0.00132827 (W 0.00379063) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.124157 ± 0.000529075 (W 0.00140153) | 0.239422 ± 0.00119941 (W 0.00175937) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.253902 ± 0.000832606 (W 0.00158429) | 0.514383 ± 0.00468544 (W 0.00544495) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.33 ± 0.000662294 (W 0.00393167) | 0.484545 ± 0.00579687 (W 0.00240606) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.400467 ± 0.000863053 (W 0.0018428) | 0.901351 ± 0.00227281 (W 0.00372209) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.539203 ± 0.00188006 (W 0.00244868) | 0.812264 ± 0.00132135 (W 0.00325271) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.24363 ± 0.00260656 (W 0.00419414) | 3.8397 ± 0.0554051 (W 0.0201516) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.91828 ± 0.0104765 (W 0.00352376) | 2.90155 ± 0.261143 (W 0.0200332) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 5.15583 ± 0.0249491 (W 0.00496742) | 16.6575 ± 0.204158 (W 0.106487) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 7.39331 ± 0.0168032 (W 0.00847572) | 12.6303 ± 1.27169 (W 0.0482315) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.768005 ± 0.00313214 (W 0.00430229) | 2.60658 ± 0.022796 (W 0.0332262) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.19153 ± 0.00404064 (W 0.0036186) | 1.37203 ± 0.193887 (W 0.0306918) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 21.0988 ± 0.417233 (W 0.0664955) | 91.4157 ± 0.835102 (W 0.871422) | - | 🔵 colmat 4.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 28.5236 ± 0.27464 (W 0.0873468) | 41.8803 ± 0.362686 (W 3.63729) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 8.13313 ± 0.263282 (W 0.0199304) | 10.2317 ± 2.06649 (W 0.39769) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.39847 ± 0.0547878 (W 0.0307772) | 13.3119 ± 1.05509 (W 1.99732) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.450306 ± 0.00289699 (W 0.00202966) | 0.652889 ± 0.00910924 (W 0.00785233) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.357299 ± 0.000175784 (W 0.00176185) | 0.566382 ± 0.0404529 (W 0.0112284) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049509 ± 0.000207052 (W 7.20784e-05) | 0.107216 ± 0.000451896 (W 0.000317539) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049668 ± 8.7178e-05 (W 9.24462e-05) | 0.107977 ± 0.000243982 (W 0.000189574) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.213964 ± 0.000629357 (W 0.00098729) | 0.433147 ± 0.000819898 (W 0.00119353) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.215083 ± 0.000544181 (W 0.0013284) | 0.435396 ± 0.00148684 (W 0.00323883) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.533693 ± 0.00183928 (W 0.00229258) | 1.01569 ± 0.00373595 (W 0.000978428) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.536243 ± 0.00171035 (W 0.00239241) | 1.01918 ± 0.00191218 (W 0.00729126) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.989769 ± 0.00529135 (W 0.00202688) | 2.0348 ± 0.00211793 (W 0.00422293) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.992489 ± 0.00150779 (W 0.00294707) | 2.02951 ± 0.00314246 (W 0.00328386) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.24202 ± 0.041702 (W 0.0498079) | 11.3617 ± 0.134206 (W 0.00729149) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 4.21906 ± 0.15913 (W 0.0602888) | 11.309 ± 0.0712724 (W 0.0165805) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 20.3405 ± 0.135958 (W 0.0870786) | 35.8436 ± 0.0468528 (W 0.0237267) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 20.2536 ± 0.0442086 (W 0.0774044) | 35.8617 ± 0.0454788 (W 0.0415443) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.903862 ± 0.0028589 (W 0.00178899) | 1.50429 ± 0.00843675 (W 0.00556287) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.908451 ± 0.00308344 (W 0.00234906) | 1.50152 ± 0.00550368 (W 0.00278645) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 23.7883 ± 0.100821 (W 0.0336303) | 40.1243 ± 0.114381 (W 0.132204) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 23.8172 ± 0.0512355 (W 0.0536221) | 40.1192 ± 0.0696724 (W 0.11174) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 15.252 ± 0.0331553 (W 0.0153475) | 31.312 ± 0.13641 (W 0.111471) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 15.2321 ± 0.0196235 (W 0.0356211) | 31.1577 ± 0.0501151 (W 0.0681963) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.852734 ± 0.00114279 (W 0.00199405) | 1.44106 ± 0.00346147 (W 0.00418373) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.849143 ± 0.0037028 (W 0.00281088) | 1.45502 ± 0.010212 (W 0.00319851) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.127186 ± 0.00202253 (W 0.000173983) | 0.155975 ± 0.000724316 (W 0.000994123) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126906 ± 0.000736569 (W 0.000110589) | 0.156565 ± 0.000366652 (W 0.000264707) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.438886 ± 0.00301364 (W 0.00233546) | 0.747286 ± 0.00538808 (W 0.00232924) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.437656 ± 0.00130692 (W 0.00188268) | 0.746897 ± 0.000497213 (W 0.00165512) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.916051 ± 0.00531461 (W 0.00173345) | 1.82424 ± 0.00272499 (W 0.00264045) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.915611 ± 0.00312372 (W 0.000816404) | 1.82451 ± 0.00405201 (W 0.0039669) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.5939 ± 0.00466065 (W 0.00430623) | 2.63097 ± 0.001927 (W 0.00511093) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.6071 ± 0.00606719 (W 0.00441899) | 2.63809 ± 0.00367061 (W 0.00420415) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.05791 ± 0.0289442 (W 0.0216851) | 13.9024 ± 0.0418198 (W 0.0143526) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.08824 ± 0.0158027 (W 0.0555191) | 13.9182 ± 0.0396383 (W 0.0462127) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 28.8302 ± 0.692249 (W 0.260826) | 46.7268 ± 0.423652 (W 0.0844121) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 29.1949 ± 0.806609 (W 0.0936214) | 47.8066 ± 0.642558 (W 0.529254) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.25504 ± 0.00208452 (W 0.00234062) | 2.11449 ± 0.00448921 (W 0.00641986) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.27226 ± 0.000584192 (W 0.00379162) | 2.12375 ± 0.0122507 (W 0.00732071) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 33.5369 ± 0.0775345 (W 0.0411104) | 55.4436 ± 0.362391 (W 0.404525) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 33.7426 ± 0.0100921 (W 0.061422) | 56.4308 ± 0.134935 (W 4.54723) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 25.4869 ± 0.355412 (W 0.0700093) | 47.2375 ± 0.0958675 (W 0.491611) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 25.5748 ± 0.0487182 (W 0.0638007) | 47.7429 ± 0.32594 (W 4.83628) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.21871 ± 0.00218126 (W 0.00278034) | 2.09463 ± 0.00615766 (W 0.0101387) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.22729 ± 0.00231512 (W 0.00322321) | 2.13854 ± 0.0826104 (W 0.00847567) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052388 ± 0.000433332 (W 0.000117632) | 0.093357 ± 0.000389744 (W 0.000135204) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052119 ± 0.000643037 (W 0.000115205) | 0.094187 ± 2e-05 (W 0.00112166) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.166925 ± 0.000299934 (W 0.00119338) | 0.395927 ± 0.00135571 (W 0.00136234) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.168485 ± 0.000225389 (W 0.000970964) | 0.397637 ± 0.000773499 (W 0.00102991) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.33095 ± 0.000416813 (W 0.00123715) | 0.928471 ± 0.00103002 (W 0.00165398) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.33368 ± 0.000150965 (W 0.000770977) | 0.929211 ± 0.000460076 (W 0.00162934) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.555972 ± 0.00159701 (W 0.00287246) | 1.81831 ± 0.00323547 (W 0.00379145) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.560562 ± 0.0034347 (W 0.00179543) | 1.81839 ± 0.000340515 (W 0.0110468) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.92618 ± 0.0053306 (W 0.00256817) | 6.97579 ± 0.0375391 (W 0.00811902) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.94249 ± 0.00228403 (W 0.00307803) | 6.99876 ± 0.027503 (W 0.0134936) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.5224 ± 0.0188549 (W 0.00960812) | 23.4468 ± 0.0891402 (W 0.0603866) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.59753 ± 0.0191728 (W 0.0141874) | 23.7108 ± 0.085477 (W 0.117087) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.411527 ± 0.000244404 (W 0.00121911) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.2087 ± 0.00139348 (W 0.00515638) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.76651 ± 0.0185602 (W 0.00879526) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3319 ± 0.02309 (W 0.0147319) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 44.5058 ± 0.139318 (W 0.058613) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 175.292 ± 0.352378 (W 0.727475) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00949 ± 6.62596e-05 (W 0.000153477) | 0.013919 ± 2.82902e-05 (W 9.78688e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00944 ± 7.50555e-05 (W 5.74125e-05) | 0.013829 ± 4.89932e-05 (W 8.31877e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.023179 ± 0.000112398 (W 0.000198419) | 0.036689 ± 0.000280262 (W 0.000304687) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.022679 ± 0.000255799 (W 0.000274824) | 0.036968 ± 0.00011662 (W 0.000197867) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.048368 ± 0.000489153 (W 0.00071245) | 0.078807 ± 2.08167e-05 (W 0.000454896) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.048538 ± 0.000324146 (W 0.000723089) | 0.079327 ± 0.000915547 (W 0.000319761) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.097387 ± 0.00181797 (W 0.000917943) | 0.126636 ± 0.000712203 (W 0.00184134) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.097857 ± 0.000698238 (W 0.00054055) | 0.127846 ± 0.000580259 (W 0.00115461) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.439836 ± 0.00199293 (W 0.00200645) | 0.526283 ± 0.0285347 (W 0.026435) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.440796 ± 1.01599 (W 0.00155457) | 0.561413 ± 0.0280617 (W 0.0255288) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.77927 ± 0.0108612 (W 0.00560789) | 3.53264 ± 0.0223107 (W 0.41595) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.78149 ± 0.021575 (W 0.00344078) | 3.51842 ± 0.427086 (W 0.470243) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.121956 ± 0.00120379 (W 0.000706258) | 0.169064 ± 0.00466681 (W 0.0133665) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.122986 ± 0.00101046 (W 0.00088851) | 0.191354 ± 0.00849827 (W 0.0121379) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 8.77422 ± 0.0784444 (W 0.0589442) | 9.23414 ± 0.0126681 (W 0.990523) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 8.90805 ± 0.206446 (W 0.230116) | 9.19156 ± 1.2259 (W 0.953545) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00833 ± 7.25282e-05 (W 3.79236e-05) | 0.00649 ± 1.48436e-05 (W 5.1051e-05) | 0.01078 ± 4.30155e-05 (W 3.6813e-05) | 🔴 colmat 1.28× slower than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00961 ± 2.08167e-05 (W 8.81033e-05) | 0.00772 ± 4.58258e-05 (W 8.34038e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029799 ± 0.000109697 (W 0.000334709) | 0.026349 ± 0.000120968 (W 0.000214551) | 0.053218 ± 3.76431e-05 (W 0.000137529) | 🔴 colmat 1.13× slower than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034999 ± 0.000344287 (W 0.000279952) | 0.029719 ± 0.000245153 (W 7.85493e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060388 ± 0.000259679 (W 0.00041112) | 0.068698 ± 0.00049 (W 0.000729021) | 0.134405 ± 0.000120403 (W 0.00136635) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107077 ± 0.000341516 (W 0.000852358) | 0.076128 ± 0.000516266 (W 0.000690455) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.103896 ± 0.000363029 (W 0.000592216) | 0.137836 ± 0.00076327 (W 0.00159134) | 0.287251 ± 0.0010053 (W 0.00124681) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.196134 ± 0.000447996 (W 0.00152392) | 0.148086 ± 0.000301717 (W 0.00167936) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.380179 ± 0.00243503 (W 0.00165909) | 0.692818 ± 0.00211191 (W 0.00956337) | 0.385548 ± 0.00105698 (W 0.00333411) | 🔵 colmat 1.82× faster than `faer` | · |  |
| `lu/n256/b1 [api-inclusive]` | 0.785415 ± 0.00425462 (W 0.00297291) | 0.744477 ± 0.00424895 (W 0.00815039) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.41655 ± 0.00346729 (W 0.00441587) | 2.43694 ± 0.0158994 (W 0.0114935) | 2.12018 ± 0.0107686 (W 0.00412693) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.90371 ± 0.0225118 (W 0.00623235) | 2.63216 ± 0.00773417 (W 0.0222495) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.271181 ± 0.00233934 (W 0.00153195) | 0.350419 ± 0.00115418 (W 0.00211713) | 0.63345 ± 0.0145282 (W 0.00182482) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31052 ± 0.000520513 (W 0.00150416) | 0.388117 ± 0.00131779 (W 0.00206241) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.59746 ± 0.0911359 (W 0.0137583) | 6.41593 ± 0.11959 (W 0.00953457) | 31.26 ± 0.448667 (W 0.0500339) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 6.80× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 5.16368 ± 0.0113604 (W 0.0103296) | 6.99955 ± 0.0226162 (W 0.00867286) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.43164 ± 0.00477184 (W 0.00821089) | 4.31186 ± 0.0292934 (W 0.148127) | 6.56952 ± 0.00450286 (W 0.0110662) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 2.98489 ± 0.00285176 (W 0.00389756) | 4.73806 ± 0.019011 (W 0.238754) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.086068 ± 0.000250067 (W 0.000339603) | 0.124666 ± 0.00111536 (W 0.0027783) | 0.211413 ± 0.000765171 (W 0.000890175) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.119766 ± 0.000541972 (W 0.000469919) | 0.158295 ± 0.000282902 (W 0.00860292) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010339 ± 4.51331e-05 (W 4.34776e-05) | 0.00915 ± 2.62742e-05 (W 2.3776e-05) | 0.014699 ± 9.83379e-05 (W 3.9627e-05) | 🔴 colmat 1.13× slower than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01177 ± 5.1316e-05 (W 4.41056e-05) | 0.01043 ± 1.1547e-05 (W 7.6048e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.067647 ± 0.000760776 (W 0.000370496) | 0.055728 ± 4.95008e-05 (W 0.000276601) | 0.098417 ± 0.000136504 (W 0.000606548) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.075208 ± 5.62168e-05 (W 0.000365362) | 0.059088 ± 0.000161463 (W 0.000285079) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.172445 ± 0.000418534 (W 0.000561693) | 0.173975 ± 0.000825785 (W 0.00121767) | 0.3111 ± 0.000911391 (W 0.000994678) | · | 🔵 colmat 1.80× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.215553 ± 0.00134431 (W 0.00127024) | 0.174304 ± 0.000440508 (W 0.00107848) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.280371 ± 0.000917297 (W 0.00156701) | 0.509675 ± 0.0049522 (W 0.0024724) | 0.808834 ± 0.00483351 (W 0.00306905) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.360868 ± 0.00177754 (W 0.0021208) | 0.490065 ± 0.00177127 (W 0.00263856) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.972139 ± 0.00937977 (W 0.00179077) | 4.04976 ± 0.0239915 (W 0.0081781) | 6.60114 ± 0.0224816 (W 0.0144834) | 🔵 colmat 4.17× faster than `faer` | 🔵 colmat 6.79× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.34513 ± 0.0142135 (W 0.00286536) | 3.84992 ± 0.0197676 (W 0.00816936) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.19707 ± 0.0114951 (W 0.00860137) | 15.7365 ± 0.00982367 (W 0.0216925) | 49.5018 ± 0.0522967 (W 0.0294564) | 🔵 colmat 3.75× faster than `faer` | 🔵 colmat 11.79× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.55192 ± 0.0108549 (W 0.0134598) | 14.7062 ± 0.133801 (W 0.0149165) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.429916 ± 0.00455785 (W 0.00198071) | 1.11925 ± 0.00486936 (W 0.00170057) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.472365 ± 0.00772777 (W 0.00295123) | 1.12085 ± 0.00404978 (W 0.00160903) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0642 ± 0.0454115 (W 0.0148873) | 13.3787 ± 0.106462 (W 0.0323107) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.3884 ± 0.0260631 (W 0.0159689) | 13.8677 ± 0.236229 (W 0.0251652) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 11.2918 ± 0.054857 (W 0.0159601) | 32.5688 ± 0.0656427 (W 0.0464194) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.6789 ± 0.122362 (W 0.0501456) | 30.8951 ± 0.0654574 (W 0.175408) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.368708 ± 0.00160551 (W 0.00199397) | 1.61429 ± 0.0168596 (W 0.00903604) | - | 🔵 colmat 4.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.381788 ± 0.0127841 (W 0.00183121) | 1.48918 ± 0.0676185 (W 0.00966047) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00302 ± 4.93288e-05 (W 9.06642e-06) | 0.00301 ± 0.00011547 (W 2.07364e-05) | 0.004599 ± 3.80832e-05 (W 3.96384e-05) | · | 🔵 colmat 1.52× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.003789 ± 6.28517e-05 (W 3.81471e-05) | 0.00349 ± 2.3094e-05 (W 2.97355e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01575 ± 0.000127594 (W 0.00012548) | 0.018429 ± 7.10422e-05 (W 0.000808323) | 0.02724 ± 0.000241758 (W 0.000143701) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01865 ± 0.000120001 (W 9.49226e-05) | 0.02016 ± 1.09697e-05 (W 5.15878e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039419 ± 8.3865e-05 (W 0.000123362) | 0.045888 ± 0.000183195 (W 0.000116466) | 0.078948 ± 8.6122e-05 (W 0.000649809) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.045328 ± 0.00028085 (W 9.72075e-05) | 0.050408 ± 8.73689e-05 (W 0.000266841) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.068528 ± 0.000275379 (W 0.00143382) | 0.083077 ± 0.000597015 (W 0.000513141) | 0.263642 ± 0.000910988 (W 0.00281271) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 3.85× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.078067 ± 0.000382126 (W 0.000167617) | 0.089447 ± 0.000236792 (W 0.00108196) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.219003 ± 0.00147641 (W 0.00120729) | 0.363879 ± 0.00550975 (W 0.0116127) | 0.273432 ± 0.000971127 (W 0.00331078) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.254342 ± 0.00134515 (W 0.00182731) | 0.402327 ± 0.00617845 (W 0.0106445) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.737557 ± 0.00501268 (W 0.00222097) | 1.07122 ± 0.00733093 (W 0.0150464) | 1.15975 ± 0.00756557 (W 0.0103856) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 1.0072 ± 0.0138581 (W 0.0144723) | 1.16985 ± 0.00819565 (W 0.0281747) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0009 ± 1.73205e-05 (W 1.87083e-05) | 0.00085 ± 1.52753e-05 (W 1.78885e-05) | 0.00064 ± 0 (W 2.23607e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.65 of the difference) | 🔴 colmat 1.41× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002199 ± 2.09841e-05 (W 2.34521e-05) | 0.00216 ± 1e-05 (W 8.94427e-06) | 0.00165 ± 0 (W 3.28055e-05) | · | 🔴 colmat 1.33× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00348 ± 2e-05 (W 1.64317e-05) | 0.00356 ± 2.51661e-05 (W 1.67332e-05) | 0.00313 ± 5.19615e-06 (W 1.12339e-05) | · | 🔴 colmat 1.11× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00526 ± 2.04206e-05 (W 3.28512e-05) | 0.00545 ± 2e-05 (W 2.50839e-05) | 0.005079 ± 9.50438e-06 (W 2.07894e-05) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.014189 ± 7.68136e-05 (W 0.000331355) | 0.01671 ± 0.000111505 (W 7.4137e-05) | 0.0177 ± 4.17971e-05 (W 4.30964e-05) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.043908 ± 0.000669806 (W 0.00181121) | 0.043729 ± 0.000890112 (W 0.000233011) | 0.066718 ± 7.02377e-05 (W 0.000264064) | · | 🔵 colmat 1.52× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00895 ± 3.55949e-05 (W 4.06731e-05) | 0.007089 ± 5.05008e-05 (W 2.99199e-05) | 0.010799 ± 7.81025e-05 (W 5.38451e-05) | 🔴 colmat 1.26× slower than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0105 ± 0.000130908 (W 8.66331e-05) | 0.00837 ± 5.08953e-05 (W 5.18768e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030839 ± 8.88819e-05 (W 0.000134052) | 0.027639 ± 0.000125367 (W 8.04313e-05) | 0.051508 ± 6.61589e-05 (W 0.000137925) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.035759 ± 0.000172434 (W 0.00042554) | 0.031419 ± 0.000197569 (W 0.000100648) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.061658 ± 0.000480867 (W 0.000301529) | 0.072798 ± 0.000708936 (W 0.000298359) | 0.129695 ± 0.000133043 (W 0.000791255) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.068427 ± 0.000292723 (W 0.000302771) | 0.078828 ± 0.000265016 (W 0.00126982) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.103507 ± 0.000499433 (W 0.000408221) | 0.131405 ± 0.0009745 (W 0.00108394) | 0.277172 ± 0.00120268 (W 0.00131062) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.193484 ± 0.000960226 (W 0.00155273) | 0.142975 ± 0.00038515 (W 0.00151428) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.361639 ± 0.00234011 (W 0.00126883) | 0.60872 ± 0.00797736 (W 0.00894974) | 0.361748 ± 0.00191109 (W 0.00174975) | 🔵 colmat 1.68× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.775376 ± 0.00394748 (W 0.00398204) | 0.65537 ± 0.000809912 (W 0.00814604) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.38162 ± 0.00220807 (W 0.00264003) | 2.28731 ± 0.0143261 (W 0.0118978) | 1.97049 ± 0.00247379 (W 0.00282582) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 2.86981 ± 0.0195084 (W 0.00327065) | 2.49174 ± 0.00529692 (W 0.0164816) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00998 ± 3.45977e-05 (W 2.91067e-05) | 0.036239 ± 0.000101489 (W 0.000595272) | 0.017039 ± 0.000140475 (W 4.64252e-05) | 🔵 colmat 3.63× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052479 ± 0.000730137 (W 6.61302e-05) | 0.160155 ± 0.000622334 (W 0.00172425) | 0.099817 ± 0.000330243 (W 8.11924e-05) | 🔵 colmat 3.05× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.165825 ± 0.000736431 (W 0.00101675) | 0.31677 ± 0.00511277 (W 0.00150008) | 0.30967 ± 0.00158699 (W 0.00107284) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.256302 ± 0.00223384 (W 0.00100992) | 0.472715 ± 0.00157839 (W 0.00387064) | 0.192434 ± 0.000960902 (W 0.00102729) | 🔵 colmat 1.84× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.827454 ± 0.00315367 (W 0.00137583) | 1.59346 ± 0.00421557 (W 0.00577041) | 0.920661 ± 0.0022466 (W 0.00200519) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 2.489 ± 0.00651115 (W 0.00811885) | 5.16822 ± 0.0195044 (W 0.0373752) | 3.54825 ± 0.00385959 (W 0.00640405) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.535443 ± 0.00129574 (W 0.00264932) | 0.94271 ± 0.00283895 (W 0.00291461) | 0.479345 ± 0.00131804 (W 0.00162829) | 🔵 colmat 1.76× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 9.05412 ± 0.0103639 (W 0.0150919) | 19.0611 ± 0.0818214 (W 0.142751) | 10.5769 ± 0.0687306 (W 0.0552515) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.37254 ± 0.0240441 (W 0.01307) | 7.2358 ± 0.030012 (W 0.209166) | 11.8749 ± 0.00755473 (W 0.0161379) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.223753 ± 0.000588246 (W 0.000918711) | 0.373758 ± 0.00527469 (W 0.0103784) | 0.427767 ± 0.00120835 (W 0.000997709) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021269 ± 0.000127163 (W 4.26181e-05) | 0.057168 ± 0.000885381 (W 0.00074522) | 0.034579 ± 0.000166533 (W 4.81664e-05) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.02343 ± 0.000624244 (W 4.07456e-05) | 0.059748 ± 0.000797038 (W 0.000434894) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.094367 ± 0.000268887 (W 0.000220159) | 0.214673 ± 0.00413162 (W 0.000935682) | 0.154515 ± 0.000266333 (W 0.00101994) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.120286 ± 0.000624836 (W 0.00288034) | 0.237263 ± 0.00340663 (W 0.00197936) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.234243 ± 0.000899904 (W 0.00225296) | 0.416537 ± 0.0118417 (W 0.00218382) | 0.413187 ± 0.000582866 (W 0.00125753) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.31917 ± 0.00187703 (W 0.00103688) | 0.489175 ± 0.00480452 (W 0.00192791) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.367449 ± 0.000704739 (W 0.00173434) | 0.63848 ± 0.00422104 (W 0.00197678) | 0.372588 ± 0.00023238 (W 0.00175721) | 🔵 colmat 1.74× faster than `faer` | · |  |
| `qr/n128/b1 [api-inclusive]` | 0.520344 ± 0.000888426 (W 0.00248087) | 0.781195 ± 0.00503889 (W 0.00413501) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.16597 ± 0.000221353 (W 0.00218094) | 2.17765 ± 0.00858477 (W 0.00416172) | 1.94222 ± 0.00398286 (W 0.00295379) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.8346 ± 0.00478645 (W 0.004637) | 2.28015 ± 0.089215 (W 0.152959) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.59372 ± 0.0058606 (W 0.00593579) | 8.25405 ± 0.0479927 (W 0.0587498) | 9.19238 ± 0.0140897 (W 0.0200528) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 7.09612 ± 0.0191144 (W 0.00989614) | 10.1258 ± 1.16386 (W 0.247697) | - | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.686668 ± 0.00951562 (W 0.0027712) | 1.2101 ± 0.0296871 (W 0.0145618) | 1.30088 ± 0.011091 (W 0.00475559) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.11684 ± 0.00534985 (W 0.00214648) | 1.2946 ± 0.0257634 (W 0.0360287) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.4269 ± 0.120813 (W 0.0144216) | 31.1245 ± 0.105566 (W 0.270685) | 27.7959 ± 0.0799542 (W 0.0824397) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 25.4836 ± 0.187834 (W 0.107714) | 34.5721 ± 3.67082 (W 3.72672) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.75257 ± 0.00460543 (W 0.0127783) | 7.70679 ± 0.199656 (W 0.178989) | 12.6977 ± 0.00989201 (W 0.0131508) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 6.23493 ± 0.00998887 (W 0.0127234) | 8.539 ± 0.278902 (W 2.10007) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.249102 ± 0.00227095 (W 0.00100281) | 0.409957 ± 0.00604392 (W 0.00585533) | 0.481415 ± 0.000927811 (W 0.00129409) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.289141 ± 0.000713466 (W 0.00173597) | 0.472875 ± 0.0075793 (W 0.00616602) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049979 ± 0.000170354 (W 4.40375e-05) | 0.105727 ± 0.000347035 (W 0.000748676) | 0.063248 ± 0.000689662 (W 8.14248e-05) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050239 ± 0.000115902 (W 0.000935613) | 0.106246 ± 0.000413562 (W 0.000113461) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.212604 ± 0.00106032 (W 0.0010319) | 0.416767 ± 0.00174512 (W 0.0013325) | 0.30413 ± 0.00278665 (W 0.00117336) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.213513 ± 0.000950216 (W 0.00120765) | 0.417587 ± 0.00114183 (W 0.000937203) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.536522 ± 0.00233298 (W 0.0017665) | 0.997808 ± 0.00218883 (W 0.000476381) | 0.858193 ± 0.00298084 (W 0.000982125) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.538133 ± 0.00342288 (W 0.00123522) | 1.00032 ± 0.00282507 (W 0.000658823) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.978159 ± 0.00353707 (W 0.00279665) | 2.00746 ± 0.00294493 (W 0.00448232) | 1.20703 ± 0.00605772 (W 0.00364967) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.98 ± 0.00129975 (W 0.00305778) | 2.00616 ± 0.019808 (W 0.00746717) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.96171 ± 0.00821132 (W 0.0150642) | 10.8925 ± 0.0898321 (W 0.0217682) | 6.54431 ± 0.0191123 (W 0.0179183) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.99361 ± 0.0169612 (W 0.0259397) | 11.0902 ± 0.0347189 (W 0.0089733) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 17.1227 ± 0.0573836 (W 0.0713712) | 34.0868 ± 0.0127529 (W 0.0600149) | 30.3038 ± 0.0129551 (W 0.0368394) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 17.026 ± 0.154779 (W 0.0445051) | 34.0286 ± 0.0431825 (W 0.0242792) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.858193 ± 0.00178084 (W 0.00174385) | 1.45643 ± 0.00438395 (W 0.00542378) | 1.42018 ± 0.00279898 (W 0.00497677) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.859763 ± 0.00312408 (W 0.00232603) | 1.4528 ± 0.00474621 (W 0.00472987) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 15.1252 ± 0.0251487 (W 0.0264794) | 31.2231 ± 0.0191063 (W 0.121827) | 19.3217 ± 0.230434 (W 0.0618679) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 15.2008 ± 0.00772816 (W 0.0315726) | 31.3249 ± 0.186949 (W 0.0768271) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 23.8646 ± 0.0644895 (W 0.0539216) | 40.1829 ± 0.00838436 (W 0.125012) | 44.0706 ± 1.72646 (W 0.697578) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 23.7799 ± 0.0688266 (W 0.0712154) | 40.1734 ± 0.0824085 (W 0.156777) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.916781 ± 0.00431618 (W 0.00241795) | 1.4954 ± 0.010995 (W 0.00295689) | 2.08905 ± 0.0247645 (W 0.011647) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.911851 ± 0.00259504 (W 0.00220292) | 1.50144 ± 0.0234487 (W 0.0048225) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.125556 ± 0.00155796 (W 0.00020647) | 0.154735 ± 9.71253e-05 (W 0.00117016) | 0.171024 ± 0.000462699 (W 0.000917887) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.125116 ± 0.000570877 (W 0.00023776) | 0.154495 ± 0.00121503 (W 0.000292741) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.431006 ± 0.001763 (W 0.00149444) | 0.765436 ± 0.000441173 (W 0.00119461) | 0.62987 ± 0.00106006 (W 0.0022386) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.434756 ± 0.000783071 (W 0.00151721) | 0.766115 ± 0.00253904 (W 0.0018755) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.909731 ± 0.00307439 (W 0.00420384) | 1.79653 ± 0.00067337 (W 0.00582968) | 1.49901 ± 0.00497452 (W 0.00425606) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.918071 ± 0.00110594 (W 0.00257434) | 1.79737 ± 0.0109708 (W 0.00415983) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.5739 ± 0.00555161 (W 0.00284707) | 2.62734 ± 0.00293794 (W 0.00523616) | 2.3033 ± 0.00889661 (W 0.00592829) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.58261 ± 0.00293171 (W 0.00304564) | 2.63214 ± 0.00486219 (W 0.00759654) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 5.84594 ± 0.0137901 (W 0.0123651) | 13.5829 ± 0.00145972 (W 0.0193429) | 11.413 ± 0.167295 (W 0.0173039) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 5.86418 ± 0.0327875 (W 0.0359714) | 13.6012 ± 0.0357946 (W 0.0328177) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 25.8905 ± 0.114392 (W 0.081957) | 45.2195 ± 0.282874 (W 0.147879) | 60.635 ± 0.157129 (W 0.251955) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 25.9501 ± 0.0814168 (W 0.0715728) | 45.3937 ± 0.403059 (W 0.399371) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.19262 ± 0.00388738 (W 0.00337912) | 2.06587 ± 0.0121227 (W 0.00771856) | 2.74631 ± 0.00265172 (W 0.00792097) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.20454 ± 0.00148167 (W 0.0018352) | 2.08684 ± 0.0115639 (W 0.00601276) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 25.1874 ± 0.0410142 (W 0.125081) | 46.7606 ± 0.177576 (W 0.195841) | 44.7433 ± 0.139077 (W 0.0833301) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 25.3297 ± 0.0398368 (W 0.0779684) | 47.153 ± 0.184217 (W 0.297338) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 33.9241 ± 0.260839 (W 0.0385355) | 55.6447 ± 0.333439 (W 0.386153) | 79.2425 ± 1.66186 (W 0.532125) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 34.0472 ± 0.168128 (W 0.0858241) | 56.3603 ± 0.169148 (W 0.465334) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.27131 ± 0.00254367 (W 0.00328612) | 2.16247 ± 0.00664586 (W 0.0105755) | 4.04243 ± 0.0371326 (W 0.0121071) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.28375 ± 0.00403612 (W 0.0027197) | 2.18087 ± 0.00909113 (W 0.205073) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052349 ± 0.000462256 (W 0.000136676) | 0.093667 ± 0.00028 (W 0.000593355) | 0.098917 ± 0.000406735 (W 0.000228509) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.052248 ± 0.000403774 (W 0.00027006) | 0.094117 ± 0.000467155 (W 0.00126561) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.166675 ± 0.000694651 (W 0.000284936) | 0.395198 ± 0.000349615 (W 0.00136652) | 0.332089 ± 0.000659523 (W 0.00165509) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.167665 ± 0.000489932 (W 0.000480864) | 0.398038 ± 0.00132296 (W 0.00153055) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.33005 ± 0.000821056 (W 0.00198293) | 0.92756 ± 0.000537578 (W 0.00198647) | 0.6481 ± 0.00103928 (W 0.00172357) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.332399 ± 0.000856575 (W 0.00127649) | 0.93248 ± 0.00125694 (W 0.00336565) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.547093 ± 0.00466991 (W 0.00222276) | 1.80939 ± 0.00348328 (W 0.00318395) | 1.04952 ± 0.00399167 (W 0.00273514) | 🔵 colmat 3.31× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.552093 ± 0.00422177 (W 0.00177659) | 1.81014 ± 0.00201437 (W 0.00482008) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.88704 ± 0.0028305 (W 0.0040204) | 6.89532 ± 0.0117717 (W 0.0154229) | 4.86249 ± 0.0135055 (W 0.0101326) | 🔵 colmat 3.65× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.90752 ± 0.00403203 (W 0.00378401) | 6.91218 ± 0.025907 (W 0.00834926) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.37231 ± 0.021798 (W 0.0234249) | 22.7828 ± 0.0684668 (W 0.0442616) | 21.6203 ± 0.0228933 (W 0.0455708) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 2.58× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 8.45883 ± 0.0144347 (W 0.0104234) | 22.8833 ± 0.127734 (W 0.0938139) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.410987 ± 0.00190694 (W 0.00150183) | - | 0.63016 ± 0.00146846 (W 0.000895444) | - | 🔵 colmat 1.53× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.18853 ± 0.00737028 (W 0.00358423) | - | 3.50396 ± 0.0219825 (W 0.00766037) | - | 🔵 colmat 1.60× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.91422 ± 0.0216172 (W 0.00419038) | - | 8.72891 ± 0.0172637 (W 0.0131053) | - | 🔵 colmat 1.48× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.3072 ± 0.0131901 (W 0.0147148) | - | 16.7298 ± 0.0160496 (W 0.0168669) | - | 🔵 colmat 1.62× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 43.5718 ± 0.217196 (W 0.0533106) | - | 62.1416 ± 0.45301 (W 0.0479195) | - | 🔵 colmat 1.43× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 170.145 ± 0.463534 (W 0.291296) | - | 397.637 ± 1.31919 (W 0.34527) | - | 🔵 colmat 2.34× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00932 ± 7.5831e-05 (W 0.000142468) | 0.013799 ± 4.7085e-05 (W 6.36734e-05) | 0.012759 ± 0.000542522 (W 0.000408675) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00942 ± 8.98907e-05 (W 4.22871e-05) | 0.013799 ± 2.62742e-05 (W 5.05401e-05) | 0.021339 ± 2.6839e-05 (W 3.77929e-05) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.023039 ± 0.000122882 (W 0.000149861) | 0.036919 ± 0.000144684 (W 0.000235502) | 0.079487 ± 0.000884918 (W 0.0021144) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 3.45× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.023109 ± 4.12351e-05 (W 0.000167575) | 0.036969 ± 0.000121655 (W 0.000275767) | 0.053109 ± 4.89932e-05 (W 0.00028105) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.046508 ± 0.000251277 (W 0.000344137) | 0.077908 ± 0.000231884 (W 0.000618917) | 0.086658 ± 0.000215987 (W 0.000862668) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.046968 ± 0.00048356 (W 0.000278906) | 0.077717 ± 0.000166233 (W 0.000449244) | 0.097606 ± 0.000139177 (W 0.000993942) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.097937 ± 0.00049689 (W 0.000892637) | 0.123716 ± 0.000339755 (W 0.001261) | 0.350899 ± 0.000774855 (W 0.0015393) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.097447 ± 0.00056003 (W 0.000382714) | 0.124467 ± 0.000555176 (W 0.00137867) | 0.176335 ± 0.000886217 (W 0.00106525) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.434576 ± 0.00440821 (W 0.00183457) | 0.563342 ± 0.0293481 (W 0.0287287) | 2.60721 ± 0.0662969 (W 0.00907767) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 6.00× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.429466 ± 0.000537457 (W 0.00312386) | 0.525143 ± 0.0241565 (W 0.0286105) | 0.98056 ± 0.0020787 (W 0.00470837) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.80327 ± 0.012965 (W 0.0104261) | 3.71829 ± 0.126841 (W 0.433775) | 13.8681 ± 0.288097 (W 0.0294438) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 4.95× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.79299 ± 0.0176166 (W 0.0182598) | 2.79677 ± 0.546567 (W 0.500512) | 5.45953 ± 0.0100932 (W 0.0122833) | · | 🔵 colmat 1.95× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.126346 ± 0.000990774 (W 0.000867831) | 0.200083 ± 0.0131001 (W 0.0154468) | 0.381628 ± 0.00114657 (W 0.00284241) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.127126 ± 2.88675e-05 (W 0.00198184) | 0.208604 ± 0.00576737 (W 0.0106535) | 0.779815 ± 0.00326246 (W 0.00253895) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 6.13× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 7.63044 ± 0.0173224 (W 0.0445491) | 10.6365 ± 0.0607525 (W 0.924243) | 18.7682 ± 0.212829 (W 0.152002) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 7.59778 ± 0.0120081 (W 0.0512263) | 10.71 ± 0.0536489 (W 0.983003) | 17.277 ± 0.141496 (W 0.0221718) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0042 ± 3.51188e-05 (W 3.03183e-05) | 0.00509 ± 1.52753e-05 (W 1.93184e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00553 ± 5.85947e-05 (W 8.74643e-05) | 0.00466 ± 3.78594e-05 (W 4.76445e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01314 ± 3.99625e-05 (W 2.96867e-05) | 0.023869 ± 0.000253837 (W 0.000449266) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.0174 ± 0.000131341 (W 0.00015248) | 0.01745 ± 0.000167661 (W 0.000131793) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.029919 ± 0.000195192 (W 0.000199549) | 0.059239 ± 7.78481e-05 (W 0.00056044) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036619 ± 0.00020664 (W 0.000145114) | 0.041099 ± 0.000262127 (W 0.000345442) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.047769 ± 0.000346411 (W 0.000239863) | 0.113336 ± 0.00198598 (W 0.00131507) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.064718 ± 0.00068486 (W 0.000483084) | 0.074328 ± 0.000541212 (W 0.000628801) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.149365 ± 0.000291433 (W 0.000805645) | 0.976738 ± 0.0139234 (W 0.0124751) | - | 🔵 colmat 6.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.288161 ± 0.00096692 (W 0.00121498) | 0.372878 ± 0.00189234 (W 0.00737503) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.555083 ± 0.00403998 (W 0.00351824) | 4.93705 ± 0.0348423 (W 0.074778) | - | 🔵 colmat 8.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.13278 ± 0.00731495 (W 0.00272448) | 2.11753 ± 0.104894 (W 0.0762061) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.130256 ± 0.000402782 (W 0.00106314) | 0.548863 ± 0.00164652 (W 0.00300274) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160145 ± 0.000115036 (W 0.000463864) | 0.200364 ± 0.000200367 (W 0.00444682) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.5349 ± 0.0022431 (W 0.0099634) | 15.8697 ± 0.171175 (W 0.021422) | - | 🔵 colmat 10.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.56608 ± 0.00326737 (W 0.0666698) | 4.75147 ± 0.0103998 (W 0.0183004) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.679448 ± 0.0216232 (W 0.00654559) | 13.1868 ± 2.23732 (W 0.120497) | - | 🔵 colmat 19.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.91478 ± 0.0107288 (W 0.0857464) | 8.16791 ± 7.47765 (W 0.0548678) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.044038 ± 0.000356259 (W 0.000458825) | 0.62595 ± 0.00651352 (W 0.103563) | - | 🔵 colmat 14.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.110686 ± 0.0003995 (W 0.000567528) | 0.208094 ± 0.000851489 (W 0.00410622) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006889 ± 0.000104403 (W 1.79221e-05) | 0.00551 ± 0.000135277 (W 3.20967e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0085 ± 2.47049e-05 (W 3.21745e-05) | 0.00672 ± 9e-05 (W 4.7172e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025849 ± 0.000290918 (W 3.60555e-05) | 0.023219 ± 0.00020502 (W 3.22211e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.02979 ± 0.000220727 (W 0.000126136) | 0.025989 ± 0.000126623 (W 7.20847e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062608 ± 0.000595175 (W 0.000450589) | 0.056508 ± 0.000920018 (W 3.56959e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071248 ± 0.000353883 (W 0.000251474) | 0.061338 ± 0.000141774 (W 0.000191351) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134596 ± 0.000559494 (W 0.000183135) | 0.123376 ± 0.00109995 (W 0.000582967) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.159735 ± 0.00186618 (W 0.00065846) | 0.135166 ± 0.00120187 (W 0.000862044) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.577931 ± 0.00612941 (W 0.00245776) | 0.888232 ± 0.00838454 (W 0.00881344) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.687498 ± 0.00476617 (W 0.00194654) | 0.840733 ± 0.00639167 (W 0.00555369) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.98587 ± 0.00742294 (W 0.00735504) | 6.60738 ± 0.00922208 (W 0.00961675) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.43772 ± 0.010213 (W 0.00601499) | 6.07463 ± 0.0487375 (W 0.0115764) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.253572 ± 0.00165367 (W 0.00154708) | 0.608281 ± 0.00800894 (W 0.00223565) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.284851 ± 0.00115621 (W 0.00766014) | 0.341219 ± 0.00296292 (W 0.00845128) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.83552 ± 0.014229 (W 0.0239076) | 16.7863 ± 0.0497513 (W 0.0361681) | - | 🔵 colmat 4.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.63874 ± 0.031436 (W 0.056006) | 6.86659 ± 0.021097 (W 0.041352) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 2.99398 ± 0.0104908 (W 0.0159739) | 4.77082 ± 0.0462106 (W 0.00962815) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.16872 ± 0.0587603 (W 0.329992) | 15.4206 ± 1.41905 (W 0.0285395) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.183245 ± 0.000944267 (W 0.00125285) | 0.3046 ± 0.00119185 (W 0.0021599) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.368939 ± 0.00570879 (W 0.0026275) | 0.705827 ± 0.00282642 (W 0.00285748) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0022 ± 2.64575e-05 (W 2.03027e-05) | 0.0026 ± 4.6188e-05 (W 1.64317e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00181 ± 3.05505e-05 (W 4.219e-05) | 0.00174 ± 1.52753e-05 (W 3.04171e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00934 ± 5.56507e-05 (W 2.40666e-05) | 0.019119 ± 0.00012741 (W 0.000117018) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00688 ± 6.37992e-05 (W 4.93579e-05) | 0.00676 ± 2.0502e-05 (W 2.78604e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017169 ± 0.000938723 (W 0.000113377) | 0.030909 ± 0.000246374 (W 0.0282026) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.0136 ± 0.000109637 (W 9.58556e-05) | 0.01771 ± 4.78226e-05 (W 0.000319624) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029479 ± 8.32666e-05 (W 0.000144845) | 0.058508 ± 0.000405771 (W 0.00196572) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.024199 ± 0.000943098 (W 0.000150749) | 0.031299 ± 0.000255147 (W 0.000202855) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.090777 ± 0.000641275 (W 0.000262648) | 0.276751 ± 0.0344528 (W 0.049626) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.106326 ± 0.000196554 (W 0.00123852) | 0.182165 ± 0.00317666 (W 0.00716721) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.32303 ± 0.00167739 (W 0.00243685) | 0.900991 ± 0.011494 (W 0.0341711) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.356309 ± 0.00193195 (W 0.00180183) | 0.772266 ± 0.0065918 (W 0.0312225) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00054 ± 1e-05 (W 2.04939e-05) | 0.00047 ± 1e-05 (W 1.30384e-05) | 0.00031 ± 0 (W 2.16795e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00109 ± 5.7735e-06 (W 2.12132e-05) | 0.00098 ± 1.52753e-05 (W 1.92354e-05) | 0.0006 ± 0 (W 1.64317e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.82× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00177 ± 2.64575e-05 (W 1.95755e-05) | 0.00166 ± 3.51188e-05 (W 1.30384e-05) | 0.00094 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.64 of the difference) | 🔴 colmat 1.88× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00241 ± 2.08167e-05 (W 2.30217e-05) | 0.00225 ± 9.50438e-06 (W 1.41421e-05) | 0.00132 ± 0 (W 1.73205e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.83× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00633 ± 6.65833e-05 (W 4.19786e-05) | 0.00593 ± 8.83195e-05 (W 4.16437e-05) | 0.00339 ± 7.51465e-05 (W 1.30384e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.014919 ± 0.000115036 (W 9.09907e-05) | 0.0136 ± 3.01164e-05 (W 0.000158982) | 0.0106 ± 0.000257747 (W 6.0977e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.41× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00491 ± 5.03322e-05 (W 2.09332e-05) | 0.00558 ± 0.000170392 (W 2.77705e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00661 ± 4.63717e-05 (W 3.05156e-05) | 0.00537 ± 2.60832e-05 (W 2.73861e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01304 ± 0.000136346 (W 8.11991e-05) | 0.024 ± 0.000436578 (W 0.000180461) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018469 ± 0.000215361 (W 4.74162e-05) | 0.018 ± 0.0002405 (W 0.000195262) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.027369 ± 0.000282135 (W 9.44458e-05) | 0.055938 ± 0.000337254 (W 0.000294765) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037869 ± 0.00020664 (W 0.000169051) | 0.039359 ± 0.000148763 (W 0.000304654) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041729 ± 0.000544353 (W 0.000262327) | 0.106056 ± 0.000406198 (W 0.000535789) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062078 ± 0.000301164 (W 0.000400749) | 0.072978 ± 0.000388887 (W 0.000456196) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.152035 ± 5.2915e-05 (W 0.000958791) | 0.690498 ± 0.00987514 (W 0.00874281) | - | 🔵 colmat 4.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.210953 ± 0.000910493 (W 0.0013631) | 0.365248 ± 0.00137981 (W 0.00511048) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.533943 ± 0.00276339 (W 0.00277206) | 3.91958 ± 0.0961256 (W 0.0691876) | - | 🔵 colmat 7.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.777255 ± 0.00469809 (W 0.00411936) | 1.92744 ± 0.0740074 (W 0.0642379) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01243 ± 0.00015019 (W 8.07546e-05) | 0.031429 ± 0.00047543 (W 0.000646398) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.024269 ± 0.000299388 (W 0.000192458) | 0.160345 ± 0.00242087 (W 0.00173393) | - | 🔵 colmat 6.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.048738 ± 0.000535472 (W 0.000265061) | 0.31683 ± 0.0034554 (W 0.00325107) | - | 🔵 colmat 6.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.087467 ± 0.000250121 (W 0.000411432) | 0.509874 ± 0.00491009 (W 0.00346143) | - | 🔵 colmat 5.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.354719 ± 0.00107588 (W 0.00199591) | 1.73405 ± 0.0140088 (W 0.0164218) | - | 🔵 colmat 4.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.0263 ± 0.0032534 (W 0.00212531) | 8.02494 ± 0.102175 (W 0.0506109) | - | 🔵 colmat 7.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.279411 ± 0.000820086 (W 0.00128328) | 1.46552 ± 0.0199785 (W 0.0244478) | - | 🔵 colmat 5.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.14026 ± 0.00740162 (W 0.00805215) | 33.3346 ± 0.0971787 (W 0.0863252) | - | 🔵 colmat 10.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.22235 ± 0.0447558 (W 0.0100564) | 4.22453 ± 0.045798 (W 0.049067) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.360049 ± 0.00390515 (W 0.00350267) | 0.465985 ± 0.0023084 (W 0.00539087) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01939 ± 0.000104532 (W 6.92264e-05) | 0.037578 ± 0.000874906 (W 0.000522464) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013779 ± 0.000327159 (W 7.80916e-05) | 0.033589 ± 0.000974902 (W 0.000465102) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.046909 ± 0.00150284 (W 0.000705365) | 0.184185 ± 0.0044349 (W 0.00345546) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.047029 ± 0.0002255 (W 0.000209092) | 0.148485 ± 0.00140664 (W 0.00160869) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.098127 ± 0.000947699 (W 0.000784634) | 0.380128 ± 0.00709818 (W 0.00323915) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.099397 ± 0.000848169 (W 0.000471012) | 0.30091 ± 0.00104975 (W 0.00365205) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.178824 ± 0.00139481 (W 0.00249529) | 0.643759 ± 0.00321676 (W 0.00590662) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.187394 ± 0.000756241 (W 0.00159124) | 0.506124 ± 0.00356195 (W 0.00470111) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.464196 ± 0.00136528 (W 0.00209857) | 1.96649 ± 0.0184445 (W 0.0180098) | - | 🔵 colmat 4.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.639829 ± 0.0017388 (W 0.00187718) | 1.30815 ± 0.0239431 (W 0.00966398) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.47327 ± 0.00544363 (W 0.00455558) | 8.75229 ± 0.116571 (W 0.0401999) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.25752 ± 0.00663731 (W 0.00428106) | 4.48569 ± 0.139514 (W 0.0136124) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.417877 ± 0.00407069 (W 0.00708089) | 1.54454 ± 0.0210902 (W 0.01536) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.444646 ± 0.00078187 (W 0.00260279) | 0.660879 ± 0.0205546 (W 0.0151186) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 5.82754 ± 0.0095109 (W 0.0171472) | 35.3261 ± 0.179341 (W 0.166116) | - | 🔵 colmat 6.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 6.98947 ± 0.00183312 (W 0.0102558) | 12.3318 ± 0.226402 (W 0.271497) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.34948 ± 0.652338 (W 0.0107826) | 4.47455 ± 0.0393012 (W 0.0532231) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 3.69344 ± 0.108878 (W 0.0598597) | 7.9583 ± 4.00773 (W 0.0527295) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.370128 ± 0.00114945 (W 0.00310692) | 0.496645 ± 0.00372101 (W 0.00268103) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.214714 ± 0.00156065 (W 0.00399523) | 0.359709 ± 0.00241637 (W 0.00263914) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032539 ± 8.3865e-05 (W 0.000140961) | 0.073298 ± 0.00021362 (W 7.50413e-05) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032919 ± 0.00032909 (W 0.000156205) | 0.073478 ± 0.000205264 (W 0.000797454) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.114887 ± 0.000508832 (W 0.000244316) | 0.263891 ± 0.0013127 (W 0.00121313) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115327 ± 0.000451387 (W 0.000297834) | 0.265792 ± 0.00114527 (W 0.000994224) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.256772 ± 0.000434856 (W 0.00140886) | 0.585751 ± 0.000808956 (W 0.00174297) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.257371 ± 0.000709852 (W 0.000579069) | 0.587561 ± 0.000801644 (W 0.00152956) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.476285 ± 0.000371663 (W 0.00107647) | 0.952509 ± 0.00189798 (W 0.00167798) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.475925 ± 0.00225952 (W 0.0014945) | 0.951109 ± 0.00220211 (W 0.00209089) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.03342 ± 0.00627312 (W 0.00701072) | 4.40683 ± 0.0849545 (W 0.0129508) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.02974 ± 0.00276029 (W 0.00614924) | 4.41883 ± 0.0123045 (W 0.00785304) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.13772 ± 0.0392595 (W 0.00740668) | 18.2666 ± 0.2611 (W 0.0189444) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.13476 ± 0.0203034 (W 0.0147351) | 18.7466 ± 0.351219 (W 0.205015) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.452545 ± 0.00253701 (W 0.00429133) | 0.889792 ± 0.00685661 (W 0.00547843) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.453206 ± 0.00129137 (W 0.00589164) | 0.891882 ± 0.0077736 (W 0.00406969) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.10809 ± 0.0114174 (W 0.00655675) | 14.3278 ± 0.0792646 (W 0.0324037) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.13756 ± 0.0111698 (W 0.00642081) | 14.3617 ± 0.531911 (W 0.0370751) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 5.99358 ± 0.0166635 (W 0.00341015) | 12.115 ± 0.0306599 (W 0.0197977) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.00949 ± 0.0154195 (W 0.0111319) | 12.1607 ± 0.125868 (W 0.0339817) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.414197 ± 0.00187214 (W 0.00118888) | 0.870073 ± 0.00689961 (W 0.00242512) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.416247 ± 0.00274197 (W 0.000984084) | 0.869272 ± 0.00203716 (W 0.00571715) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.080237 ± 0.00103232 (W 0.00101996) | 0.090797 ± 0.00547588 (W 0.000121161) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082877 ± 0.000479851 (W 0.000368648) | 0.092097 ± 0.000765759 (W 0.000661285) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.240102 ± 0.000429108 (W 0.000988137) | 0.360438 ± 0.00230656 (W 0.00168375) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.251122 ± 0.00322351 (W 0.00161233) | 0.363779 ± 0.00110401 (W 0.00195783) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.455316 ± 0.000330424 (W 0.00181922) | 1.03455 ± 0.00115182 (W 0.00333253) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.455966 ± 0.00200982 (W 0.00112224) | 1.03654 ± 0.00147473 (W 0.00551133) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.785605 ± 0.00630964 (W 0.00158802) | 1.29246 ± 0.0037319 (W 0.00613069) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.785966 ± 0.00198593 (W 0.00221364) | 1.29997 ± 0.0011732 (W 0.0121856) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.64856 ± 0.00715891 (W 0.00959812) | 5.59723 ± 0.00534806 (W 0.0158428) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.65631 ± 0.00802115 (W 0.00631649) | 5.62995 ± 0.00875086 (W 0.0164315) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 10.3549 ± 0.203271 (W 0.02407) | 22.5404 ± 0.080051 (W 0.029266) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 10.36 ± 0.00532962 (W 0.0193247) | 22.6265 ± 0.205753 (W 0.128575) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.591021 ± 0.00308092 (W 0.00210298) | 1.06169 ± 0.0117048 (W 0.00290727) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.592161 ± 0.00315228 (W 0.00164203) | 1.05663 ± 0.00611882 (W 0.00395492) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.30505 ± 0.0161299 (W 0.0115992) | 17.7231 ± 0.00847326 (W 0.065787) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.4985 ± 0.0216169 (W 0.00929023) | 17.7028 ± 0.100876 (W 0.0764988) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 7.22949 ± 0.011526 (W 0.00878047) | 15.8406 ± 0.121647 (W 0.0246807) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 7.39441 ± 0.0139488 (W 0.0120125) | 15.9497 ± 0.0888164 (W 0.0566244) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.549853 ± 0.00130113 (W 0.00251518) | 1.05408 ± 0.00672612 (W 0.00609507) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.556823 ± 0.00161093 (W 0.00136038) | 1.05299 ± 0.00519338 (W 0.00534452) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037929 ± 0.000259679 (W 0.00023699) | 0.058048 ± 0.000266646 (W 0.000117175) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038069 ± 0.000212838 (W 0.000233088) | 0.058458 ± 5.25389e-05 (W 7.82943e-05) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.102167 ± 0.000279344 (W 0.000553763) | 0.218883 ± 0.00103769 (W 0.000992748) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.102617 ± 0.000897686 (W 0.000251649) | 0.220683 ± 0.000791981 (W 0.000814451) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.211293 ± 0.00163521 (W 0.00117436) | 0.507734 ± 0.00179723 (W 0.00171536) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.222123 ± 0.00209261 (W 0.002109) | 0.510044 ± 0.00199077 (W 0.00190565) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.334559 ± 0.000201743 (W 0.001422) | 1.01637 ± 0.0016223 (W 0.00827422) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.336489 ± 0.00197938 (W 0.00132668) | 1.01529 ± 0.0115357 (W 0.00611654) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.06835 ± 0.0017049 (W 0.00141588) | 2.79054 ± 0.00367657 (W 0.0168692) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.07351 ± 0.00511021 (W 0.00271353) | 2.80679 ± 0.140244 (W 0.0188976) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 3.66965 ± 0.00826778 (W 0.00580686) | 9.27932 ± 0.025528 (W 0.0249295) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.70036 ± 0.0089972 (W 0.00723713) | 9.24259 ± 0.0147739 (W 0.0400279) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004469 ± 0.000145558 (W 0.00010568) | 0.00411 ± 1e-05 (W 5.64641e-05) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00426 ± 6.4291e-05 (W 6.44205e-05) | 0.00412 ± 5.7735e-06 (W 4.1833e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01052 ± 0.000210373 (W 0.000540336) | 0.017839 ± 0.000414512 (W 0.00121971) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.010599 ± 0.0001155 (W 0.000530024) | 0.017169 ± 0.000377064 (W 0.000991641) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01646 ± 0.000257132 (W 0.000367337) | 0.028089 ± 0.000448144 (W 0.000560884) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01682 ± 0.000277921 (W 0.000454666) | 0.02767 ± 0.000833457 (W 0.00126758) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.026699 ± 0.000165158 (W 0.000905025) | 0.042458 ± 0.000744587 (W 0.000731365) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.02369 ± 0.00064282 (W 0.00043723) | 0.043049 ± 0.000475511 (W 0.00113459) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.089377 ± 0.000863095 (W 0.00124362) | 0.175864 ± 0.00233755 (W 0.00606103) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.090327 ± 0.000870689 (W 0.00152523) | 0.175435 ± 0.00239045 (W 0.00406904) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.471425 ± 0.00278238 (W 0.0030046) | 0.682258 ± 0.00342118 (W 0.0523306) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.475395 ± 0.00245053 (W 0.00347039) | 0.6151 ± 0.0562079 (W 0.0592794) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.047189 ± 0.000583633 (W 0.00101347) | 0.050908 ± 0.000101392 (W 0.00172816) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.048738 ± 0.000228321 (W 0.00109269) | 0.051388 ± 0.00086992 (W 0.00165454) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 0.94605 ± 0.00309666 (W 0.00363995) | 1.32039 ± 0.0963708 (W 0.095217) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.94407 ± 0.00935904 (W 0.00339871) | 1.32057 ± 0.111629 (W 0.103026) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00335 ± 1e-05 (W 2.49439e-05) | 0.0036 ± 6.245e-05 (W 2.91548e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00425 ± 1.52753e-05 (W 3.08221e-05) | 0.00447 ± 3.05505e-05 (W 6.10737e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01148 ± 0.000135574 (W 0.000172451) | 0.01439 ± 8.72372e-05 (W 0.00017656) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01314 ± 0.000124231 (W 0.00012554) | 0.01653 ± 1.58219e-05 (W 0.00019572) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02394 ± 0.000193745 (W 0.000223858) | 0.035659 ± 0.000308058 (W 0.000930575) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026569 ± 0.000222711 (W 0.000167282) | 0.039149 ± 0.000257941 (W 0.000522503) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.038799 ± 0.000300888 (W 0.00054696) | 0.063698 ± 6.61085e-05 (W 0.000633963) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.048988 ± 0.000394509 (W 0.000299316) | 0.070077 ± 0.00111996 (W 0.00111581) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.126336 ± 0.000820325 (W 0.00119282) | 0.292021 ± 0.00663468 (W 0.00942165) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.220073 ± 0.000623084 (W 0.00131353) | 0.31109 ± 0.00528027 (W 0.00759133) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.457455 ± 0.0013357 (W 0.00124578) | 1.19835 ± 0.0805492 (W 0.0735311) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.853313 ± 0.00210324 (W 0.00235397) | 1.28375 ± 0.0136831 (W 0.03969) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086847 ± 0.000230651 (W 0.000324006) | 0.157095 ± 0.00116258 (W 0.00207355) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.096127 ± 0.000404516 (W 0.000816468) | 0.166994 ± 0.00227809 (W 0.00225239) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.13234 ± 0.00152057 (W 0.00293766) | 2.37682 ± 0.00545404 (W 0.00751866) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.28507 ± 0.00399694 (W 0.00418655) | 2.53511 ± 0.0185442 (W 0.00907502) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.583522 ± 0.00269609 (W 0.00242561) | 1.07647 ± 0.023245 (W 0.0408235) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 0.686638 ± 0.00329881 (W 0.00164796) | 1.25904 ± 0.0151001 (W 0.0465011) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.034809 ± 0.000344727 (W 0.000341077) | 0.062158 ± 0.00110368 (W 0.00420179) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.043549 ± 0.00046774 (W 0.000285227) | 0.072477 ± 0.000436681 (W 0.00145518) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00644 ± 8.0829e-05 (W 5.09333e-05) | 0.005549 ± 5.19615e-06 (W 3.06137e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00732 ± 7.81025e-05 (W 3.53582e-05) | 0.00647 ± 4.04145e-05 (W 3.24376e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.023819 ± 0.00031628 (W 4.95005e-05) | 0.023649 ± 0.000112281 (W 0.000901405) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025929 ± 0.000300721 (W 0.000126887) | 0.025549 ± 0.000133167 (W 0.000202095) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059318 ± 0.000398497 (W 0.00043643) | 0.057218 ± 0.000888669 (W 9.09945e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.062018 ± 0.00015 (W 0.000366422) | 0.059848 ± 0.000524309 (W 0.000138839) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.137535 ± 0.000179751 (W 0.000920788) | 0.123806 ± 0.000603352 (W 0.000746907) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.141885 ± 0.00611142 (W 0.000520505) | 0.129736 ± 0.00141409 (W 0.00031356) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.549943 ± 0.000927739 (W 0.00199061) | 0.834274 ± 0.00257938 (W 0.00464609) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.62115 ± 0.00512861 (W 0.00304865) | 0.774645 ± 0.00372503 (W 0.00502027) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.86592 ± 0.0393021 (W 0.00278654) | 5.64218 ± 0.0206198 (W 0.0104427) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.1253 ± 0.0132161 (W 0.00510446) | 5.37797 ± 0.00173743 (W 0.00779942) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.212413 ± 0.000606957 (W 0.00148722) | 0.319889 ± 0.000970643 (W 0.0013047) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.222893 ± 0.00188022 (W 0.00164172) | 0.301771 ± 0.000748833 (W 0.00557998) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 3.43517 ± 0.00407649 (W 0.0213625) | 4.71363 ± 0.00507303 (W 0.015503) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 3.35268 ± 0.0341932 (W 0.0126743) | 4.63411 ± 0.0230311 (W 0.037329) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.1139 ± 0.0301629 (W 0.0058826) | 10.1368 ± 0.0225413 (W 0.0181387) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 2.93278 ± 0.0164697 (W 0.00537046) | 9.77984 ± 0.0434914 (W 0.019523) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.306381 ± 0.00130414 (W 0.00151204) | 0.558892 ± 0.00257597 (W 0.0026778) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30171 ± 0.000168028 (W 0.00088305) | 0.560942 ± 0.00309694 (W 0.00572206) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00115 ± 0.000120968 (W 1.09545e-05) | 0.001299 ± 1.00167e-05 (W 1.78885e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00174 ± 2.3094e-05 (W 3.07604e-05) | 0.00167 ± 5.7735e-06 (W 2.54951e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00451 ± 0.000783026 (W 1.67332e-05) | 0.00566 ± 4.3589e-05 (W 1.51394e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00681 ± 4.3589e-05 (W 6.30809e-05) | 0.0066 ± 4.04145e-05 (W 4.50688e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01124 ± 7.55667e-05 (W 1.77539e-05) | 0.01494 ± 0.000231474 (W 0.000168728) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013379 ± 7.75263e-05 (W 7.81812e-05) | 0.017319 ± 0.000218251 (W 0.000274484) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02028 ± 8.72372e-05 (W 0.000111795) | 0.025499 ± 0.000150444 (W 0.000394819) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.02425 ± 0.00028543 (W 0.000103248) | 0.030159 ± 0.000298385 (W 0.000380434) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.067648 ± 0.000146401 (W 0.000399162) | 0.143645 ± 0.0012131 (W 0.00559984) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.081968 ± 0.00050452 (W 0.000343798) | 0.159225 ± 0.00215038 (W 0.0026351) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.205514 ± 0.000569078 (W 0.001653) | 0.461965 ± 0.00599762 (W 0.0315424) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.253122 ± 0.00279838 (W 0.00191262) | 0.551542 ± 0.0163657 (W 0.0387267) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00058 ± 5.7735e-06 (W 1.67332e-05) | 0.0005 ± 0 (W 1.34164e-05) | 0.00031 ± 0 (W 2.88097e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00126 ± 1.52753e-05 (W 1.75841e-05) | 0.00113 ± 1.73205e-05 (W 1.51658e-05) | 0.00058 ± 0 (W 2.44949e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 2.17× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00191 ± 1.1547e-05 (W 2.07364e-05) | 0.00174 ± 2.08167e-05 (W 1.22474e-05) | 0.00089 ± 0 (W 2.51237e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00289 ± 2.08167e-05 (W 2.68328e-05) | 0.00272 ± 2.08167e-05 (W 3.04959e-05) | 0.00124 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 2.33× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00759 ± 4.3589e-05 (W 5.60999e-05) | 0.00727 ± 4.3589e-05 (W 4.33036e-05) | 0.003189 ± 1.51767e-05 (W 1.49733e-05) | · | 🔴 colmat 2.38× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.017629 ± 0.000243311 (W 0.000208546) | 0.0172 ± 0.000210064 (W 9.05721e-05) | 0.010169 ± 8.19776e-05 (W 0.000110522) | · | 🔴 colmat 1.73× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00415 ± 5.50757e-05 (W 4.12335e-05) | 0.00402 ± 3.21455e-05 (W 4.15596e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00527 ± 4.72582e-05 (W 7.36763e-05) | 0.00497 ± 6.1101e-05 (W 3.70567e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01231 ± 4.93288e-05 (W 7.58109e-05) | 0.014919 ± 0.000271717 (W 0.000275696) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01397 ± 0.000138276 (W 6.19217e-05) | 0.016959 ± 0.000100135 (W 0.000192988) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025219 ± 8.66025e-05 (W 0.000163619) | 0.033629 ± 0.000445084 (W 0.000299883) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028049 ± 0.000145007 (W 0.000175983) | 0.037179 ± 0.00023516 (W 0.000461444) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.039789 ± 0.000225633 (W 0.000238112) | 0.062088 ± 0.000266896 (W 0.000715722) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045249 ± 0.000744688 (W 0.000375853) | 0.067418 ± 0.000130512 (W 0.000850473) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.121856 ± 0.000755006 (W 0.000551453) | 0.271211 ± 0.00103544 (W 0.00489822) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.222943 ± 0.000722657 (W 0.00122255) | 0.29601 ± 0.00392782 (W 0.00750438) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.434326 ± 0.00284071 (W 0.00262955) | 1.1855 ± 0.0631693 (W 0.0757138) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.838354 ± 0.00185867 (W 0.00267016) | 1.27541 ± 0.0288825 (W 0.0553127) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005769 ± 0.00010982 (W 8.62392e-05) | 0.026339 ± 0.000745006 (W 0.000509141) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.018649 ± 0.000151229 (W 0.000154552) | 0.121496 ± 0.00069419 (W 0.00180624) | - | 🔵 colmat 6.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.041729 ± 0.000594671 (W 0.000201416) | 0.237882 ± 0.0035024 (W 0.00205712) | - | 🔵 colmat 5.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.078337 ± 0.000526156 (W 0.00029678) | 0.370749 ± 0.00862712 (W 0.00274476) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.324419 ± 0.00079801 (W 0.00176478) | 0.974778 ± 0.0163864 (W 0.00533094) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 0.92556 ± 0.0013962 (W 0.00152578) | 2.6411 ± 0.0227254 (W 0.0120429) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.235462 ± 0.000557584 (W 0.00119351) | 0.550193 ± 0.00684322 (W 0.00277455) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 2.84001 ± 0.0246306 (W 0.00404061) | 7.48327 ± 0.0413349 (W 0.0353914) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.18782 ± 0.00163234 (W 0.00139708) | 2.16523 ± 0.0303417 (W 0.01594) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.082637 ± 0.000193822 (W 0.000188396) | 0.181365 ± 0.000726705 (W 0.00119577) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011259 ± 0.000141846 (W 0.00015862) | 0.031369 ± 0.000141892 (W 0.000503885) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01279 ± 3.59212e-05 (W 0.000111132) | 0.032959 ± 0.000134288 (W 0.000426286) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.039999 ± 0.000157162 (W 0.000211313) | 0.143626 ± 0.00110099 (W 0.00132644) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.042709 ± 0.000400521 (W 0.000442962) | 0.144496 ± 0.000620675 (W 0.00163174) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.085467 ± 0.000366924 (W 0.000353207) | 0.286001 ± 0.00306002 (W 0.00268567) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.089897 ± 0.000305942 (W 0.000310313) | 0.293381 ± 0.00064583 (W 0.00241135) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.145875 ± 0.000666574 (W 0.000388849) | 0.485405 ± 0.00519021 (W 0.0026819) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.169434 ± 0.000355402 (W 0.0022692) | 0.496554 ± 0.00462368 (W 0.0114573) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.420426 ± 0.00681577 (W 0.00190687) | 1.20398 ± 0.0167425 (W 0.0113977) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.570332 ± 0.00912722 (W 0.00148629) | 1.23805 ± 0.0125767 (W 0.00471166) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.32909 ± 0.00471614 (W 0.0032262) | 3.50421 ± 0.0100846 (W 0.014505) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 1.96983 ± 0.00550848 (W 0.00239757) | 3.6442 ± 0.015276 (W 0.022669) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.278621 ± 0.00144462 (W 0.000768908) | 0.614041 ± 0.00507314 (W 0.00469109) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.373808 ± 0.00359378 (W 0.00191153) | 0.656789 ± 0.014203 (W 0.0125994) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 4.31789 ± 0.0475127 (W 0.00729202) | 9.73273 ± 0.0384577 (W 0.0288899) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 5.91888 ± 0.0121962 (W 0.0104981) | 9.82786 ± 0.195346 (W 0.260882) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.27719 ± 0.00123611 (W 0.00264631) | 2.39466 ± 0.0314849 (W 0.0340968) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 1.43571 ± 0.0108885 (W 0.00533828) | 2.62671 ± 11.3095 (W 0.0350247) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.093597 ± 0.00015695 (W 0.000197416) | 0.205633 ± 0.00107182 (W 0.00203015) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.144466 ± 0.00312122 (W 0.00297154) | 0.220103 ± 0.00109357 (W 0.00271931) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033109 ± 4.93288e-05 (W 7.81025e-05) | 0.072727 ± 0.000170823 (W 0.000859772) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033349 ± 0.000175594 (W 0.000105736) | 0.072788 ± 0.000198109 (W 0.000123654) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115896 ± 0.000114136 (W 0.000214197) | 0.264272 ± 0.000763001 (W 0.00137241) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115586 ± 0.000713099 (W 0.000473503) | 0.264932 ± 0.000595007 (W 0.000969013) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.258002 ± 0.00110947 (W 0.00145056) | 0.573562 ± 0.00152056 (W 0.00144688) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.259042 ± 0.00265528 (W 0.00077019) | 0.575722 ± 0.00145511 (W 0.000975618) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.470015 ± 0.000179258 (W 0.00110414) | 0.93168 ± 0.0015012 (W 0.00274551) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.468825 ± 0.00107503 (W 0.00167055) | 0.930351 ± 0.00139168 (W 0.00443703) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.9581 ± 0.00225108 (W 0.00473075) | 4.29564 ± 0.00900759 (W 0.00758678) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.95435 ± 0.00152219 (W 0.00498703) | 4.29747 ± 0.016822 (W 0.00713614) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.60913 ± 0.0314737 (W 0.00636894) | 17.7775 ± 0.0603114 (W 0.010325) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.55557 ± 0.0290372 (W 0.0135983) | 17.751 ± 0.0653372 (W 0.0186064) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.418506 ± 0.00121082 (W 0.00221593) | 0.864063 ± 0.00388511 (W 0.00269567) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.417647 ± 0.00228653 (W 0.00169195) | 0.864513 ± 0.00683141 (W 0.00302552) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 5.9224 ± 0.0144699 (W 0.0102106) | 12.1942 ± 0.0295181 (W 0.0481866) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 5.93932 ± 0.0139817 (W 0.00592829) | 12.1718 ± 0.0646926 (W 0.0332598) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.03095 ± 0.00127921 (W 0.0120685) | 14.3497 ± 0.698259 (W 0.0344063) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.03235 ± 0.0590327 (W 0.0152755) | 14.4278 ± 0.0481182 (W 0.0430043) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.451126 ± 0.00204866 (W 0.00277078) | 0.888332 ± 0.00338475 (W 0.00472059) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.450946 ± 0.00303645 (W 0.00309078) | 0.890981 ± 0.00409244 (W 0.00338377) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.083617 ± 0.000806344 (W 0.00107849) | 0.096907 ± 0.00195256 (W 0.000231257) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.084377 ± 0.00094659 (W 0.000249789) | 0.097166 ± 0.000296896 (W 0.00013094) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.235912 ± 0.00113904 (W 0.0014225) | 0.362728 ± 0.00147274 (W 0.0020231) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.246722 ± 0.00718449 (W 0.0010584) | 0.363429 ± 0.00658368 (W 0.00124515) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.456855 ± 0.000567994 (W 0.00159798) | 1.02924 ± 0.000750489 (W 0.00375791) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.460615 ± 0.00145811 (W 0.00181209) | 1.03246 ± 0.00318645 (W 0.004872) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.780365 ± 0.00347285 (W 0.00252488) | 1.29686 ± 0.00658999 (W 0.0102321) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.783775 ± 0.00125271 (W 0.00231756) | 1.30951 ± 0.00534455 (W 0.00967182) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.59427 ± 0.00889236 (W 0.0049507) | 5.5977 ± 0.00658096 (W 0.00858056) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.59138 ± 0.0155757 (W 0.00162995) | 5.62822 ± 0.0149574 (W 0.010905) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 9.73596 ± 0.0160077 (W 0.014938) | 21.948 ± 0.0181404 (W 0.0388826) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 9.76668 ± 0.0526339 (W 0.0141782) | 22.0331 ± 0.0365 (W 0.037395) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.557242 ± 0.000235344 (W 0.00211948) | 1.06409 ± 0.0152802 (W 0.00470334) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.562482 ± 0.000309892 (W 0.00188879) | 1.06012 ± 0.00567419 (W 0.00528694) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 7.20925 ± 0.0127111 (W 0.0123108) | 16.0022 ± 0.129694 (W 0.0792468) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 7.39953 ± 0.0250893 (W 0.0126008) | 15.9933 ± 0.155952 (W 0.419537) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.29763 ± 0.0285398 (W 0.0206869) | 17.6805 ± 0.1498 (W 0.0513141) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.50879 ± 0.0224909 (W 0.0165287) | 17.6637 ± 0.0431857 (W 0.0493864) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.589351 ± 0.000656359 (W 0.00158288) | 1.04639 ± 0.00700922 (W 0.00258022) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.592671 ± 0.00286505 (W 0.00281639) | 1.05901 ± 0.00978614 (W 0.00244752) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037819 ± 0.000243311 (W 0.000111669) | 0.057728 ± 0.000223943 (W 8.34338e-05) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038428 ± 0.000328416 (W 0.000206817) | 0.058528 ± 0.000197569 (W 9.21965e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.101746 ± 0.000532792 (W 0.00043559) | 0.218454 ± 0.00125056 (W 0.000872869) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.102727 ± 0.000231589 (W 0.000350594) | 0.218663 ± 0.000933613 (W 0.000906446) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.212393 ± 0.000374834 (W 0.00116081) | 0.506744 ± 0.00241758 (W 0.00291996) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.220593 ± 0.00542484 (W 0.00139355) | 0.507564 ± 0.00392271 (W 0.002077) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.33322 ± 0.000553769 (W 0.00129431) | 1.00959 ± 0.00218277 (W 0.0037152) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.334379 ± 0.000955055 (W 0.00163344) | 1.01313 ± 0.0022073 (W 0.00189083) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.04231 ± 0.00292338 (W 0.00255499) | 2.7678 ± 0.00899011 (W 0.0103356) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.04648 ± 0.0036076 (W 0.00242344) | 2.78894 ± 0.00910629 (W 0.0184758) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.53482 ± 0.00424091 (W 0.00705505) | 9.09274 ± 0.011591 (W 0.0264829) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.57786 ± 0.0198832 (W 0.00441359) | 9.03913 ± 0.0141947 (W 0.0190118) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00423 ± 3.05014e-05 (W 7.59605e-05) | 0.00451 ± 1e-05 (W 4.02492e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00417 ± 9.84395e-05 (W 8.74025e-05) | 0.00448 ± 2.88675e-05 (W 3.64692e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00875 ± 9.12159e-05 (W 0.000159227) | 0.016709 ± 0.000490028 (W 0.000645646) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.008769 ± 0.000191068 (W 0.000245335) | 0.01677 ± 0.000407308 (W 0.00191079) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.014179 ± 6.30106e-05 (W 0.000154596) | 0.025719 ± 1.0504e-05 (W 0.000436543) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.014089 ± 0.00025697 (W 0.000218065) | 0.02584 ± 0.000302821 (W 0.00044737) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.02326 ± 0.000246435 (W 0.000504691) | 0.044749 ± 0.0010668 (W 0.00140162) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.02261 ± 0.00012329 (W 0.000369385) | 0.044249 ± 0.000407226 (W 0.000825298) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.092047 ± 0.000579339 (W 0.0011986) | 0.177795 ± 0.00524158 (W 0.00766511) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.091887 ± 0.000628039 (W 0.00115201) | 0.183304 ± 0.00203572 (W 0.00562741) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.499784 ± 0.00363681 (W 0.00275549) | 0.63546 ± 0.0386096 (W 0.0414295) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.499544 ± 0.00105942 (W 0.00259303) | 0.686018 ± 0.0717759 (W 0.0671386) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.039559 ± 0.000460457 (W 0.000334733) | 0.061688 ± 0.000650103 (W 0.000895785) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.040178 ± 0.000220742 (W 0.000506508) | 0.061738 ± 0.000620967 (W 0.0013045) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 0.932251 ± 0.00512421 (W 0.00403808) | 1.58583 ± 0.0251516 (W 0.120552) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 0.926691 ± 0.00649706 (W 0.00399616) | 1.59288 ± 0.133465 (W 0.119447) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007019 ± 6.61589e-05 (W 4.81892e-05) | 0.006559 ± 1.53948e-05 (W 3.59611e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00834 ± 4.09919e-05 (W 7.08752e-05) | 0.00628 ± 2.51661e-05 (W 5.1051e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028389 ± 0.000274651 (W 0.00062608) | 0.029859 ± 2.95014e-05 (W 0.000103404) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028669 ± 2.51661e-05 (W 0.000161806) | 0.025269 ± 0.000173494 (W 0.000567417) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060568 ± 0.000225906 (W 0.00123466) | 0.072808 ± 0.000583393 (W 0.000445338) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.058818 ± 0.000431868 (W 0.000121372) | 0.062688 ± 0.00052144 (W 0.00127293) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.099436 ± 0.000913929 (W 0.00100204) | 0.193684 ± 9.84886e-05 (W 0.000953221) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097007 ± 0.000650333 (W 0.000260703) | 0.115426 ± 0.000623664 (W 0.00207916) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.30241 ± 0.00237769 (W 0.000973817) | 1.55284 ± 0.016929 (W 0.0186472) | - | 🔵 colmat 5.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.526483 ± 0.00169752 (W 0.0022122) | 0.558203 ± 0.0129149 (W 0.0167865) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.11831 ± 0.00115454 (W 0.00243654) | 8.50997 ± 0.119304 (W 0.115467) | - | 🔵 colmat 7.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.12156 ± 0.00771016 (W 0.00493982) | 3.8738 ± 0.0323572 (W 0.0406627) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.266361 ± 0.000549752 (W 0.00173637) | 0.62687 ± 0.000155027 (W 0.00691818) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.30282 ± 0.000956734 (W 0.00117209) | 0.31205 ± 0.00716514 (W 0.00161144) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.94134 ± 0.0117546 (W 0.00696015) | 21.3053 ± 0.0466022 (W 0.0464621) | - | 🔵 colmat 5.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.505 ± 0.0188112 (W 0.0104581) | 8.37516 ± 0.0156731 (W 0.0175655) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.5623 ± 0.0148934 (W 0.00272748) | 21.2531 ± 0.167453 (W 3.44246) | - | 🔵 colmat 13.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 4.38144 ± 0.00252624 (W 0.287577) | 7.76098 ± 0.295978 (W 0.0732953) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.086887 ± 0.00124536 (W 0.00153008) | 0.691678 ± 0.00269346 (W 0.110339) | - | 🔵 colmat 7.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.148495 ± 0.000268887 (W 0.000196802) | 0.248232 ± 0.00125852 (W 0.00947621) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008249 ± 9.75551e-05 (W 4.14873e-05) | 0.00708 ± 6.61589e-05 (W 2.36072e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01068 ± 5.68624e-05 (W 8.36797e-05) | 0.00819 ± 5.7735e-06 (W 5.60553e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037628 ± 0.000196588 (W 4.73835e-05) | 0.034569 ± 7.2111e-05 (W 5.97495e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044748 ± 2.60832e-05 (W 5.16072e-05) | 0.038069 ± 8.02081e-05 (W 5.54905e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.116047 ± 9.66454e-05 (W 0.000579206) | 0.099867 ± 5.45619e-05 (W 0.00117672) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.139726 ± 0.000789988 (W 0.00177685) | 0.108857 ± 0.000367469 (W 0.00223535) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.205463 ± 0.000508055 (W 0.00138721) | 0.239842 ± 0.000705136 (W 0.00171173) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.231873 ± 0.000364737 (W 0.00131807) | 0.252392 ± 0.00123322 (W 0.00199232) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.791795 ± 0.00448913 (W 0.0023827) | 2.29154 ± 0.00825543 (W 0.0110413) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.00102 ± 0.0080169 (W 0.00218657) | 2.17503 ± 0.00986628 (W 0.00467295) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.83596 ± 0.019482 (W 0.00768023) | 12.1392 ± 0.0545624 (W 0.0157803) | - | 🔵 colmat 4.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.74873 ± 0.018062 (W 0.00637162) | 12.2492 ± 0.0733567 (W 0.0172778) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.376298 ± 0.00311307 (W 0.00142946) | 0.898632 ± 0.00394165 (W 0.00378535) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.412757 ± 0.00298004 (W 0.00106123) | 0.668269 ± 0.00187506 (W 0.00264771) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.82795 ± 0.00316368 (W 0.0108017) | 27.8219 ± 0.0369494 (W 0.0341124) | - | 🔵 colmat 4.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.24866 ± 0.0581334 (W 0.0303151) | 11.878 ± 0.00568288 (W 0.0202712) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.30964 ± 0.0244309 (W 0.00722683) | 7.62588 ± 0.017458 (W 0.00967412) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.32798 ± 0.124828 (W 0.0101222) | 24.9596 ± 5.82581 (W 0.0250465) | - | 🔵 colmat 3.00× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.252142 ± 0.000396274 (W 0.00158051) | 0.572812 ± 0.000292803 (W 0.00129326) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.390808 ± 0.00141792 (W 0.00238518) | 0.95627 ± 0.00645729 (W 0.00149037) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00849 ± 1.0504e-05 (W 3.50742e-05) | 0.00598 ± 1e-05 (W 1.747e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0081 ± 5.2915e-05 (W 4.0315e-05) | 0.00803 ± 1.0504e-05 (W 5.68093e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047029 ± 4.95681e-05 (W 0.000764596) | 0.046018 ± 4.59384e-05 (W 3.15167e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044608 ± 5.52298e-05 (W 0.000100774) | 0.044568 ± 9.96009e-05 (W 0.000116877) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070888 ± 3.21455e-05 (W 0.000731138) | 0.072087 ± 0.000812786 (W 0.000868573) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068218 ± 0.000147242 (W 0.000232844) | 0.072488 ± 5.50757e-05 (W 0.0010533) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.122097 ± 0.000410317 (W 0.000341062) | 0.131576 ± 0.00184343 (W 0.0884041) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121496 ± 0.000293655 (W 0.000370181) | 0.128536 ± 0.000504777 (W 0.000631759) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.354749 ± 0.000435928 (W 0.00223183) | 0.63553 ± 0.110752 (W 0.0860728) | - | 🔵 colmat 1.79× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.339179 ± 0.00174949 (W 0.00140625) | 0.422547 ± 0.00258896 (W 0.0174617) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.966219 ± 0.00196915 (W 0.00159619) | 1.80238 ± 0.00204443 (W 0.0170888) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.996249 ± 0.00831584 (W 0.00201134) | 1.86271 ± 0.0440664 (W 0.0237202) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00076 ± 1.1547e-05 (W 2.19089e-05) | 0.00065 ± 5.7735e-06 (W 1.34164e-05) | 0.00068 ± 0 (W 2.60768e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00173 ± 1.1547e-05 (W 2.3795e-05) | 0.00145 ± 1e-05 (W 1.51658e-05) | 0.00152 ± 5.7735e-06 (W 2.30217e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00295 ± 5.7735e-06 (W 3.16228e-05) | 0.00259 ± 1.48436e-05 (W 1.22474e-05) | 0.00255 ± 0 (W 1.81989e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00418 ± 5.7735e-06 (W 3.58357e-05) | 0.0037 ± 2.3094e-05 (W 2.54401e-05) | 0.00382 ± 5.7735e-06 (W 1.47716e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01066 ± 2.3388e-05 (W 5.02623e-05) | 0.009989 ± 9.05373e-05 (W 4.17995e-05) | 0.011109 ± 3.80832e-05 (W 3.55992e-05) | 🔴 colmat 1.07× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.025809 ± 0.000185203 (W 0.000121902) | 0.024349 ± 0.000404063 (W 0.00208562) | 0.037389 ± 0.000172715 (W 0.000195064) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.45× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00764 ± 2.88675e-05 (W 5.07858e-05) | 0.007169 ± 2.28108e-05 (W 3.8887e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009579 ± 2.02567e-05 (W 3.55429e-05) | 0.00718 ± 2.51661e-05 (W 4.90133e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026339 ± 1.1547e-05 (W 0.000231628) | 0.030979 ± 0.000205994 (W 0.0001614) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030019 ± 4.41626e-05 (W 0.000121158) | 0.026279 ± 9.0185e-05 (W 0.000251074) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053428 ± 0.000202237 (W 0.000423194) | 0.070587 ± 0.000309204 (W 0.000195485) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.067268 ± 0.000136504 (W 0.00174905) | 0.062238 ± 0.000253246 (W 0.00156044) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.077867 ± 0.000665049 (W 0.000813198) | 0.155735 ± 0.00079758 (W 0.000474268) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.099007 ± 0.000480507 (W 0.000426526) | 0.116296 ± 0.000814838 (W 0.00140333) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.290851 ± 0.00206326 (W 0.00128448) | 1.17557 ± 0.00342529 (W 0.0170825) | - | 🔵 colmat 4.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.355728 ± 0.0057084 (W 0.00153194) | 0.504934 ± 0.0213179 (W 0.0151589) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.0469 ± 0.00531003 (W 0.00290453) | 6.64787 ± 0.0886952 (W 0.0507967) | - | 🔵 colmat 6.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.38329 ± 0.0034981 (W 0.00220301) | 3.7149 ± 0.0320486 (W 0.0220691) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02036 ± 0.000305189 (W 0.000768676) | 0.037859 ± 0.000338575 (W 0.000472764) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.046558 ± 0.000742803 (W 8.87203e-05) | 0.180614 ± 0.00385658 (W 0.00412727) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.131376 ± 0.000295691 (W 0.000334068) | 0.362808 ± 0.00350697 (W 0.00473469) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.197353 ± 0.000896865 (W 0.000754595) | 0.569792 ± 0.00539408 (W 0.0105333) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.583291 ± 0.00103789 (W 0.00182671) | 2.1852 ± 0.0296561 (W 0.015059) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.75913 ± 0.00340638 (W 0.00575654) | 12.6058 ± 0.61341 (W 0.0517272) | - | 🔵 colmat 7.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.441535 ± 0.000655279 (W 0.00134239) | 2.03518 ± 0.037263 (W 0.0732376) | - | 🔵 colmat 4.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.42437 ± 0.0343701 (W 0.00713285) | 46.9021 ± 0.106821 (W 0.275442) | - | 🔵 colmat 7.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.1416 ± 0.0483882 (W 0.0121499) | 6.42222 ± 0.0511985 (W 0.125069) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.369389 ± 0.00160595 (W 0.00230462) | 0.476025 ± 0.0100416 (W 0.00976636) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034299 ± 0.000232451 (W 0.000122352) | 0.051878 ± 0.000457056 (W 0.00107524) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.0244 ± 0.000546678 (W 6.50784e-05) | 0.047068 ± 0.000251595 (W 0.000653955) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.084057 ± 0.00200954 (W 0.000612711) | 0.231803 ± 0.00291769 (W 0.00426198) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.083027 ± 0.00222943 (W 0.000628863) | 0.184044 ± 0.00176959 (W 0.00201485) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.198494 ± 6.245e-05 (W 0.00185598) | 0.433216 ± 0.0105519 (W 0.00546604) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.222233 ± 0.000829779 (W 0.00223916) | 0.369309 ± 0.00525563 (W 0.00194297) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.30678 ± 0.000517912 (W 0.00185816) | 0.709307 ± 0.00992097 (W 0.0103253) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.365748 ± 0.000994761 (W 0.00135406) | 0.60519 ± 0.00726796 (W 0.00349027) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.782936 ± 0.00109553 (W 0.00161296) | 2.57989 ± 0.00164931 (W 0.012875) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.15433 ± 0.00343366 (W 0.00247254) | 1.76661 ± 0.0873105 (W 0.113929) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 3.07192 ± 0.0095671 (W 0.00522312) | 13.8049 ± 0.600872 (W 0.0395268) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 4.33443 ± 0.0206968 (W 0.0210299) | 7.76964 ± 0.0473499 (W 0.350871) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.563093 ± 0.00091168 (W 0.00282496) | 2.11635 ± 0.0315398 (W 0.0791866) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.766355 ± 0.00575544 (W 0.00224884) | 1.08402 ± 0.0419234 (W 0.0273343) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 11.6098 ± 0.03386 (W 0.0255263) | 52.4338 ± 0.0872421 (W 0.139008) | - | 🔵 colmat 4.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 15.3548 ± 0.0401592 (W 0.0217109) | 26.7615 ± 1.42693 (W 1.93531) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.4059 ± 0.171827 (W 0.0207916) | 6.75759 ± 0.0946147 (W 0.123484) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 6.26614 ± 0.0218006 (W 0.00925161) | 11.1461 ± 0.386715 (W 0.130043) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.387108 ± 0.00182505 (W 0.00240654) | 0.505934 ± 0.00501766 (W 0.00589784) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.262732 ± 0.000521632 (W 0.0010207) | 0.470966 ± 0.00522286 (W 0.00512032) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039849 ± 0.000270247 (W 7.63819e-05) | 0.078188 ± 0.000185831 (W 0.000638747) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039978 ± 0.000177962 (W 5.4123e-05) | 0.078148 ± 0.000185608 (W 0.000102763) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.149375 ± 0.000465135 (W 0.000306813) | 0.29779 ± 0.000690674 (W 0.00120058) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.149655 ± 0.0014714 (W 0.000402269) | 0.297581 ± 0.000470628 (W 0.00125947) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.361548 ± 0.00138325 (W 0.00197403) | 0.679458 ± 0.000825676 (W 0.00115874) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.360738 ± 0.00178804 (W 0.00192519) | 0.685949 ± 0.00067314 (W 0.00130232) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.702218 ± 0.000866083 (W 0.00100492) | 1.20768 ± 0.00388603 (W 0.00324855) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.701537 ± 0.00328053 (W 0.00200156) | 1.20631 ± 0.00402128 (W 0.00444963) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.8648 ± 0.0137119 (W 0.0630854) | 6.38876 ± 0.00190393 (W 0.0107488) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.86371 ± 0.015246 (W 0.0511664) | 6.40116 ± 0.00616684 (W 0.00646609) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.3251 ± 0.660175 (W 0.178043) | 27.8013 ± 0.978096 (W 0.0255039) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 14.0293 ± 0.0815621 (W 0.106142) | 27.6894 ± 0.0712187 (W 0.570012) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.661209 ± 0.00175815 (W 0.00436791) | 1.20748 ± 0.00114734 (W 0.0037394) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.659588 ± 0.000394829 (W 0.00455684) | 1.2105 ± 0.00385343 (W 0.0076364) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.0884 ± 0.0886517 (W 0.053484) | 24.74 ± 0.0317032 (W 0.0649633) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.1411 ± 0.0778895 (W 0.143798) | 24.8035 ± 0.0522197 (W 0.0703111) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.1566 ± 0.0272496 (W 0.112086) | 20.6741 ± 0.00942993 (W 0.0678186) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.185 ± 0.00990186 (W 0.0567476) | 20.6757 ± 0.0558459 (W 0.0528489) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.61919 ± 0.00130216 (W 0.00171968) | 1.14808 ± 0.00386028 (W 0.00432711) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.618981 ± 0.00204378 (W 0.00206905) | 1.14305 ± 0.00455445 (W 0.00349678) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.103427 ± 0.00185507 (W 0.000366609) | 0.112666 ± 0.000904815 (W 0.000698788) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102246 ± 0.000603921 (W 0.000147778) | 0.113736 ± 0.000310548 (W 0.00130475) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.30407 ± 0.000728004 (W 0.000851078) | 0.420047 ± 0.000939521 (W 0.00099817) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.305391 ± 0.00113284 (W 0.00175896) | 0.421137 ± 0.000649333 (W 0.00184681) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.621621 ± 0.00179614 (W 0.00228253) | 1.19498 ± 0.00487875 (W 0.00213671) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.62082 ± 0.00176019 (W 0.00159936) | 1.19886 ± 0.00129341 (W 0.00131468) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.09313 ± 0.00298813 (W 0.00215025) | 1.60338 ± 0.00371412 (W 0.00362829) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.09681 ± 0.00511726 (W 0.0037801) | 1.60499 ± 0.00333061 (W 0.00297122) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.92376 ± 0.00559132 (W 0.0380374) | 8.07346 ± 0.0319386 (W 0.0329366) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.91772 ± 0.00855223 (W 0.0210213) | 8.0974 ± 0.00716288 (W 0.0356561) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.3098 ± 0.1826 (W 0.200363) | 34.4774 ± 1.16768 (W 0.083046) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 18.2001 ± 0.210012 (W 0.306624) | 36.4084 ± 0.260039 (W 0.90418) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.879812 ± 0.00123349 (W 0.00409583) | 1.47523 ± 0.00731258 (W 0.00620568) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.889692 ± 0.00170916 (W 0.00467521) | 1.48586 ± 0.000924941 (W 0.00549521) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 18.6775 ± 0.039814 (W 0.0470714) | 32.7507 ± 0.103404 (W 0.162098) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 18.9322 ± 0.0981745 (W 0.119099) | 32.9916 ± 0.0356766 (W 0.125755) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.0482 ± 0.133339 (W 0.124365) | 29.0209 ± 0.139453 (W 0.0980492) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.2476 ± 0.156715 (W 0.0902675) | 29.0153 ± 0.139464 (W 0.757531) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.851363 ± 0.00105083 (W 0.00194651) | 1.46601 ± 0.00519014 (W 0.0035381) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.861213 ± 0.00196977 (W 0.00231812) | 1.4716 ± 0.0237461 (W 0.0053822) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047918 ± 0.000250121 (W 0.000148308) | 0.069008 ± 0.000190351 (W 0.000128016) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047998 ± 0.000327735 (W 0.000175853) | 0.069238 ± 0.000233524 (W 0.000152513) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.135596 ± 0.000589689 (W 0.000211727) | 0.256832 ± 0.000484458 (W 0.00142886) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.136175 ± 0.000751922 (W 0.000193045) | 0.258042 ± 0.000340343 (W 0.00140144) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.287621 ± 0.000568536 (W 0.00161559) | 0.576932 ± 0.0028256 (W 0.00207354) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.290411 ± 0.000884432 (W 0.00107056) | 0.580722 ± 0.00101633 (W 0.000950297) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.472835 ± 0.00197325 (W 0.00272085) | 1.16748 ± 0.0012045 (W 0.00185784) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.475145 ± 0.00301331 (W 0.0019288) | 1.17173 ± 0.00256556 (W 0.00211343) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.54833 ± 0.00879493 (W 0.00362993) | 4.12856 ± 0.0064561 (W 0.0712194) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.56491 ± 0.00485129 (W 0.0037549) | 4.14473 ± 0.0033854 (W 0.0749336) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.96548 ± 0.00635991 (W 0.0109119) | 14.6622 ± 0.316758 (W 0.0471623) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.00224 ± 0.0022453 (W 0.00990968) | 14.6639 ± 0.219339 (W 0.155276) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.006889 ± 0.000257249 (W 7.31519e-05) | 0.00927 ± 3.15753e-05 (W 4.62731e-05) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.006959 ± 3.05014e-05 (W 0.000103601) | 0.009319 ± 6.96443e-05 (W 3.437e-05) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01574 ± 0.000274846 (W 0.000261859) | 0.022619 ± 0.000401273 (W 0.000305076) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.015599 ± 0.000213745 (W 0.000252789) | 0.022519 ± 0.000291033 (W 0.000289194) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.031989 ± 0.000250067 (W 0.000521709) | 0.053559 ± 0.000365692 (W 0.000292833) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.031239 ± 0.000164418 (W 0.000447247) | 0.054118 ± 0.000482321 (W 0.000928338) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.058258 ± 0.000150401 (W 0.000942867) | 0.085417 ± 0.000308248 (W 0.00131588) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.058158 ± 9.60902e-05 (W 0.000667856) | 0.084357 ± 0.000843109 (W 0.00094652) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.230062 ± 0.00224021 (W 0.0015066) | 0.33632 ± 0.00880786 (W 0.0133063) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.229622 ± 0.0010946 (W 0.00185496) | 0.324279 ± 0.00785156 (W 0.013458) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.49806 ± 0.00417486 (W 0.0064038) | 1.97671 ± 0.244156 (W 0.266826) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.49817 ± 0.00337763 (W 0.00586222) | 1.58918 ± 0.209755 (W 0.224593) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.097797 ± 0.00146585 (W 0.00358667) | 0.118316 ± 0.000659952 (W 0.0059098) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.098437 ± 0.000353034 (W 0.00262723) | 0.117126 ± 0.00482984 (W 0.00638376) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.45386 ± 0.015018 (W 0.0165556) | 4.43759 ± 0.00513259 (W 0.446257) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.45383 ± 0.034477 (W 0.00869202) | 4.42462 ± 0.00358287 (W 0.558927) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00594 ± 3.21455e-05 (W 5.7855e-05) | 0.005239 ± 2.52389e-05 (W 2.87611e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00716 ± 2.64575e-05 (W 8.85618e-05) | 0.00617 ± 0.000115902 (W 5.31526e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02144 ± 0.000122882 (W 0.000157833) | 0.02195 ± 6.95006e-05 (W 0.00013885) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023849 ± 0.000158578 (W 0.000165421) | 0.02459 ± 9.06661e-05 (W 0.000352259) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042869 ± 0.000350243 (W 0.000297572) | 0.049349 ± 0.000126729 (W 0.000247225) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048088 ± 0.000303217 (W 0.000265402) | 0.060688 ± 0.000861336 (W 0.00147365) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.072818 ± 0.000922442 (W 0.000440409) | 0.091887 ± 0.000345302 (W 0.000951299) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.080488 ± 0.000754507 (W 0.000349032) | 0.102417 ± 0.000832847 (W 0.00109944) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.264931 ± 0.00122177 (W 0.00106553) | 0.441386 ± 0.0153018 (W 0.0163842) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.454926 ± 0.00101483 (W 0.00184307) | 0.450946 ± 0.0170382 (W 0.0145407) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.01371 ± 0.00232457 (W 0.00402418) | 1.79583 ± 0.00323355 (W 0.0299372) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.80199 ± 0.01419 (W 0.00445479) | 1.87486 ± 0.0058646 (W 0.049037) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.217973 ± 0.00190432 (W 0.000859884) | 0.239033 ± 0.000523192 (W 0.00156255) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.236973 ± 0.000432632 (W 0.00164587) | 0.257272 ± 0.00172047 (W 0.0012388) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.46727 ± 0.00493101 (W 0.0104639) | 4.03497 ± 0.014559 (W 0.00784667) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.76518 ± 0.00618806 (W 0.00557108) | 4.30586 ± 0.00308067 (W 0.00816661) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.45404 ± 0.00324125 (W 0.00350164) | 2.0131 ± 0.0421943 (W 0.0538147) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.7231 ± 0.000416234 (W 0.00546503) | 2.30215 ± 0.0330288 (W 0.0444923) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.061108 ± 0.00153692 (W 0.00104411) | 0.097377 ± 0.000270617 (W 0.000834524) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.077948 ± 0.000690507 (W 0.000368079) | 0.114256 ± 0.00117695 (W 0.00672873) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00833 ± 7.63763e-05 (W 2.07894e-05) | 0.007059 ± 2.5697e-05 (W 4.38543e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00947 ± 0.000121327 (W 4.38098e-05) | 0.00802 ± 9.50438e-06 (W 3.63346e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037978 ± 8.31084e-05 (W 7.66759e-05) | 0.034649 ± 2.08167e-05 (W 2.88097e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040349 ± 7.50555e-05 (W 0.000110857) | 0.037129 ± 9.96845e-05 (W 7.21679e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.119666 ± 0.000448003 (W 0.000353016) | 0.100286 ± 0.000300117 (W 0.00238866) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.129476 ± 0.000919946 (W 0.00112667) | 0.107877 ± 0.000150401 (W 0.00154744) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.211423 ± 0.000469138 (W 0.00107967) | 0.238533 ± 0.00101083 (W 0.00108128) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.216823 ± 0.00158726 (W 0.00108895) | 0.237012 ± 0.000292005 (W 0.00121075) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.767126 ± 0.00343039 (W 0.0030051) | 2.10099 ± 0.00343996 (W 0.00930024) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.930771 ± 0.0113672 (W 0.00205656) | 2.07344 ± 0.0077613 (W 0.00483318) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.74468 ± 0.0415046 (W 0.00383079) | 10.5807 ± 0.0293509 (W 0.0139306) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.46824 ± 0.00437258 (W 0.00501414) | 10.4184 ± 0.0299402 (W 0.0254995) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.3177 ± 0.00141756 (W 0.00155651) | 0.60912 ± 0.00153951 (W 0.00134677) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.33739 ± 0.00215842 (W 0.00166216) | 0.613001 ± 0.00148885 (W 0.00242891) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.3713 ± 0.00316149 (W 0.00925753) | 7.85051 ± 0.0169755 (W 0.00991322) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.54961 ± 0.0196889 (W 0.0070915) | 7.87427 ± 0.0297569 (W 0.0221692) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.74302 ± 0.071331 (W 0.0106397) | 19.0876 ± 0.0295642 (W 0.0215557) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.66377 ± 0.0670934 (W 0.00781242) | 18.326 ± 0.019347 (W 0.0230587) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32262 ± 0.00107094 (W 0.00125003) | 0.822094 ± 0.0104457 (W 0.0014355) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.326359 ± 0.00171171 (W 0.0013265) | 0.804114 ± 0.00226902 (W 0.00532961) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00763 ± 9.50438e-06 (W 2.81993e-05) | 0.007629 ± 2.58908e-05 (W 3.03677e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00811 ± 3e-05 (W 5.49108e-05) | 0.00806 ± 2.88675e-05 (W 3.90551e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043448 ± 8.11193e-05 (W 0.000761848) | 0.043319 ± 7.05006e-05 (W 0.000106936) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044789 ± 5.87963e-05 (W 0.000178525) | 0.044379 ± 0.000148763 (W 0.000125237) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064888 ± 0.000230723 (W 0.000198545) | 0.068428 ± 0.000436157 (W 0.000217337) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068298 ± 0.000191398 (W 0.00020137) | 0.072307 ± 0.000320885 (W 0.00074682) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112236 ± 0.000360417 (W 0.000158355) | 0.119076 ± 0.000246226 (W 0.000351945) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.118277 ± 0.000214119 (W 0.000184101) | 0.123966 ± 0.000502129 (W 0.000507277) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.291401 ± 0.00109441 (W 0.00179862) | 0.361749 ± 0.0129285 (W 0.0180783) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.31274 ± 0.000896902 (W 0.0010656) | 0.378368 ± 0.00320794 (W 0.0134742) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.772945 ± 0.00170184 (W 0.00146935) | 0.96576 ± 0.00992846 (W 0.0181539) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.862962 ± 0.0020366 (W 0.00293326) | 1.06011 ± 0.0141235 (W 0.0350225) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00081 ± 2e-05 (W 1.34164e-05) | 0.00077 ± 5.7735e-06 (W 1.22474e-05) | 0.000639 ± 5.50757e-06 (W 2.07894e-05) | · | 🔴 colmat 1.27× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00182 ± 1.1547e-05 (W 2.07364e-05) | 0.00173 ± 0 (W 1.30384e-05) | 0.00141 ± 5.7735e-06 (W 6.53621e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.29× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00298 ± 3.45977e-05 (W 2.50998e-05) | 0.00288 ± 2.3094e-05 (W 2e-05) | 0.00242 ± 1e-05 (W 9.1214e-06) | · | 🔴 colmat 1.23× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00456 ± 1.52753e-05 (W 2.88998e-05) | 0.00446 ± 3.21455e-05 (W 1.41421e-05) | 0.00366 ± 5.7735e-06 (W 1.35351e-05) | · | 🔴 colmat 1.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010709 ± 0.0003526 (W 0.000160693) | 0.01041 ± 7.76745e-05 (W 0.000656197) | 0.01094 ± 3.05505e-05 (W 1.76153e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.029449 ± 0.000276225 (W 0.000843681) | 0.02803 ± 0.000457701 (W 0.00018918) | 0.037349 ± 0.00010504 (W 9.66292e-05) | · | 🔵 colmat 1.27× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00679 ± 1e-05 (W 3.52732e-05) | 0.00585 ± 1e-05 (W 2.80393e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00815 ± 4.04145e-05 (W 4.3188e-05) | 0.00688 ± 5.7735e-06 (W 3.02357e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02276 ± 0.00010065 (W 0.000117091) | 0.023049 ± 0.000120139 (W 0.000583525) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025239 ± 0.000138337 (W 8.66268e-05) | 0.025379 ± 0.00221577 (W 0.000420821) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.044048 ± 0.000286409 (W 0.000239606) | 0.048788 ± 8.96289e-05 (W 0.000713036) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057088 ± 0.000332281 (W 0.00171172) | 0.061088 ± 0.000193993 (W 0.000217325) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.071788 ± 0.000483929 (W 0.000413914) | 0.088907 ± 0.000317857 (W 0.000541066) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.082078 ± 0.000252528 (W 0.000300833) | 0.100507 ± 8.44808e-05 (W 0.000969099) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.255782 ± 0.00126083 (W 0.00192095) | 0.381917 ± 0.00130495 (W 0.0148542) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.450136 ± 0.00118614 (W 0.00309865) | 0.413647 ± 0.0151151 (W 0.0138706) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.92844 ± 0.00194482 (W 0.00415101) | 1.57669 ± 0.0233972 (W 0.0298178) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.75683 ± 0.00509604 (W 0.00428081) | 1.66056 ± 0.0228669 (W 0.0320772) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00932 ± 0.000584494 (W 2.92455e-05) | 0.031499 ± 0.000378065 (W 0.000522226) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040819 ± 0.000440719 (W 5.92132e-05) | 0.139796 ± 0.00197555 (W 0.000904917) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.123396 ± 0.00040501 (W 9.47101e-05) | 0.271532 ± 0.00435823 (W 0.00177581) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.187034 ± 0.000949438 (W 0.000835207) | 0.398077 ± 0.0108559 (W 0.00310892) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 0.545303 ± 0.0013299 (W 0.00156323) | 1.22985 ± 0.0135354 (W 0.0112682) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.63879 ± 0.00468271 (W 0.00556737) | 3.73639 ± 0.0329962 (W 0.0261157) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.392388 ± 0.00175741 (W 0.00202698) | 0.818164 ± 0.00883839 (W 0.00193595) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 5.99176 ± 0.00487374 (W 0.00806133) | 14.0339 ± 0.0224117 (W 0.0394552) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.13181 ± 0.00469899 (W 0.00842564) | 4.47004 ± 0.123261 (W 0.0895548) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.156565 ± 0.000333242 (W 0.000138672) | 0.289071 ± 0.00568707 (W 0.00669953) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021439 ± 0.000128946 (W 2.3586e-05) | 0.045378 ± 0.000740849 (W 0.000919676) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02312 ± 0.000135277 (W 5.62254e-05) | 0.047108 ± 0.000430968 (W 0.00051963) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.072297 ± 0.00251065 (W 0.000148341) | 0.173754 ± 0.00130738 (W 0.00132556) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.076767 ± 0.000527273 (W 0.000232296) | 0.178604 ± 0.000572547 (W 0.00182035) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.181025 ± 0.000775519 (W 0.00103455) | 0.33757 ± 0.00793331 (W 0.00273943) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.212223 ± 0.00161929 (W 0.00182146) | 0.367279 ± 0.00462628 (W 0.00306127) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.277361 ± 0.000420278 (W 0.000838797) | 0.514634 ± 0.00875363 (W 0.00295933) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.348549 ± 0.00122904 (W 0.00176975) | 0.576582 ± 0.0110804 (W 0.00206996) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.744727 ± 0.000999285 (W 0.00134732) | 1.57807 ± 0.0533099 (W 0.0100394) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 1.083 ± 0.00128859 (W 0.00250593) | 1.69274 ± 0.0245581 (W 0.0312828) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.77861 ± 0.000978724 (W 0.00470812) | 5.55384 ± 0.0260594 (W 0.0511128) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.0242 ± 0.0129657 (W 0.00624434) | 5.9587 ± 0.508268 (W 0.440109) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.481615 ± 0.000984343 (W 0.00154925) | 0.957419 ± 0.0142488 (W 0.00491936) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.694818 ± 0.009799 (W 0.00673881) | 1.03069 ± 0.0296048 (W 0.0281511) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 10.1457 ± 0.0729522 (W 0.018595) | 19.987 ± 0.121052 (W 0.0940387) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 13.6622 ± 0.0705708 (W 0.0181163) | 20.9811 ± 0.0463908 (W 0.411231) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.34686 ± 0.0294269 (W 0.0106645) | 4.73251 ± 0.0209955 (W 0.146826) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.60694 ± 0.014577 (W 0.00650847) | 5.05993 ± 0.157629 (W 0.103376) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.174515 ± 0.000297977 (W 0.000784876) | 0.31122 ± 0.00404073 (W 0.00536203) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.193024 ± 0.000776595 (W 0.00081678) | 0.33557 ± 0.00206348 (W 0.00383483) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040098 ± 5.74195e-05 (W 7.49553e-05) | 0.078308 ± 0.000169638 (W 0.000101908) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040739 ± 0.00024023 (W 0.000101972) | 0.078377 ± 0.000175605 (W 7.07057e-05) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.150086 ± 0.00042604 (W 0.000363984) | 0.293551 ± 0.000329292 (W 0.000914689) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.150075 ± 0.000581578 (W 0.000354326) | 0.293021 ± 0.000326548 (W 0.000870548) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.368378 ± 0.000909799 (W 0.00105634) | 0.679559 ± 0.000220568 (W 0.00130092) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.368549 ± 0.001182 (W 0.00103591) | 0.687288 ± 0.00460929 (W 0.00135077) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.684728 ± 0.00398323 (W 0.00154729) | 1.19741 ± 0.00435322 (W 0.00442258) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.685568 ± 0.000924626 (W 0.00192817) | 1.19426 ± 0.00295148 (W 0.00212113) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.80724 ± 0.110987 (W 0.0197946) | 6.31376 ± 0.0261963 (W 0.0107304) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 2.79609 ± 0.0328142 (W 0.106287) | 6.32584 ± 0.0296945 (W 0.00951745) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.2234 ± 0.131037 (W 0.259452) | 25.8113 ± 0.388867 (W 0.0323839) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.2517 ± 0.0703015 (W 0.251347) | 25.69 ± 0.0821842 (W 0.0131371) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.621769 ± 0.00199234 (W 0.00208322) | 1.14944 ± 0.00797556 (W 0.00305243) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.623551 ± 0.00184962 (W 0.000809396) | 1.15583 ± 0.00168844 (W 0.00542694) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.1499 ± 0.0722549 (W 0.0642867) | 20.7314 ± 0.0870282 (W 0.0538249) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.1793 ± 0.0481728 (W 0.115369) | 20.7494 ± 0.00898461 (W 0.0815276) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.1107 ± 0.0621471 (W 0.0854932) | 24.8539 ± 0.0159564 (W 0.0554226) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.1277 ± 0.0223347 (W 0.11994) | 24.7959 ± 0.065956 (W 0.0388105) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.662359 ± 0.00115075 (W 0.00318171) | 1.19939 ± 0.00762268 (W 0.00714112) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.667229 ± 0.0034211 (W 0.00439065) | 1.19275 ± 0.00679314 (W 0.00371571) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100037 ± 0.000634011 (W 0.000180083) | 0.113967 ± 0.000315647 (W 0.00103214) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100827 ± 0.00107539 (W 0.000136555) | 0.115106 ± 0.000635576 (W 0.00023824) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.302901 ± 0.000982904 (W 0.00133602) | 0.424617 ± 0.000946425 (W 0.00136325) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.304841 ± 0.0022196 (W 0.000938987) | 0.426786 ± 0.00183576 (W 0.00105038) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.620281 ± 0.00271208 (W 0.00295767) | 1.20715 ± 0.00116605 (W 0.00212335) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.6222 ± 0.00431765 (W 0.00126915) | 1.21157 ± 0.00267681 (W 0.003136) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.08308 ± 0.00104312 (W 0.00390218) | 1.58795 ± 0.00239627 (W 0.00471617) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.08574 ± 0.00390777 (W 0.00186527) | 1.60278 ± 0.00892205 (W 0.00396881) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 3.82619 ± 0.0136329 (W 0.0228323) | 7.98595 ± 0.0236647 (W 0.0155779) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 3.83736 ± 0.00514238 (W 0.0304027) | 8.0066 ± 0.0076498 (W 0.0231373) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 16.1001 ± 0.132667 (W 0.191657) | 32.4016 ± 0.430749 (W 0.048776) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 16.3445 ± 0.151716 (W 0.225254) | 32.5611 ± 0.326986 (W 0.0572344) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.834764 ± 0.00146433 (W 0.00145295) | 1.45923 ± 0.00290995 (W 0.00318546) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.845184 ± 0.00149231 (W 0.00211588) | 1.46999 ± 0.00400301 (W 0.00588632) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 14.7848 ± 0.0556717 (W 0.0888462) | 28.7566 ± 0.0254682 (W 0.121992) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.0383 ± 0.0435204 (W 0.093357) | 28.9278 ± 0.918158 (W 2.53633) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 19.0091 ± 0.0539569 (W 0.100999) | 32.9438 ± 0.20832 (W 0.146688) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.2218 ± 0.0986925 (W 0.0923463) | 33.2526 ± 0.0198087 (W 0.167749) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.897862 ± 0.00570779 (W 0.00318693) | 1.50626 ± 0.0093286 (W 0.00816271) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.903682 ± 0.003242 (W 0.00399427) | 1.49189 ± 0.00406323 (W 0.0325528) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047578 ± 8.59089e-05 (W 0.000158746) | 0.069158 ± 0.000133167 (W 8.04748e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047988 ± 9.39521e-05 (W 0.000113962) | 0.069188 ± 0.000137961 (W 0.00125948) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.135226 ± 0.000431084 (W 0.000794852) | 0.257012 ± 0.000265877 (W 0.00139271) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.135806 ± 0.000157162 (W 0.000369998) | 0.257782 ± 0.000970618 (W 0.000892349) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.288601 ± 0.000755932 (W 0.00145486) | 0.579622 ± 0.000804135 (W 0.00156145) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.289971 ± 0.000482753 (W 0.00132951) | 0.581182 ± 0.00609783 (W 0.00130795) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.470655 ± 0.000389923 (W 0.00138767) | 1.16856 ± 0.00207181 (W 0.00456744) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.471145 ± 0.000999467 (W 0.00223154) | 1.17239 ± 0.0018108 (W 0.00373414) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.52164 ± 0.0039302 (W 0.00137392) | 4.09971 ± 0.00562594 (W 0.0080953) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.5253 ± 0.00392863 (W 0.00186931) | 4.09539 ± 0.00561239 (W 0.0184186) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.80329 ± 0.006183 (W 0.00779768) | 13.8392 ± 0.039194 (W 0.0482798) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 5.8484 ± 0.00695082 (W 0.0104134) | 13.9687 ± 0.0416413 (W 0.0496427) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00696 ± 7.02377e-05 (W 0.000119038) | 0.00941 ± 1.73205e-05 (W 5.50454e-05) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00695 ± 0.000130512 (W 0.000147953) | 0.009489 ± 5.22526e-05 (W 6.28753e-05) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01576 ± 8.7178e-05 (W 0.000226436) | 0.021609 ± 0.000115052 (W 0.000194472) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0157 ± 4.04145e-05 (W 0.000264224) | 0.02189 ± 3.23574e-05 (W 0.000240165) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.029409 ± 0.000263881 (W 0.00021647) | 0.052528 ± 0.00017673 (W 0.0007269) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.030069 ± 6.08276e-05 (W 0.000319224) | 0.053209 ± 0.00068695 (W 0.000756836) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.055649 ± 0.000528025 (W 0.000548207) | 0.086177 ± 0.00021443 (W 0.00160315) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.055918 ± 0.00041138 (W 0.000266364) | 0.086247 ± 0.000306649 (W 0.000697015) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.232413 ± 0.00176957 (W 0.00203591) | 0.31489 ± 0.0111946 (W 0.0104803) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.234033 ± 0.000964379 (W 0.00137807) | 0.33091 ± 0.000724369 (W 0.0152647) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.51996 ± 0.00421223 (W 0.00329259) | 2.00514 ± 0.0482636 (W 0.206236) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.51957 ± 0.00151744 (W 0.00375181) | 1.99317 ± 0.257703 (W 0.263783) | - | 🔵 colmat 1.31× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.094526 ± 0.00405324 (W 0.000852529) | 0.138425 ± 0.00368521 (W 0.00448315) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.097767 ± 0.00138019 (W 0.00108025) | 0.138905 ± 0.00139536 (W 0.00602318) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.3182 ± 0.0138753 (W 0.00468246) | 4.97427 ± 0.0237701 (W 0.444879) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.32359 ± 0.00388574 (W 0.00505856) | 4.99363 ± 0.577083 (W 0.547197) | - | 🔵 colmat 1.50× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms mkl --threads 8 --label p177.6-small-mkl-t8`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261231T042001Z-p177.6-small-mkl-t8/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2949539.319 kHz, median 2969407.0 kHz; max 55.25 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 13306 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (536 sample(s) across 18 cell(s); recorded; run kept).**
</details>

# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-30T00:02:06.340620Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
- vendor arm: `aocl` 5.2.0, linked shared, kernel `blis=zen5, flame=avx512`, openmp threading, config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.77%, worst 676.79% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 166 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.29%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 5.7735e-06 (W 2.88097e-05) | 0.000969 ± 1.12694e-05 (W 2.38747e-05) | 0.00088 ± 1.52753e-05 (W 3.70135e-05) | · | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006309 ± 5.45008e-05 (W 6.44686e-05) | 0.00625 ± 4.2194e-05 (W 5.76472e-05) | 0.00587 ± 0.000117898 (W 3.67178e-05) | · | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019909 ± 6.02522e-05 (W 5.66065e-05) | 0.01989 ± 0.000132503 (W 4.79823e-05) | 0.019249 ± 8.09135e-05 (W 3.68008e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047869 ± 0.000428599 (W 0.000102997) | 0.048069 ± 6.50641e-05 (W 4.22528e-05) | 0.049118 ± 3.21455e-05 (W 0.00109802) | · | · |  |
| `gemm/192x192x192/b1` | 0.159885 ± 6e-05 (W 0.000939319) | 0.159985 ± 0.000225906 (W 0.000895165) | 0.164855 ± 0.000392598 (W 0.00125336) | · | · |  |
| `gemm/256x256x256/b1` | 0.379519 ± 0.00232971 (W 0.00155766) | 0.380098 ± 0.00419734 (W 0.00206035) | 0.398578 ± 0.00793074 (W 0.00185226) | · | · |  |
| `gemm/384x384x384/b1` | 1.25449 ± 0.00130671 (W 0.00752501) | 1.2515 ± 0.00255666 (W 0.00178518) | 1.52269 ± 0.0387569 (W 0.00472443) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.93964 ± 0.0269365 (W 0.00243317) | 2.94468 ± 0.010248 (W 0.00717708) | 5.94831 ± 0.0928992 (W 0.0126267) | · | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0722 ± 0.0384895 (W 0.00507913) | 10.1112 ± 0.0537974 (W 0.00653256) | 11.7152 ± 0.740776 (W 0.0379832) | · | 🔵 colmat 1.16× faster than `lapack-aocl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.540983 ± 0.00283021 (W 0.00336115) | 0.529423 ± 0.00871208 (W 0.00205126) | 0.361329 ± 0.000732416 (W 0.00163438) | · | 🔴 colmat 1.50× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.499015 ± 0.000787259 (W 0.00414922) | 0.502994 ± 0.00272048 (W 0.00633445) | 0.596781 ± 0.020964 (W 0.00587472) | · | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.384368 ± 0.00120683 (W 0.00177456) | 0.383608 ± 0.00771391 (W 0.00108096) | 0.394498 ± 0.00376489 (W 0.00130381) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.416187 ± 0.00403597 (W 0.00143086) | 0.415707 ± 0.00123064 (W 0.00154293) | 0.580743 ± 0.163368 (W 0.00381554) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 2.51661e-05 (W 3.04959e-05) | 0.00095 ± 5.7735e-06 (W 2.52626e-05) | 0.0009 ± 5.7735e-06 (W 3.28634e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` (marginal: spread 0.63 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00625 ± 7e-05 (W 4.52018e-05) | 0.006239 ± 3.05014e-05 (W 5.54274e-05) | 0.00581 ± 0.000129423 (W 2.19089e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01979 ± 4.51331e-05 (W 5.51924e-05) | 0.01996 ± 0.000155242 (W 4.75836e-05) | 0.019279 ± 5.7735e-06 (W 3.42826e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.048009 ± 0.000232071 (W 6.98591e-05) | 0.048038 ± 0.000266321 (W 0.000101849) | 0.049109 ± 3.19427e-05 (W 8.59552e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.160185 ± 0.000325167 (W 0.000831449) | 0.160275 ± 0.000517333 (W 0.00089073) | 0.165975 ± 0.000981183 (W 0.000957075) | · | · |  |
| `gemm/256x256x256/b1` | 0.378618 ± 0.00208313 (W 0.00141593) | 0.379818 ± 0.00183845 (W 0.00154547) | 0.394537 ± 0.0036323 (W 0.0025603) | · | · |  |
| `gemm/384x384x384/b1` | 1.255 ± 0.013715 (W 0.00141064) | 1.25664 ± 0.00343746 (W 0.00131349) | 1.5488 ± 0.0264642 (W 0.00922099) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.94807 ± 0.0111087 (W 0.00145754) | 2.94239 ± 0.00505813 (W 0.00618319) | 6.01652 ± 0.049987 (W 0.00652836) | · | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.1322 ± 0.0121198 (W 0.00793105) | 10.1308 ± 0.0358276 (W 0.00712728) | 12.3236 ± 0.302754 (W 0.0382818) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.355119 ± 0.00200725 (W 0.00166854) | 0.356099 ± 0.00241797 (W 0.00131883) | 0.366968 ± 0.00245186 (W 0.00169943) | · | · |  |
| `gemm/4096x16x240/b1` | 0.512494 ± 0.00233731 (W 0.0053438) | 0.509074 ± 0.0055731 (W 0.0030263) | 0.543223 ± 0.00748343 (W 0.0172992) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.413117 ± 0.00326894 (W 0.00188892) | 0.415057 ± 0.0025028 (W 0.00183719) | 0.614551 ± 0.144011 (W 0.00501061) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.384778 ± 0.00232752 (W 0.0013142) | 0.386947 ± 0.00367791 (W 0.00124123) | 0.392448 ± 0.000109697 (W 0.000842033) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00334 ± 4.50925e-05 (W 3.49314e-05) | 0.00328 ± 1.52753e-05 (W 2.70185e-05) | 0.00302 ± 1.1547e-05 (W 2.96648e-05) | · | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023459 ± 2.51661e-05 (W 4.79917e-05) | 0.023459 ± 4.3589e-05 (W 4.62299e-05) | 0.023629 ± 0.000130577 (W 0.0013368) | · | · |  |
| `gemm/96x96x96/b1` | 0.077627 ± 0.00025501 (W 6.10352e-05) | 0.077717 ± 0.000184609 (W 0.00110224) | 0.076447 ± 0.000550999 (W 0.000392119) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186634 ± 0.00139345 (W 0.00166677) | 0.186134 ± 0.000755246 (W 0.00160287) | 0.180914 ± 0.00111968 (W 0.0010282) | · | · |  |
| `gemm/192x192x192/b1` | 0.613352 ± 0.000665195 (W 0.00168836) | 0.614612 ± 0.00348322 (W 0.00164585) | 0.61599 ± 0.0185752 (W 0.00141062) | · | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 1.46958 ± 0.00559959 (W 0.00157208) | 1.46728 ± 0.00177778 (W 0.00167056) | 1.97288 ± 0.0209032 (W 0.00420408) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.86315 ± 0.00791438 (W 0.00939313) | 4.86071 ± 0.00805988 (W 0.00173877) | 5.38959 ± 0.0407738 (W 0.00248473) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5301 ± 0.0363155 (W 0.00484407) | 11.5411 ± 0.0154182 (W 0.00572764) | 15.5772 ± 0.24817 (W 0.0185302) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.7154 ± 0.0572083 (W 0.0299113) | 39.6761 ± 0.0431191 (W 0.0256593) | 51.4973 ± 0.249462 (W 0.0245424) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.49352 ± 0.0140237 (W 0.00129463) | 1.49772 ± 0.00976823 (W 0.00308255) | 1.43202 ± 0.00864786 (W 0.00246236) | · | · |  |
| `gemm/4096x16x240/b1` | 1.60228 ± 0.0170194 (W 0.0032111) | 1.60024 ± 0.00724576 (W 0.002813) | 1.46271 ± 0.0200348 (W 0.00213538) | · | 🔴 colmat 1.10× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.49079 ± 0.00270023 (W 0.00154425) | 1.49666 ± 0.00767819 (W 0.00192831) | 1.57274 ± 0.0048338 (W 0.00231391) | · | 🔵 colmat 1.05× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51603 ± 0.00213139 (W 0.00173973) | 1.53491 ± 0.0149134 (W 0.00195354) | 1.86885 ± 0.0130772 (W 0.00329739) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00328 ± 6.08276e-06 (W 2.50998e-05) | 0.0033 ± 2.0664e-05 (W 2.88097e-05) | 0.00302 ± 5.1316e-05 (W 2.69481e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023509 ± 0.000140607 (W 6.00433e-05) | 0.023379 ± 3.51188e-05 (W 3.999e-05) | 0.023659 ± 0.000145717 (W 4.07456e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077587 ± 0.000200101 (W 0.000195065) | 0.077347 ± 0.000244357 (W 8.96454e-05) | 0.075497 ± 0.000109302 (W 0.000378501) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.184595 ± 0.000840464 (W 0.000314134) | 0.187324 ± 0.00141086 (W 0.00123422) | 0.179734 ± 0.000941982 (W 0.00103563) | · | · |  |
| `gemm/192x192x192/b1` | 0.61762 ± 0.00246552 (W 0.00175145) | 0.615231 ± 0.00736639 (W 0.00128195) | 0.612272 ± 0.0183341 (W 0.00158839) | · | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 1.47268 ± 0.00172369 (W 0.00171028) | 1.47005 ± 0.00207179 (W 0.00165146) | 1.96206 ± 0.0200117 (W 0.00303299) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.85762 ± 0.0107027 (W 0.0049449) | 4.85923 ± 0.02623 (W 0.00280487) | 5.41068 ± 0.0304853 (W 0.00201238) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5292 ± 0.00442694 (W 0.0116869) | 11.5235 ± 0.0399751 (W 0.0105236) | 15.5647 ± 0.0737105 (W 0.0148561) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.7454 ± 0.0256697 (W 0.018268) | 39.6297 ± 0.0447907 (W 0.0521803) | 51.2358 ± 0.396424 (W 0.0233503) | · | 🔵 colmat 1.29× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35106 ± 0.00840439 (W 0.00170481) | 1.34928 ± 0.00215056 (W 0.00204413) | 1.54174 ± 0.00387191 (W 0.00188663) | · | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 1.60792 ± 0.00656471 (W 0.00313733) | 1.60658 ± 0.00415475 (W 0.00163807) | 1.59745 ± 0.0279389 (W 0.00410389) | · | · |  |
| `gemm/4096x64x64/b1` | 1.52061 ± 0.00452567 (W 0.00192914) | 1.53243 ± 0.0115678 (W 0.00175756) | 1.89173 ± 0.402707 (W 0.00374151) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.49052 ± 0.00371198 (W 0.00247093) | 1.49015 ± 0.00526506 (W 0.00141379) | 1.57221 ± 0.00944072 (W 0.00195418) | · | 🔵 colmat 1.05× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 0 (W 2.77489e-05) | 0.00054 ± 2e-05 (W 3.64692e-05) | 0.00131 ± 1.1547e-05 (W 4.01273e-05) | · | 🔵 colmat 2.34× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 5.7735e-06 (W 2.77489e-05) | 0.00304 ± 2.88675e-05 (W 2.79285e-05) | 0.00382 ± 2e-05 (W 5.74456e-05) | · | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00992 ± 7.97308e-05 (W 3.92849e-05) | 0.00985 ± 9.05373e-05 (W 3.05483e-05) | 0.010479 ± 1.78979e-05 (W 3.54993e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02453 ± 9.62306e-05 (W 0.000139532) | 0.024519 ± 0.000177764 (W 0.000133537) | 0.024799 ± 0.000277291 (W 0.000178054) | · | · |  |
| `gemm/192x192x192/b1` | 0.077698 ± 0.000318858 (W 5.84662e-05) | 0.077578 ± 0.00022723 (W 6.87263e-05) | 0.078268 ± 0.000149923 (W 0.00112732) | · | · |  |
| `gemm/256x256x256/b1` | 0.186354 ± 0.000557704 (W 0.00120007) | 0.186015 ± 0.00114328 (W 0.0015416) | 0.187975 ± 0.000216472 (W 0.0011947) | · | · |  |
| `gemm/384x384x384/b1` | 0.620632 ± 0.0237116 (W 0.00186023) | 0.633122 ± 0.0111765 (W 0.00155006) | 0.623351 ± 0.00165552 (W 0.00144235) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 1.46264 ± 0.00200139 (W 0.00205365) | 1.4647 ± 0.0018218 (W 0.00165597) | 1.45978 ± 0.00295815 (W 0.00233912) | · | · |  |
| `gemm/768x768x768/b1` | 5.08894 ± 0.0409608 (W 0.00673004) | 5.08863 ± 0.0929485 (W 0.00175578) | 5.16896 ± 0.0121151 (W 0.00268923) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.233392 ± 0.00556789 (W 0.00106099) | 0.236232 ± 0.00504223 (W 0.00165099) | 0.194164 ± 0.000359212 (W 0.00123195) | · | 🔴 colmat 1.20× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.192734 ± 0.000781046 (W 0.000954437) | 0.196184 ± 0.000195192 (W 0.00135685) | 0.192504 ± 0.000796513 (W 0.000684733) | · | · |  |
| `gemm/4096x64x64/b1` | 0.185084 ± 0.000487402 (W 0.00144714) | 0.184154 ± 0.00113062 (W 0.00127843) | 0.184944 ± 0.000265016 (W 0.00125686) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.206864 ± 0.00125163 (W 0.00130216) | 0.205514 ± 0.000598999 (W 0.00158479) | 0.226453 ± 0.00185155 (W 0.00108253) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 5.7735e-06 (W 3e-05) | 0.00052 ± 5.7735e-06 (W 3.27109e-05) | 0.00131 ± 5.7735e-06 (W 3.64692e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.38× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00307 ± 5.7735e-06 (W 2.19089e-05) | 0.00304 ± 6.08276e-06 (W 2.16795e-05) | 0.0038 ± 1.52753e-05 (W 4.39318e-05) | · | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00983 ± 2.58908e-05 (W 3.21139e-05) | 0.00984 ± 5.7735e-06 (W 3.84864e-05) | 0.01051 ± 2.08167e-05 (W 4.47012e-05) | · | 🔵 colmat 1.07× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024419 ± 0.0001405 (W 0.000140856) | 0.024399 ± 0.000225019 (W 0.000158503) | 0.02482 ± 6.67108e-05 (W 5.36209e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077698 ± 9.80833e-05 (W 5.61088e-05) | 0.077387 ± 0.000308627 (W 0.00029999) | 0.078258 ± 0.000111355 (W 0.00031842) | · | · |  |
| `gemm/256x256x256/b1` | 0.186434 ± 0.000801087 (W 0.00135947) | 0.186684 ± 0.000431393 (W 0.00135536) | 0.188844 ± 0.00105102 (W 0.00143669) | · | · |  |
| `gemm/384x384x384/b1` | 0.620952 ± 0.0019255 (W 0.00136877) | 0.6202 ± 0.0008981 (W 0.00181689) | 0.622461 ± 0.00168186 (W 0.00155664) | · | · |  |
| `gemm/512x512x512/b1` | 1.46281 ± 0.00513187 (W 0.00139123) | 1.45948 ± 0.00133426 (W 0.00169613) | 1.46306 ± 0.00193201 (W 0.00175876) | · | · |  |
| `gemm/768x768x768/b1` | 4.99644 ± 0.246321 (W 0.00383328) | 5.1049 ± 0.262775 (W 0.00356191) | 5.15287 ± 0.026545 (W 0.00277406) | · | · | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.337509 ± 0.00249618 (W 0.00132651) | 0.33554 ± 0.000455533 (W 0.00140894) | 0.248402 ± 0.0021243 (W 0.00166522) | · | 🔴 colmat 1.36× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.217143 ± 0.000450925 (W 0.00141776) | 0.218824 ± 0.00151388 (W 0.00142599) | 0.230153 ± 0.0105868 (W 0.00115036) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.206114 ± 0.000491664 (W 0.00157621) | 0.206223 ± 0.000866424 (W 0.00123085) | 0.228193 ± 0.0031836 (W 0.00121371) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.184174 ± 0.00123108 (W 0.00129791) | 0.186094 ± 0.000493862 (W 0.00132504) | 0.185004 ± 0.00146519 (W 0.00109561) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00164 ± 1.1547e-05 (W 3.44413e-05) | 0.00162 ± 2e-05 (W 3.39116e-05) | 0.00169 ± 0 (W 2.91548e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012199 ± 1.78979e-05 (W 4.52913e-05) | 0.01225 ± 0.00011185 (W 3.04844e-05) | 0.01131 ± 5.74485e-05 (W 3.37239e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038729 ± 5e-05 (W 5.46827e-05) | 0.038689 ± 7.0946e-05 (W 0.000104825) | 0.038929 ± 0.000264456 (W 0.000642593) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090808 ± 0.000178979 (W 8.00519e-05) | 0.090687 ± 0.000161967 (W 0.000101143) | 0.093307 ± 0.000693686 (W 0.000991218) | · | · |  |
| `gemm/192x192x192/b1` | 0.305641 ± 0.00090015 (W 0.00152452) | 0.30557 ± 0.000729109 (W 0.00178424) | 0.303611 ± 0.00110002 (W 0.00132324) | · | · |  |
| `gemm/256x256x256/b1` | 0.734307 ± 0.00119685 (W 0.0016443) | 0.732377 ± 0.00159004 (W 0.00189724) | 0.725447 ± 0.00236308 (W 0.00136892) | · | · |  |
| `gemm/384x384x384/b1` | 2.43447 ± 0.00433936 (W 0.0057878) | 2.43207 ± 0.00472696 (W 0.00235586) | 2.42187 ± 0.00522675 (W 0.00213478) | · | · |  |
| `gemm/512x512x512/b1` | 5.73458 ± 0.00883001 (W 0.00236363) | 5.74312 ± 0.00734396 (W 0.00612716) | 14.6062 ± 0.0236206 (W 0.0122253) | · | 🔵 colmat 2.55× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5473 ± 0.0121282 (W 0.00904775) | 19.5578 ± 0.0103081 (W 0.0250068) | 19.8007 ± 0.0174425 (W 0.0100604) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.766776 ± 0.0100075 (W 0.00208534) | 0.762266 ± 0.00474735 (W 0.00157001) | 0.683708 ± 0.00224039 (W 0.00162047) | · | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.803356 ± 0.00513859 (W 0.000969392) | 0.800715 ± 0.000383002 (W 0.00215207) | 0.754176 ± 0.0313677 (W 0.00863594) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.769096 ± 0.00282681 (W 0.00150418) | 0.770046 ± 0.00102477 (W 0.00112444) | 0.728177 ± 0.00654607 (W 0.00162578) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.762126 ± 0.00827172 (W 0.00131747) | 0.766516 ± 0.0045792 (W 0.00141032) | 0.94447 ± 0.0198749 (W 0.00298384) | · | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00164 ± 1.1547e-05 (W 3.53553e-05) | 0.00162 ± 1.1547e-05 (W 2.19089e-05) | 0.00171 ± 2.3094e-05 (W 3.56371e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012189 ± 3.01164e-05 (W 4.43543e-05) | 0.01234 ± 9.29157e-05 (W 3.75406e-05) | 0.01137 ± 4.04145e-05 (W 2.42343e-05) | · | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038739 ± 5.50757e-05 (W 3.76723e-05) | 0.038709 ± 3.45977e-05 (W 3.40617e-05) | 0.038849 ± 8.14453e-05 (W 7e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091137 ± 0.000240105 (W 6.83374e-05) | 0.090667 ± 0.000152775 (W 6.91759e-05) | 0.093737 ± 0.000349476 (W 0.000432299) | · | · |  |
| `gemm/192x192x192/b1` | 0.30639 ± 0.00139155 (W 0.00144233) | 0.305631 ± 0.000772101 (W 0.00146365) | 0.303811 ± 0.000914677 (W 0.00143576) | · | · |  |
| `gemm/256x256x256/b1` | 0.732897 ± 0.00116518 (W 0.00185276) | 0.731077 ± 0.000675599 (W 0.00137728) | 0.726827 ± 0.00654192 (W 0.00157437) | · | · |  |
| `gemm/384x384x384/b1` | 2.43646 ± 0.00123135 (W 0.00163693) | 2.44088 ± 0.00816186 (W 0.00623506) | 2.42031 ± 0.00350786 (W 0.00175737) | · | · |  |
| `gemm/512x512x512/b1` | 5.75494 ± 0.0149064 (W 0.00626298) | 5.73037 ± 0.0112556 (W 0.00251588) | 14.5519 ± 0.340832 (W 0.0113767) | · | 🔵 colmat 2.53× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5824 ± 0.0623123 (W 0.012999) | 19.6088 ± 0.105092 (W 0.0242914) | 19.9105 ± 0.137826 (W 0.0103141) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.796545 ± 0.00108339 (W 0.00171238) | 0.795955 ± 0.00140301 (W 0.00197816) | 0.686058 ± 0.000587095 (W 0.00148438) | · | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.801576 ± 0.00456207 (W 0.00129522) | 0.802795 ± 0.00408149 (W 0.00164743) | 0.846603 ± 0.00875063 (W 0.00173111) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.761146 ± 0.00782444 (W 0.00157343) | 0.762486 ± 0.0111247 (W 0.00224423) | 0.95063 ± 0.0267712 (W 0.00324836) | · | 🔵 colmat 1.25× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.770516 ± 0.00729993 (W 0.00155985) | 0.769555 ± 0.00195886 (W 0.00108896) | 0.730897 ± 0.00129841 (W 0.00110584) | · | 🔴 colmat 1.05× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00464 ± 9.50438e-05 (W 3.84083e-05) | 0.00531 ± 0.000299812 (W 3.9105e-05) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00601 ± 9.07377e-05 (W 7.91593e-05) | 0.00499 ± 0.000284488 (W 2.1429e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.015289 ± 0.000237557 (W 2.48857e-05) | 0.021909 ± 0.000217141 (W 7.89892e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01993 ± 0.000230059 (W 0.00103426) | 0.016909 ± 7.81025e-05 (W 0.000100674) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.033629 ± 0.000391535 (W 0.000101143) | 0.051499 ± 0.000670918 (W 0.0001368) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048679 ± 0.000531539 (W 0.000259885) | 0.041569 ± 0.000181934 (W 0.00147104) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.060908 ± 0.000243311 (W 0.000202929) | 0.164985 ± 0.00074467 (W 0.00134808) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.075578 ± 0.000555932 (W 0.000152129) | 0.081328 ± 0.000646931 (W 0.000889652) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.285341 ± 0.00324925 (W 0.00158103) | 1.62409 ± 0.00651464 (W 0.00599061) | - | 🔵 colmat 5.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.534983 ± 0.00627505 (W 0.0019795) | 0.62237 ± 0.000623458 (W 0.00274263) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.83358 ± 0.00820564 (W 0.0054414) | 13.6851 ± 0.135545 (W 0.0320744) | - | 🔵 colmat 7.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.76149 ± 0.0430592 (W 0.00509854) | 5.30267 ± 0.00936771 (W 0.00789458) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.184754 ± 0.00224395 (W 0.00143688) | 0.553942 ± 0.00321684 (W 0.00203802) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.201513 ± 0.00133143 (W 0.00138647) | 0.285261 ± 0.00100381 (W 0.00240464) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.53671 ± 0.0103923 (W 0.0107587) | 25.026 ± 0.05581 (W 0.0314242) | - | 🔵 colmat 4.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.03049 ± 0.0449829 (W 0.0374944) | 10.0514 ± 0.0187041 (W 0.0314576) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.1297 ± 0.0493323 (W 0.00271463) | 68.9546 ± 18.4902 (W 0.106861) | - | 🔵 colmat 13.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 8.15852 ± 0.00637854 (W 0.0571168) | 18.6486 ± 71.2874 (W 0.111004) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.160605 ± 0.000575007 (W 0.000914669) | 2.09307 ± 0.00730188 (W 0.0131052) | - | 🔵 colmat 13.03× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.259692 ± 0.0018221 (W 0.00172675) | 0.31728 ± 0.00134748 (W 0.00146277) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00665 ± 4.6188e-05 (W 3.54429e-05) | 0.00592 ± 2.64575e-05 (W 2.80036e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00854 ± 0.000184636 (W 7.76479e-05) | 0.00711 ± 0.000230153 (W 0.000106575) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.031199 ± 0.000120139 (W 8.19756e-05) | 0.027839 ± 7.2111e-05 (W 4.40817e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035849 ± 0.000122202 (W 0.000157039) | 0.030859 ± 8.14064e-05 (W 7.12741e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.090518 ± 0.000611831 (W 0.00076606) | 0.079868 ± 0.00032573 (W 7.32755e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.100307 ± 0.00100321 (W 0.00149928) | 0.090427 ± 0.000310966 (W 0.00151827) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.203364 ± 0.000441962 (W 0.00161176) | 0.208773 ± 0.000724739 (W 0.000967953) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.206503 ± 0.000337032 (W 0.00107156) | 0.232333 ± 0.000171222 (W 0.00196291) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.34685 ± 0.00803088 (W 0.00265025) | 2.0925 ± 0.00453255 (W 0.00844618) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.45543 ± 0.00923732 (W 0.00276768) | 2.00607 ± 0.00922549 (W 0.00743836) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 10.4079 ± 0.0647695 (W 0.00984536) | 17.0866 ± 0.0528833 (W 0.0223164) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.8878 ± 0.0662145 (W 0.0582755) | 18.2958 ± 0.618377 (W 0.727885) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.577722 ± 0.00209909 (W 0.00189452) | 0.802244 ± 0.00449848 (W 0.00366557) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.507104 ± 0.000792864 (W 0.00172413) | 0.541983 ± 0.00186447 (W 0.00287687) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 29.6154 ± 0.104959 (W 0.0518531) | 57.4567 ± 0.069543 (W 0.0520662) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 29.0758 ± 0.0408711 (W 0.447815) | 33.866 ± 0.0710187 (W 0.0459518) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 29.4378 ± 0.0261302 (W 0.0173907) | 31.0078 ± 0.0445378 (W 0.0181948) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 34.1065 ± 1.20517 (W 0.842592) | 46.6521 ± 6.94328 (W 0.0501835) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.448446 ± 0.00128157 (W 0.00150059) | 0.512773 ± 0.000649588 (W 0.00179557) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.775956 ± 0.0154663 (W 0.00169747) | 0.825234 ± 0.00540295 (W 0.00199446) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00255 ± 1.67432e-05 (W 1.71814e-05) | 0.00272 ± 4.93288e-05 (W 8.94427e-06) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00218 ± 1.1547e-05 (W 2.80036e-05) | 0.00217 ± 2.3094e-05 (W 3.36155e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00851 ± 8.12835e-05 (W 5.43249e-05) | 0.01958 ± 4.98698e-05 (W 1.10589e-05) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00744 ± 2.64575e-05 (W 4.73202e-05) | 0.011299 ± 0.000750822 (W 4.85417e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017879 ± 0.00026839 (W 8.24215e-05) | 0.101417 ± 3.17857e-05 (W 0.000809703) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.016379 ± 0.000119626 (W 6.56529e-05) | 0.020259 ± 0.000892136 (W 9.15822e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.032209 ± 0.000195533 (W 9.95992e-05) | 0.181244 ± 0.000453586 (W 0.000949336) | - | 🔵 colmat 5.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034139 ± 0.000395769 (W 0.000293937) | 0.040799 ± 0.00132538 (W 0.000399539) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.167284 ± 0.00113421 (W 0.00153778) | 0.474915 ± 0.00107177 (W 0.0025758) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.176035 ± 0.000910692 (W 0.00129104) | 0.205774 ± 0.00321719 (W 0.00122055) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.03922 ± 0.00823628 (W 0.00126876) | 2.15203 ± 0.00935081 (W 0.00518327) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.04047 ± 0.00276626 (W 0.00238784) | 1.78626 ± 0.00527508 (W 0.00425324) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0005 ± 1e-05 (W 2.68328e-05) | 0.00045 ± 1.1547e-05 (W 1.64317e-05) | 0.00063 ± 0 (W 2.16795e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00114 ± 1e-05 (W 1.87083e-05) | 0.00104 ± 1e-05 (W 3.28634e-05) | 0.0012 ± 5.7735e-06 (W 1.78885e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00198 ± 2e-05 (W 2.50998e-05) | 0.00185 ± 2.3094e-05 (W 3.03315e-05) | 0.00179 ± 5.7735e-06 (W 1.10544e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00308 ± 3.60555e-05 (W 3.08901e-05) | 0.00286 ± 3.05505e-05 (W 3.50714e-05) | 0.0024 ± 0 (W 1.78885e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.28× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00806 ± 5e-05 (W 6.34996e-05) | 0.00761 ± 2.12211e-05 (W 6.13775e-05) | 0.00513 ± 1.73205e-05 (W 1.6947e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.57× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.031419 ± 0.00038553 (W 0.000242961) | 0.029019 ± 0.00111808 (W 0.000182546) | 0.018659 ± 0.000801332 (W 0.000143935) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.83 of the difference) | 🔴 colmat 1.68× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0048 ± 8.18535e-05 (W 2.96648e-05) | 0.005719 ± 2.66521e-05 (W 4.20262e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00678 ± 5.1316e-05 (W 3.60167e-05) | 0.00554 ± 2.51661e-05 (W 3.22831e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.014319 ± 0.000241786 (W 5.67477e-05) | 0.022949 ± 0.000103184 (W 4.16557e-05) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.020569 ± 0.000218251 (W 4.89929e-05) | 0.01762 ± 0.000241786 (W 4.95913e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.029939 ± 0.000384318 (W 6.64831e-05) | 0.051219 ± 0.000454962 (W 0.000947409) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049408 ± 8.75043e-05 (W 0.00160921) | 0.041409 ± 0.000101195 (W 0.000110979) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053959 ± 0.000509968 (W 0.000108564) | 0.121496 ± 0.00389995 (W 0.00264098) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.076367 ± 0.000615408 (W 0.000181293) | 0.107817 ± 0.000572003 (W 0.00182131) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.258491 ± 0.00186126 (W 0.0016493) | 1.18194 ± 0.023151 (W 0.00540929) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.376578 ± 0.00249789 (W 0.00225582) | 0.601501 ± 0.00143514 (W 0.0030099) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.74865 ± 0.0637773 (W 0.0031718) | 9.13663 ± 0.0531553 (W 0.0198345) | - | 🔵 colmat 5.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.03277 ± 0.0123136 (W 0.00306942) | 5.13955 ± 0.0318281 (W 0.0053275) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0128 ± 0.000237557 (W 8.99906e-05) | 0.01901 ± 0.000140536 (W 8.33805e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.045748 ± 0.000277543 (W 0.00125129) | 0.085477 ± 0.000370541 (W 0.000195883) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.088437 ± 0.000609948 (W 0.000147273) | 0.185294 ± 0.000323074 (W 0.00118298) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.151615 ± 0.0004395 (W 0.00117122) | 0.33672 ± 0.00234492 (W 0.00166876) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.795824 ± 0.00533539 (W 0.00127226) | 1.71865 ± 0.004826 (W 0.00452577) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.17391 ± 0.0697705 (W 0.00410655) | 12.4148 ± 0.0751672 (W 0.0215015) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.500845 ± 0.00327614 (W 0.00168568) | 1.16504 ± 0.00350292 (W 0.00359702) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 12.8454 ± 0.0683007 (W 0.0533523) | 46.836 ± 0.109279 (W 0.0576517) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 12.5524 ± 0.628008 (W 0.0168932) | 12.4412 ± 0.0378018 (W 0.024667) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.565653 ± 0.000213417 (W 0.00267895) | 0.578052 ± 0.0033118 (W 0.00157244) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02091 ± 0.000156462 (W 8.45352e-05) | 0.027049 ± 9.68005e-05 (W 0.000101219) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01406 ± 4.99032e-05 (W 6.54775e-05) | 0.02149 ± 0.000146323 (W 0.000255361) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.069328 ± 0.000174356 (W 0.001163) | 0.110087 ± 0.000275155 (W 0.000951746) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.049789 ± 0.00013502 (W 0.000145166) | 0.076038 ± 0.000444744 (W 0.000139145) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.136676 ± 0.00035527 (W 0.000944928) | 0.235402 ± 0.000856904 (W 0.0013038) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.138166 ± 0.000634061 (W 0.00110153) | 0.184324 ± 0.000406243 (W 0.00143155) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.255412 ± 0.000648614 (W 0.00117272) | 0.435646 ± 0.000851254 (W 0.00106765) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.285131 ± 0.000611583 (W 0.00134508) | 0.346579 ± 0.00128508 (W 0.00125157) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.37526 ± 0.0162345 (W 0.00245708) | 2.26948 ± 0.00369674 (W 0.004086) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.55562 ± 0.00960425 (W 0.00113517) | 1.6503 ± 0.0196668 (W 0.0015675) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.10224 ± 0.484121 (W 0.00849507) | 17.4723 ± 1.38748 (W 0.0268461) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 8.84652 ± 0.112461 (W 0.0131479) | 10.7325 ± 0.018979 (W 0.0126026) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.706517 ± 0.000121903 (W 0.00198492) | 1.39188 ± 0.00764622 (W 0.00244933) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.810724 ± 0.000586325 (W 0.00263024) | 0.94196 ± 0.00213751 (W 0.00261062) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 28.1782 ± 0.206723 (W 0.0515453) | 59.9711 ± 0.0164188 (W 0.0993667) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 28.179 ± 0.168853 (W 0.0430575) | 31.6764 ± 0.0624983 (W 0.0522968) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 13.0865 ± 1.42521 (W 0.0308588) | 13.7092 ± 0.60192 (W 0.0185865) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 13.2982 ± 0.105818 (W 0.784934) | 20.9865 ± 23.6882 (W 1.05831) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.587041 ± 0.000734362 (W 0.00554728) | 0.591991 ± 0.00474007 (W 0.00502534) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.379789 ± 0.00133667 (W 0.00142983) | 0.450696 ± 0.00424004 (W 0.00317458) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038799 ± 4.3589e-05 (W 0.000144015) | 0.093617 ± 0.000219393 (W 5.1672e-05) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039198 ± 0.000155725 (W 0.000146657) | 0.094007 ± 0.000287002 (W 0.000995045) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.138665 ± 0.00111176 (W 0.00117714) | 0.34261 ± 0.000359458 (W 0.00113266) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.138996 ± 0.000448531 (W 0.000192926) | 0.342649 ± 0.00134142 (W 0.00154367) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.31539 ± 0.000246002 (W 0.00137511) | 0.784455 ± 0.000375484 (W 0.00137223) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.31572 ± 0.000997261 (W 0.00125697) | 0.785483 ± 0.00103024 (W 0.00145507) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.61352 ± 0.00347887 (W 0.00242763) | 1.77541 ± 0.00472511 (W 0.00260077) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.611781 ± 0.0019591 (W 0.0021097) | 1.7793 ± 0.00500644 (W 0.00186624) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.1211 ± 0.0259138 (W 0.00801482) | 8.20314 ± 0.0306387 (W 0.0365112) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.11583 ± 0.0161599 (W 0.004353) | 8.2208 ± 0.0117479 (W 0.0112427) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 22.1832 ± 0.125779 (W 0.0510781) | 48.5285 ± 0.196115 (W 0.090334) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 22.2673 ± 0.213188 (W 0.0307549) | 48.5382 ± 0.28714 (W 0.0294434) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.584041 ± 0.00806432 (W 0.00391392) | 0.898232 ± 0.000910066 (W 0.00486423) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.581142 ± 0.00445166 (W 0.0037242) | 0.897962 ± 0.00403599 (W 0.00308464) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.0996 ± 0.0402436 (W 0.0171756) | 23.6202 ± 0.0207037 (W 0.0217805) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 18.1406 ± 0.0724213 (W 0.0282415) | 23.617 ± 0.0539108 (W 0.0304046) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.0741 ± 0.0331357 (W 0.0124486) | 19.5348 ± 0.0470197 (W 0.0195467) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.0534 ± 0.0349132 (W 0.00937041) | 19.4699 ± 0.0228281 (W 0.0154383) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.531963 ± 0.00120985 (W 0.00316211) | 0.845734 ± 0.00168454 (W 0.00300606) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.532154 ± 0.00184034 (W 0.00204229) | 0.845474 ± 0.000954353 (W 0.00196081) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095477 ± 0.000384231 (W 0.00068695) | 0.121346 ± 0.000641431 (W 9.28978e-05) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097436 ± 0.00372437 (W 0.000863832) | 0.122406 ± 0.000929534 (W 0.000127406) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.365728 ± 0.00129504 (W 0.00122014) | 0.601371 ± 0.00214814 (W 0.00108827) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.366009 ± 0.00158889 (W 0.00139795) | 0.61557 ± 0.000324513 (W 0.00206665) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.807175 ± 0.00765489 (W 0.00167828) | 1.40226 ± 0.00152706 (W 0.00154143) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.809454 ± 0.00167313 (W 0.00134602) | 1.46064 ± 0.00728551 (W 0.00172942) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.48602 ± 0.00187812 (W 0.0020623) | 2.32441 ± 0.00175898 (W 0.00253274) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.49066 ± 0.00522663 (W 0.00211251) | 2.33501 ± 0.00364267 (W 0.00275204) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.14772 ± 0.00453555 (W 0.00865803) | 11.0749 ± 0.00972105 (W 0.0044867) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.16845 ± 0.0217488 (W 0.00649312) | 11.0781 ± 0.0147389 (W 0.0113175) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 43.4117 ± 0.155272 (W 0.0294696) | 64.5288 ± 0.818094 (W 0.5867) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 43.8327 ± 0.875109 (W 0.544011) | 64.3563 ± 1.64291 (W 0.0707726) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.00638 ± 0.00308213 (W 0.00342064) | 1.40464 ± 0.00431571 (W 0.00272197) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.01039 ± 0.00252482 (W 0.00232617) | 1.41122 ± 0.00270578 (W 0.00358938) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 35.4013 ± 0.082801 (W 0.0299757) | 39.565 ± 0.109374 (W 0.0460721) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 35.6428 ± 0.0379216 (W 0.0749679) | 39.7865 ± 0.0355152 (W 0.0359529) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 31.3405 ± 0.170942 (W 0.0587556) | 35.7783 ± 0.0589914 (W 0.136191) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 31.5273 ± 0.101063 (W 0.0109528) | 35.8319 ± 0.0466409 (W 0.0150261) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.95378 ± 0.00381923 (W 0.00248032) | 1.36823 ± 0.00348085 (W 0.00217686) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.95286 ± 0.00102334 (W 0.00162524) | 1.3726 ± 0.000636216 (W 0.00108096) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.056188 ± 0.000116363 (W 9.93187e-05) | 0.075098 ± 0.000110604 (W 0.000115893) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056468 ± 0.00024173 (W 0.00022365) | 0.075747 ± 0.000215144 (W 0.000117142) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.171344 ± 0.00076023 (W 0.00127511) | 0.32051 ± 0.000850933 (W 0.000992437) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.177944 ± 0.000890618 (W 0.00156052) | 0.32069 ± 0.00026 (W 0.000854296) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.356968 ± 0.000559366 (W 0.00141844) | 0.760846 ± 0.00336061 (W 0.0013496) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.360108 ± 0.00043519 (W 0.00149413) | 0.771106 ± 0.00274171 (W 0.00209899) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.633361 ± 0.00350885 (W 0.00101374) | 1.47159 ± 0.00482924 (W 0.00269689) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.63243 ± 0.00455167 (W 0.0013413) | 1.47599 ± 0.00255208 (W 0.00143904) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.95649 ± 0.022734 (W 0.00238024) | 5.94553 ± 0.0143159 (W 0.00711264) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.98698 ± 0.0157588 (W 0.00341131) | 5.9873 ± 0.0178923 (W 0.00224279) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 17.0875 ± 0.260023 (W 0.0189476) | 29.124 ± 0.0876958 (W 0.0236266) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 17.2497 ± 0.154549 (W 0.0770453) | 28.863 ± 0.566826 (W 0.0245118) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.187664 ± 0.000200333 (W 0.00110543) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.914671 ± 0.00267425 (W 0.00137339) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.11992 ± 0.0114409 (W 0.00284001) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.14021 ± 0.0327886 (W 0.00369205) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 24.8295 ± 0.00321257 (W 0.0433718) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 172.144 ± 0.427397 (W 0.0942844) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004549 ± 3.72872e-05 (W 5.59464e-05) | 0.00441 ± 2.64575e-05 (W 3.937e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00457 ± 6.80686e-05 (W 3.20936e-05) | 0.00444 ± 4.04145e-05 (W 1.51658e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.019359 ± 9.53939e-05 (W 6.36734e-05) | 0.01901 ± 0.000223227 (W 6.66431e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.019329 ± 2.5697e-05 (W 3.74326e-05) | 0.019089 ± 0.000232616 (W 7.10085e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054349 ± 0.000332616 (W 0.00015996) | 0.053038 ± 0.000199851 (W 0.000199104) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.054148 ± 0.000260832 (W 0.000201354) | 0.052928 ± 0.000235018 (W 0.000120579) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.111016 ± 0.000775263 (W 0.00145674) | 0.111957 ± 0.000735786 (W 0.00125417) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.110706 ± 0.000498769 (W 0.000288659) | 0.111017 ± 0.000250081 (W 0.000462205) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.828584 ± 0.000913419 (W 0.0016826) | 0.796265 ± 0.00405236 (W 0.00272271) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.827974 ± 0.00221618 (W 0.00225167) | 0.795215 ± 0.00247575 (W 0.00278956) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 6.24485 ± 0.02345 (W 0.00415315) | 7.56638 ± 0.302157 (W 0.0511519) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 6.28039 ± 0.021851 (W 0.00697411) | 7.16941 ± 0.219 (W 0.00839313) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.227603 ± 0.00316266 (W 0.00284175) | 0.221783 ± 0.000416378 (W 0.00156749) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.225173 ± 0.00171001 (W 0.00257022) | 0.223053 ± 0.000599361 (W 0.00159382) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.4654 ± 0.137435 (W 0.0243457) | 13.6239 ± 0.702016 (W 0.284265) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.4767 ± 0.0312533 (W 0.0218849) | 13.4914 ± 0.708529 (W 0.0202442) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00366 ± 5.7735e-05 (W 3.62933e-05) | 0.0039 ± 2e-05 (W 2.8217e-05) | 0.00288 ± 1.73205e-05 (W 3.63208e-05) | 🔵 colmat 1.07× faster than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00455 ± 9.29157e-05 (W 6.9282e-05) | 0.00486 ± 3.21455e-05 (W 3.68944e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.0131 ± 0.00020751 (W 7.3091e-05) | 0.0141 ± 4.33628e-05 (W 0.000117547) | 0.01757 ± 0.000160126 (W 3.81484e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.015759 ± 0.000119626 (W 0.000166971) | 0.016549 ± 6.55744e-05 (W 0.0001235) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02934 ± 0.000239931 (W 0.000237032) | 0.030779 ± 0.000183576 (W 0.000132778) | 0.046828 ± 0.000674327 (W 0.000310856) | · | 🔵 colmat 1.60× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037828 ± 0.000140524 (W 0.0014821) | 0.040189 ± 6.76782e-05 (W 0.00154074) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055349 ± 0.000933553 (W 0.000264424) | 0.060088 ± 0.000545619 (W 0.000289862) | 0.079528 ± 0.000132478 (W 0.000231016) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.060188 ± 0.000610765 (W 0.000252058) | 0.066447 ± 0.000417026 (W 0.000182711) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.287781 ± 5.51392e-05 (W 0.00178534) | 0.362198 ± 0.000289742 (W 0.00198745) | 0.556422 ± 0.000849518 (W 0.00310613) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.469925 ± 0.00310969 (W 0.00272009) | 0.526843 ± 0.000827406 (W 0.00281045) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.6801 ± 0.00370633 (W 0.00347381) | 2.55486 ± 0.0130602 (W 0.00450763) | 5.84369 ± 0.0470663 (W 0.0169269) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 3.48× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.47152 ± 0.0175939 (W 0.00358043) | 3.29608 ± 0.0177225 (W 0.00360422) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.122816 ± 0.000927853 (W 0.00091084) | 0.215584 ± 0.000547997 (W 0.00131901) | 0.141156 ± 0.0011454 (W 0.000861475) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.130446 ± 0.00156666 (W 0.00107488) | 0.225023 ± 0.0010459 (W 0.00139346) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.48221 ± 0.0107775 (W 0.00345837) | 5.79638 ± 0.0142513 (W 0.00918076) | 5.43141 ± 0.0312723 (W 0.00925081) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 4.53707 ± 0.0078174 (W 0.00867901) | 5.9295 ± 0.0149352 (W 0.00735388) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.78806 ± 0.00370392 (W 0.00279197) | 7.2148 ± 0.0259529 (W 0.0106557) | 14.7236 ± 0.0432467 (W 0.0202391) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.92519 ± 0.00725472 (W 0.00953846) | 6.24076 ± 0.0160746 (W 0.0110913) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.177935 ± 0.00125868 (W 0.00115956) | 0.170854 ± 0.00229069 (W 0.00158332) | 0.136026 ± 0.00186495 (W 0.00136767) | · | 🔴 colmat 1.31× slower than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.186114 ± 0.000585295 (W 0.0014534) | 0.180045 ± 0.000599375 (W 0.000914833) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006449 ± 8.87149e-05 (W 1.75841e-05) | 0.00596 ± 2.51661e-05 (W 2.97691e-05) | 0.022899 ± 6.55515e-05 (W 3.11801e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 3.55× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00738 ± 0.000118955 (W 5.24423e-05) | 0.00695 ± 1.52753e-05 (W 0.000155815) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.031069 ± 0.000241937 (W 8.19756e-05) | 0.027989 ± 0.0128235 (W 3.74166e-05) | 0.154266 ± 0.000642897 (W 0.00116994) | · | 🔵 colmat 4.97× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031349 ± 0.000210317 (W 0.000706491) | 0.030269 ± 8.3865e-05 (W 7.32134e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.088547 ± 0.000180583 (W 0.00107342) | 0.079487 ± 0.00045094 (W 0.00200995) | 0.502394 ± 0.000794313 (W 0.00107075) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 5.67× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.091137 ± 0.000516753 (W 0.00136362) | 0.089448 ± 0.000650892 (W 0.00154899) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.205734 ± 0.00133323 (W 0.0010401) | 0.205194 ± 0.0107493 (W 0.00152882) | 1.17882 ± 0.00369502 (W 0.00142476) | · | 🔵 colmat 5.73× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.215673 ± 0.00247011 (W 0.00141245) | 0.216293 ± 0.00118277 (W 0.00117784) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.36938 ± 0.0026444 (W 0.00165955) | 1.88178 ± 0.00523963 (W 0.00590957) | 10.1349 ± 0.0652862 (W 0.0132514) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 7.40× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.36335 ± 0.0156866 (W 0.00973664) | 1.89982 ± 0.00970545 (W 0.00520808) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 11.0606 ± 0.04445 (W 0.0150738) | 15.333 ± 0.147048 (W 0.0164175) | 270.873 ± 4.4813 (W 0.338548) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 24.49× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.6385 ± 0.0570433 (W 0.0347166) | 15.0573 ± 0.0657323 (W 0.0856151) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.478525 ± 0.0030047 (W 0.00126589) | 0.527054 ± 0.000687496 (W 0.0014369) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.437496 ± 0.0017945 (W 0.00121954) | 0.486245 ± 0.000418928 (W 0.00179306) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 29.8715 ± 0.0819542 (W 0.0214435) | 30.8338 ± 0.0273193 (W 0.0231008) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 26.7888 ± 0.0352243 (W 0.0174603) | 27.5668 ± 0.095295 (W 0.0218215) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 37.3614 ± 0.0509375 (W 0.0532946) | 48.1731 ± 0.0418715 (W 0.0484317) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 30.0893 ± 0.762025 (W 0.331257) | 40.3022 ± 0.353929 (W 0.0979809) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.744676 ± 0.0182119 (W 0.0011036) | 0.724648 ± 0.00685051 (W 0.0016446) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.686448 ± 0.0164652 (W 0.00173574) | 0.678269 ± 0.00906317 (W 0.00284916) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00169 ± 1.1547e-05 (W 8.3666e-06) | 0.00184 ± 0.00012822 (W 1.30384e-05) | 0.00171 ± 2e-05 (W 3.91152e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00217 ± 2.88675e-05 (W 0.000133304) | 0.0024 ± 0.000138564 (W 3.11448e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00613 ± 5.7735e-06 (W 2.50839e-05) | 0.00876 ± 3.72872e-05 (W 3.08756e-05) | 0.0085 ± 0.00185755 (W 7.66042e-05) | 🔵 colmat 1.43× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00749 ± 2.08167e-05 (W 6.08046e-05) | 0.01008 ± 2.64575e-05 (W 3.98911e-05) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.013709 ± 6.0803e-05 (W 3.07945e-05) | 0.016229 ± 0.000898402 (W 3.76869e-05) | 0.01703 ± 0.000199575 (W 0.00107668) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.63 of the difference) | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01647 ± 7.0946e-05 (W 6.87772e-05) | 0.01902 ± 0.000869178 (W 6.0144e-05) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.026259 ± 0.000355528 (W 9.21857e-05) | 0.033829 ± 8.544e-05 (W 0.000116748) | 0.031229 ± 0.000626924 (W 0.000125419) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.03077 ± 9.31504e-05 (W 0.000119529) | 0.038169 ± 0.000213542 (W 0.000102495) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.137246 ± 0.000910897 (W 0.000921253) | 0.152885 ± 0.00195215 (W 0.00123955) | 0.146835 ± 0.00377173 (W 0.00110995) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.74 of the difference) |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.149525 ± 0.000486179 (W 0.00144491) | 0.164855 ± 0.00341729 (W 0.00115474) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.95116 ± 0.00417684 (W 0.00118168) | 0.976159 ± 0.00726551 (W 0.00225654) | 0.816594 ± 0.00789788 (W 0.00177656) | · | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.93435 ± 0.00222307 (W 0.00058034) | 0.97442 ± 0.00281625 (W 0.00106686) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00055 ± 5.7735e-06 (W 1.81659e-05) | 0.00052 ± 0 (W 1.14018e-05) | 0.00052 ± 5.7735e-06 (W 1.34164e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.61 of the difference) | 🔴 colmat 1.06× slower than `lapack-aocl` (marginal: spread 0.61 of the difference) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00132 ± 1.1547e-05 (W 2.07364e-05) | 0.00124 ± 2.08167e-05 (W 1.67332e-05) | 0.00098 ± 4.50925e-05 (W 3.42053e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00268 ± 2e-05 (W 3.42082e-05) | 0.00251 ± 5.7735e-06 (W 2.2786e-05) | 0.00143 ± 5.7735e-06 (W 2.70185e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00366 ± 4.08697e-05 (W 5.30961e-05) | 0.0035 ± 0.000124231 (W 2.94958e-05) | 0.00196 ± 5.7735e-06 (W 1.94936e-05) | · | 🔴 colmat 1.87× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00854 ± 1.52753e-05 (W 7.03015e-05) | 0.00823 ± 2.08167e-05 (W 4.16917e-05) | 0.00405 ± 0.00017088 (W 4.68316e-05) | · | 🔴 colmat 2.11× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.033809 ± 0.000525008 (W 0.000228517) | 0.031279 ± 0.0025549 (W 0.000264008) | 0.017539 ± 0.000109697 (W 0.000897613) | · | 🔴 colmat 1.93× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00422 ± 9.58662e-05 (W 3.92326e-05) | 0.00415 ± 4.20357e-05 (W 4.3292e-05) | 0.0032 ± 1.1547e-05 (W 4.15933e-05) | · | 🔴 colmat 1.32× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005329 ± 6.30106e-05 (W 4.42176e-05) | 0.00525 ± 2.5632e-05 (W 1.48054e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01361 ± 8.11193e-05 (W 2.51058e-05) | 0.01423 ± 0.00012897 (W 4.65972e-05) | 0.0165 ± 0.000271091 (W 5.26146e-05) | · | 🔵 colmat 1.21× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.015949 ± 0.000190867 (W 5.74047e-05) | 0.01661 ± 9.60052e-05 (W 5.90957e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029639 ± 0.000176163 (W 5.31037e-05) | 0.031019 ± 7.76745e-05 (W 0.000115888) | 0.041639 ± 0.000491464 (W 7.88879e-05) | · | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.039429 ± 0.00142019 (W 0.00155365) | 0.039899 ± 0.000320828 (W 0.00205742) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053728 ± 0.000443528 (W 0.000142545) | 0.057549 ± 0.000721961 (W 0.000162201) | 0.069937 ± 0.00064557 (W 0.000289576) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.058658 ± 0.000797266 (W 0.000143108) | 0.090317 ± 0.000367151 (W 0.000269539) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.277411 ± 0.000315647 (W 0.00130855) | 0.31249 ± 0.00131081 (W 0.00191367) | 0.266562 ± 0.00150944 (W 0.00166553) | 🔵 colmat 1.13× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.30365 ± 6.12127e-05 (W 0.00138905) | 0.505084 ± 0.00146292 (W 0.00217906) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.66268 ± 0.000766223 (W 0.002302) | 2.40991 ± 0.013474 (W 0.0041613) | 1.88594 ± 0.0714507 (W 0.0059925) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` (marginal: spread 0.61 of the difference) | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.72806 ± 0.00263022 (W 0.0020359) | 3.14248 ± 0.0069418 (W 0.00325305) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00579 ± 0.000102632 (W 5.66321e-05) | 0.01222 ± 7e-05 (W 0.000106425) | 0.00473 ± 1e-05 (W 2.78604e-05) | 🔵 colmat 2.11× faster than `faer` | 🔴 colmat 1.22× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020759 ± 5.56776e-05 (W 7.25548e-05) | 0.050059 ± 0.000492392 (W 0.000167724) | 0.024679 ± 0.000188237 (W 0.000142131) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.051788 ± 9.03715e-05 (W 0.00106716) | 0.105377 ± 0.000676558 (W 0.000199364) | 0.075387 ± 0.000547729 (W 6.87408e-05) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107257 ± 0.000447706 (W 0.000186942) | 0.172794 ± 0.001071 (W 0.000847331) | 0.413616 ± 0.00294345 (W 0.000953476) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 3.86× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.64558 ± 0.00197193 (W 0.00207308) | 0.700558 ± 0.00291143 (W 0.00171251) | 1.84374 ± 0.0148708 (W 0.00222034) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 3.41144 ± 0.0112048 (W 0.00494937) | 3.61547 ± 0.0572021 (W 0.00193086) | 9.51006 ± 0.0388829 (W 0.0177633) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.33995 ± 0.00292939 (W 0.00135275) | 0.436756 ± 0.00204164 (W 0.00181773) | 0.400177 ± 0.00256773 (W 0.00552919) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 10.1957 ± 0.0138677 (W 0.0060416) | 11.1403 ± 0.00834637 (W 0.0181213) | 12.9109 ± 0.0855284 (W 0.0151459) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 10.0644 ± 0.0312012 (W 0.0105463) | 9.87623 ± 0.0289944 (W 0.00733856) | 53.9575 ± 0.140044 (W 0.0711602) | · | 🔵 colmat 5.36× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.288651 ± 0.00084388 (W 0.00110383) | 0.277552 ± 0.00167815 (W 0.00116974) | 0.680359 ± 0.0122671 (W 0.00356409) | · | 🔵 colmat 2.36× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01124 ± 2.82902e-05 (W 2.83602e-05) | 0.019729 ± 0.000191312 (W 7.36702e-05) | 0.01167 ± 1.52753e-05 (W 4.342e-05) | 🔵 colmat 1.76× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012689 ± 4.74377e-05 (W 7.40831e-05) | 0.02137 ± 0.000131112 (W 8.26511e-05) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.042239 ± 0.00021166 (W 7.75513e-05) | 0.070758 ± 0.000505487 (W 0.000120097) | 0.079247 ± 0.00038527 (W 0.00109749) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.045388 ± 0.000211346 (W 0.000116118) | 0.074048 ± 0.000768397 (W 0.000170092) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.105127 ± 0.000245832 (W 0.000897073) | 0.154795 ± 0.00210849 (W 0.00096395) | 0.170904 ± 0.000919063 (W 0.00117883) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.127816 ± 0.000395395 (W 0.00125145) | 0.178903 ± 0.00141901 (W 0.00150838) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.213243 ± 0.000603987 (W 0.000556963) | 0.275571 ± 0.0009847 (W 0.0013811) | 0.673219 ± 0.00015 (W 0.00431147) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.267922 ± 0.000156558 (W 0.00198319) | 0.33065 ± 0.00237457 (W 0.00171615) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.20017 ± 0.00770871 (W 0.00159524) | 1.25437 ± 0.0100176 (W 0.00171509) | 3.26546 ± 0.00376064 (W 0.00709808) | · | 🔵 colmat 2.72× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.47491 ± 0.0155531 (W 0.00251852) | 1.542 ± 0.00661218 (W 0.00276809) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.4388 ± 0.0172893 (W 0.00613653) | 7.89394 ± 0.159377 (W 0.00556509) | 20.9814 ± 0.0507529 (W 0.0259302) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 2.82× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 8.4646 ± 0.080466 (W 0.00911872) | 8.91883 ± 0.107567 (W 0.00532361) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.582532 ± 0.00413299 (W 0.00148237) | 0.671139 ± 0.00459415 (W 0.0012753) | 0.857153 ± 0.00464125 (W 0.00608668) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.739376 ± 0.00593949 (W 0.00226376) | 0.890171 ± 0.00285382 (W 0.00342798) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 24.6455 ± 0.0937989 (W 0.046823) | 23.9992 ± 0.0179467 (W 0.014812) | 32.9114 ± 0.0502215 (W 0.04273) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 26.6469 ± 0.153819 (W 0.0364552) | 27.3217 ± 0.0326706 (W 0.015847) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.5849 ± 0.0231333 (W 0.00413108) | 10.4244 ± 0.00827764 (W 0.0113677) | 54.981 ± 0.0200997 (W 0.0786409) | · | 🔵 colmat 5.19× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.9723 ± 0.102556 (W 0.0433286) | 10.8341 ± 0.0306622 (W 0.0477215) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.306531 ± 0.00154 (W 0.00114033) | 0.29246 ± 0.00121452 (W 0.00142036) | 0.707329 ± 0.00166959 (W 0.00547083) | · | 🔵 colmat 2.31× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.30965 ± 0.00123615 (W 0.00185555) | 0.301621 ± 0.00169316 (W 0.00197029) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038869 ± 0.000308923 (W 0.000719881) | 0.094997 ± 0.000162891 (W 0.00116669) | 0.079387 ± 0.000151327 (W 5.03815e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.039288 ± 0.000291216 (W 9.3093e-05) | 0.094787 ± 0.000117189 (W 0.00131264) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.139965 ± 0.000547747 (W 0.00125888) | 0.356659 ± 0.000337491 (W 0.000954342) | 0.142085 ± 0.000460905 (W 0.00116602) | 🔵 colmat 2.55× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.140545 ± 0.000555011 (W 0.00112822) | 0.356019 ± 0.000116367 (W 0.00139219) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.323199 ± 0.000597746 (W 0.00133052) | 0.789145 ± 0.00108645 (W 0.00105213) | 0.340369 ± 0.00372574 (W 0.000857251) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.3235 ± 0.000961248 (W 0.000872801) | 0.788565 ± 0.000478792 (W 0.00117074) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.598701 ± 0.00110654 (W 0.00126898) | 1.72291 ± 0.00163836 (W 0.00224562) | 0.680438 ± 0.00248655 (W 0.000925097) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.599161 ± 0.0009517 (W 0.00141766) | 1.72789 ± 0.00444864 (W 0.00256883) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.01655 ± 0.00625747 (W 0.00319508) | 8.10027 ± 0.0109609 (W 0.00760249) | 4.00162 ± 0.043717 (W 0.00952984) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.01687 ± 0.00422514 (W 0.00356434) | 8.09315 ± 0.013823 (W 0.0139217) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 18.9442 ± 0.0978783 (W 0.0194634) | 45.1925 ± 0.284837 (W 0.0442473) | 29.6506 ± 0.256059 (W 0.0180824) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 18.9303 ± 0.159427 (W 0.0112247) | 45.2506 ± 0.267795 (W 0.0294333) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.531403 ± 0.00170167 (W 0.00165286) | 0.839263 ± 0.00189388 (W 0.00494087) | 0.61401 ± 0.00119468 (W 0.00409451) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.530553 ± 0.00296595 (W 0.00131201) | 0.841703 ± 0.0150985 (W 0.00472872) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.9881 ± 0.015514 (W 0.0129498) | 19.532 ± 0.0287524 (W 0.0234769) | 19.3883 ± 0.0970627 (W 0.0426254) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.0463 ± 0.018167 (W 0.0154732) | 19.4998 ± 0.0233405 (W 0.0230937) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.0214 ± 0.0430054 (W 0.0221323) | 23.6629 ± 0.0212561 (W 0.0175988) | 41.3546 ± 0.205346 (W 0.0553084) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 17.992 ± 0.0526537 (W 0.026715) | 23.6778 ± 0.0415932 (W 0.0237562) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.580312 ± 0.00215602 (W 0.00463835) | 0.887752 ± 0.00247655 (W 0.00312378) | 1.3609 ± 0.00393617 (W 0.0114543) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.578392 ± 0.00317631 (W 0.00475859) | 0.885562 ± 0.00138857 (W 0.0035254) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.096607 ± 0.00049689 (W 0.000198167) | 0.122826 ± 0.000771492 (W 0.000295842) | 0.112626 ± 0.000143377 (W 7.07128e-05) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097667 ± 0.000344287 (W 0.000211285) | 0.123706 ± 0.000720578 (W 0.00122798) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.371368 ± 0.000522214 (W 0.00140262) | 0.63109 ± 0.00114484 (W 0.00128198) | 0.411317 ± 0.00119875 (W 0.00150901) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.371398 ± 0.000879727 (W 0.00116682) | 0.64569 ± 0.00480837 (W 0.00272159) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.811834 ± 0.0030867 (W 0.00138902) | 1.40054 ± 0.00182073 (W 0.00544131) | 0.869522 ± 0.00430809 (W 0.000723547) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.814745 ± 0.00222913 (W 0.00152896) | 1.45815 ± 0.00501675 (W 0.0044465) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.47287 ± 0.00691114 (W 0.00123788) | 2.32492 ± 0.00699072 (W 0.00152853) | 1.72772 ± 0.00503471 (W 0.00448691) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.48247 ± 0.00861681 (W 0.001427) | 2.33066 ± 0.00252122 (W 0.00321705) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.08374 ± 0.0210567 (W 0.0080599) | 11.0082 ± 0.0333433 (W 0.0105281) | 8.99817 ± 0.0165136 (W 0.0138987) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 7.10596 ± 0.0110374 (W 0.00803708) | 11.0404 ± 0.0303148 (W 0.0208497) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 41.5864 ± 0.353559 (W 0.051655) | 62.2931 ± 0.330236 (W 0.0510929) | 67.6968 ± 0.463357 (W 0.0674116) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 41.8915 ± 0.239831 (W 0.0678042) | 62.496 ± 0.440126 (W 0.0580095) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.960419 ± 0.00343211 (W 0.00160353) | 1.37001 ± 0.00188959 (W 0.00229639) | 1.44122 ± 0.0027104 (W 0.0060545) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.95833 ± 0.00425962 (W 0.00169048) | 1.37468 ± 0.00130621 (W 0.00206307) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 31.4486 ± 0.0463138 (W 0.0234258) | 35.8374 ± 0.0449018 (W 0.0289118) | 54.2679 ± 1.17959 (W 0.696425) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 31.6051 ± 0.0626112 (W 0.0230935) | 35.9182 ± 0.0333443 (W 0.0366357) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 35.4198 ± 0.0743883 (W 0.0339416) | 39.5694 ± 0.128992 (W 0.0490587) | 88.4518 ± 0.258288 (W 3.53112) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 35.6493 ± 0.0933516 (W 0.0748037) | 39.6575 ± 0.115704 (W 0.045019) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.00177 ± 0.00482718 (W 0.00550726) | 1.41397 ± 0.00384308 (W 0.0068129) | 2.50917 ± 0.0112435 (W 0.0118234) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.00897 ± 0.00329739 (W 0.00323509) | 1.4185 ± 0.00506096 (W 0.00304015) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.055999 ± 0.000214314 (W 7.82637e-05) | 0.075107 ± 0.000135242 (W 0.000128893) | 0.071978 ± 6.65833e-05 (W 0.000106692) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.056568 ± 0.000185203 (W 0.00110978) | 0.075478 ± 0.000439204 (W 0.000909144) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.172835 ± 0.000743297 (W 0.00109653) | 0.32028 ± 0.000890917 (W 0.0011958) | 0.476835 ± 0.00166456 (W 0.0011543) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.177305 ± 0.000673209 (W 0.000632404) | 0.32135 ± 0.0011905 (W 0.00131367) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.359439 ± 0.00116498 (W 0.00158741) | 0.759726 ± 0.000698307 (W 0.00131005) | 0.568982 ± 0.000670249 (W 0.00122559) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.359319 ± 0.000472035 (W 0.00153417) | 0.771566 ± 0.00124609 (W 0.00226074) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.62735 ± 0.00217484 (W 0.00149148) | 1.47201 ± 0.00408785 (W 0.00416406) | 1.08449 ± 0.000935724 (W 0.00279945) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.630231 ± 0.00231249 (W 0.00177348) | 1.46761 ± 0.00814667 (W 0.00190012) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.90546 ± 0.0242927 (W 0.00165482) | 5.94209 ± 0.0075755 (W 0.0042996) | 4.9343 ± 0.0117289 (W 0.00559726) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.97469 ± 0.0428031 (W 0.00523634) | 5.9257 ± 0.0220619 (W 0.00262146) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 16.8211 ± 0.126901 (W 0.0215914) | 27.9245 ± 0.210206 (W 0.0369912) | 29.9063 ± 0.158782 (W 0.0468849) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 17.2 ± 0.119834 (W 0.0299096) | 27.8376 ± 0.222873 (W 0.0715221) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.202573 ± 0.000353412 (W 0.00114101) | - | 0.200863 ± 0.000215523 (W 0.00116176) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.905621 ± 0.000819898 (W 0.00092913) | - | 0.917381 ± 0.00141105 (W 0.000436596) | - | · | `*` one row has no measurement here |
| `eig/n96/b1` | 2.95778 ± 0.00614327 (W 0.00564292) | - | 4.07654 ± 0.0233929 (W 0.00143088) | - | 🔵 colmat 1.38× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 4.99133 ± 0.01131 (W 0.00690333) | - | 7.6405 ± 0.0257424 (W 0.00498812) | - | 🔵 colmat 1.53× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 24.1962 ± 0.085971 (W 0.028234) | - | 26.3524 ± 0.100278 (W 0.0120749) | - | 🔵 colmat 1.09× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 175.04 ± 0.472352 (W 0.0528176) | - | 336.131 ± 1.26177 (W 0.813667) | - | 🔵 colmat 1.92× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00448 ± 2.51661e-05 (W 5.84996e-05) | 0.00446 ± 3.52184e-05 (W 4.43847e-05) | 0.01421 ± 0.000122882 (W 4.95308e-05) | · | 🔵 colmat 3.17× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00564 ± 8.544e-05 (W 3.18009e-05) | 0.00442 ± 4.72582e-05 (W 3.31662e-05) | 0.00672 ± 1.53948e-05 (W 2.36685e-05) | 🔴 colmat 1.28× slower than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01942 ± 9.48701e-05 (W 7.62902e-05) | 0.01932 ± 5.68624e-05 (W 7.25831e-05) | 0.030719 ± 0.000101489 (W 7.4364e-05) | · | 🔵 colmat 1.58× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01929 ± 5.47449e-05 (W 0.000106922) | 0.019379 ± 0.000110151 (W 8.62972e-05) | 0.054569 ± 0.000212439 (W 0.00011983) | · | 🔵 colmat 2.83× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054748 ± 0.000169815 (W 0.000120889) | 0.054208 ± 0.000436601 (W 0.00122969) | 0.057968 ± 0.000147309 (W 0.000150765) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.055268 ± 0.000238607 (W 0.000142794) | 0.053868 ± 0.000177502 (W 9.94098e-05) | 0.095337 ± 0.000402356 (W 0.000142127) | · | 🔵 colmat 1.72× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.110296 ± 0.00171207 (W 0.00135478) | 0.110277 ± 0.000329292 (W 0.000238252) | 0.224233 ± 0.00195613 (W 0.00496815) | · | 🔵 colmat 2.03× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.110176 ± 0.000251258 (W 0.000739412) | 0.110167 ± 0.000361156 (W 0.00147017) | 0.262302 ± 0.00204427 (W 0.00385173) | · | 🔵 colmat 2.38× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.824844 ± 0.0223119 (W 0.00172262) | 0.791975 ± 0.0122667 (W 0.00229393) | 1.393 ± 0.00198091 (W 0.0044796) | · | 🔵 colmat 1.69× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.820345 ± 0.00547682 (W 0.001589) | 0.816494 ± 0.0169354 (W 0.00492234) | 1.45451 ± 0.0108153 (W 0.00786318) | · | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 6.00687 ± 0.0461787 (W 0.00741096) | 6.8393 ± 0.0374848 (W 0.0075075) | 11.5515 ± 0.00270818 (W 0.0151664) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.97654 ± 0.0347638 (W 0.0224401) | 6.80995 ± 0.0163415 (W 0.0132232) | 11.5013 ± 0.0835935 (W 0.0164659) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.239752 ± 0.00167673 (W 0.00182969) | 0.238642 ± 0.00251733 (W 0.000978946) | 0.32563 ± 0.0130404 (W 0.00293907) | · | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.240322 ± 0.00149045 (W 0.00117029) | 0.238402 ± 0.000945304 (W 0.00115504) | 0.457786 ± 0.00195252 (W 0.00429227) | · | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 12.9589 ± 1.095 (W 0.0176273) | 12.9132 ± 0.425622 (W 0.029085) | 17.7261 ± 3.70322 (W 0.0532513) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 12.8938 ± 0.0711785 (W 0.0376662) | 12.9121 ± 0.279525 (W 0.0405411) | 19.2412 ± 3.11472 (W 0.0375838) | · | 🔵 colmat 1.49× faster than `lapack-aocl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0093 ± 8.62168e-05 (W 3.39161e-05) | 0.00689 ± 4.04145e-05 (W 2.54794e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01095 ± 7.0406e-05 (W 5.35938e-05) | 0.00749 ± 0.000198578 (W 3.94233e-05) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.033109 ± 4.64794e-05 (W 7.70065e-05) | 0.031429 ± 0.000541479 (W 0.000102323) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038908 ± 0.0001138 (W 0.000162451) | 0.030539 ± 7.23418e-05 (W 0.000211825) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.076717 ± 4.33628e-05 (W 0.000928895) | 0.077328 ± 0.000578444 (W 0.000621703) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.125616 ± 0.000140119 (W 0.000859186) | 0.107837 ± 0.00167492 (W 0.00121367) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.144365 ± 0.000413739 (W 0.000756328) | 0.359759 ± 0.000586174 (W 0.00192745) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.246293 ± 0.00379642 (W 0.00154478) | 0.245512 ± 0.00180828 (W 0.00252057) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.834774 ± 0.00429081 (W 0.00158572) | 3.28398 ± 0.0117241 (W 0.0146265) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.2757 ± 0.00628152 (W 0.00263497) | 1.56467 ± 0.00832525 (W 0.00464868) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.39453 ± 0.012087 (W 0.00270982) | 17.2588 ± 0.0229286 (W 0.029497) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 6.91579 ± 0.112303 (W 0.00527613) | 8.89424 ± 0.16087 (W 0.00591717) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.451275 ± 0.000720084 (W 0.00186657) | 0.908171 ± 0.0721359 (W 0.00900079) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.477795 ± 0.00202134 (W 0.00121409) | 0.539372 ± 0.0028295 (W 0.00315224) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 17.9409 ± 0.233284 (W 0.0292341) | 50.6084 ± 0.0689868 (W 0.0682682) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 19.7832 ± 0.0594472 (W 0.0257364) | 26.0767 ± 0.0987785 (W 0.0459181) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 17.9085 ± 1.7656 (W 0.02312) | 81.945 ± 1.41406 (W 0.120269) | - | 🔵 colmat 4.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 21.3181 ± 0.327736 (W 0.0593603) | 28.2684 ± 91.6707 (W 0.0581476) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.444657 ± 0.00315997 (W 0.00175654) | 2.36666 ± 0.00437259 (W 0.00663619) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.531934 ± 0.00552124 (W 0.00169161) | 0.577213 ± 0.165519 (W 0.00199612) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010199 ± 4.68722e-05 (W 3.23775e-05) | 0.00922 ± 0.000104403 (W 5.50209e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013049 ± 5.53203e-05 (W 8.43285e-05) | 0.0105 ± 0.000168028 (W 4.61974e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.057808 ± 0.000309823 (W 0.00013476) | 0.055578 ± 0.000216703 (W 0.000188195) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.066988 ± 0.000255147 (W 0.000920508) | 0.060358 ± 0.000109302 (W 0.000171596) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.173385 ± 0.00145878 (W 0.000989308) | 0.173614 ± 0.000600122 (W 0.000822097) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.225942 ± 0.000520327 (W 0.00157658) | 0.207273 ± 0.00104542 (W 0.00203105) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.393638 ± 0.00206481 (W 0.00980856) | 0.526644 ± 0.00669437 (W 0.00348709) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.412587 ± 0.00166722 (W 0.00133482) | 0.581192 ± 0.00205855 (W 0.00421825) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.96733 ± 0.0363427 (W 0.00367268) | 4.29257 ± 0.0399419 (W 0.00932154) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.27211 ± 0.0351735 (W 0.0101989) | 4.50086 ± 0.0114258 (W 0.0217071) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 23.1031 ± 0.128195 (W 0.105218) | 30.1161 ± 0.0693914 (W 0.0285246) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 23.944 ± 0.0501763 (W 0.0183644) | 31.5907 ± 0.445836 (W 0.278041) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.23992 ± 0.00814462 (W 0.00364468) | 1.74059 ± 0.0076239 (W 0.0162513) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.15099 ± 0.00662969 (W 0.00810419) | 1.19961 ± 0.0104792 (W 0.00172066) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 69.6219 ± 0.292135 (W 0.149733) | 111.551 ± 1.88859 (W 0.198911) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 67.1132 ± 0.192016 (W 0.0653455) | 73.3015 ± 3.13305 (W 0.059264) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 67.5936 ± 0.185131 (W 0.128498) | 68.9987 ± 0.08966 (W 0.0728337) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 78.1032 ± 2.86164 (W 0.399698) | 110.048 ± 11.904 (W 0.379709) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 1.01886 ± 0.011696 (W 0.00140482) | 1.07781 ± 0.0021451 (W 0.00327784) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.33948 ± 0.00166057 (W 0.00216364) | 1.68345 ± 0.196399 (W 0.0136691) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00391 ± 7.37111e-05 (W 3.53723e-05) | 0.00688 ± 2e-05 (W 9.1214e-06) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00336 ± 0.000104403 (W 3.53553e-05) | 0.00348 ± 2.08167e-05 (W 3.70135e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01816 ± 0.000111072 (W 0.00010918) | 0.050218 ± 9.05373e-05 (W 0.000161426) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01712 ± 0.000124808 (W 6.82664e-05) | 0.02039 ± 5.00033e-05 (W 4.44106e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.045378 ± 0.000171105 (W 0.00124385) | 0.267641 ± 6.07481e-05 (W 0.00156926) | - | 🔵 colmat 5.90× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044138 ± 9.26841e-05 (W 0.000850421) | 0.047748 ± 7.78267e-05 (W 0.000188712) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.089327 ± 0.000298698 (W 0.000915516) | 0.486077 ± 0.000444119 (W 0.000792749) | - | 🔵 colmat 5.44× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.092398 ± 0.000302854 (W 7.77817e-05) | 0.100787 ± 0.000576938 (W 0.000748465) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.517023 ± 0.00134007 (W 0.00183932) | 1.32792 ± 0.00296916 (W 0.00227349) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.506914 ± 0.00428767 (W 0.00137426) | 0.625254 ± 0.052052 (W 0.0014523) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 3.09133 ± 0.0173084 (W 0.00593892) | 4.70873 ± 0.0134915 (W 0.00442983) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 3.28508 ± 0.00738479 (W 0.0091332) | 3.77506 ± 0.0156842 (W 0.00321207) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00083 ± 1e-05 (W 2e-05) | 0.00071 ± 5.7735e-06 (W 1.87083e-05) | 0.00086 ± 5.7735e-06 (W 2e-05) | 🔴 colmat 1.17× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00203 ± 1e-05 (W 1.47037e-05) | 0.00177 ± 8.3865e-05 (W 2.28035e-05) | 0.00179 ± 1.52753e-05 (W 2.50998e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0036 ± 6.08276e-06 (W 3.17049e-05) | 0.00322 ± 7.37111e-05 (W 4.06596e-05) | 0.002919 ± 5.50757e-06 (W 1.51063e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00532 ± 3.51188e-05 (W 4.9982e-05) | 0.00478 ± 3.60555e-05 (W 4.09414e-05) | 0.00421 ± 5.19615e-06 (W 2.15453e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.26× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01625 ± 0.000138337 (W 5.20989e-05) | 0.01534 ± 7.02377e-05 (W 7.27001e-05) | 0.01133 ± 6.03352e-05 (W 5.95508e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.43× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.060528 ± 0.00039425 (W 0.000323985) | 0.057568 ± 0.000317962 (W 0.00032458) | 0.042219 ± 0.00534644 (W 0.000244551) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.43× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00949 ± 6.02771e-05 (W 3.8682e-05) | 0.007629 ± 5.5109e-05 (W 3.58929e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01195 ± 3.51188e-05 (W 4.10159e-05) | 0.008289 ± 3.40637e-05 (W 4.30848e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032219 ± 6.06658e-05 (W 3.64692e-05) | 0.032709 ± 0.000105357 (W 0.00010015) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040629 ± 0.000245832 (W 0.000120113) | 0.032109 ± 0.000130512 (W 9.17606e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.073618 ± 0.000164318 (W 0.000143336) | 0.079797 ± 0.000194251 (W 0.00086385) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.092747 ± 0.000981733 (W 0.00113153) | 0.107007 ± 0.000841804 (W 0.00174344) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.138086 ± 0.001035 (W 0.000211036) | 0.249542 ± 0.00112882 (W 0.00178568) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.179635 ± 0.000601033 (W 0.00147174) | 0.240653 ± 0.000734589 (W 0.00222467) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.823954 ± 0.00644591 (W 0.00132823) | 2.50652 ± 0.00119453 (W 0.0128253) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.961559 ± 0.00617753 (W 0.0060034) | 1.56504 ± 0.0308535 (W 0.00502077) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.17108 ± 0.020872 (W 0.00295862) | 13.0482 ± 0.122726 (W 0.0197178) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 6.11976 ± 0.0427353 (W 0.00919234) | 8.86121 ± 0.103449 (W 0.016159) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02368 ± 0.000301955 (W 0.000221953) | 0.030679 ± 0.000140119 (W 0.000276821) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.086267 ± 0.000470779 (W 0.000225233) | 0.144325 ± 0.000473399 (W 0.000905656) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.185415 ± 0.0013958 (W 0.000851883) | 0.30961 ± 0.00098475 (W 0.00116468) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.339279 ± 0.00147656 (W 0.00118458) | 0.600622 ± 0.00189631 (W 0.00161717) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 2.14306 ± 0.00413196 (W 0.0115913) | 3.67641 ± 0.143232 (W 0.00551601) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 12.2125 ± 0.0288986 (W 0.019302) | 21.6663 ± 0.247445 (W 0.0340587) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.10523 ± 0.00377106 (W 0.00270812) | 2.24426 ± 0.0394278 (W 0.0126013) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 39.2222 ± 0.118959 (W 0.081123) | 97.3939 ± 0.982681 (W 1.28217) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 37.7916 ± 0.782348 (W 0.0385647) | 38.2973 ± 1.30825 (W 0.022026) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 1.21964 ± 0.0641614 (W 0.00266223) | 1.26191 ± 0.00779248 (W 0.00208897) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.044259 ± 0.000180093 (W 0.000170274) | 0.051719 ± 0.00012141 (W 0.000185055) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024679 ± 0.000669505 (W 8.56458e-05) | 0.045948 ± 9.01499e-05 (W 0.000189471) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.156255 ± 0.000235018 (W 0.00041717) | 0.228383 ± 0.00116352 (W 0.00189271) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.143346 ± 0.00121712 (W 0.00203533) | 0.193493 ± 0.00127851 (W 0.00247778) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.341309 ± 0.000557165 (W 0.00134241) | 0.482155 ± 0.00222578 (W 0.00161886) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.383377 ± 0.00126854 (W 0.0022111) | 0.458455 ± 0.000453668 (W 0.0020065) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.673679 ± 0.000992891 (W 0.00155246) | 0.95293 ± 0.0052074 (W 0.000877122) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.801816 ± 0.0035962 (W 0.00171308) | 0.891833 ± 0.00188987 (W 0.00121277) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.26989 ± 0.0865349 (W 0.01043) | 5.94139 ± 0.17848 (W 0.0102518) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 4.78394 ± 0.0194588 (W 0.00771287) | 5.42242 ± 0.0159638 (W 0.00450666) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 27.4493 ± 0.0458066 (W 0.0345894) | 34.5604 ± 0.0880585 (W 0.00589597) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 28.2795 ± 0.0507482 (W 0.0376553) | 30.5864 ± 0.0784855 (W 0.0249533) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.96972 ± 0.0226845 (W 0.00204341) | 2.92142 ± 0.100966 (W 0.00676018) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 2.21276 ± 0.00562119 (W 0.00855887) | 2.45394 ± 0.009456 (W 0.00341434) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 100.439 ± 2.08378 (W 0.97645) | 158.134 ± 0.675261 (W 1.02124) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 94.1983 ± 0.428496 (W 0.12984) | 101.41 ± 0.491851 (W 0.377347) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 43.8022 ± 3.21508 (W 0.0595452) | 44.268 ± 6.82845 (W 0.0642851) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 40.0938 ± 0.340228 (W 0.0808932) | 59.0392 ± 40.3154 (W 0.772539) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 1.29673 ± 0.0120135 (W 0.00421566) | 1.32513 ± 0.0136432 (W 0.0048786) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 1.15218 ± 0.00581074 (W 0.00130258) | 1.2091 ± 0.00255231 (W 0.00283893) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049338 ± 7.99396e-05 (W 8.96454e-05) | 0.106647 ± 0.000185831 (W 9.58504e-05) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049598 ± 2.58908e-05 (W 0.000766887) | 0.106817 ± 8.14453e-05 (W 0.000749768) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.205143 ± 0.000306247 (W 0.00144397) | 0.427527 ± 0.000186405 (W 0.00142176) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.205623 ± 7.63763e-05 (W 0.00104719) | 0.428926 ± 0.00030315 (W 0.000930731) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.529883 ± 0.00145027 (W 0.00136597) | 0.992168 ± 0.00147902 (W 0.00106625) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.531034 ± 0.00199318 (W 0.00168381) | 0.992987 ± 0.001791 (W 0.00136454) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.10224 ± 0.00180058 (W 0.00194822) | 2.27811 ± 0.00756358 (W 0.00336449) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.10397 ± 0.00141766 (W 0.00382293) | 2.27932 ± 0.00674595 (W 0.00257501) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.57071 ± 0.156928 (W 0.00721398) | 12.6187 ± 0.147071 (W 0.0119281) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 6.60109 ± 0.169763 (W 0.00423207) | 12.5974 ± 0.0435168 (W 0.0177134) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 42.5894 ± 0.887213 (W 0.61074) | 74.8805 ± 0.253463 (W 0.0976) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 41.146 ± 0.136708 (W 0.0203926) | 74.6521 ± 0.897405 (W 0.34268) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.2785 ± 0.0099647 (W 0.00236664) | 1.63926 ± 0.0177708 (W 0.00136191) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.27873 ± 0.0109186 (W 0.00191294) | 1.64637 ± 0.0228443 (W 0.00270024) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 48.8565 ± 0.0799574 (W 0.0400781) | 56.5743 ± 2.70908 (W 0.0823548) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 48.8978 ± 0.156364 (W 0.0317446) | 56.7759 ± 2.50623 (W 0.0423794) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 40.3273 ± 0.184487 (W 0.0471155) | 47.7387 ± 1.00127 (W 0.0790447) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 40.6548 ± 0.113859 (W 0.0759179) | 49.2128 ± 0.772187 (W 0.0728622) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.18376 ± 0.0136639 (W 0.00201566) | 1.55952 ± 0.00427574 (W 0.00335068) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.18112 ± 0.0153625 (W 0.00126001) | 1.55611 ± 0.000970505 (W 0.00217605) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.124336 ± 0.00090835 (W 0.000742648) | 0.155365 ± 0.000431895 (W 0.000977737) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.124966 ± 0.000939273 (W 0.000998957) | 0.155425 ± 0.000774711 (W 0.00151033) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.541933 ± 0.0026944 (W 0.00165249) | 0.767294 ± 0.00363266 (W 0.00186103) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.543213 ± 0.00242248 (W 0.00159885) | 0.770205 ± 0.00369127 (W 0.00124773) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.25895 ± 0.00423225 (W 0.00119064) | 1.90964 ± 0.000590808 (W 0.00064913) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.25971 ± 0.00270173 (W 0.00170118) | 1.91438 ± 0.00267509 (W 0.00737991) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.47723 ± 0.00390659 (W 0.00276856) | 3.38337 ± 0.00378649 (W 0.00460562) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 2.48193 ± 0.00669037 (W 0.00325537) | 3.38845 ± 0.00436821 (W 0.00331057) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 14.8661 ± 0.0589461 (W 0.0161544) | 19.2568 ± 0.239904 (W 0.0256142) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 14.8985 ± 0.243913 (W 0.0247581) | 19.2234 ± 0.182839 (W 0.019253) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 93.5935 ± 0.251979 (W 0.140017) | 113.143 ± 0.357798 (W 0.270136) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 93.7292 ± 0.532757 (W 0.0891461) | 112.736 ± 0.322493 (W 0.270906) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.40345 ± 0.0119453 (W 0.00699196) | 2.85 ± 0.00337189 (W 0.00710241) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.40549 ± 0.0120791 (W 0.00260567) | 2.86978 ± 0.00735366 (W 0.00466157) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 108.825 ± 0.0518497 (W 0.0857468) | 112.227 ± 0.509807 (W 0.115597) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 108.944 ± 1.50623 (W 1.08659) | 112.696 ± 0.509885 (W 0.090142) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 101.238 ± 0.563964 (W 0.112055) | 103.688 ± 0.358703 (W 0.143772) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 100.404 ± 0.16242 (W 0.195725) | 104.414 ± 0.343945 (W 0.179491) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.36566 ± 0.025382 (W 0.00296401) | 2.80906 ± 0.000809342 (W 0.00131289) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.37287 ± 0.0223509 (W 0.00165886) | 2.823 ± 0.00837986 (W 0.00272271) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.065258 ± 0.000198578 (W 9.88433e-05) | 0.093987 ± 0.000475219 (W 0.0007321) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.065858 ± 0.000100167 (W 0.000741816) | 0.094017 ± 0.00025149 (W 0.000872164) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.252612 ± 0.000134649 (W 0.00112475) | 0.409136 ± 0.00113057 (W 0.000940226) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.253382 ± 0.000722934 (W 0.00132558) | 0.423357 ± 0.000995905 (W 0.00267121) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.567152 ± 0.00806848 (W 0.00152683) | 0.993788 ± 0.00110008 (W 0.000638681) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.568731 ± 0.00167285 (W 0.00145063) | 0.995079 ± 0.0013115 (W 0.000557851) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.11444 ± 0.00496136 (W 0.00111099) | 1.98729 ± 0.00178771 (W 0.000964223) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.11711 ± 0.00721699 (W 0.00136089) | 1.98873 ± 0.00494243 (W 0.001984) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 6.62337 ± 0.0280466 (W 0.00445641) | 9.7995 ± 0.0186423 (W 0.00971489) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 6.61351 ± 0.0351465 (W 0.00397028) | 9.83531 ± 0.0607851 (W 0.0109862) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 44.1424 ± 0.0799247 (W 0.0275927) | 57.1337 ± 0.150739 (W 0.0505281) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 44.2803 ± 0.165806 (W 0.0481319) | 56.5838 ± 0.289916 (W 0.0340544) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.404597 ± 0.000837218 (W 0.00144751) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.21136 ± 0.00237703 (W 0.0022751) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.56049 ± 0.0092919 (W 0.00237558) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1255 ± 0.0461622 (W 0.00928495) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 57.1725 ± 0.210968 (W 0.116385) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 280.241 ± 0.822782 (W 1.16016) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.01278 ± 7e-05 (W 7.51818e-05) | 0.01359 ± 2.91605e-05 (W 4.77211e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.0128 ± 3.05505e-05 (W 4.74679e-05) | 0.013639 ± 5.22526e-05 (W 5.37987e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.065738 ± 9.29157e-05 (W 7.92465e-05) | 0.069868 ± 0.000190788 (W 0.00012043) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.065838 ± 0.000172143 (W 6.02495e-05) | 0.069688 ± 0.000115182 (W 5.87988e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.186404 ± 0.000243311 (W 0.000340147) | 0.194934 ± 0.00065972 (W 0.000980836) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.186904 ± 0.00019975 (W 0.00108164) | 0.195264 ± 0.000335609 (W 0.0011625) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.431636 ± 0.00210716 (W 0.000448141) | 0.426387 ± 0.00128908 (W 0.00135731) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.431396 ± 0.00298138 (W 0.000827316) | 0.426896 ± 0.0037066 (W 0.00124352) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.92106 ± 0.00456299 (W 0.000859546) | 2.90502 ± 0.00612773 (W 0.00234102) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.92521 ± 0.00728021 (W 0.00300988) | 2.90955 ± 0.00802019 (W 0.00809466) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.8045 ± 0.342192 (W 0.0199197) | 20.6133 ± 0.48613 (W 0.0269827) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.9928 ± 0.243249 (W 0.0147942) | 20.8131 ± 0.379187 (W 0.0348471) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.772825 ± 0.000750964 (W 0.00367209) | 0.808585 ± 0.00437467 (W 0.00211139) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.771555 ± 0.00154199 (W 0.00111897) | 0.784015 ± 0.0164301 (W 0.000701729) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 49.2311 ± 0.21509 (W 0.0496601) | 48.7684 ± 0.0488656 (W 0.0486143) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 49.2242 ± 0.0437654 (W 0.0315256) | 48.7058 ± 0.166006 (W 0.0581871) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00823 ± 2.5697e-05 (W 5.73263e-05) | 0.00635 ± 2.60832e-05 (W 3.75127e-05) | 0.00443 ± 5.19615e-05 (W 4.29791e-05) | 🔴 colmat 1.30× slower than `faer` | 🔴 colmat 1.86× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00964 ± 5.89661e-05 (W 7.56518e-05) | 0.00749 ± 4.32474e-05 (W 7.003e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030329 ± 6.65833e-05 (W 0.00014188) | 0.026109 ± 9.07377e-05 (W 5.27257e-05) | 0.02166 ± 0.000470681 (W 0.000185357) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.40× slower than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034179 ± 0.000105453 (W 9.5395e-05) | 0.029509 ± 0.000135769 (W 6.10737e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.072287 ± 0.000266083 (W 0.000168876) | 0.066628 ± 0.000155027 (W 0.000633491) | 0.051079 ± 0.000318711 (W 0.000110383) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.115007 ± 0.00137272 (W 0.00112388) | 0.105297 ± 0.000948543 (W 0.00171471) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.140576 ± 0.000377403 (W 0.000858119) | 0.137636 ± 0.000134649 (W 0.000348351) | 0.192444 ± 0.00127071 (W 0.00122524) | · | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.230353 ± 0.00223617 (W 0.00156991) | 0.219473 ± 0.00188612 (W 0.00171133) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.813294 ± 0.00236242 (W 0.00182476) | 0.894941 ± 0.00450447 (W 0.00214011) | 1.94633 ± 0.0139371 (W 0.0055265) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 1.21649 ± 0.0040233 (W 0.00206535) | 1.28094 ± 0.00945967 (W 0.00291752) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.20263 ± 0.0115141 (W 0.00984502) | 5.4816 ± 0.00820451 (W 0.00341892) | 9.91948 ± 0.180105 (W 0.0112734) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 6.65535 ± 0.194005 (W 0.00364738) | 7.08717 ± 0.127532 (W 0.00708276) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.386518 ± 0.00383781 (W 0.00230839) | 0.437156 ± 0.00301888 (W 0.0153901) | 0.398587 ± 0.000880636 (W 0.00258905) | 🔵 colmat 1.13× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.404118 ± 0.00216232 (W 0.00111542) | 0.458665 ± 0.00523173 (W 0.00138743) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 15.4968 ± 0.0609787 (W 0.0299329) | 16.3846 ± 0.0688388 (W 0.0169692) | 17.9498 ± 2.2402 (W 0.0186963) | 🔵 colmat 1.06× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 15.7915 ± 0.0627496 (W 0.0193639) | 16.7348 ± 0.0855886 (W 0.0252526) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.78 ± 0.132325 (W 0.0161902) | 17.9153 ± 0.0270005 (W 0.0297639) | 34.6507 ± 0.0854786 (W 0.0436664) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 17.2889 ± 0.418427 (W 0.0271251) | 16.9685 ± 0.0870678 (W 0.0187152) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.447826 ± 0.00287098 (W 0.00212978) | 0.441596 ± 0.0016163 (W 0.00148195) | 0.33671 ± 0.00426253 (W 0.00192357) | · | 🔴 colmat 1.33× slower than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.465595 ± 0.000746175 (W 0.00170469) | 0.462475 ± 0.00585166 (W 0.00177956) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01043 ± 5.18684e-05 (W 4.17888e-05) | 0.00917 ± 9.20887e-05 (W 5.18189e-05) | 0.110006 ± 0.000699872 (W 0.000851937) | 🔴 colmat 1.14× slower than `faer` | 🔵 colmat 10.55× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011709 ± 8.34286e-05 (W 5.87478e-05) | 0.01042 ± 0.000135277 (W 6.04003e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.058448 ± 0.00028 (W 0.000113446) | 0.055748 ± 6.55744e-05 (W 0.00103611) | 1.82134 ± 0.00104159 (W 0.00251955) | · | 🔵 colmat 31.16× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.062398 ± 0.000309892 (W 0.000102078) | 0.059118 ± 0.00025865 (W 0.000200175) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.174334 ± 0.000851963 (W 0.000743944) | 0.174045 ± 0.00180722 (W 0.000904409) | 6.26294 ± 0.00605924 (W 0.00856148) | · | 🔵 colmat 35.92× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.216694 ± 0.0014179 (W 0.00145121) | 0.204233 ± 0.000834572 (W 0.00119209) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.398548 ± 0.000386044 (W 0.00271956) | 0.488945 ± 0.00231817 (W 0.00643353) | 14.9093 ± 0.0057202 (W 0.0293211) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 37.41× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.466865 ± 0.0017346 (W 0.00132926) | 0.560603 ± 0.00397227 (W 0.00403271) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.97137 ± 0.134652 (W 0.00608792) | 3.91225 ± 0.0204505 (W 0.00775663) | 117.757 ± 0.713288 (W 0.046978) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 39.63× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.19373 ± 0.033608 (W 0.00568308) | 4.18465 ± 0.0219755 (W 0.00615906) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 24.2311 ± 0.141588 (W 0.0283605) | 28.3784 ± 0.0739928 (W 0.0600763) | 981.139 ± 9.88397 (W 1.30043) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 40.49× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 23.6028 ± 0.0854488 (W 0.0699176) | 28.148 ± 0.0478851 (W 0.0397005) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.08635 ± 0.00718063 (W 0.00171875) | 1.13466 ± 0.00272285 (W 0.00173609) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.07123 ± 0.00452106 (W 0.00118464) | 1.11753 ± 0.00287587 (W 0.00525363) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 68.2554 ± 0.27497 (W 0.138855) | 68.9994 ± 0.389101 (W 0.11813) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 63.4695 ± 0.0303241 (W 0.0610618) | 64.9345 ± 0.458601 (W 0.0949804) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 79.9205 ± 0.180219 (W 0.179294) | 97.0326 ± 8.94209 (W 0.148806) | - | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 72.1357 ± 1.21386 (W 0.295244) | 90.2572 ± 1.09175 (W 0.616617) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.33414 ± 0.0143989 (W 0.00245702) | 1.53854 ± 0.0482617 (W 0.0105963) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.26213 ± 0.163702 (W 0.00300563) | 1.48938 ± 0.0534809 (W 0.0085596) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0029 ± 6.35085e-05 (W 1.51658e-05) | 0.003 ± 2.3094e-05 (W 1.54337e-05) | 0.026929 ± 0.000211266 (W 8.04363e-05) | · | 🔵 colmat 9.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00349 ± 5.2915e-05 (W 2.50998e-05) | 0.00349 ± 1.52753e-05 (W 3.71484e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.014899 ± 0.000115902 (W 2.5501e-05) | 0.018379 ± 0.000155242 (W 3.65418e-05) | 0.050819 ± 0.000140096 (W 7.29884e-05) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 3.41× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017069 ± 9.05373e-05 (W 8.00956e-05) | 0.02014 ± 7.59627e-05 (W 6.93924e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038729 ± 0.0002071 (W 7.70922e-05) | 0.043938 ± 0.0001895 (W 7.16819e-05) | 0.086838 ± 0.000536274 (W 0.000228064) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.042888 ± 0.000252864 (W 9.30715e-05) | 0.047119 ± 7.56329e-05 (W 6.75078e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077598 ± 0.000380158 (W 9.78535e-05) | 0.089258 ± 5.48361e-05 (W 0.00106699) | 0.137036 ± 0.000802579 (W 0.00109109) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.084487 ± 0.000174605 (W 0.000226526) | 0.093348 ± 0.00030456 (W 8.06226e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.458176 ± 0.00251992 (W 0.00129126) | 0.518536 ± 0.00246972 (W 0.00155212) | 0.562652 ± 0.00255946 (W 0.00141061) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.477945 ± 0.00213985 (W 0.00165079) | 0.524513 ± 0.00288752 (W 0.0012047) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.90015 ± 0.00327727 (W 0.00113704) | 3.01781 ± 0.0128111 (W 0.00193746) | 2.86783 ± 0.00226952 (W 0.00166863) | · | · |  |
| `cholesky/n512/b1 [api-inclusive]` | 3.12406 ± 0.0739822 (W 0.00615297) | 3.06671 ± 0.0120942 (W 0.00140154) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00088 ± 2e-05 (W 1.78885e-05) | 0.00085 ± 1.52753e-05 (W 2.12132e-05) | 0.00078 ± 5.7735e-06 (W 2.58844e-05) | · | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00227 ± 1e-05 (W 2.79285e-05) | 0.0022 ± 2.64575e-05 (W 1.7782e-05) | 0.00165 ± 1e-05 (W 1.58114e-05) | · | 🔴 colmat 1.38× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00386 ± 5.7735e-06 (W 4e-05) | 0.00367 ± 4.3589e-05 (W 4.78351e-05) | 0.00277 ± 1.1547e-05 (W 1.73205e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00563 ± 3.78594e-05 (W 2.86356e-05) | 0.005069 ± 5.83981e-05 (W 2.09332e-05) | 0.00417 ± 1.48436e-05 (W 1.81163e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01744 ± 0.000115976 (W 7.21131e-05) | 0.016709 ± 0.000279321 (W 7.22586e-05) | 0.012909 ± 0.000168049 (W 9.81239e-05) | · | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.060328 ± 0.000207558 (W 0.000286236) | 0.058608 ± 0.000581062 (W 0.000218909) | 0.045898 ± 0.000140631 (W 0.000292439) | · | 🔴 colmat 1.31× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00906 ± 6.82422e-05 (W 3.9866e-05) | 0.00693 ± 5.7735e-05 (W 4.02517e-05) | 0.00508 ± 0.000262869 (W 9.47692e-05) | 🔴 colmat 1.31× slower than `faer` | 🔴 colmat 1.78× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01054 ± 4.93288e-05 (W 6.75374e-05) | 0.008209 ± 5.19615e-06 (W 3.04171e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033179 ± 0.000662143 (W 0.000137949) | 0.027829 ± 8.18535e-05 (W 7.48331e-05) | 0.0212 ± 1e-05 (W 4.8024e-05) | 🔴 colmat 1.19× slower than `faer` | 🔴 colmat 1.57× slower than `lapack-aocl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.035789 ± 0.000359542 (W 0.000221427) | 0.030789 ± 5.56776e-05 (W 4.50555e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.075328 ± 0.000106397 (W 0.000872766) | 0.068608 ± 9.86577e-05 (W 0.000186867) | 0.050108 ± 0.000132288 (W 0.000137457) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.50× slower than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.121665 ± 0.00298 (W 0.00173714) | 0.105296 ± 0.00113865 (W 0.00183523) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.149315 ± 0.000296935 (W 0.00124807) | 0.134866 ± 0.000785451 (W 0.00085007) | 0.132296 ± 0.000817394 (W 0.00124725) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.238752 ± 0.00115795 (W 0.00266974) | 0.216383 ± 0.000613297 (W 0.00155877) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.828174 ± 0.00660734 (W 0.00602323) | 0.847354 ± 0.00554852 (W 0.00159713) | 1.04182 ± 0.00212004 (W 0.00219993) | · | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.888762 ± 0.00740921 (W 0.00885853) | 1.2392 ± 0.0100819 (W 0.00295005) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.1945 ± 0.0195318 (W 0.00387617) | 5.19032 ± 0.00683718 (W 0.00433152) | 6.15672 ± 0.0377929 (W 0.00595476) | · | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 5.55568 ± 0.0117795 (W 0.00967998) | 6.99121 ± 0.028455 (W 0.0228421) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01006 ± 0.000125831 (W 4.56749e-05) | 0.023059 ± 0.000175214 (W 0.000127441) | 0.01283 ± 8.27063e-05 (W 4.09671e-05) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052208 ± 0.000225855 (W 6.0583e-05) | 0.097166 ± 0.000524176 (W 0.000357183) | 0.060578 ± 0.00040501 (W 0.000963424) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.148966 ± 0.000105263 (W 0.000784838) | 0.222933 ± 0.00129526 (W 0.00104735) | 0.171965 ± 0.000264172 (W 0.00130189) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.335709 ± 0.00603634 (W 0.00137182) | 0.397378 ± 0.00119102 (W 0.00114667) | 0.375028 ± 0.00198258 (W 0.0014045) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 1.96422 ± 0.00846541 (W 0.00263549) | 2.04148 ± 0.00685016 (W 0.00216321) | 2.44441 ± 0.0130163 (W 0.0064612) | · | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 11.2181 ± 0.032598 (W 0.0086474) | 11.574 ± 0.0420359 (W 0.0104546) | 14.9092 ± 0.0460327 (W 0.0158883) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.918121 ± 0.00908709 (W 0.00221543) | 1.12154 ± 0.0195435 (W 0.00224492) | 0.867832 ± 0.00865543 (W 0.00246195) | 🔵 colmat 1.22× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 33.0219 ± 0.0763492 (W 0.0214374) | 35.1058 ± 1.86578 (W 0.0215148) | 47.4645 ± 3.1392 (W 0.179239) | · | 🔵 colmat 1.44× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 34.9186 ± 0.123656 (W 0.0224479) | 35.3528 ± 0.0662035 (W 0.0577803) | 66.3036 ± 0.318161 (W 0.337915) | · | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.991189 ± 0.000641997 (W 0.00187151) | 1.01642 ± 0.00653326 (W 0.00135774) | 1.22292 ± 0.00706252 (W 0.0028435) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021 ± 0.000164885 (W 4.11376e-05) | 0.044258 ± 0.000267726 (W 0.000138298) | 0.024069 ± 0.000115902 (W 9.3232e-05) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.02329 ± 0.00011537 (W 0.000106992) | 0.046168 ± 8.63153e-05 (W 0.000179979) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.120896 ± 0.000381881 (W 0.000627033) | 0.173924 ± 0.000417253 (W 0.00109182) | 0.200513 ± 0.000419067 (W 0.00104493) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.140395 ± 0.000487268 (W 0.00145192) | 0.193043 ± 0.00193772 (W 0.00146057) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.30475 ± 0.00354417 (W 0.00110797) | 0.386388 ± 0.00191279 (W 0.00150877) | 0.447355 ± 0.00287843 (W 0.00165471) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.373077 ± 0.000275022 (W 0.00122694) | 0.453196 ± 0.00153711 (W 0.0023353) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.672548 ± 0.0134522 (W 0.00135826) | 0.744467 ± 0.00183511 (W 0.00135836) | 1.04323 ± 0.0039029 (W 0.00223212) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.783735 ± 0.00200559 (W 0.00168556) | 0.868273 ± 0.00197059 (W 0.0024813) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.13574 ± 0.0182254 (W 0.00286694) | 4.243 ± 0.0156686 (W 0.00333217) | 6.73215 ± 0.198471 (W 0.0071719) | · | 🔵 colmat 1.63× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 4.73212 ± 0.024599 (W 0.00487041) | 4.85053 ± 0.01097 (W 0.00904547) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 25.9955 ± 0.11127 (W 0.0270851) | 26.3526 ± 0.0625842 (W 0.0333194) | 39.9275 ± 0.474448 (W 0.0387282) | · | 🔵 colmat 1.54× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 28.1239 ± 0.0704449 (W 0.0305116) | 28.7187 ± 0.0247119 (W 0.0247055) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.77727 ± 0.0135872 (W 0.00752249) | 1.93434 ± 0.0164055 (W 0.00577732) | 2.22292 ± 0.0462237 (W 0.0062468) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 2.142 ± 0.00396138 (W 0.00197321) | 2.36748 ± 0.00323501 (W 0.00289821) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 85.6928 ± 0.269419 (W 0.0626895) | 84.2381 ± 0.288312 (W 0.140322) | 113.834 ± 1.02904 (W 0.374939) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 92.0464 ± 0.557349 (W 0.247163) | 92.4793 ± 3.69487 (W 0.179826) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 37.0598 ± 0.12517 (W 0.142875) | 37.4133 ± 0.115693 (W 0.110005) | 72.3583 ± 2.19857 (W 0.235623) | · | 🔵 colmat 1.95× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 36.9531 ± 0.0914189 (W 0.0934474) | 37.4821 ± 0.0917101 (W 0.0508647) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.06041 ± 0.00405091 (W 0.00134299) | 1.08022 ± 0.00140082 (W 0.000966995) | 1.40703 ± 0.032712 (W 0.00319242) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 1.07809 ± 0.0030634 (W 0.00117887) | 1.08913 ± 0.00325198 (W 0.00170553) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049899 ± 9.56574e-05 (W 5.86882e-05) | 0.105186 ± 0.000126532 (W 0.000791687) | 0.063828 ± 0.000240208 (W 0.000671342) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.049979 ± 7.15565e-05 (W 9.47433e-05) | 0.105387 ± 0.000122748 (W 8.11622e-05) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.204193 ± 0.000805519 (W 0.000958678) | 0.411147 ± 0.000710477 (W 0.0015593) | 0.227822 ± 0.000302259 (W 0.000910086) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.204033 ± 0.00051541 (W 0.000867633) | 0.412227 ± 0.000663677 (W 0.00150489) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.529662 ± 0.00197301 (W 0.0014073) | 0.972987 ± 0.000893259 (W 0.000531977) | 0.553343 ± 0.00195264 (W 0.0017259) | 🔵 colmat 1.84× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.530523 ± 0.0032278 (W 0.00120658) | 0.973207 ± 0.0012761 (W 0.00824217) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.08398 ± 0.00331399 (W 0.000716499) | 2.2648 ± 0.00320007 (W 0.00685561) | 1.12582 ± 0.00774158 (W 0.00120115) | 🔵 colmat 2.09× faster than `faer` | · |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.08638 ± 0.00129859 (W 0.0016562) | 2.27403 ± 0.0237372 (W 0.00305871) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.03698 ± 0.0421117 (W 0.0017181) | 12.3181 ± 0.0742018 (W 0.00874554) | 8.45979 ± 0.121185 (W 0.0942578) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 6.01136 ± 0.0147676 (W 0.00449619) | 12.3673 ± 0.0225249 (W 0.0178426) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 39.3838 ± 0.157757 (W 0.0500457) | 71.5549 ± 0.0577041 (W 0.0722047) | 51.6192 ± 0.0599642 (W 0.0558922) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 39.2905 ± 0.0882231 (W 0.0309986) | 71.6965 ± 0.162516 (W 0.152944) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.1946 ± 0.0028352 (W 0.0100173) | 1.56007 ± 0.00244127 (W 0.00177963) | 1.16761 ± 0.0112151 (W 0.00556704) | 🔵 colmat 1.31× faster than `faer` | · |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.18934 ± 0.00285105 (W 0.00234566) | 1.56239 ± 0.00288 (W 0.00313874) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 40.2463 ± 0.0711498 (W 0.0589798) | 47.5348 ± 0.0542179 (W 0.0304234) | 59.6768 ± 1.75344 (W 0.435717) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 40.2572 ± 0.0400851 (W 0.0420407) | 47.5743 ± 0.0527304 (W 0.0268333) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 48.9193 ± 0.108274 (W 0.04326) | 56.6504 ± 0.243427 (W 0.0416239) | 137.277 ± 0.846129 (W 0.327305) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 48.9061 ± 0.207771 (W 0.136394) | 61.3408 ± 2.64729 (W 0.0483511) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 1.26399 ± 0.0172421 (W 0.00211979) | 1.6375 ± 0.00393005 (W 0.00217382) | 2.37205 ± 0.027144 (W 0.00363421) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.26421 ± 0.0139648 (W 0.00269166) | 1.63367 ± 0.00566858 (W 0.00188607) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.122966 ± 0.000219317 (W 0.000753816) | 0.153335 ± 0.000178214 (W 0.000864685) | 0.138346 ± 0.00039128 (W 0.000944959) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.123626 ± 0.000438216 (W 0.000800007) | 0.155945 ± 0.00152054 (W 0.000949162) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.535693 ± 0.00182421 (W 0.00116373) | 0.790574 ± 0.000848021 (W 0.00122071) | 0.550851 ± 0.00384758 (W 0.00167841) | 🔵 colmat 1.48× faster than `faer` | · |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.538663 ± 0.00125346 (W 0.00140983) | 0.790865 ± 0.0019106 (W 0.0013555) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.25391 ± 0.000859714 (W 0.00137123) | 1.88002 ± 0.00622904 (W 0.00115112) | 1.4721 ± 0.00965989 (W 0.00128971) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 1.25846 ± 0.00284948 (W 0.00144391) | 1.8869 ± 0.0032697 (W 0.00165645) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.45505 ± 0.0120409 (W 0.00256676) | 3.36904 ± 0.0147098 (W 0.0029676) | 2.97223 ± 0.0270595 (W 0.0120012) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 2.46634 ± 0.0163737 (W 0.0088976) | 3.37446 ± 0.0105565 (W 0.00283468) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 14.278 ± 0.0679723 (W 0.0216269) | 18.7697 ± 0.148259 (W 0.0461445) | 19.0604 ± 0.347933 (W 0.0141571) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 14.2791 ± 0.0572575 (W 0.0286972) | 18.8077 ± 0.0639147 (W 0.0135442) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 91.9798 ± 0.141897 (W 0.174578) | 110.616 ± 0.212122 (W 0.295482) | 115.863 ± 0.801242 (W 0.0891889) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 91.8966 ± 0.241978 (W 0.11217) | 110.79 ± 0.439174 (W 0.314823) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.32425 ± 0.0056898 (W 0.00653706) | 2.79208 ± 0.00534712 (W 0.00236933) | 2.78167 ± 0.037301 (W 0.00457473) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.32723 ± 0.00165883 (W 0.00266375) | 2.82363 ± 0.00920101 (W 0.00325646) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 100.395 ± 0.0990307 (W 0.116304) | 103.189 ± 0.23265 (W 0.0578494) | 147.224 ± 3.91085 (W 0.783548) | · | 🔵 colmat 1.47× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 100.801 ± 0.068683 (W 0.277548) | 103.724 ± 0.247604 (W 0.0524713) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 108.944 ± 0.0522087 (W 0.0885439) | 112.371 ± 0.27811 (W 0.21921) | 292.167 ± 4.55404 (W 1.56295) | · | 🔵 colmat 2.68× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 108.605 ± 0.13143 (W 0.101714) | 113.665 ± 1.32225 (W 0.172062) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.42269 ± 0.00994487 (W 0.00193584) | 2.88277 ± 0.0181148 (W 0.00368811) | 5.265 ± 0.0862157 (W 0.00841495) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.42951 ± 0.0042058 (W 0.00342725) | 2.89244 ± 0.0114454 (W 0.00218925) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.065548 ± 0.000222442 (W 0.000178855) | 0.093727 ± 0.000155671 (W 0.000179639) | 0.098826 ± 0.00102864 (W 0.00114485) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.065718 ± 0.000904673 (W 0.00118585) | 0.094036 ± 0.000221962 (W 0.000936552) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.252872 ± 0.000547936 (W 0.00109536) | 0.409517 ± 0.000345977 (W 0.00169016) | 0.415407 ± 0.00287267 (W 0.00118784) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.253562 ± 0.000697161 (W 0.000877428) | 0.423936 ± 0.000569772 (W 0.00113001) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.564481 ± 0.00219425 (W 0.00158751) | 0.993607 ± 0.000923104 (W 0.00365737) | 1.01491 ± 0.00108274 (W 0.00140942) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.566602 ± 0.00129745 (W 0.00121682) | 0.994388 ± 0.0010637 (W 0.000787743) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.11071 ± 0.00492658 (W 0.00117907) | 1.97555 ± 0.00426411 (W 0.00222286) | 1.96878 ± 0.00283033 (W 0.00184465) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 1.10923 ± 0.00310364 (W 0.0016456) | 1.9816 ± 0.00088642 (W 0.000651669) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 6.60726 ± 0.0253587 (W 0.00292183) | 9.73814 ± 0.0392858 (W 0.00539554) | 11.1148 ± 0.115004 (W 0.0124273) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 6.57892 ± 0.0274449 (W 0.0097939) | 9.71308 ± 0.0175036 (W 0.00903922) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 44.2382 ± 0.179041 (W 0.0207466) | 55.7952 ± 0.100576 (W 0.0385472) | 73.8889 ± 0.116034 (W 0.16915) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 44.2541 ± 0.0767575 (W 0.0248103) | 55.8029 ± 0.249604 (W 0.129467) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.404717 ± 0.00220082 (W 0.0024582) | - | 1.10122 ± 0.0115028 (W 0.00134303) | - | 🔵 colmat 2.72× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.19772 ± 0.00310315 (W 0.00337435) | - | 5.85178 ± 0.00666513 (W 0.00635688) | - | 🔵 colmat 2.66× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.69632 ± 0.0247077 (W 0.00866718) | - | 10.986 ± 0.0365707 (W 0.00711423) | - | 🔵 colmat 1.93× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1495 ± 0.0649893 (W 0.0184347) | - | 20.3401 ± 0.098226 (W 0.031217) | - | 🔵 colmat 2.00× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 56.7552 ± 0.268303 (W 0.0868962) | - | 82.8929 ± 0.484433 (W 0.106861) | - | 🔵 colmat 1.46× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 275.407 ± 1.3024 (W 0.395179) | - | 486.729 ± 1.00064 (W 1.04066) | - | 🔵 colmat 1.77× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.012749 ± 3.60555e-05 (W 5.18382e-05) | 0.01361 ± 7.55447e-05 (W 4.81176e-05) | 0.02296 ± 0.00018628 (W 4.82411e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.01106 ± 0.00014121 (W 1.54984e-05) | 0.01365 ± 2.51661e-05 (W 3.54993e-05) | 0.01125 ± 0.000108214 (W 2.98379e-05) | 🔵 colmat 1.23× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.064818 ± 0.000160935 (W 0.000119034) | 0.069347 ± 0.000110546 (W 7.09803e-05) | 0.092577 ± 0.000512152 (W 0.000439795) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.065038 ± 0.000171561 (W 4.54115e-05) | 0.069287 ± 0.000185599 (W 5.50291e-05) | 0.138815 ± 0.000517823 (W 0.000805065) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.184894 ± 0.000752684 (W 0.00123915) | 0.193233 ± 0.000491244 (W 0.00143882) | 0.193944 ± 0.00361353 (W 0.00127143) | · | · |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.184455 ± 0.000307225 (W 0.00163732) | 0.192844 ± 0.00108985 (W 0.000866673) | 0.272401 ± 0.00293014 (W 0.00109849) | · | 🔵 colmat 1.48× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.427507 ± 0.000850176 (W 0.00107671) | 0.420137 ± 0.00267815 (W 0.00148653) | 0.570872 ± 0.00505206 (W 0.00271066) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.428737 ± 0.00207579 (W 0.000908139) | 0.419746 ± 0.00126063 (W 0.00104839) | 0.674599 ± 0.000867717 (W 0.00131731) | · | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.89083 ± 0.0426388 (W 0.001145) | 2.87769 ± 0.0715413 (W 0.00272521) | 4.14916 ± 0.0390961 (W 0.0130879) | · | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.89374 ± 0.026895 (W 0.0016618) | 2.88682 ± 0.0548368 (W 0.00213258) | 4.39193 ± 0.0780796 (W 0.00919405) | · | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.4903 ± 0.238249 (W 0.0409921) | 20.9949 ± 0.358446 (W 0.0213264) | 25.9155 ± 0.0862535 (W 0.0248617) | · | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.4783 ± 0.420692 (W 0.0141838) | 20.4113 ± 0.382243 (W 0.015298) | 24.7348 ± 0.247721 (W 0.0155387) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.810534 ± 0.0233304 (W 0.00183404) | 0.846503 ± 0.00238183 (W 0.0018425) | 1.05539 ± 0.00623508 (W 0.00287244) | · | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.833564 ± 0.014731 (W 0.00108727) | 0.847064 ± 0.00175609 (W 0.00256085) | 1.35138 ± 0.00413143 (W 0.00380308) | · | 🔵 colmat 1.62× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 48.8962 ± 1.85962 (W 0.122529) | 49.0848 ± 1.14249 (W 0.087698) | 72.3053 ± 24.7339 (W 0.761733) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 49.004 ± 0.842208 (W 0.0656029) | 49.5659 ± 4.20986 (W 0.418591) | 67.3433 ± 45.1696 (W 0.0509766) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00413 ± 1.1547e-05 (W 4.35683e-05) | 0.00513 ± 4.16333e-05 (W 3.1305e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00547 ± 3.09892e-05 (W 6.72101e-05) | 0.00464 ± 2.08167e-05 (W 5.39185e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.012989 ± 4.95008e-05 (W 4.2957e-05) | 0.021299 ± 0.00042768 (W 8.6234e-05) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017099 ± 0.000198184 (W 8.92485e-05) | 0.014689 ± 5.51392e-05 (W 0.00066816) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026989 ± 0.000151438 (W 9.5688e-05) | 0.049728 ± 0.0005223 (W 0.000253111) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036759 ± 0.000226053 (W 0.000160022) | 0.030919 ± 0.000177764 (W 0.000156908) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.045008 ± 0.000424959 (W 0.000249009) | 0.096807 ± 0.000747016 (W 0.00134363) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.062428 ± 0.000649333 (W 0.00030045) | 0.056519 ± 0.000270962 (W 0.000170224) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.191354 ± 0.00083008 (W 0.00138319) | 0.937201 ± 0.0100454 (W 0.00874976) | - | 🔵 colmat 4.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.343819 ± 0.000276225 (W 0.00217504) | 0.359439 ± 0.00319901 (W 0.0020897) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.977409 ± 0.000881533 (W 0.000866995) | 6.93514 ± 0.0442767 (W 0.0172858) | - | 🔵 colmat 7.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.75778 ± 0.00197643 (W 0.00229405) | 2.62928 ± 0.197343 (W 0.00530516) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.187734 ± 0.00186401 (W 0.00128814) | 0.503374 ± 0.00555693 (W 0.00211482) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.157285 ± 0.00198802 (W 0.000996116) | 0.192944 ± 0.00333026 (W 0.00367448) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.73547 ± 0.035255 (W 0.00381811) | 17.0371 ± 0.069836 (W 0.0207789) | - | 🔵 colmat 4.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.94066 ± 0.0319966 (W 0.0234587) | 5.7949 ± 0.0201435 (W 0.0127509) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.94511 ± 0.111995 (W 0.00724777) | 42.6944 ± 0.324219 (W 0.0954169) | - | 🔵 colmat 14.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 6.04052 ± 0.147777 (W 0.0331069) | 9.90441 ± 2.66846 (W 0.072565) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.107386 ± 0.000495981 (W 0.000860072) | 2.06377 ± 0.00625931 (W 0.0129993) | - | 🔵 colmat 19.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.231633 ± 0.000512406 (W 0.000896998) | 0.288291 ± 0.00112263 (W 0.00266061) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00689 ± 6.4291e-05 (W 2.42322e-05) | 0.005559 ± 0.000144742 (W 2.5044e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00829 ± 5.1316e-05 (W 5.56165e-05) | 0.0067 ± 0.000134686 (W 4.32574e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025739 ± 0.000178979 (W 1.91364e-05) | 0.02303 ± 0.000639305 (W 5.94668e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030249 ± 0.000361432 (W 4.38178e-05) | 0.025429 ± 8.3865e-05 (W 7.3104e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.061858 ± 0.000215716 (W 7.26636e-05) | 0.056709 ± 0.00056072 (W 0.000107597) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.070918 ± 0.000405134 (W 0.000274995) | 0.061048 ± 0.000769502 (W 0.000834488) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136826 ± 0.00246483 (W 0.000396123) | 0.129165 ± 0.000397304 (W 0.000788678) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.150446 ± 0.000855732 (W 0.000722839) | 0.134296 ± 0.00127445 (W 0.000955879) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.856593 ± 0.00396859 (W 0.00213775) | 0.886862 ± 0.000523195 (W 0.0118944) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.877823 ± 0.00164927 (W 0.00214465) | 0.917901 ± 0.00414412 (W 0.00390253) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.41231 ± 0.010513 (W 0.00716067) | 8.81755 ± 0.0753411 (W 0.0150028) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.55689 ± 0.0651865 (W 0.0112843) | 8.8486 ± 0.262438 (W 0.0235022) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.385048 ± 0.00268284 (W 0.00562994) | 0.605031 ± 0.0075497 (W 0.00211948) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.31842 ± 0.000526783 (W 0.0012447) | 0.33751 ± 0.00105458 (W 0.00439383) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 15.9515 ± 0.153721 (W 0.183763) | 30.8328 ± 0.48938 (W 0.107515) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.9192 ± 0.0941539 (W 0.156239) | 17.6355 ± 0.0496985 (W 0.031307) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 14.5155 ± 0.0525378 (W 0.0122636) | 16.0817 ± 0.194955 (W 0.017217) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.332 ± 0.38213 (W 0.562695) | 30.9721 ± 0.836201 (W 1.23338) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.240233 ± 0.0162524 (W 0.00177759) | 0.303181 ± 0.0010987 (W 0.0012815) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.63091 ± 0.248948 (W 0.00159725) | 0.692308 ± 0.109569 (W 0.0030071) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00222 ± 9.16515e-05 (W 2.40666e-05) | 0.00268 ± 0.000933506 (W 1.51658e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00177 ± 0.000110151 (W 2.34521e-05) | 0.00177 ± 1.1547e-05 (W 2.98865e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0102 ± 0.000512602 (W 1.60717e-05) | 0.019259 ± 0.000261974 (W 1.61338e-05) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007529 ± 0.000513673 (W 3.30333e-05) | 0.00684 ± 5.7735e-06 (W 3.55837e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017799 ± 0.000644058 (W 4.14283e-05) | 0.099496 ± 6.22923e-05 (W 0.00120109) | - | 🔵 colmat 5.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01422 ± 0.00065823 (W 4.58399e-05) | 0.013129 ± 6.10765e-05 (W 9.55997e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02894 ± 0.0010117 (W 4.6854e-05) | 0.176385 ± 0.0001823 (W 0.00141851) | - | 🔵 colmat 6.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.023579 ± 0.00105732 (W 0.000126788) | 0.023669 ± 7.80833e-05 (W 4.46464e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.116786 ± 0.00169238 (W 0.000741361) | 0.410027 ± 0.000389358 (W 0.000938786) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.122497 ± 0.00326751 (W 0.00239623) | 0.125436 ± 1.1547e-05 (W 0.00199174) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.717927 ± 0.00556721 (W 0.00334722) | 1.2121 ± 0.00527758 (W 0.00266723) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.62922 ± 0.0058744 (W 0.00106723) | 0.743487 ± 0.0105596 (W 0.00148018) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00051 ± 5.7735e-06 (W 1.39714e-05) | 0.00046 ± 0 (W 1.52381e-05) | 0.00059 ± 5.7735e-06 (W 2.30217e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00108 ± 0 (W 1.48324e-05) | 0.00098 ± 0 (W 2e-05) | 0.00109 ± 1e-05 (W 2.07364e-05) | 🔴 colmat 1.10× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00179 ± 5.7735e-06 (W 2.07364e-05) | 0.00167 ± 5.7735e-06 (W 1.22474e-05) | 0.00162 ± 1.1547e-05 (W 1.81659e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00248 ± 1.1547e-05 (W 2.04255e-05) | 0.002299 ± 3.50761e-05 (W 2.48998e-05) | 0.00218 ± 2.3094e-05 (W 3.14197e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00631 ± 5.68624e-05 (W 3.42374e-05) | 0.00594 ± 1.52753e-05 (W 2.10286e-05) | 0.00462 ± 1.09697e-05 (W 2.07894e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01695 ± 0.00018791 (W 7.87674e-05) | 0.01623 ± 9.00019e-05 (W 0.000796675) | 0.011649 ± 0.000174605 (W 8.73516e-05) | · | 🔴 colmat 1.46× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00477 ± 4.6694e-05 (W 2.80927e-05) | 0.00562 ± 3.78594e-05 (W 2.56164e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006469 ± 6.60328e-05 (W 2.76442e-05) | 0.00534 ± 0.00010116 (W 0.000105082) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01279 ± 0.0001005 (W 4.11619e-05) | 0.021989 ± 0.000136137 (W 4.54115e-05) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018319 ± 3e-05 (W 6.46552e-05) | 0.01532 ± 2.52389e-05 (W 8.35123e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024849 ± 3.05505e-05 (W 4.63379e-05) | 0.049898 ± 0.000424013 (W 0.000134057) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.036509 ± 0.00038553 (W 0.000961465) | 0.030659 ± 8.88819e-05 (W 5.87367e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.039959 ± 0.000746659 (W 0.000178306) | 0.093537 ± 0.000205264 (W 0.000219203) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062848 ± 0.000407962 (W 0.000129885) | 0.056239 ± 0.000214314 (W 0.000190971) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.168025 ± 0.000770753 (W 0.000949875) | 0.510394 ± 0.0068496 (W 0.00468932) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.263432 ± 0.00170147 (W 0.00164934) | 0.355248 ± 0.000221956 (W 0.00266776) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.878663 ± 0.00196442 (W 0.000843669) | 5.12206 ± 0.0102037 (W 0.0095084) | - | 🔵 colmat 5.83× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.3705 ± 0.00493666 (W 0.00368151) | 2.33708 ± 0.0171135 (W 0.00412208) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01215 ± 0.000204712 (W 8.56925e-05) | 0.016639 ± 7.89958e-05 (W 0.000773155) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040039 ± 4.3589e-05 (W 0.00015105) | 0.079838 ± 0.00036402 (W 0.000109423) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.073138 ± 0.000272213 (W 0.000148133) | 0.167895 ± 0.000400924 (W 0.000573928) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.117006 ± 8.24035e-05 (W 0.000747081) | 0.29015 ± 0.000976057 (W 0.000836236) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.621939 ± 0.00264509 (W 0.00167564) | 1.09749 ± 0.000826753 (W 0.00264807) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.78269 ± 0.00917891 (W 0.0033938) | 6.69278 ± 0.0546402 (W 0.00822289) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.398628 ± 0.000903567 (W 0.00136642) | 0.98229 ± 0.000737677 (W 0.0014613) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 9.61116 ± 0.0309141 (W 0.0394476) | 31.3132 ± 0.14792 (W 0.0448644) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 8.84316 ± 0.298273 (W 0.0102279) | 9.0501 ± 0.161678 (W 0.0132943) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.511804 ± 0.00181207 (W 0.00302871) | 0.520684 ± 0.00300591 (W 0.00394049) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.018859 ± 0.000143272 (W 7.95129e-05) | 0.02274 ± 5.9808e-05 (W 5.8019e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013779 ± 4.0501e-05 (W 0.000129009) | 0.01913 ± 0.000133043 (W 8.67543e-05) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.059578 ± 0.000308058 (W 5.6993e-05) | 0.101717 ± 0.000172143 (W 0.000762995) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.045188 ± 0.000420952 (W 0.000113032) | 0.069288 ± 0.000260097 (W 0.00016059) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.120656 ± 3.21455e-05 (W 0.000234067) | 0.217443 ± 0.000478003 (W 0.00077873) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.109927 ± 0.000308448 (W 0.000299602) | 0.159295 ± 0.00059079 (W 0.00140605) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.218473 ± 0.000610928 (W 0.000872868) | 0.394988 ± 0.00260251 (W 0.00121751) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.224313 ± 0.00202413 (W 0.00175441) | 0.296481 ± 0.00163112 (W 0.00226031) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.98445 ± 0.00278913 (W 0.00141273) | 1.43891 ± 0.00361091 (W 0.000850606) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.04913 ± 0.00448304 (W 0.00181442) | 1.13202 ± 0.00194043 (W 0.0017194) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 5.29611 ± 0.042874 (W 0.00538866) | 9.21456 ± 0.0899821 (W 0.0154248) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.39225 ± 0.0333112 (W 0.0132041) | 6.52833 ± 0.0383513 (W 0.0100649) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.556633 ± 0.000698663 (W 0.00227042) | 1.1059 ± 0.00203505 (W 0.002193) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.566663 ± 0.00405928 (W 0.00160395) | 0.654589 ± 0.00361677 (W 0.00322875) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 19.5361 ± 0.0482663 (W 0.0340393) | 38.3808 ± 0.0767165 (W 0.0742553) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 19.1926 ± 0.0328973 (W 0.0148208) | 18.5423 ± 0.648661 (W 0.027281) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 9.67564 ± 4.0689 (W 0.0163884) | 9.67679 ± 0.145826 (W 0.0253776) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.67744 ± 0.0667759 (W 0.0513185) | 12.3153 ± 0.138911 (W 0.0542116) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.527873 ± 0.00137284 (W 0.0058534) | 0.529833 ± 0.000620967 (W 0.00365223) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.371548 ± 0.00250056 (W 0.00172308) | 0.453246 ± 0.00308503 (W 0.000918687) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.030959 ± 0.000108167 (W 9.60208e-05) | 0.073387 ± 0.000135709 (W 9.24083e-05) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.031399 ± 7.23418e-05 (W 0.000197535) | 0.073557 ± 0.000141387 (W 0.000137096) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.112476 ± 0.000315975 (W 0.000367704) | 0.266761 ± 0.00103828 (W 0.000852796) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.112586 ± 0.000334709 (W 0.000463026) | 0.267492 ± 0.00028613 (W 0.00108503) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.246372 ± 0.000931522 (W 0.00109961) | 0.589061 ± 0.00121358 (W 0.00138383) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.246642 ± 0.00160531 (W 0.00104593) | 0.601351 ± 0.000906359 (W 0.00125183) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.439827 ± 0.000714778 (W 0.0010265) | 1.13136 ± 0.00669467 (W 0.000503223) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.438897 ± 0.00156896 (W 0.00175566) | 1.13346 ± 0.0016358 (W 0.00244297) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.99329 ± 0.00633583 (W 0.00615587) | 5.15297 ± 0.0082122 (W 0.00525822) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.99305 ± 0.00086288 (W 0.00304951) | 5.17087 ± 0.0188692 (W 0.00358244) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 10.9544 ± 0.260293 (W 0.0134052) | 27.0962 ± 0.257733 (W 0.0165796) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 11.4782 ± 0.139159 (W 0.00749037) | 27.3374 ± 0.324222 (W 0.0130809) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.468915 ± 0.00182261 (W 0.00275573) | 0.712987 ± 0.00397764 (W 0.00219235) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.469256 ± 0.00283984 (W 0.00286649) | 0.716358 ± 0.00484401 (W 0.00612963) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.374 ± 0.0293201 (W 0.054966) | 15.1858 ± 0.566484 (W 0.0117358) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.3656 ± 0.0302904 (W 0.00649422) | 15.1785 ± 0.574045 (W 0.0166384) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.3103 ± 0.11276 (W 0.0100216) | 13.1099 ± 0.0765373 (W 0.0128151) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.3006 ± 0.0563543 (W 0.00514276) | 13.0767 ± 0.0438129 (W 0.0124713) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.439446 ± 0.00117373 (W 0.00205498) | 0.681139 ± 0.00210264 (W 0.00182627) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.439756 ± 0.00100072 (W 0.00129733) | 0.681419 ± 0.00117364 (W 0.00240948) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.080987 ± 0.000280416 (W 0.00104873) | 0.091167 ± 0.00355892 (W 0.000673247) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.081698 ± 0.00100106 (W 0.000355811) | 0.091557 ± 0.00026727 (W 0.000133791) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.28605 ± 0.000441826 (W 0.00138498) | 0.354369 ± 0.0119769 (W 0.00167887) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.289851 ± 0.00397144 (W 0.00183252) | 0.356969 ± 0.00553786 (W 0.00110952) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.61172 ± 0.005254 (W 0.0013972) | 1.02713 ± 0.00283628 (W 0.000730979) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.610811 ± 0.00360885 (W 0.00150077) | 1.04908 ± 0.00146564 (W 0.00177582) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.08511 ± 0.00115581 (W 0.00106285) | 1.49224 ± 0.00455087 (W 0.00389123) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.08569 ± 0.00116972 (W 0.00102879) | 1.49477 ± 0.00910127 (W 0.00241965) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.34634 ± 0.00459445 (W 0.00497601) | 6.86043 ± 0.0292373 (W 0.00398337) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.34285 ± 0.0106544 (W 0.00864817) | 6.87552 ± 0.0118919 (W 0.0156791) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.8458 ± 0.0679528 (W 0.0165753) | 37.3259 ± 0.165187 (W 0.0275638) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 23.5595 ± 0.293781 (W 0.0275859) | 37.4421 ± 0.761636 (W 0.0130328) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.771966 ± 0.00101278 (W 0.00243423) | 0.937781 ± 0.0061762 (W 0.00132585) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.771225 ± 0.00359029 (W 0.00316196) | 1.03274 ± 0.00309719 (W 0.00180731) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 23.4205 ± 0.100487 (W 0.0186213) | 23.5182 ± 0.136661 (W 0.0248495) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 23.4861 ± 0.062746 (W 0.0239289) | 23.6479 ± 0.05089 (W 0.0161993) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 21.2404 ± 0.210894 (W 0.0289547) | 22.0771 ± 0.143253 (W 0.0170237) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 21.4347 ± 0.0457511 (W 0.0153773) | 22.2597 ± 0.168736 (W 0.0459219) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.741797 ± 0.00118938 (W 0.00165032) | 0.920721 ± 0.00163525 (W 0.00134309) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.742827 ± 0.00164834 (W 0.00163841) | 1.01886 ± 0.00167207 (W 0.0102087) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046938 ± 8.10987e-05 (W 9.9681e-05) | 0.058328 ± 0.00038527 (W 0.000103827) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047268 ± 0.000291925 (W 0.000140891) | 0.058718 ± 0.000287855 (W 0.000134786) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.141486 ± 0.000495981 (W 0.00011973) | 0.214263 ± 0.000403968 (W 0.000883957) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.142156 ± 0.000582993 (W 0.000601287) | 0.215233 ± 0.00022723 (W 0.00092247) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.307011 ± 0.000765552 (W 0.00230999) | 0.501264 ± 0.000360185 (W 0.0017348) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31519 ± 0.000855823 (W 0.00232029) | 0.503024 ± 0.00127595 (W 0.00136758) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.520694 ± 0.00204557 (W 0.00182347) | 0.99756 ± 0.00277468 (W 0.00320927) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.519124 ± 0.00217028 (W 0.00172151) | 1.00012 ± 0.00246604 (W 0.00145313) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.07675 ± 0.00814348 (W 0.00205357) | 3.64392 ± 0.00949217 (W 0.00418004) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.05724 ± 0.0101071 (W 0.00383005) | 3.64167 ± 0.0097262 (W 0.00403538) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 10.3328 ± 0.0967728 (W 0.0139074) | 16.408 ± 0.0776465 (W 0.0116943) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 10.3988 ± 0.0100283 (W 0.0240512) | 16.3363 ± 0.0952694 (W 0.0171594) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0041 ± 2.02567e-05 (W 5.67027e-05) | 0.003839 ± 4.0501e-05 (W 3.60555e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00415 ± 1.1547e-05 (W 2.30478e-05) | 0.00386 ± 2.51661e-05 (W 3.43511e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01506 ± 0.000265769 (W 6.6538e-05) | 0.01404 ± 3.40637e-05 (W 7.27276e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.015129 ± 0.0002571 (W 4.6436e-05) | 0.014099 ± 4.17971e-05 (W 4.96417e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.040549 ± 0.000153298 (W 0.000145671) | 0.038589 ± 8.08723e-05 (W 6.04591e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.041799 ± 0.000722311 (W 9.66395e-05) | 0.038609 ± 0.000104644 (W 3.29575e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072108 ± 0.000185581 (W 0.000191111) | 0.070858 ± 0.000393421 (W 0.000752267) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072208 ± 0.000245832 (W 0.000792776) | 0.071218 ± 0.000341931 (W 6.68079e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.444026 ± 0.00450622 (W 0.00191378) | 0.432877 ± 0.0016978 (W 0.00238477) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.444897 ± 0.00363991 (W 0.0021036) | 0.434517 ± 0.00138961 (W 0.00188777) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.17212 ± 0.00256709 (W 0.00585911) | 3.09209 ± 0.0626037 (W 0.00865078) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.17264 ± 0.0280753 (W 0.00241163) | 3.08462 ± 0.0488149 (W 0.00576067) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.106567 ± 0.000275379 (W 0.00110838) | 0.105366 ± 0.000935938 (W 0.000967171) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.107007 ± 0.000654505 (W 0.000137238) | 0.105326 ± 0.000873062 (W 0.0010209) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.21152 ± 0.0425806 (W 0.0222212) | 6.19552 ± 0.0427996 (W 0.0113674) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.19952 ± 0.0282427 (W 0.00575026) | 6.2045 ± 0.0460929 (W 0.0113084) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00323 ± 3.60555e-05 (W 2.77489e-05) | 0.0036 ± 1e-05 (W 2.16795e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00415 ± 4.45758e-05 (W 2.68738e-05) | 0.00443 ± 1e-05 (W 3.42082e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011399 ± 1.21244e-05 (W 0.000101293) | 0.012089 ± 0.000150001 (W 9.37139e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013129 ± 6.95725e-05 (W 0.000259937) | 0.01393 ± 1.76163e-05 (W 0.000122973) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.024019 ± 8.07279e-05 (W 0.000340598) | 0.02562 ± 9.02053e-05 (W 0.000135706) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026779 ± 0.000200333 (W 0.000162069) | 0.02887 ± 0.000151229 (W 0.000168307) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.043648 ± 0.000275923 (W 0.000265929) | 0.046239 ± 0.000290057 (W 0.000372928) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.047968 ± 0.000361797 (W 0.000248571) | 0.051808 ± 0.000288271 (W 0.000148382) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.194184 ± 0.00217776 (W 0.00126957) | 0.204883 ± 0.000434856 (W 0.00128905) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.279521 ± 0.00173385 (W 0.00129066) | 0.291331 ± 0.000589661 (W 0.00158151) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.08204 ± 0.00403158 (W 0.00125033) | 1.26994 ± 0.00634026 (W 0.00323649) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.45998 ± 0.00929135 (W 0.00401195) | 1.67199 ± 0.00561402 (W 0.00429945) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085697 ± 0.000534893 (W 0.000536644) | 0.146436 ± 0.00129334 (W 0.00230678) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.089297 ± 0.000345109 (W 0.000983448) | 0.151376 ± 0.000774694 (W 0.0013341) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.57354 ± 0.0118817 (W 0.00328394) | 3.48293 ± 0.044101 (W 0.00713423) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.63437 ± 0.00823646 (W 0.00326372) | 3.53335 ± 0.0707848 (W 0.0115449) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 3.69369 ± 0.0112444 (W 0.00297392) | 3.48065 ± 0.007429 (W 0.00403279) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.69821 ± 0.0173017 (W 0.00352996) | 3.47198 ± 0.00641902 (W 0.0063134) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.155125 ± 0.000795676 (W 0.000809765) | 0.146416 ± 0.000790523 (W 0.000893133) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.159305 ± 0.00128515 (W 0.00109954) | 0.150275 ± 0.000747561 (W 0.000687872) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00629 ± 1.73205e-05 (W 2.62526e-05) | 0.005659 ± 0.000141269 (W 2.67245e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00711 ± 1.52753e-05 (W 3.82923e-05) | 0.00641 ± 9.86577e-05 (W 2.997e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.02471 ± 0.000140144 (W 3.70446e-05) | 0.023089 ± 0.000393002 (W 0.000881515) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025839 ± 4.50925e-05 (W 5.21536e-05) | 0.024879 ± 0.000447921 (W 0.000844098) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059128 ± 0.000642988 (W 0.000420892) | 0.056128 ± 0.000295691 (W 0.000103833) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061558 ± 0.000165025 (W 0.000723996) | 0.059668 ± 0.000545619 (W 9.22291e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.133495 ± 0.00177655 (W 0.000992151) | 0.128396 ± 0.000383536 (W 0.000167631) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.130656 ± 0.00205254 (W 0.000889218) | 0.127946 ± 0.0017411 (W 0.00099004) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.810444 ± 0.00657527 (W 0.00163221) | 0.823435 ± 0.0152204 (W 0.00283358) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.807445 ± 0.00689529 (W 0.00299069) | 0.839544 ± 0.00681427 (W 0.00555615) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.43199 ± 0.0275134 (W 0.00504374) | 7.98665 ± 0.0901564 (W 0.0104289) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.22195 ± 0.0413067 (W 0.010342) | 7.80979 ± 0.0448204 (W 0.053096) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.267462 ± 0.0183254 (W 0.00102582) | 0.31939 ± 0.00158648 (W 0.00142334) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.249972 ± 0.000266521 (W 0.000935273) | 0.301421 ± 0.000683094 (W 0.00114161) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 15.0065 ± 0.0350722 (W 0.0102818) | 16.0849 ± 0.048519 (W 0.0190809) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.3477 ± 0.0371201 (W 0.0213157) | 14.3925 ± 0.0430601 (W 0.0390671) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 20.2316 ± 0.467952 (W 0.10034) | 23.8358 ± 0.225322 (W 0.0699518) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 17.4888 ± 0.130184 (W 0.0345167) | 22.7363 ± 0.382704 (W 0.0277143) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.601251 ± 0.020362 (W 0.000585304) | 0.551182 ± 0.00600631 (W 0.0038719) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.561642 ± 0.00589948 (W 0.00356947) | 0.548953 ± 0.00986297 (W 0.00196893) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00131 ± 9.2376e-05 (W 1.30384e-05) | 0.0013 ± 5.7735e-06 (W 1.34164e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00176 ± 0.00010116 (W 3.63318e-05) | 0.00172 ± 1.1547e-05 (W 2.77489e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0065 ± 0.000508068 (W 1.80056e-05) | 0.005719 ± 3.19427e-05 (W 1.64682e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00771 ± 0.000546168 (W 3.09726e-05) | 0.00664 ± 2.64575e-05 (W 3.84864e-05) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.012079 ± 0.000618806 (W 1.91651e-05) | 0.01086 ± 6.80686e-05 (W 2.48636e-05) | - | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.014469 ± 0.000588405 (W 5.56983e-05) | 0.0127 ± 0.000111969 (W 6.05087e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.021359 ± 0.000150699 (W 5.67565e-05) | 0.01961 ± 8.28674e-05 (W 3.23775e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.025749 ± 9.53939e-05 (W 6.96649e-05) | 0.022859 ± 6.97639e-05 (W 5.01926e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.091567 ± 0.00178715 (W 0.000785831) | 0.088187 ± 0.000253837 (W 0.000740351) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.107197 ± 0.00232568 (W 0.000756176) | 0.099837 ± 0.000555818 (W 0.00109494) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.485395 ± 9.84395e-05 (W 0.00197709) | 0.482585 ± 0.00122462 (W 0.00167727) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.536963 ± 0.00132254 (W 0.00148666) | 0.529513 ± 0.0012131 (W 0.00155601) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 5.7735e-06 (W 1.48324e-05) | 0.00051 ± 1e-05 (W 1.41421e-05) | 0.0005 ± 1.73205e-05 (W 1.78885e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00126 ± 1.52753e-05 (W 2.31991e-05) | 0.00116 ± 1.52753e-05 (W 1.94936e-05) | 0.00092 ± 0 (W 2.48998e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00191 ± 5.7735e-06 (W 1.78885e-05) | 0.001779 ± 1.12694e-05 (W 1.94936e-05) | 0.00133 ± 0 (W 2.16795e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00297 ± 2.51661e-05 (W 3.96232e-05) | 0.00278 ± 1e-05 (W 3.1305e-05) | 0.00183 ± 2.3094e-05 (W 2.40832e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.62× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.007919 ± 6.22923e-05 (W 4.60359e-05) | 0.00755 ± 3.60555e-05 (W 7.82061e-05) | 0.00384 ± 1.1547e-05 (W 1.29692e-05) | · | 🔴 colmat 2.06× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01883 ± 0.000136737 (W 7.17098e-05) | 0.018149 ± 0.00025054 (W 6.9378e-05) | 0.010119 ± 0.000224812 (W 5.80371e-05) | · | 🔴 colmat 1.86× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00401 ± 1e-05 (W 2.18906e-05) | 0.00398 ± 6.65833e-05 (W 2.16795e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00512 ± 2.88675e-05 (W 3.26067e-05) | 0.005 ± 2.51661e-05 (W 4.74342e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012149 ± 0.00012995 (W 3.30802e-05) | 0.01239 ± 5.22526e-05 (W 4.86857e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01377 ± 0.000100167 (W 6.73595e-05) | 0.01431 ± 7.59408e-05 (W 4.93386e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02413 ± 0.000315611 (W 9.32968e-05) | 0.025459 ± 0.000137961 (W 3.64033e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.026469 ± 2.70247e-05 (W 0.000120487) | 0.028539 ± 8.544e-05 (W 9.73252e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.042568 ± 0.000389226 (W 0.000116496) | 0.045088 ± 0.000104213 (W 6.97875e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045739 ± 0.000370509 (W 0.000272429) | 0.049948 ± 0.000253792 (W 0.000765978) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.186625 ± 0.00142874 (W 0.00083779) | 0.199034 ± 0.000400666 (W 0.00131741) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.194614 ± 0.000531062 (W 0.00118672) | 0.286231 ± 0.00114093 (W 0.00220089) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.03236 ± 0.00277079 (W 0.00139475) | 1.19235 ± 0.00406763 (W 0.0026707) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.08011 ± 0.00342199 (W 0.00114897) | 1.62099 ± 0.0014229 (W 0.0040859) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0058 ± 8.88819e-05 (W 8.21048e-05) | 0.01118 ± 5.19615e-06 (W 6.86171e-05) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.019319 ± 0.000150444 (W 0.000954619) | 0.046038 ± 5.19615e-05 (W 0.000114124) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042579 ± 0.000363066 (W 0.000257679) | 0.098207 ± 0.000244909 (W 0.000421215) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.079957 ± 0.000674552 (W 0.00051406) | 0.162145 ± 0.00023388 (W 0.000612332) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.483064 ± 0.0020661 (W 0.0017343) | 0.547664 ± 0.00109294 (W 0.00133382) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.18985 ± 0.00340129 (W 0.00519802) | 2.41128 ± 0.0111217 (W 0.00510078) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.260271 ± 0.00146372 (W 0.00121351) | 0.370838 ± 0.00195577 (W 0.00137515) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.34078 ± 0.0591484 (W 0.00608812) | 7.63891 ± 0.0576394 (W 0.00608957) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 6.96816 ± 0.0141769 (W 0.00496907) | 6.82334 ± 0.0342946 (W 0.0116623) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.233193 ± 0.000284166 (W 0.00126248) | 0.226803 ± 0.000549909 (W 0.00106353) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01117 ± 6.08276e-05 (W 4.04141e-05) | 0.01727 ± 3.4641e-05 (W 2.96699e-05) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012419 ± 0.00012178 (W 9.78274e-05) | 0.018699 ± 8.79223e-05 (W 6.88571e-05) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.038298 ± 0.000183222 (W 0.000209633) | 0.064158 ± 0.000191572 (W 9.09945e-05) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.040948 ± 6.16468e-05 (W 0.000160842) | 0.066958 ± 0.000313741 (W 0.000160997) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.096647 ± 0.000255799 (W 0.000158588) | 0.149836 ± 0.000311481 (W 0.00113942) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.099916 ± 0.00016547 (W 0.00051023) | 0.155095 ± 0.000409512 (W 0.00105165) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.186735 ± 0.000841307 (W 0.000868833) | 0.265612 ± 0.000775504 (W 0.00203535) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.205344 ± 0.000891871 (W 0.00203066) | 0.286451 ± 0.00118534 (W 0.00191944) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.847444 ± 0.00173653 (W 0.00166139) | 0.912841 ± 0.00393295 (W 0.00156444) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.975599 ± 0.00426176 (W 0.00190179) | 1.05673 ± 0.00489649 (W 0.00226568) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.5875 ± 0.0102272 (W 0.00785179) | 4.81152 ± 0.0421151 (W 0.00474677) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.13265 ± 0.0147505 (W 0.0134924) | 5.37138 ± 0.0101705 (W 0.0144187) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.424737 ± 0.00193795 (W 0.00197591) | 0.504155 ± 0.00111514 (W 0.00154544) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.498904 ± 0.00153239 (W 0.00181039) | 0.60837 ± 0.00102456 (W 0.00226902) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.1452 ± 0.0523809 (W 0.0128073) | 14.5987 ± 0.0803408 (W 0.0232353) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 18.1599 ± 0.0822038 (W 0.0198976) | 16.2898 ± 0.100768 (W 0.0133559) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.34922 ± 0.0244302 (W 0.00759744) | 7.2448 ± 0.00923892 (W 0.0040603) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 7.48771 ± 0.0165242 (W 0.0211214) | 7.26168 ± 0.0740842 (W 0.0116084) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.248412 ± 0.0013832 (W 0.00130189) | 0.241373 ± 0.000982487 (W 0.00106836) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.30393 ± 0.0020282 (W 0.0013867) | 0.30047 ± 0.00184055 (W 0.00342779) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032169 ± 0.000117898 (W 7.33485e-05) | 0.072657 ± 0.000151163 (W 7.12053e-05) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032389 ± 0.000112694 (W 0.00013755) | 0.072928 ± 6.48614e-05 (W 7.42583e-05) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.114537 ± 0.000436425 (W 0.000677974) | 0.267781 ± 0.000250067 (W 0.000866549) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.114387 ± 0.00066787 (W 0.00101109) | 0.267101 ± 0.00049743 (W 0.000819085) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.248942 ± 0.000183394 (W 0.000887733) | 0.578032 ± 0.000659523 (W 0.00138709) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.248622 ± 0.000371124 (W 0.00135336) | 0.589611 ± 0.00979107 (W 0.00111729) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.437186 ± 0.00169095 (W 0.00137949) | 1.11025 ± 0.00261851 (W 0.0013259) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.436256 ± 0.000670135 (W 0.00110329) | 1.10837 ± 0.00102005 (W 0.00123493) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.92791 ± 0.00347011 (W 0.00202087) | 5.04775 ± 0.00521838 (W 0.00371844) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.92619 ± 0.00467136 (W 0.00228321) | 5.05819 ± 0.0193597 (W 0.00528535) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 10.3278 ± 0.0223753 (W 0.00648177) | 26.0857 ± 0.0986175 (W 0.0139608) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 10.3376 ± 0.0281311 (W 0.0145567) | 26.3729 ± 0.00659925 (W 0.0379131) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.440696 ± 0.00127998 (W 0.00158276) | 0.680609 ± 0.00319794 (W 0.00158948) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.441466 ± 0.00135803 (W 0.00137081) | 0.681239 ± 0.0021345 (W 0.00114476) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.2226 ± 0.0450431 (W 0.0205908) | 13.076 ± 0.0393142 (W 0.0118974) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.2255 ± 0.0412423 (W 0.0110587) | 13.1064 ± 0.0507907 (W 0.0149283) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.3461 ± 0.0713205 (W 0.009093) | 15.1689 ± 0.569343 (W 0.0126421) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.2848 ± 0.0320149 (W 0.00860272) | 15.2009 ± 0.565962 (W 0.0279206) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.466945 ± 0.00177894 (W 0.00464053) | 0.707248 ± 0.00109162 (W 0.00205808) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.468945 ± 0.00221594 (W 0.00322554) | 0.707277 ± 0.000535323 (W 0.00308222) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.084487 ± 0.000759974 (W 0.000619932) | 0.096867 ± 0.000396779 (W 0.000813499) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.085527 ± 0.000795047 (W 0.0011431) | 0.097297 ± 0.000556776 (W 0.00024168) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.285541 ± 0.0013042 (W 0.000668386) | 0.355519 ± 0.000400949 (W 0.000977104) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.288181 ± 0.00319033 (W 0.00129957) | 0.359249 ± 0.00182837 (W 0.00122677) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.613161 ± 0.00315082 (W 0.00150623) | 1.02633 ± 0.000966209 (W 0.00162978) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.607531 ± 0.00108088 (W 0.00115262) | 1.0457 ± 0.00328572 (W 0.00150391) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.08888 ± 0.00448175 (W 0.00114538) | 1.48959 ± 0.0023634 (W 0.0024273) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.08329 ± 0.00203153 (W 0.00132616) | 1.49118 ± 0.00471025 (W 0.00139332) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.28328 ± 0.00919925 (W 0.00459396) | 6.8734 ± 0.0060233 (W 0.0100375) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.31184 ± 0.0165301 (W 0.0023886) | 6.90308 ± 0.0224079 (W 0.00946036) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 22.8434 ± 0.0109751 (W 0.0348483) | 36.1648 ± 0.12941 (W 0.0318573) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 22.8769 ± 0.0461113 (W 0.0231811) | 36.2316 ± 0.20631 (W 0.0287942) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.749847 ± 0.00165152 (W 0.00162186) | 0.936781 ± 0.0174236 (W 0.00132698) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.749966 ± 0.000421284 (W 0.0077332) | 1.03069 ± 0.0060741 (W 0.00311497) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.3888 ± 0.167936 (W 0.015086) | 22.0296 ± 0.14966 (W 0.0176027) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.5224 ± 0.0871497 (W 0.0407593) | 21.9757 ± 0.160266 (W 0.0270584) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 23.3122 ± 0.00898532 (W 0.0173781) | 23.6168 ± 0.0681156 (W 0.0117718) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 23.4801 ± 0.0156624 (W 0.022255) | 23.8233 ± 0.674457 (W 0.0215167) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.771035 ± 0.00274648 (W 0.00265062) | 0.927851 ± 0.00216174 (W 0.00139208) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.772575 ± 0.0010826 (W 0.00473077) | 1.03033 ± 0.000538176 (W 0.00345568) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046948 ± 0.000172917 (W 0.000120496) | 0.058098 ± 0.000255794 (W 5.81378e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047338 ± 0.000274008 (W 0.000145115) | 0.058328 ± 0.000273191 (W 9.56985e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.141385 ± 0.000420278 (W 0.000303887) | 0.214633 ± 0.000796417 (W 0.000802826) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.141795 ± 0.000625441 (W 0.000415785) | 0.214733 ± 0.000500833 (W 0.000785003) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.30741 ± 0.00066955 (W 0.00109426) | 0.500264 ± 0.000208231 (W 0.00386043) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31522 ± 0.00148894 (W 0.00242924) | 0.500264 ± 0.000365103 (W 0.00119826) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.517464 ± 0.00206942 (W 0.00140316) | 0.998988 ± 0.00117274 (W 0.00106642) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.520774 ± 0.00191454 (W 0.00146204) | 0.9996 ± 0.00151405 (W 0.00120872) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.0429 ± 0.0137384 (W 0.00734034) | 3.62671 ± 0.00500436 (W 0.00358127) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.03635 ± 0.00866967 (W 0.00237274) | 3.63918 ± 0.00941833 (W 0.00327962) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 10.3188 ± 0.133534 (W 0.0126808) | 16.1503 ± 0.070632 (W 0.00853013) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 10.3041 ± 0.108446 (W 0.0161879) | 16.1357 ± 0.0543516 (W 0.0100237) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00451 ± 4.98029e-05 (W 5.77347e-05) | 0.00426 ± 2.64575e-05 (W 3.70135e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00582 ± 0.000281129 (W 0.000155306) | 0.00431 ± 1.52753e-05 (W 2.70185e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01605 ± 7.49689e-05 (W 0.000119215) | 0.01575 ± 6.35085e-06 (W 5.31977e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01614 ± 4.51331e-05 (W 7.59032e-05) | 0.01582 ± 6.55006e-05 (W 4.61519e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.044098 ± 0.000126242 (W 0.00104603) | 0.043009 ± 0.000103055 (W 0.000105119) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.044349 ± 3.00056e-05 (W 5.08262e-05) | 0.043159 ± 8.56174e-05 (W 8.8155e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.075998 ± 0.00013956 (W 0.000142538) | 0.075627 ± 0.000189518 (W 0.000189196) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.076367 ± 0.00025062 (W 0.000176401) | 0.075268 ± 0.000297171 (W 0.00136337) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.456285 ± 0.00425655 (W 0.000956558) | 0.456906 ± 0.00272846 (W 0.00190603) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.455306 ± 0.0016671 (W 0.000809076) | 0.455856 ± 0.00105586 (W 0.0013398) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.34258 ± 0.0084974 (W 0.00464394) | 3.2408 ± 0.0122793 (W 0.0123928) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.34097 ± 0.0139495 (W 0.00361521) | 3.23603 ± 0.00973183 (W 0.0127376) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.122576 ± 0.00037899 (W 0.00120655) | 0.122516 ± 0.00040129 (W 0.000905699) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.123286 ± 0.00102589 (W 0.00121824) | 0.122706 ± 0.000625806 (W 0.000396396) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.40843 ± 0.0328439 (W 0.0059063) | 6.44019 ± 0.0579877 (W 0.00779105) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.41536 ± 0.158095 (W 0.00493573) | 6.40339 ± 0.100632 (W 0.0123562) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00719 ± 7.84241e-05 (W 4.48921e-05) | 0.00678 ± 0.000141774 (W 2.67058e-05) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00864 ± 9.76746e-05 (W 2.62336e-05) | 0.00643 ± 6.55744e-05 (W 2.56944e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.024699 ± 0.000188654 (W 0.000485912) | 0.028239 ± 0.000117304 (W 0.000107703) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029439 ± 9.50438e-05 (W 7.95563e-05) | 0.02289 ± 4.20357e-05 (W 9.16035e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.054829 ± 0.000648313 (W 0.000309227) | 0.067718 ± 0.00219973 (W 0.000195627) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.065578 ± 0.000194979 (W 0.00017292) | 0.056029 ± 0.000347175 (W 0.00153909) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100086 ± 0.000805649 (W 0.00181276) | 0.191344 ± 0.00330155 (W 0.00155786) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.119496 ± 0.000417321 (W 0.000997222) | 0.109947 ± 0.000345591 (W 0.000751817) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.498854 ± 0.00341245 (W 0.00204805) | 1.7393 ± 0.00898215 (W 0.00371424) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.774395 ± 0.00318026 (W 0.00236702) | 0.765096 ± 0.00775962 (W 0.00367468) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.03894 ± 0.0394718 (W 0.00277234) | 14.3754 ± 0.0819718 (W 0.0305704) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.20603 ± 0.0386404 (W 0.011324) | 5.99612 ± 0.213791 (W 0.00835762) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.379548 ± 0.00107156 (W 0.00251885) | 0.6274 ± 0.014614 (W 0.00271213) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.360689 ± 0.00190249 (W 0.00159652) | 0.341889 ± 0.00351475 (W 0.003236) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 10.1307 ± 0.0326116 (W 0.00846123) | 26.1571 ± 0.140855 (W 0.0501987) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.6984 ± 0.00664106 (W 0.0534733) | 12.9526 ± 0.1127 (W 0.0301582) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.32605 ± 0.064232 (W 0.0168507) | 77.2619 ± 1.96499 (W 0.0971175) | - | 🔵 colmat 8.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 12.6047 ± 0.0627559 (W 0.0203696) | 15.5016 ± 0.282694 (W 0.0154905) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.292381 ± 0.000762911 (W 0.00225368) | 2.35067 ± 0.0058087 (W 0.00668992) | - | 🔵 colmat 8.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.384628 ± 0.00180632 (W 0.00164233) | 0.440466 ± 0.00176389 (W 0.00156958) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00814 ± 1.18462e-05 (W 3.68673e-05) | 0.00718 ± 0.000209841 (W 2.96176e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01065 ± 8.02081e-05 (W 9.85099e-05) | 0.00815 ± 2.64575e-05 (W 4.64898e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037668 ± 0.000315722 (W 7.05422e-05) | 0.034929 ± 0.00657835 (W 3.87079e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045159 ± 0.000255454 (W 0.000105078) | 0.037898 ± 0.000147751 (W 6.80162e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.105687 ± 0.000653154 (W 0.00105625) | 0.099767 ± 0.000123423 (W 0.000973672) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.125386 ± 0.000515978 (W 0.00148623) | 0.110077 ± 0.000393218 (W 9.14729e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.230643 ± 0.00209872 (W 0.000503518) | 0.236613 ± 0.000910988 (W 0.00187626) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.255902 ± 0.00139507 (W 0.00164552) | 0.279201 ± 0.000453909 (W 0.00261739) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.69013 ± 0.007847 (W 0.00373746) | 2.2733 ± 0.0355619 (W 0.00485638) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.78694 ± 0.00735588 (W 0.0059719) | 2.33396 ± 0.0258143 (W 0.00684577) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.8252 ± 0.0828218 (W 0.0113032) | 18.3965 ± 0.531419 (W 0.0243479) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 13.2859 ± 0.0596998 (W 0.0223897) | 20.5367 ± 0.150647 (W 0.551297) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.755397 ± 0.00286231 (W 0.0023675) | 0.885052 ± 0.00483599 (W 0.00233128) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.671449 ± 0.00284944 (W 0.00209856) | 0.667529 ± 0.0028389 (W 0.00490002) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 36.282 ± 0.0640242 (W 0.0280415) | 61.3308 ± 3.72221 (W 0.0852189) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 35.4579 ± 0.534502 (W 0.197531) | 39.8158 ± 0.121119 (W 0.0363125) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 33.088 ± 0.294937 (W 0.0246255) | 35.0097 ± 0.592619 (W 0.0202546) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 40.0359 ± 1.12218 (W 0.599206) | 54.2908 ± 92.0197 (W 0.128873) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.508934 ± 0.0105679 (W 0.00137605) | 0.570682 ± 0.000685055 (W 0.00201654) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.871593 ± 0.00127384 (W 0.00160055) | 0.96513 ± 0.0402142 (W 0.00225708) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00852 ± 5.56776e-05 (W 2.92267e-05) | 0.006009 ± 1.12694e-05 (W 1.02567e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0081 ± 2.08167e-05 (W 3.82387e-05) | 0.008109 ± 1.12694e-05 (W 3.31858e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046988 ± 1.53948e-05 (W 0.000126279) | 0.046339 ± 0.000179258 (W 2.64632e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044609 ± 6.76782e-05 (W 0.000105254) | 0.044499 ± 6.94286e-05 (W 0.000131553) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070977 ± 0.0002418 (W 0.000187215) | 0.293931 ± 0.000336006 (W 0.00143311) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066958 ± 0.000109986 (W 0.000197006) | 0.067697 ± 8.17333e-05 (W 0.000889672) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.126816 ± 0.000292182 (W 0.000801912) | 0.529673 ± 0.000711023 (W 0.00120301) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.124666 ± 0.000369504 (W 0.000728251) | 0.126136 ± 0.000251197 (W 0.000963854) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.477535 ± 0.00132918 (W 0.0015556) | 1.2492 ± 0.000136844 (W 0.00125273) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.445076 ± 0.000859058 (W 0.00109882) | 0.472235 ± 0.00187799 (W 0.00124059) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.2356 ± 0.0115718 (W 0.00317489) | 3.79989 ± 0.0191546 (W 0.00799062) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 2.05823 ± 0.00170013 (W 0.00188782) | 2.79614 ± 0.086175 (W 0.00365686) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00074 ± 5.7735e-06 (W 1.78885e-05) | 0.00064 ± 1.1547e-05 (W 1.67332e-05) | 0.000949 ± 5.50757e-06 (W 2.07364e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00169 ± 1.52753e-05 (W 1.64317e-05) | 0.00144 ± 5.7735e-06 (W 1.67332e-05) | 0.00188 ± 0 (W 2.76622e-05) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00294 ± 1.1547e-05 (W 2.19089e-05) | 0.00259 ± 1.52753e-05 (W 1.87083e-05) | 0.00287 ± 0 (W 1.80056e-05) | 🔴 colmat 1.14× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00417 ± 1.1547e-05 (W 2.50998e-05) | 0.0037 ± 1.58219e-05 (W 2.23875e-05) | 0.00401 ± 5.7735e-06 (W 1.56589e-05) | 🔴 colmat 1.13× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01088 ± 0.000100135 (W 3.75007e-05) | 0.010129 ± 7.49689e-05 (W 5.96599e-05) | 0.009629 ± 6.45006e-05 (W 2.35627e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.036179 ± 0.000346497 (W 0.000216666) | 0.033819 ± 0.000460688 (W 0.000287623) | 0.029099 ± 0.000910897 (W 0.000138744) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007729 ± 1.76163e-05 (W 2.09332e-05) | 0.00734 ± 1.57162e-05 (W 2.96176e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00954 ± 5.03322e-05 (W 6.07643e-05) | 0.00749 ± 4.68722e-05 (W 5.84226e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.024079 ± 0.00023 (W 0.000441941) | 0.029239 ± 0.000242693 (W 3.76829e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.029939 ± 0.000151438 (W 6.22511e-05) | 0.024029 ± 1.58219e-05 (W 3.75127e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053828 ± 0.000485421 (W 0.000588396) | 0.069358 ± 0.000477996 (W 0.000924816) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.065888 ± 4.16333e-05 (W 0.000907672) | 0.057508 ± 0.00047585 (W 0.00158668) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.096127 ± 0.000212211 (W 0.00120654) | 0.146435 ± 0.00260914 (W 0.00461065) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.119116 ± 0.00028599 (W 0.000179291) | 0.136426 ± 0.0010304 (W 0.00200802) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.477015 ± 0.00124532 (W 0.00215257) | 1.30161 ± 0.00161541 (W 0.00410369) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.59622 ± 0.00127082 (W 0.00158127) | 0.752946 ± 0.00484717 (W 0.00296823) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.95196 ± 0.0295954 (W 0.00319318) | 9.87674 ± 0.0361074 (W 0.0280637) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.41413 ± 0.00864714 (W 0.00321729) | 5.85018 ± 0.0152375 (W 0.00744804) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01971 ± 0.000472028 (W 0.000143378) | 0.02354 ± 3.15753e-05 (W 4.2228e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.063908 ± 0.000788226 (W 0.000147377) | 0.116116 ± 0.000511615 (W 0.000158525) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.130736 ± 0.000473533 (W 0.000809925) | 0.255321 ± 0.000950456 (W 0.000748746) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.229583 ± 0.000792225 (W 0.000852079) | 0.459405 ± 0.00134156 (W 0.00129018) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.28297 ± 0.00199028 (W 0.00150508) | 2.05118 ± 0.0102962 (W 0.00253667) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.90757 ± 0.0226722 (W 0.00768511) | 15.578 ± 0.138656 (W 0.0172946) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.751157 ± 0.00248767 (W 0.00188607) | 1.93615 ± 0.00212308 (W 0.00143929) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 22.3839 ± 0.274469 (W 0.0409157) | 51.7355 ± 0.223631 (W 0.0810564) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 21.4429 ± 0.577612 (W 0.0347528) | 21.8883 ± 0.0101631 (W 0.023319) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.832443 ± 0.00363703 (W 0.00282156) | 0.819784 ± 0.00160114 (W 0.00257017) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.033618 ± 0.000457599 (W 0.000120748) | 0.037519 ± 7.63763e-05 (W 0.000106678) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024309 ± 0.000114806 (W 7.21817e-05) | 0.033259 ± 0.000275741 (W 0.00125897) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.110126 ± 0.000642897 (W 0.00076392) | 0.168974 ± 0.00111072 (W 0.000825572) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.093287 ± 0.000986526 (W 0.000833295) | 0.120736 ± 0.000400541 (W 0.00231029) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.237902 ± 0.000262863 (W 0.000884596) | 0.370429 ± 0.000649333 (W 0.00111389) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.251242 ± 0.00223242 (W 0.00231455) | 0.295581 ± 0.000727372 (W 0.00211301) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.459386 ± 0.000948878 (W 0.00123207) | 0.698288 ± 0.00185234 (W 0.00130795) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.520313 ± 0.00175404 (W 0.00229187) | 0.583942 ± 0.000399555 (W 0.00213219) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.42528 ± 0.00691645 (W 0.00244578) | 3.21092 ± 0.002103 (W 0.00370932) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.62301 ± 0.00591134 (W 0.00211941) | 2.77201 ± 0.00803794 (W 0.00240595) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 15.5773 ± 0.0324052 (W 0.0141582) | 24.0421 ± 0.316182 (W 0.027136) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 15.3807 ± 0.0424102 (W 0.0200083) | 19.0015 ± 0.880594 (W 0.00848078) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.20467 ± 0.00696994 (W 0.0023691) | 2.38309 ± 0.00741668 (W 0.0015752) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.30213 ± 0.00418914 (W 0.00321618) | 1.4825 ± 0.00125094 (W 0.0031272) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 55.4985 ± 2.74126 (W 0.0939825) | 77.9567 ± 3.70443 (W 0.117483) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 51.1931 ± 0.209153 (W 0.0473678) | 53.2825 ± 0.965744 (W 0.0588363) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 22.7496 ± 1.90266 (W 0.0161322) | 23.6221 ± 0.633823 (W 0.0295847) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 23.7382 ± 0.0317181 (W 0.1893) | 31.8914 ± 6.11215 (W 0.039968) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.867723 ± 0.00165748 (W 0.00242707) | 0.861062 ± 0.00213698 (W 0.00229593) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.737187 ± 0.0105113 (W 0.0014493) | 0.812914 ± 0.00172858 (W 0.0055374) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038279 ± 0.000159478 (W 9.45209e-05) | 0.078477 ± 0.000298385 (W 5.39935e-05) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.038468 ± 0.00017164 (W 3.57099e-05) | 0.078788 ± 9.60052e-05 (W 6.4283e-05) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.141295 ± 0.000468338 (W 0.000669215) | 0.3026 ± 0.0004764 (W 0.00117661) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.141635 ± 0.000433728 (W 0.000998255) | 0.303201 ± 0.000530792 (W 0.00167979) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.3426 ± 0.000900972 (W 0.00135752) | 0.688338 ± 0.000500833 (W 0.00126226) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.341979 ± 0.000491223 (W 0.00158363) | 0.691518 ± 0.0011002 (W 0.000985043) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.674499 ± 0.00237386 (W 0.00238434) | 1.39989 ± 0.0120363 (W 0.00174019) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.677019 ± 0.00309738 (W 0.000927289) | 1.39749 ± 0.00909437 (W 0.00227022) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.4417 ± 0.0140211 (W 0.00570329) | 7.36615 ± 0.00625799 (W 0.0219288) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.44577 ± 0.0126051 (W 0.00657151) | 7.4003 ± 0.0256737 (W 0.0318825) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 24.3462 ± 0.0484254 (W 0.0389799) | 48.9403 ± 0.171096 (W 0.0819771) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 24.3875 ± 0.260466 (W 0.0484551) | 48.8105 ± 0.0563382 (W 0.0481066) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.831394 ± 0.00139735 (W 0.00281141) | 1.16347 ± 0.0023689 (W 0.00430672) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.830155 ± 0.00322657 (W 0.00273528) | 1.16359 ± 0.00438699 (W 0.00229782) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.4301 ± 0.12444 (W 0.0270104) | 32.3071 ± 0.103104 (W 0.046593) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 27.353 ± 0.0607689 (W 0.0223492) | 32.3885 ± 0.0577616 (W 0.0354365) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 23.4013 ± 0.130208 (W 0.016151) | 28.4506 ± 0.10927 (W 0.0219309) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 23.4093 ± 0.202076 (W 0.0176253) | 28.477 ± 0.0585847 (W 0.040036) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.781875 ± 0.00122398 (W 0.00173489) | 1.1079 ± 0.00267185 (W 0.00152872) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.782115 ± 0.00168356 (W 0.00203166) | 1.11137 ± 0.00177954 (W 0.00208574) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.099707 ± 0.000472582 (W 0.00138007) | 0.113146 ± 0.000166233 (W 0.000784221) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100017 ± 0.00039879 (W 0.000152106) | 0.114016 ± 0.000323316 (W 0.00109048) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.365928 ± 0.00152614 (W 0.000918336) | 0.441776 ± 0.0192396 (W 0.00150176) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.371268 ± 0.00559965 (W 0.00140623) | 0.459866 ± 0.00318175 (W 0.00272677) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.848563 ± 0.00470447 (W 0.000988661) | 1.28956 ± 0.00353488 (W 0.00188967) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.853103 ± 0.00462804 (W 0.00142305) | 1.28977 ± 0.00242332 (W 0.00167142) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.60393 ± 0.00547701 (W 0.00235223) | 2.05836 ± 0.00565073 (W 0.0101254) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.60501 ± 0.00360036 (W 0.00164134) | 2.06425 ± 0.0123267 (W 0.00889649) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.61953 ± 0.00820908 (W 0.00566474) | 10.9262 ± 0.0546076 (W 0.0300823) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.66082 ± 0.0405762 (W 0.0192758) | 11.0378 ± 0.0480036 (W 0.0473058) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 48.6979 ± 0.949054 (W 0.106411) | 70.5222 ± 0.808354 (W 0.104789) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 50.1923 ± 0.318009 (W 0.0765916) | 70.2843 ± 0.593288 (W 0.531591) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.47941 ± 0.00328319 (W 0.00320587) | 1.72815 ± 0.00431138 (W 0.00225806) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.49011 ± 0.00186307 (W 0.00338835) | 1.72991 ± 0.0147503 (W 0.0106145) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 58.6117 ± 0.119157 (W 0.0578728) | 60.4668 ± 0.522052 (W 0.0622389) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 58.6925 ± 0.0389718 (W 0.0733668) | 60.7047 ± 0.0970076 (W 0.0664266) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 54.9207 ± 0.137378 (W 0.0417511) | 56.7979 ± 0.0383272 (W 0.115024) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 55.1269 ± 0.205319 (W 0.0757307) | 56.9205 ± 0.0437308 (W 0.0413985) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.44857 ± 0.00152225 (W 0.00123774) | 1.71502 ± 0.00339261 (W 0.00472056) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.4527 ± 0.00542011 (W 0.00251728) | 1.7186 ± 0.0030962 (W 0.00691132) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.056018 ± 0.000164621 (W 0.000143385) | 0.069178 ± 0.000317228 (W 9.51693e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056278 ± 0.000159478 (W 9.64946e-05) | 0.069328 ± 0.00032131 (W 8.01012e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.190044 ± 0.000355012 (W 0.00108283) | 0.263402 ± 0.00128882 (W 0.000759403) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.190304 ± 0.000773828 (W 0.000982678) | 0.263922 ± 0.000770556 (W 0.00085385) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.421257 ± 0.000200176 (W 0.00128447) | 0.62422 ± 0.000863964 (W 0.00117626) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.422667 ± 0.00149748 (W 0.0013177) | 0.64147 ± 0.00169155 (W 0.00203856) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.786785 ± 0.00132832 (W 0.00154026) | 1.28947 ± 0.00306666 (W 0.00136369) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.787805 ± 0.00125315 (W 0.00119483) | 1.28942 ± 0.00315511 (W 0.00125767) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 3.9453 ± 0.00443654 (W 0.00364968) | 5.76652 ± 0.00501314 (W 0.00216205) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 3.94423 ± 0.00307871 (W 0.00400371) | 5.7732 ± 0.00985707 (W 0.00280464) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 24.236 ± 0.0650776 (W 0.0311186) | 32.2843 ± 0.0370915 (W 0.0358263) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 24.2927 ± 0.0451166 (W 0.0328937) | 32.2975 ± 0.0469333 (W 0.0206308) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.008789 ± 5.22526e-05 (W 7.49953e-05) | 0.009109 ± 3.59212e-05 (W 7.24452e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00878 ± 2.08167e-05 (W 4.85201e-05) | 0.009089 ± 2.09841e-05 (W 5.24404e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040289 ± 0.000160935 (W 0.000104098) | 0.042128 ± 8.00021e-05 (W 0.000128722) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040279 ± 0.000115326 (W 0.000763344) | 0.042099 ± 0.0001249 (W 0.000940284) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.111706 ± 0.000275893 (W 0.00118764) | 0.116047 ± 0.000155597 (W 0.000180874) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.111727 ± 5.64535e-05 (W 0.000832801) | 0.115927 ± 0.000144362 (W 0.000651454) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.228772 ± 0.000941016 (W 0.0015423) | 0.236602 ± 0.00015885 (W 0.00119902) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.228453 ± 0.00112434 (W 0.000985101) | 0.236452 ± 0.00100201 (W 0.00140665) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.54701 ± 0.00403056 (W 0.00233837) | 1.52046 ± 0.00490452 (W 0.00126094) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.54887 ± 0.00338203 (W 0.00607536) | 1.51904 ± 0.00244018 (W 0.00260865) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.9211 ± 0.008623 (W 0.0124102) | 10.912 ± 0.0240163 (W 0.00745383) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.9225 ± 0.0146571 (W 0.00657143) | 10.8931 ± 0.0170281 (W 0.00489427) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.403497 ± 0.0009608 (W 0.00159468) | 0.406058 ± 0.000800592 (W 0.0021583) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.405977 ± 0.00172017 (W 0.00172025) | 0.405617 ± 0.000397895 (W 0.00140515) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 23.7696 ± 0.018074 (W 0.0275829) | 23.5283 ± 0.113955 (W 0.0254392) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 23.8832 ± 0.0186951 (W 0.0368409) | 23.5434 ± 0.0415114 (W 0.0313452) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00619 ± 3.50761e-05 (W 3.04664e-05) | 0.005409 ± 2.51064e-05 (W 3.59054e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0073 ± 4.14769e-05 (W 5.97846e-05) | 0.00631 ± 5.68624e-05 (W 5.79155e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.022239 ± 0.000194526 (W 0.000109221) | 0.01972 ± 0.000510696 (W 8.04748e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02476 ± 0.000166764 (W 0.000150211) | 0.02214 ± 8.63153e-05 (W 9.87988e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.050148 ± 0.00039357 (W 0.000148867) | 0.045499 ± 0.000281603 (W 0.000153419) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.054568 ± 0.000392471 (W 0.000178561) | 0.054468 ± 6.37207e-05 (W 0.000185198) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.096407 ± 0.00035473 (W 0.000409292) | 0.088277 ± 0.000771643 (W 0.000307565) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.103047 ± 0.000154727 (W 0.000319919) | 0.094657 ± 0.000290057 (W 0.000335976) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.507364 ± 0.000844452 (W 0.0016054) | 0.477725 ± 0.00319988 (W 0.00201156) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.696518 ± 0.00382227 (W 0.00145698) | 0.667259 ± 0.0027312 (W 0.0036582) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.04353 ± 0.00589486 (W 0.00252368) | 3.25207 ± 0.00682518 (W 0.00647767) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.83961 ± 0.0124319 (W 0.00265639) | 3.9687 ± 0.0277735 (W 0.0070497) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.277802 ± 0.000856468 (W 0.000870958) | 0.271472 ± 0.00133568 (W 0.00144706) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.287811 ± 0.00293422 (W 0.00202937) | 0.280581 ± 0.00311821 (W 0.00335443) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.6988 ± 0.0237987 (W 0.0163247) | 8.65447 ± 0.0889707 (W 0.0137297) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.78486 ± 0.0197027 (W 0.00563706) | 8.80406 ± 0.0300766 (W 0.0207231) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.78902 ± 0.00724924 (W 0.0103378) | 9.24552 ± 0.0568492 (W 0.00962439) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 9.98148 ± 0.00377513 (W 0.00733667) | 9.28785 ± 0.0371808 (W 0.0126546) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.304531 ± 0.00145025 (W 0.00176371) | 0.293261 ± 0.00247227 (W 0.00128693) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.31662 ± 0.00118154 (W 0.00138198) | 0.30337 ± 0.00261868 (W 0.00140746) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00822 ± 1e-05 (W 3.29272e-05) | 0.007209 ± 0.000243982 (W 3.23141e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00928 ± 7.13933e-05 (W 5.32851e-05) | 0.00808 ± 6.15386e-05 (W 4.20749e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.038098 ± 0.00293934 (W 7.25831e-05) | 0.034648 ± 5.04017e-05 (W 8.33978e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040129 ± 0.000298581 (W 7.7519e-05) | 0.037119 ± 0.000130128 (W 3.07604e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.107036 ± 0.000345789 (W 0.000607027) | 0.099747 ± 0.000170392 (W 8.06982e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.115387 ± 0.000244043 (W 0.00111753) | 0.108916 ± 0.000178942 (W 0.00159423) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.236532 ± 0.000371124 (W 0.00163101) | 0.234053 ± 0.00221274 (W 0.00168714) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.263501 ± 0.00384079 (W 0.00101854) | 0.263271 ± 0.000559026 (W 0.00146557) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.59588 ± 0.0194143 (W 0.00820036) | 2.08297 ± 0.0158511 (W 0.00482377) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.72349 ± 0.0144783 (W 0.00318746) | 2.22986 ± 0.049571 (W 0.00600715) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.6533 ± 0.227794 (W 0.0253763) | 16.7902 ± 0.0480836 (W 0.0217297) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 13.0326 ± 0.133375 (W 0.0723215) | 16.9354 ± 0.166345 (W 0.0337319) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.592932 ± 0.000731082 (W 0.00156747) | 0.606891 ± 0.00189922 (W 0.00192158) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.594581 ± 0.00116128 (W 0.00135604) | 0.610521 ± 0.00112777 (W 0.00175679) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 34.4619 ± 0.0634341 (W 0.0494163) | 35.0765 ± 0.118021 (W 0.0401331) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 32.9392 ± 0.187856 (W 0.0352927) | 33.4508 ± 2.18613 (W 0.022748) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 41.3572 ± 0.206409 (W 0.0479575) | 52.0113 ± 0.246606 (W 0.0442526) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 36.7801 ± 0.143083 (W 0.0773816) | 47.148 ± 1.54639 (W 0.0252837) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.817854 ± 0.0146341 (W 0.001592) | 0.804265 ± 0.00221508 (W 0.00244688) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.796975 ± 0.000788691 (W 0.00128955) | 0.800965 ± 0.00438509 (W 0.0018827) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00763 ± 2.51661e-05 (W 2.97187e-05) | 0.00762 ± 3.66106e-05 (W 3.5402e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0081 ± 1.73205e-05 (W 3.54711e-05) | 0.00809 ± 2.0502e-05 (W 6.06317e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043419 ± 2.85832e-05 (W 0.000132462) | 0.043339 ± 9.06661e-05 (W 9.27319e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044599 ± 5.11892e-05 (W 0.000146394) | 0.044608 ± 7.59627e-05 (W 0.000129485) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064338 ± 0.000135277 (W 0.000143631) | 0.065008 ± 0.000108167 (W 0.000177989) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066738 ± 4.50925e-05 (W 0.000121737) | 0.067757 ± 4.59384e-05 (W 0.000843629) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.117187 ± 8.54225e-05 (W 0.000833051) | 0.118886 ± 0.000182008 (W 0.000475419) | - | · | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120616 ± 0.000215686 (W 0.000599016) | 0.122736 ± 0.000192632 (W 0.000896455) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.401268 ± 0.000168138 (W 0.0013595) | 0.412887 ± 0.000504985 (W 0.0013022) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.415788 ± 0.00149312 (W 0.000971558) | 0.428116 ± 0.00115833 (W 0.00138825) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.88999 ± 0.00343979 (W 0.00243424) | 1.95097 ± 0.00662264 (W 0.0010855) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.93588 ± 0.00230975 (W 0.00226359) | 2.00354 ± 0.00266222 (W 0.000575679) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0008 ± 1e-05 (W 1.78885e-05) | 0.00077 ± 1.1547e-05 (W 1.30384e-05) | 0.00074 ± 5.7735e-06 (W 1.81659e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00181 ± 1e-05 (W 1.94936e-05) | 0.00176 ± 1.57162e-05 (W 2.28298e-05) | 0.00148 ± 1.52753e-05 (W 1.78885e-05) | · | 🔴 colmat 1.22× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0034 ± 1e-05 (W 3.39116e-05) | 0.00331 ± 3.05505e-05 (W 3.16228e-05) | 0.002389 ± 2.00083e-05 (W 2.16795e-05) | · | 🔴 colmat 1.42× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00468 ± 9.50438e-06 (W 2.93292e-05) | 0.00459 ± 1e-05 (W 3.11448e-05) | 0.00348 ± 6.08276e-06 (W 1.58177e-05) | · | 🔴 colmat 1.34× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01047 ± 0.000109576 (W 8.15862e-05) | 0.01029 ± 7.50555e-05 (W 5.59044e-05) | 0.00959 ± 6.29312e-05 (W 4.06227e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.037779 ± 0.000273008 (W 0.000334219) | 0.037069 ± 0.000644236 (W 0.000603711) | 0.031429 ± 0.000382143 (W 0.000159123) | · | 🔴 colmat 1.20× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0069 ± 7.29178e-05 (W 1.54013e-05) | 0.00606 ± 0.000137961 (W 4.08069e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00806 ± 4e-05 (W 5.97512e-05) | 0.00718 ± 1.0504e-05 (W 3.12442e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.023029 ± 5.32948e-05 (W 5.73254e-05) | 0.02081 ± 3.52184e-05 (W 0.000750056) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025349 ± 9.84886e-05 (W 9.93338e-05) | 0.023149 ± 6.1101e-05 (W 4.27937e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.051009 ± 0.000205257 (W 8.49194e-05) | 0.047318 ± 9.43416e-05 (W 0.000136738) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.055218 ± 0.0002405 (W 8.23966e-05) | 0.056108 ± 0.000501431 (W 0.00150396) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.095527 ± 0.000375278 (W 0.000125778) | 0.088818 ± 0.000214516 (W 0.000326655) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.101207 ± 0.000326241 (W 0.000102714) | 0.120906 ± 0.000416378 (W 0.00104261) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.495174 ± 0.00323093 (W 0.00143404) | 0.461115 ± 0.000686299 (W 0.00245997) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.525392 ± 0.00142598 (W 0.0012396) | 0.654338 ± 0.0040415 (W 0.0029569) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.98348 ± 0.0164579 (W 0.00227885) | 2.98712 ± 0.00540677 (W 0.00745018) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.07307 ± 0.00294641 (W 0.00156906) | 3.83965 ± 0.00286629 (W 0.0063144) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00907 ± 9.89966e-05 (W 3.00865e-05) | 0.017509 ± 6.245e-05 (W 8.00831e-05) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.039819 ± 0.000166224 (W 7.38803e-05) | 0.070137 ± 0.000285337 (W 0.00111981) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.105366 ± 0.00295578 (W 0.00011937) | 0.157255 ± 7.0946e-05 (W 0.000868316) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.221552 ± 0.00408342 (W 0.00107955) | 0.280031 ± 0.00155 (W 0.000795554) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.113 ± 0.00157203 (W 0.00100483) | 1.20954 ± 0.00441535 (W 0.000711753) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.16458 ± 0.0163943 (W 0.00587069) | 6.53759 ± 0.00767272 (W 0.00591634) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.581432 ± 0.001606 (W 0.00165152) | 0.774657 ± 0.000485871 (W 0.00162948) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 19.1534 ± 0.0443369 (W 0.0104767) | 21.0868 ± 0.0502397 (W 0.00609921) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 19.7296 ± 0.0793559 (W 0.0147294) | 19.9928 ± 0.0888266 (W 0.0167517) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.611871 ± 0.00166506 (W 0.00326705) | 0.61653 ± 0.0011033 (W 0.00200386) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021269 ± 0.000136137 (W 4.36028e-05) | 0.031399 ± 0.000137961 (W 0.000138311) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.022849 ± 3.78594e-05 (W 6.71804e-05) | 0.032999 ± 0.0002 (W 0.000789797) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.085168 ± 0.0016705 (W 0.000131903) | 0.115056 ± 0.000153731 (W 0.000157865) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.088987 ± 0.0017542 (W 0.000156946) | 0.120046 ± 0.000730365 (W 0.00149822) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.214883 ± 0.000651038 (W 0.000949329) | 0.267551 ± 0.00117472 (W 0.00121585) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.239023 ± 0.000346497 (W 0.00134948) | 0.291681 ± 0.000940266 (W 0.00164284) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.442526 ± 0.00121923 (W 0.000862688) | 0.512864 ± 0.001265 (W 0.00128256) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.502154 ± 0.00570594 (W 0.00215268) | 0.566872 ± 0.00118496 (W 0.00110093) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.25636 ± 0.0016049 (W 0.00353406) | 2.37511 ± 0.00799121 (W 0.0028177) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.54936 ± 0.00743777 (W 0.0025643) | 2.67202 ± 0.00869799 (W 0.00282467) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 14.0669 ± 0.0234044 (W 0.00722989) | 14.5976 ± 0.0593598 (W 0.00793682) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 14.9924 ± 0.0109258 (W 0.0123674) | 15.6409 ± 0.0363448 (W 0.0106112) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.04344 ± 0.00243444 (W 0.00101757) | 1.19877 ± 0.000712592 (W 0.00352582) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.22245 ± 0.000857088 (W 0.0028472) | 1.42827 ± 0.0050961 (W 0.00295668) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 47.307 ± 0.15072 (W 0.0192346) | 45.6509 ± 0.809969 (W 0.034135) | - | · | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 49.4783 ± 0.0307706 (W 0.0333218) | 49.012 ± 0.152814 (W 0.126656) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 20.9368 ± 0.0188155 (W 0.0109165) | 21.1327 ± 0.0437609 (W 0.0259144) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 21.004 ± 0.0266872 (W 0.0149007) | 21.6116 ± 0.0707334 (W 0.0203374) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.64906 ± 0.00244862 (W 0.00185577) | 0.656519 ± 0.00025552 (W 0.00134814) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.65483 ± 0.000559294 (W 0.00147104) | 0.670768 ± 0.00308634 (W 0.00152767) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038559 ± 0.000332682 (W 7.50413e-05) | 0.078677 ± 0.000278927 (W 0.000869114) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.038739 ± 0.000111894 (W 6.38686e-05) | 0.078937 ± 0.000181357 (W 9.69758e-05) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.141095 ± 0.00111033 (W 0.00100437) | 0.29847 ± 0.000505206 (W 0.00101292) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.141655 ± 0.000430155 (W 0.00110454) | 0.298561 ± 0.000257003 (W 0.00135818) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.345729 ± 0.00121911 (W 0.00122822) | 0.688209 ± 0.00105836 (W 0.0016368) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.344879 ± 0.000800021 (W 0.0012241) | 0.690498 ± 0.000430535 (W 0.00130074) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.662209 ± 0.00164416 (W 0.000828523) | 1.38172 ± 0.00600973 (W 0.00164197) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.661509 ± 0.00127445 (W 0.00140349) | 1.37758 ± 0.00443793 (W 0.00173216) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.33589 ± 0.0125325 (W 0.0051637) | 7.30871 ± 0.0471198 (W 0.0329278) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.34617 ± 0.00450679 (W 0.00544371) | 7.30919 ± 0.0143017 (W 0.0154004) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 21.1386 ± 0.0136228 (W 0.0189877) | 45.7788 ± 0.102988 (W 0.0833069) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 21.1912 ± 0.0555022 (W 0.0226616) | 45.5832 ± 0.0717178 (W 0.0614375) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.783315 ± 0.00260511 (W 0.00123584) | 1.10918 ± 0.00150461 (W 0.000947583) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.783085 ± 0.00221436 (W 0.00217804) | 1.10881 ± 0.000997472 (W 0.00165171) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 23.3597 ± 0.023393 (W 0.011865) | 28.4463 ± 0.549387 (W 0.0276694) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 23.3691 ± 0.118801 (W 0.0455841) | 28.4983 ± 0.0331949 (W 0.0576096) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.3796 ± 0.0619914 (W 0.037868) | 32.4593 ± 0.07969 (W 0.0389506) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.4169 ± 0.0521339 (W 0.0390492) | 32.4441 ± 0.0212853 (W 0.0255824) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.833514 ± 0.00141189 (W 0.00331147) | 1.16018 ± 0.00110659 (W 0.00512476) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.836054 ± 0.00509765 (W 0.00394721) | 1.15966 ± 0.00305018 (W 0.00388874) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100046 ± 0.00136751 (W 0.000182752) | 0.114797 ± 0.000222816 (W 0.000803911) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100727 ± 0.000715844 (W 0.000151394) | 0.116047 ± 0.00181855 (W 0.00134241) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.365328 ± 0.0024532 (W 0.00112173) | 0.444406 ± 0.00672703 (W 0.0013719) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.366038 ± 0.00022723 (W 0.00105652) | 0.464185 ± 0.000789684 (W 0.00364412) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.845603 ± 0.00146 (W 0.00163346) | 1.30302 ± 0.00446015 (W 0.00200738) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.846294 ± 0.000591836 (W 0.00439992) | 1.30022 ± 0.00391022 (W 0.00121865) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.5813 ± 0.00420186 (W 0.00196125) | 2.05237 ± 0.007891 (W 0.00432071) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.5897 ± 0.000877576 (W 0.00240115) | 2.04939 ± 0.000290964 (W 0.00532615) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.51587 ± 0.0153939 (W 0.0045286) | 10.8479 ± 0.0323206 (W 0.023653) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.55446 ± 0.0154189 (W 0.0124586) | 10.9256 ± 0.0270382 (W 0.039618) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 46.6395 ± 0.0140299 (W 0.175857) | 67.3003 ± 0.334878 (W 0.0596116) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 47.0915 ± 0.161657 (W 0.0327349) | 67.0254 ± 0.178887 (W 0.0970791) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.43596 ± 0.000628016 (W 0.00157108) | 1.69687 ± 0.0112667 (W 0.00368012) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.4383 ± 0.00269438 (W 0.002981) | 1.6987 ± 0.00251435 (W 0.0023387) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 54.533 ± 0.270519 (W 0.0984435) | 56.5247 ± 0.712848 (W 0.0736786) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 54.6326 ± 0.0546412 (W 0.074289) | 56.6055 ± 0.759092 (W 0.0391351) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 59.0735 ± 1.09077 (W 0.344124) | 60.7813 ± 0.121293 (W 0.148555) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 59.0832 ± 0.213036 (W 0.116709) | 60.8886 ± 0.0812172 (W 0.0946232) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.50766 ± 0.00210644 (W 0.00459506) | 1.73812 ± 0.000912737 (W 0.00190089) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.51119 ± 0.00261078 (W 0.00720392) | 1.74929 ± 0.00124585 (W 0.00300957) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.056348 ± 0.000214554 (W 8.36971e-05) | 0.068938 ± 0.000268576 (W 8.8075e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056458 ± 0.000181475 (W 0.000104672) | 0.069577 ± 0.000139429 (W 8.45175e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.189484 ± 0.000251595 (W 0.00120734) | 0.263691 ± 0.000520128 (W 0.000900826) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.190314 ± 0.000264575 (W 0.00103543) | 0.264352 ± 0.00081347 (W 0.00109934) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.421756 ± 0.0016156 (W 0.00115701) | 0.62412 ± 0.000710845 (W 0.00128847) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.422227 ± 0.00107559 (W 0.00137318) | 0.63971 ± 0.00352611 (W 0.00237238) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.783005 ± 0.00188639 (W 0.0010255) | 1.28751 ± 0.0032031 (W 0.00127533) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.782365 ± 0.00151565 (W 0.000853406) | 1.29032 ± 0.00215416 (W 0.00147956) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 3.92306 ± 0.00119093 (W 0.00197186) | 5.73009 ± 0.00551741 (W 0.00433754) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 3.92211 ± 0.00572092 (W 0.00172092) | 5.73502 ± 0.0029429 (W 0.00290432) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 24.1477 ± 0.0365926 (W 0.0275275) | 30.8105 ± 0.115092 (W 0.0303909) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 24.2306 ± 0.0837066 (W 0.018246) | 30.8981 ± 0.0252188 (W 0.0359756) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00896 ± 3.21455e-05 (W 4.9952e-05) | 0.00926 ± 8.92767e-05 (W 7.63544e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.011809 ± 0.00018221 (W 1.97053e-05) | 0.009289 ± 8.52467e-05 (W 3.36155e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040289 ± 0.000163147 (W 0.000147707) | 0.042358 ± 0.000152513 (W 7.19041e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040188 ± 0.000130424 (W 0.000100714) | 0.042278 ± 9.15442e-05 (W 0.000874163) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.114007 ± 0.000496166 (W 0.000896299) | 0.118366 ± 0.000740428 (W 0.000922963) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.114726 ± 0.000380487 (W 0.000809259) | 0.118086 ± 0.000412517 (W 0.00106856) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.228372 ± 0.00103779 (W 0.000828374) | 0.237582 ± 0.00019975 (W 0.00115791) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.228073 ± 0.000953537 (W 0.00122728) | 0.237662 ± 8.5049e-05 (W 0.000783269) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.57389 ± 0.0128499 (W 0.00167402) | 1.54565 ± 0.0158732 (W 0.00128744) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.5777 ± 0.0081015 (W 0.00212561) | 1.5253 ± 0.0201092 (W 0.000993287) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.8472 ± 0.0194671 (W 0.00959346) | 10.8584 ± 0.0133159 (W 0.0293401) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.8464 ± 0.0159455 (W 0.00935912) | 10.8604 ± 0.0275064 (W 0.0196189) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.428767 ± 0.00127555 (W 0.00164824) | 0.429947 ± 0.00121858 (W 0.00184496) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.426677 ± 0.000763381 (W 0.00142412) | 0.430107 ± 0.000450533 (W 0.00286267) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 24.2578 ± 0.198236 (W 0.0293975) | 24.0731 ± 0.775917 (W 0.0473409) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 24.5877 ± 0.961283 (W 0.0310402) | 24.0852 ± 1.08798 (W 0.022275) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- measured binary SHA-256: `f9a859dae3a721f36678883e04c5c59c4d143731cea328d1382a92b33dd02229`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms aocl --threads 1 --label p177.6-small-aocl-t1`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261229T223244Z-p177.6-small-aocl-t1/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.2.0; kernel dispatched to `blis=zen5, flame=avx512`; openmp threading; config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`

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
  - 1T: min 2958013 kHz, mean 2976353.753 kHz, median 2976373.5 kHz; max 69.85 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 15800 sample(s))
</details>
